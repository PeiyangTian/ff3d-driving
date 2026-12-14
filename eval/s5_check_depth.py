"""Check a completed S5 reconstruction against LiDAR before scaling up.

Usage: python eval/s5_check_depth.py MODEL clips.json --out check.json
Uses the existing depth.collect and depth_errors path after lift.py MODEL lidar.
This does not tune any parameter; mini only is the intended preprocessing gate.
"""
import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from depth import MARGIN_PX, collect
from metrics import depth_errors
from nuscenes_io import OUT, frame, lidar_in_camera, load_clips


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("model")
    ap.add_argument("clips")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    clips = load_clips(args.clips)
    lidar = {}
    kernel = np.ones((2 * MARGIN_PX + 1,) * 2, np.uint8)
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        uv, xyz = lidar_in_camera(f["token"])
        lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
        with np.load(f"{OUT}/masks/oracle_gt/{clip['clip_id']}.npz") as masks:
            covered = masks["masks"][clip["ref_index"]].any(0)
        background = ~cv2.dilate(covered.astype(np.uint8), kernel).astype(bool)
        lidar[clip["clip_id"]] = (f["size"], lu, lv, xyz[:, 2], covered[lv, lu], background[lv, lu])
    d = collect(f"{args.model}/lidar", "oracle_gt", clips, lidar)
    summary = {"model": args.model, "n_clips": len(clips), "mini_smoke_only": True,
               "background": depth_errors(d["pred"][d["background"]], d["lidar"][d["background"]])}
    args.out.write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
