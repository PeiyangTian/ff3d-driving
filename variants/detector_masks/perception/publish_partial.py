"""Publish explicitly PARTIAL P1 readiness for completed clips; never touch the full-val gate.

Usage: ff3d_set val; python perception/publish_partial.py --project $P --minimum 950
Checks ZIP headers/small arrays/provenance. Full retention/IoU audits remain the P1 coordinator's job.
"""
import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
from common import atomic_json, sha256


def header(path, key):
    with zipfile.ZipFile(path) as z, z.open(key + ".npy") as f:
        version = np.lib.format.read_magic(f)
        shape, _, dtype = np.lib.format._read_array_header(f, version)
    return shape, dtype


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True)
    ap.add_argument("--minimum", type=int, default=950)
    args = ap.parse_args()
    p = Path(args.project)
    run = p / "runs/s3"
    intended = run / "p1/val_all.json"
    full = json.loads(intended.read_text())
    sources = ["oracle_gt_video", "gdino_sam2_video", "movable_union_gdino_v1"]
    root = p / "root/outputs/val/masks"
    clips = [c for c in full if all((root / s / f"{c['clip_id']}.npz").exists() for s in sources)]
    if len(clips) < args.minimum:
        raise SystemExit(f"Only {len(clips)} complete clips; require {args.minimum}")
    revisions = {}
    for clip in clips:
        t = len(clip["sample_data_tokens"])
        for source in sources:
            path = root / source / f"{clip['clip_id']}.npz"
            shape, dtype = header(path, "movable_union")
            assert shape == (t, 900, 1600) and dtype == bool, path
            with np.load(path) as a:
                meta = json.loads(str(a["metadata"]))
                assert not meta["dirty"], path
                rev = meta["git_revision"]
                revisions[rev] = revisions.get(rev, 0) + 1
                if source == "movable_union_gdino_v1":
                    assert a["counts"].shape == (t,) and (a["counts"] >= 0).all(), path
                else:
                    mshape, mdtype = header(path, "masks")
                    k = len(a["track_ids"])
                    assert mshape == (t, k, 900, 1600) and mdtype == bool, path
                    assert a["labels"].shape == (k,) and a["scores"].shape == (t, k), path
                    assert a["boxes"].shape == (k, 4) and np.isfinite(a["boxes"]).all(), path
                    assert np.isfinite(a["scores"]).all() and (a["scores"] >= 0).all(), path
                    if source == "oracle_gt_video":
                        assert a["gt_instance_tokens"].shape == (k,) and a["gt_ann_tokens"].shape == (k,), path
    from datetime import datetime
    folder = run / f"partial_val_{len(clips):04d}"
    folder.mkdir(parents=True, exist_ok=True)
    clip_path = folder / "clips.json"
    atomic_json(clip_path, clips)
    record = {"partial": True, "time": datetime.now().astimezone().isoformat(timespec="seconds"),
              "clips": len(clips), "scenes": len({c["scene"] for c in clips}), "declared_clips": len(full),
              "clip_list": str(clip_path), "clip_list_sha256": sha256(clip_path),
              "intended_clip_list": str(intended), "intended_sha256": sha256(intended),
              "sources": sources, "artifact_revisions": revisions,
              "verification": "ZIP array headers, small-array shapes/finiteness, clean producer provenance. Deep 138-clip audits passed separately; full retention/IoU audit remains pending.",
              "deep_audits": [str(run / f"audit_first_val_{s}/summary.json") for s in sources[:2]]}
    atomic_json(folder / "readiness.json", record)
    atomic_json(p / "gates/s3_video_masks_partial_ready", record)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
