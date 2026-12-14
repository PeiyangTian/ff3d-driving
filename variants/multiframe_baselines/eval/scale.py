"""Audit per-clip scale against the same model's LiDAR-fitted scale.

Usage: python eval/scale.py vggt cut3r mast3r monst3r dav2_metric --unit scene
Writes eval/oracle_gt/scale.md and scale.json. Multiplicative 10% means 1/1.1 < ratio < 1.1,
matching the Nov 30 protocol. Missing scales remain in the reported failure denominator.
"""
import argparse
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
from metrics import cluster_bootstrap  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402

SCALES = ("ego_motion", "ego_or_ground", "mono_depth_focal", "ground_plane", "mono_depth", "native")


def finite_median(a):
    a = a[np.isfinite(a)]
    return float(np.median(a)) if len(a) else float("nan")


def finite_within(a):
    a = a[np.isfinite(a)]
    return float(np.mean(np.abs(np.log(a)) < np.log(1.1))) if len(a) else float("nan")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("models", nargs="+")
    ap.add_argument("--unit", choices=("scene", "clip"), default="scene")
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--name", default="scale")
    args = ap.parse_args()
    clips = load_clips()
    units = list(dict.fromkeys(c["scene" if args.unit == "scene" else "clip_id"] for c in clips))
    output = Path(OUT) / "eval/oracle_gt"
    output.mkdir(parents=True, exist_ok=True)
    summary = []
    md = [f"# Scale accuracy, {len(clips)} clips, bootstrap unit {args.unit}", "",
          "Ratios are scale / LiDAR-fitted scale on the same clip. Within 10% means 1/1.1 < ratio < 1.1. "
          "Missing scales do not enter ratio statistics. All declared scenes, including empty clusters, "
          f"enter the {args.boot}-resample 95% scene bootstrap (seed 0).", "",
          "| model / scale | available / total | missing | median ratio [95% CI] | within 10% [95% CI] |",
          "|---|---|---|---|---|"]
    for model in args.models:
        for scale in SCALES:
            groups = {u: [] for u in units}
            ratios, missing, exists = [], 0, 0
            for c in clips:
                folder = Path(OUT) / f"lifted/oracle_gt/{model}"
                path = folder / scale / (c["clip_id"] + ".json")
                if not path.exists():
                    missing += 1
                    continue
                exists += 1
                measured = json.loads(path.read_text())["scale"]
                fitted = json.loads((folder / "lidar" / (c["clip_id"] + ".json")).read_text())["scale"]
                if measured is None or fitted is None or measured <= 0 or fitted <= 0 or not np.isfinite(measured / fitted):
                    missing += 1
                    continue
                ratio = measured / fitted
                ratios.append(ratio)
                groups[c["scene" if args.unit == "scene" else "clip_id"]].append(ratio)
            if not exists:
                continue
            arrays = [np.asarray(v, float) for v in groups.values()]
            med = finite_median(np.asarray(ratios))
            within = finite_within(np.asarray(ratios))
            ci_med = cluster_bootstrap(arrays, finite_median, args.boot)
            ci_within = cluster_bootstrap(arrays, finite_within, args.boot)
            row = dict(model=model, scale=scale, total=len(clips), available=len(ratios), missing=missing,
                       median_ratio=med, median_ci=ci_med, within_10=within, within_ci=ci_within)
            summary.append(row)
            md.append(f"| {model}/{scale} | {len(ratios)}/{len(clips)} | {missing / len(clips):.2%} | "
                      f"{med:.4f} [{ci_med[0]:.4f}, {ci_med[1]:.4f}] | "
                      f"{within:.2%} [{ci_within[0]:.2%}, {ci_within[1]:.2%}] |")
    (output / f"{args.name}.md").write_text("\n".join(md) + "\n")
    (output / f"{args.name}.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(output / f"{args.name}.md")


if __name__ == "__main__":
    main()
