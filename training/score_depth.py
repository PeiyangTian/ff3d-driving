"""Score a VGGT checkpoint's reference-frame depth against the LiDAR targets of a set of scenes, with the same
metrics as the training monitor: AbsRel and delta < 1.25 without alignment and after per-image median alignment,
on all LiDAR pixels and on pixels of car / pedestrian boxes, the predicted / LiDAR ratio by range, and the
ego-motion scale over the LiDAR scale. Used for the overfitting control: held-out train scenes against val scenes.
Per-scene values go to the JSON so that intervals can resample scenes.
Usage: python training/score_depth.py --weights <VGGT dir> [--ckpt best.pt] --targets <dir> --dataroot <nuscenes>
       --scenes-from <split or file of scene names> --out <json> [--every 2]"""
import argparse
import json
import os
import sys

import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "geometry"))
from common import depth_summary, load_vggt, reference_depth  # noqa: E402
from data import Clips, collate, scene_files  # noqa: E402
from lift import ego_motion_scale  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--weights", required=True)
ap.add_argument("--ckpt")
ap.add_argument("--targets", required=True)
ap.add_argument("--dataroot", required=True)
ap.add_argument("--scenes-from", required=True, help="an official split name, or a text file with one scene per line")
ap.add_argument("--every", type=int, default=2, help="every k-th keyframe is scored")
ap.add_argument("--out", required=True)
ap.add_argument("--workers", type=int, default=8)
ap.add_argument("--vram-gb", type=float, default=21)
args = ap.parse_args()
torch.cuda.set_per_process_memory_fraction(args.vram_gb * 2**30 / torch.cuda.get_device_properties(0).total_memory)

if os.path.exists(args.scenes_from):
    scenes = [s for s in open(args.scenes_from).read().split() if s]
else:
    from nuscenes.utils.splits import create_splits_scenes
    scenes = sorted(create_splits_scenes()[args.scenes_from])
data = Clips(scene_files(args.targets, scenes), args.dataroot, every=args.every)
model, depth_scale, _ = load_vggt(args.weights, args.ckpt)
print(f"{len(data)} clips from {len(set(data.scenes))} scenes; checkpoint {args.ckpt}; depth_scale {depth_scale}", flush=True)

preds, gts, cls, ego = [], [], [], []
loader = torch.utils.data.DataLoader(data, batch_size=1, collate_fn=collate, num_workers=args.workers)
with torch.no_grad():
    for b in loader:
        with torch.autocast("cuda", dtype=torch.bfloat16):
            depth, pose = reference_depth(model, b["images"].cuda(), with_pose=True)
        p = (depth[0].float() * depth_scale).flatten()[b["idx"][0].cuda()].cpu().numpy()
        preds.append(p)
        gts.append(b["z"][0].numpy())
        cls.append(b["cls"][0].numpy())
        s, _ = ego_motion_scale(pose[0].cpu().numpy(), b["poses"][0].numpy(), 0)
        ego.append(np.nan if s is None else s / (float(np.median(gts[-1] / p)) * depth_scale))

out = dict(ckpt=args.ckpt, weights=args.weights, n_clips=len(data), n_scenes=len(set(data.scenes)), every=args.every,
           raw=depth_summary(preds, gts, cls, False), aligned=depth_summary(preds, gts, cls, True), per_scene={})
ego = np.array(ego)
ok = np.isfinite(ego)
out["ego_over_lidar"] = dict(median=float(np.median(ego[ok])), within10=float(np.mean(np.abs(ego[ok] - 1) < 0.1)),
                             n=int(ok.sum()))
for s in sorted(set(data.scenes)):
    i = [k for k, sc in enumerate(data.scenes) if sc == s]
    out["per_scene"][s] = dict(n_clips=len(i), raw=depth_summary([preds[k] for k in i], [gts[k] for k in i],
                                                                  [cls[k] for k in i], False),
                               aligned=depth_summary([preds[k] for k in i], [gts[k] for k in i], [cls[k] for k in i], True))
os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
with open(args.out, "w") as fh:
    json.dump(out, fh, indent=1)
for mode in ("raw", "aligned"):
    m = out[mode]
    print(f"{mode:8s} AbsRel all {m['all/abs_rel']:.4f} car {m['car/abs_rel']:.4f} ped {m['pedestrian/abs_rel']:.4f} | "
          f"d1 all {m['all/delta1']:.3f} | ratio " + " ".join(f"{k.split('ratio_')[1]}:{v:.3f}" for k, v in m.items()
                                                          if k.startswith("all/ratio_")))
print("ego/LiDAR scale", out["ego_over_lidar"])
