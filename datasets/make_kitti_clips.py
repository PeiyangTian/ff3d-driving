"""Write a KITTI clips.json (format in docs/interfaces.md, with dataset "kitti" and frame tokens "<seq>/<idx>"):
8 consecutive frames at 10 Hz that end at the reference frame, a reference frame every 10 frames. Like the
nuScenes clips, a clip only uses the past. Frames without an image, scan or label file are skipped with the
clips that need them, and counted.
Run KITTI stages with FF3D_OUTPUT_SET=kitti so that clips, reconstructions and evaluations stay
apart from the nuScenes outputs.
Usage: FF3D_OUTPUT_SET=kitti python datasets/make_kitti_clips.py [--seqs 08 05 07 01] [--frames 8] [--every 10]"""
import argparse
import json
import os

import kitti_io
from nuscenes_io import OUT

ap = argparse.ArgumentParser()
ap.add_argument("--seqs", nargs="+", default=["08"])
ap.add_argument("--frames", type=int, default=8)
ap.add_argument("--every", type=int, default=10)
ap.add_argument("--out", default=f"{OUT}/clips.json")
args = ap.parse_args()

clips = []
for seq in args.seqs:
    d = kitti_io.seq_dir(seq)
    n = len(kitti_io.times(seq))
    present = [all(os.path.exists(f"{d}/{sub}/{i:06d}.{ext}")
                   for sub, ext in (("image_2", "png"), ("velodyne", "bin"), ("labels", "label"))) for i in range(n)]
    skipped = 0
    for ref in range(args.frames - 1, n, args.every):
        idx = list(range(ref - args.frames + 1, ref + 1))
        if not all(present[i] for i in idx):
            skipped += 1
            continue
        clips.append(dict(clip_id=f"kitti_{seq}_{ref:06d}", dataset="kitti", scene=seq, camera="image_2",
                          sample_data_tokens=[f"{seq}/{i:06d}" for i in idx], ref_index=args.frames - 1))
    print(f"sequence {seq}: {n} frames, {sum(c['scene'] == seq for c in clips)} clips, {skipped} skipped for missing files")

os.makedirs(os.path.dirname(args.out), exist_ok=True)
with open(args.out, "w") as f:
    json.dump(clips, f, indent=1)
print(len(clips), "clips ->", args.out)
