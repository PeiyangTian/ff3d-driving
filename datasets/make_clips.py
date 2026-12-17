"""Write causal nuScenes clips, optionally filtering to complete on-disk inputs.

Defaults reproduce the 47-clip mini baseline unchanged. Full sets:
  FF3D_NUSC_VERSION=v1.0-trainval FF3D_DATAROOT=/path/to/full FF3D_OUTPUT_SET=val \
    python datasets/make_clips.py --split val --every 2 --available-only
  ... FF3D_OUTPUT_SET=traincal python datasets/make_clips.py --split traincal --every 2
Use --scene-table and --selection-out to record the metadata-only stratification.
"""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path

import numpy as np

from nuscenes_io import NIGHT_PATTERN, OUT, RAIN_PATTERN, nusc, scene_conditions

MINI_SCENES = ["scene-0103", "scene-0916", "scene-0061", "scene-0553", "scene-1094"]
SEED = 543


def scene_rows(n):
    from nuscenes.utils.splits import create_splits_scenes
    splits = create_splits_scenes()
    train, val = set(splits["train"]), set(splits["val"])
    rows = []
    for scene in sorted(n.scene, key=lambda s: s["name"]):
        rows.append(dict(scene=scene["name"], split="val" if scene["name"] in val else
                         "train" if scene["name"] in train else "other",
                         location=n.get("log", scene["log_token"])["location"],
                         **scene_conditions(scene["description"]),
                         keyframes=scene["nbr_samples"], list="none", description=scene["description"]))
    return rows


def select_traincal(rows, seed=SEED):
    """Match val counts in location x night x rain strata using train metadata only.

    In an undersupplied stratum take every train scene there, then fill remaining places from
    the shuffled unused train pool. No images, labels, predictions or evaluation scores are used.
    """
    rng = np.random.default_rng(seed)
    groups = defaultdict(list)
    def strata(r):
        return r["location"], r["night"], r["rain"]
    target = Counter(strata(r) for r in rows if r["split"] == "val")
    for row in rows:
        if row["split"] == "train":
            groups[strata(row)].append(row["scene"])
    selected = []
    for key in sorted(target):
        pool = sorted(groups[key])
        rng.shuffle(pool)
        selected.extend(pool[:target[key]])
    remaining = sorted(r["scene"] for r in rows if r["split"] == "train" and r["scene"] not in selected)
    rng.shuffle(remaining)
    selected.extend(remaining[:sum(target.values()) - len(selected)])
    if len(selected) != 150 or len(set(selected)) != 150:
        raise ValueError(f"Expected 150 distinct traincal scenes, got {len(selected)}")
    return sorted(selected)


def make_clips(n, scenes, camera="CAM_FRONT", frames=8, every=4, stride=1):
    clips = []
    for scene in n.scene:
        if scene["name"] not in scenes:
            continue
        tok, k = scene["first_sample_token"], 0
        while tok:
            sample = n.get("sample", tok)
            if k % every == 0:
                tokens = [sample["data"][camera]]
                for _ in range(frames - 1):
                    previous = tokens[0]
                    for _ in range(stride):
                        previous = n.get("sample_data", previous)["prev"]
                        if not previous:
                            break
                    if not previous:
                        break
                    tokens.insert(0, previous)
                if len(tokens) == frames:
                    clips.append(dict(clip_id=f"{scene['name']}_{camera}_{k:03d}", dataset="nuscenes",
                                      scene=scene["name"], camera=camera,
                                      sample_data_tokens=tokens, ref_index=frames - 1))
            tok, k = sample["next"], k + 1
    return clips


def available(n, clip):
    ref = n.get("sample_data", clip["sample_data_tokens"][clip["ref_index"]])
    lidar = n.get("sample", ref["sample_token"])["data"]["LIDAR_TOP"]
    return all(Path(n.get_sample_data_path(t)).is_file() for t in clip["sample_data_tokens"] + [lidar])


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=1) + "\n")
    tmp.replace(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scenes", nargs="+")
    ap.add_argument("--split", choices=("val", "traincal", "train"))
    ap.add_argument("--camera", default="CAM_FRONT")
    ap.add_argument("--frames", type=int, default=8)
    ap.add_argument("--every", type=int, default=4)
    ap.add_argument("--stride", type=int, default=1)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--out", default=f"{OUT}/clips.json")
    ap.add_argument("--all-out", help="also record the intended list before input availability filtering")
    ap.add_argument("--available-only", action="store_true")
    ap.add_argument("--scene-table")
    ap.add_argument("--selection-out")
    args = ap.parse_args()
    if min(args.frames, args.every, args.stride) < 1:
        ap.error("frames, every and stride must be positive")
    if args.scenes and args.split:
        ap.error("Choose scenes or split")
    n = nusc()
    rows = scene_rows(n)
    selected = select_traincal(rows, args.seed) if args.split == "traincal" or args.scene_table or args.selection_out else []
    scenes = set(args.scenes or (selected if args.split == "traincal" else
                                [r["scene"] for r in rows if r["split"] == args.split] if args.split else MINI_SCENES))
    for row in rows:
        row["list"] = "val" if row["split"] == "val" else "traincal" if row["scene"] in selected else "none"
    if args.scene_table:
        Path(args.scene_table).parent.mkdir(parents=True, exist_ok=True)
        with open(args.scene_table, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    if args.selection_out:
        write_json(args.selection_out, dict(seed=args.seed, traincal=selected,
                   rule=dict(night=NIGHT_PATTERN, rain=RAIN_PATTERN, flags="case insensitive; after rain counts; independent"),
                   condition="night if night else rain if rain else day_clear",
                   stratification="location x night x rain; shuffled sorted pools; undersupply filled from unused train"))
    clips = make_clips(n, scenes, args.camera, args.frames, args.every, args.stride)
    total = len(clips)
    if args.all_out:
        write_json(args.all_out, clips)
    if args.available_only:
        clips = [c for c in clips if available(n, c)]
    write_json(args.out, clips)
    missing = sorted(scenes - {c["scene"] for c in clips})
    print(f"{len(clips)}/{total} clips from {len(scenes) - len(missing)}/{len(scenes)} scenes -> {args.out}")
    if missing:
        print("Missing scenes:", ", ".join(missing))


if __name__ == "__main__":
    main()
