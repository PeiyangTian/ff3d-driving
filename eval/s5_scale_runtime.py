"""Audit native metric scale and inference cost, with scene bootstrap intervals.

Usage: python eval/s5_scale_runtime.py MODEL [...] --out REPORT.md
Native/LiDAR-fit is 1 / fitted_scale. The within-10% convention matches the
existing baseline: abs(log(ratio)) < log(1.1). Seed 0, 1000 scene resamples.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
from metrics import cluster_bootstrap
from nuscenes_io import OUT, load_clips


def summarize(model, clips):
    rows = []
    for clip in clips:
        cid = clip["clip_id"]
        with np.load(f"{OUT}/recon/{model}/{cid}.npz") as r:
            row = {"scene": clip["scene"], "seconds": float(r["seconds"]), "vram_mb": float(r["vram_mb"])}
        with open(f"{OUT}/lifted/oracle_gt/{model}/lidar/{cid}.json") as stream:
            scale = json.load(stream)["scale"]
        assert scale is not None and np.isfinite(scale) and scale > 0
        row.update(native_over_lidar=1 / scale, within_10=abs(np.log(1 / scale)) < np.log(1.1))
        rows.append(row)
    scenes = sorted({r["scene"] for r in rows})
    result = {"model": model, "n_clips": len(rows), "n_scenes": len(scenes), "bootstrap_seed": 0,
              "peak_allocated_mib": max(r["vram_mb"] for r in rows)}
    for field, stat in [("native_over_lidar", np.median), ("within_10", np.mean), ("seconds", np.median)]:
        groups = [np.array([r[field] for r in rows if r["scene"] == s], float) for s in scenes]
        result[field] = {"value": float(stat(np.concatenate(groups))), "ci95_scene": cluster_bootstrap(groups, stat)}
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("models", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    results = [summarize(m, load_clips()) for m in args.models]
    md = ["# S5 native scale and runtime", "", "95% intervals: 1000 scene bootstrap resamples, seed 0.", "",
          "| model | clips | scenes | native / LiDAR fit | within 10% | seconds / clip | peak allocated MiB |",
          "|---|---:|---:|---|---|---|---:|"]
    for r in results:
        cells = []
        for field in ["native_over_lidar", "within_10", "seconds"]:
            v, (lo, hi) = r[field]["value"], r[field]["ci95_scene"]
            cells.append(f"{v:.3f} [{lo:.3f}, {hi:.3f}]")
        md.append(f"| {r['model']} | {r['n_clips']} | {r['n_scenes']} | " + " | ".join(cells) +
                  f" | {r['peak_allocated_mib']:.0f} |")
    args.out.write_text("\n".join(md) + "\n")
    args.out.with_suffix(".json").write_text(json.dumps(results, indent=2))
    print("\n".join(md))


if __name__ == "__main__":
    main()
