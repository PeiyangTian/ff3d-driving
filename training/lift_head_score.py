"""Write E6 per-object rows using the shared scorer; bootstrap tables are generated once by lift_head_report.

Usage: python training/lift_head_score.py oracle_gt model/scale+head --keys key,... --split val --name head_model_scale
"""
import argparse
import csv
import json
import os
import sys

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval", f"{CODE}/geometry", f"{CODE}/training"]
from lift_head import tier_of
from lift_head_features import can_speed
from localization import context, evaluate
from nuscenes_io import OUT, load_clips


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mask_source")
    ap.add_argument("run")
    ap.add_argument("--keys", required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--name", required=True)
    args = ap.parse_args()
    from nuscenes.utils.splits import create_splits_scenes
    allowed = set(create_splits_scenes()[args.split])
    clips = [c for c in load_clips() if c["scene"] in allowed]
    assert clips, "empty evaluation cohort"
    ctx = {c["clip_id"]: context(c) for c in clips}
    free = tier_of(args.run.removesuffix("+head")) == "lidar_free"
    speeds = {c["clip_id"]: can_speed(c) for c in clips} if free else {}
    folder = f"{OUT}/eval/{args.mask_source}/rows/{args.name}"
    os.makedirs(folder, exist_ok=True)
    for key in args.keys.split(","):
        rows, _ = evaluate(args.run, key, args.mask_source, clips, ctx)
        assert rows, "no scored objects"
        for row in rows:
            row["ego_speed_source"] = "can_bus" if free else "dataset_ego_poses"
            if free:
                row["ego_speed"] = speeds[row["clip"]]
        with open(f"{folder}/{args.run.replace('/', '_')}__{key}.csv", "w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        print(key, len(rows), flush=True)
    with open(f"{folder}/cohort.json", "w") as fh:
        json.dump({"clips": [c["clip_id"] for c in clips], "scenes": sorted({c["scene"] for c in clips}),
                       "split": args.split, "scorer": "eval/localization.evaluate"}, fh, indent=1)


if __name__ == "__main__":
    main()
