"""Read frozen reconstruction caches at the training target pixels; no additional val model inference.
These all-pixel raw/median-aligned diagnostics match the held-out monitor's definitions. The standard
eval/depth.py table remains the background/object-mask, scale-source evaluation.
Usage: python training/cache_scores.py --targets DIR --clips FILE --models vggt ... --out FILE
"""
import argparse
import json
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import depth_summary, model_pixel_index  # noqa: E402

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--targets", type=Path, required=True)
ap.add_argument("--clips", type=Path, required=True)
ap.add_argument("--models", nargs="+", required=True)
ap.add_argument("--out", type=Path, required=True)
args = ap.parse_args()
clips = json.loads(args.clips.read_text())
root = Path(os.environ["FF3D_ROOT"]) / "outputs" / os.environ["FF3D_OUTPUT_SET"]
by_scene = {}
for c in clips:
    by_scene.setdefault(c["scene"], []).append(c)
output = {}
for model in args.models:
    p_all, g_all, c_all, scene_scores = [], [], [], {}
    for scene, subset in by_scene.items():
        preds, gt, cls = [], [], []
        with np.load(args.targets / f"{scene}.npz") as target:
            ids = {str(cid): i for i, cid in enumerate(target["clip_ids"])}
            offsets = target["offsets"]
            for clip in subset:
                i = ids[clip["clip_id"]]
                a, b = offsets[i:i + 2]
                with np.load(root / "recon" / model / f"{clip['clip_id']}.npz") as rec:
                    depth = rec["depth"]
                index = model_pixel_index(target["uv"][a:b], target["size"], depth.shape)
                preds.append(depth.ravel()[index])
                gt.append(target["z"][a:b])
                cls.append(target["cls"][a:b])
        scene_scores[scene] = dict(n_clips=len(subset), raw=depth_summary(preds, gt, cls, False),
                                   aligned=depth_summary(preds, gt, cls, True))
        p_all += preds
        g_all += gt
        c_all += cls
    output[model] = dict(n_clips=len(clips), n_scenes=len(by_scene),
                         raw=depth_summary(p_all, g_all, c_all, False),
                         aligned=depth_summary(p_all, g_all, c_all, True), per_scene=scene_scores)
args.out.parent.mkdir(parents=True, exist_ok=True)
args.out.write_text(json.dumps(output, indent=1) + "\n")
