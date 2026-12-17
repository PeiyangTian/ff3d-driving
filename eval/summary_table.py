"""Model x scale matrix of recall at 2 m (with 95% intervals) and of the median error, from the per-object
rows that localization.py wrote. Prints Markdown, and LaTeX rows with --latex.
Usage: python eval/summary_table.py [mask_source] [--name localization] [--latex]"""
import argparse
import csv
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from metrics import cluster_bootstrap  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402

MODELS = (("vggt", "VGGT"), ("mast3r", "MASt3R (pairs)"), ("cut3r", "CUT3R"), ("monst3r", "MonST3R (pairs)"),
          ("dav2_metric", "Single-image metric depth"))
SCALES = (("lidar", "LiDAR fit"), ("ego_or_ground", "ego motion"), ("mono_depth_focal", "metric depth, focal-corrected"),
          ("ground_plane", "road plane"), ("mono_depth", "metric depth, as released"), ("native", "none"))

ap = argparse.ArgumentParser()
ap.add_argument("mask_source", nargs="?", default="oracle_gt")
ap.add_argument("--name", default="localization")
ap.add_argument("--key", default="center_prior")
ap.add_argument("--latex", action="store_true")
ap.add_argument("--unit", choices=("clip", "scene"), default="clip")
args = ap.parse_args()
folder = f"{OUT}/eval/{args.mask_source}/rows/{args.name}"


def cell(model, scale, label):
    """(recall at 2 m in %, interval low, interval high, median error) or None if the run was not scored."""
    path = f"{folder}/{model}_{scale}__{args.key}.csv"
    if not os.path.exists(path):
        return None
    clips = {c["scene"]: [] for c in load_clips()} if args.unit == "scene" else {}
    err = []
    for r in csv.DictReader(open(path)):
        if r["label"] == label:
            clips.setdefault(r[args.unit], []).append(r["hit@2"] == "True")
            err.append(float(r["err"]))
    groups = [np.array(v, float) for v in clips.values()]
    lo, hi = cluster_bootstrap(groups, np.mean, 1000)
    err = np.array(err)
    return 100 * np.concatenate(groups).mean(), 100 * lo, 100 * hi, float(np.median(err[np.isfinite(err)]))


for label in ("car", "pedestrian"):
    top = cell("lidar_oracle", "native", label)
    if args.latex:
        print(f"% {label}s: ceiling {top[0]:.0f}")
        for model, name in MODELS:
            cells = [cell(model, s, label) for s, _ in SCALES]
            print(f"{name} & " + " & ".join("--" if c is None else f"{c[0]:.0f}" for c in cells) + " \\\\")
        continue
    print(f"\n**{label.capitalize()}s**: recall at 2 m in % [95% interval], median error in m. "
          f"Ceiling (LiDAR in the mask): {top[0]:.0f} [{top[1]:.0f}, {top[2]:.0f}], {top[3]:.2f} m.\n")
    print("| depth from | " + " | ".join(n for _, n in SCALES) + " |")
    print("|---|" + "---|" * len(SCALES))
    for model, name in MODELS:
        cells = [cell(model, s, label) for s, _ in SCALES]
        print(f"| {name} | " + " | ".join("–" if c is None else f"{c[0]:.0f} [{c[1]:.0f}, {c[2]:.0f}], {c[3]:.2f}" for c in cells) + " |")
