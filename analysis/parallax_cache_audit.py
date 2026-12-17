"""Audit E8 required cache presence and deterministic first/middle/last tensor samples.

CPU only; no inference or metrics. Usage: python analysis/parallax_cache_audit.py
    --output-root /.../outputs/s12_val_<tag> --model cut3r --output /.../audit.json
NaN pose rows are intentional for unused frames; exactly frames_used must be finite.
"""
import argparse
import hashlib
import json
import os
import time
from datetime import datetime
from pathlib import Path

import numpy as np


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output-root', type=Path, required=True)
    ap.add_argument('--model', choices=['vggt', 'cut3r', 'pi3'], required=True)
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--wait', action='store_true')
    args = ap.parse_args()
    out = args.output_root
    common = json.loads((out / 's12/clips_common.json').read_text())
    ids = {c['clip_id'] for c in common}
    variants = ['n1', 'n2', 'n4', 'n8', 's2', 's4', 'shuf']
    counts = {}
    while True:
        for v in variants:
            counts[v] = len(ids.intersection(f.name[:-4] for f in os.scandir(out / f'recon/{args.model}_{v}')
                                            if f.name.endswith('.npz')))
        if all(n == len(ids) for n in counts.values()):
            break
        assert args.wait, counts
        time.sleep(60)
    samples = []
    for v in variants:
        records = {c['clip_id']: c for c in json.loads((out / f's12/clips_{v}.json').read_text())}
        for index in [0, len(common) // 2, len(common) - 1]:
            cid = common[index]['clip_id']
            rec = records[cid]
            order = ([rec['ref_index']] + rec['context_order'] if args.model == 'vggt'
                     else rec['context_order'] + [rec['ref_index']])
            path = out / f'recon/{args.model}_{v}/{cid}.npz'
            with np.load(path) as a:
                depth, pose = a['depth'], a['cam_to_world']
                assert depth.ndim == 2 and depth.size and np.isfinite(depth).all()
                assert (depth > 0).any()
                assert pose.shape == (len(rec['sample_data_tokens']), 4, 4)
                finite_rows = np.flatnonzero(np.isfinite(pose).all(axis=(1, 2))).tolist()
                assert finite_rows == sorted(rec['frames_used'])
                assert np.allclose(pose[finite_rows, 3], [0., 0., 0., 1.], atol=1e-6)
                rot = pose[finite_rows, :3, :3]
                orth = float(np.max(np.abs(rot @ np.swapaxes(rot, 1, 2) - np.eye(3))))
                assert orth < .001
                if 'input_order' in a:
                    assert a['input_order'].tolist() == order
                else:
                    assert v == 'n8', 'wrapper metadata missing'
                if 'sample_data_tokens' in a:
                    tokens = [t.decode() if isinstance(t, bytes) else str(t) for t in a['sample_data_tokens']]
                    assert tokens == rec['sample_data_tokens']
                compact = None
                if 'metadata_json' in a:
                    metadata = json.loads(a['metadata_json'].item())
                    compact = metadata.get('compact_cpu_transfer', False)
                    if args.model == 'cut3r':
                        assert compact is False, 'val compact-transfer path must remain disabled'
                conf = a.get('conf')
                if conf is not None:
                    assert conf.shape == depth.shape
                samples.append({'variant': v, 'clip_id': cid, 'depth_shape': list(depth.shape),
                                'depth_dtype': str(depth.dtype), 'depth_min': float(depth.min()),
                                'depth_max': float(depth.max()), 'positive_depth_fraction': float((depth > 0).mean()),
                                'confidence_finite': bool(np.isfinite(conf).all()) if conf is not None else None,
                                'pose_shape': list(pose.shape), 'finite_pose_rows': finite_rows,
                                'rotation_orthogonality_max_error': orth, 'ref_index': rec['ref_index'],
                                'input_order': order, 'compact_cpu_transfer': compact})
    root = Path(__file__).resolve().parents[1]
    result = {'type': 'full required-cache presence and sampled-format audit; no scientific metrics',
              'at': datetime.now().astimezone().isoformat(), 'clips': len(common),
              'scenes': len({c['scene'] for c in common}), 'model': args.model,
              'cache_counts_on_required_ids': counts, 'samples': samples,
              'wrapper_sha256': hashlib.sha256((root / 'geometry/recon_frames.py').read_bytes()).hexdigest(),
              'inference_seed': 543,
              'note': 'All required IDs present; tensor checks cover exactly first/middle/last per variant. Standard n8 reused.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(args.model, len(common), 'required clips; samples', len(samples), 'passed')


if __name__ == '__main__':
    main()
