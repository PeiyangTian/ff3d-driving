"""Correct archived E4 gallery directions without recomputing or changing measured metrics.

Usage: python setup/s9_fix_galleries.py --run-dir /P/runs/s9/mini --out docs/results/s9/mini
Original gallery indices are retained in reporting_corrections/strict_sign; regenerate images in
a new examples_strict_sign directory to avoid leaving old, longer direction lists in place.
"""
import argparse
import csv
import shutil
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from s9_reporting import signed_extremes
from s9_utils import code_revision, json_write, sha256

METRICS = ("rotation_deg", "direction_deg", "ate_m", "ego_motion_abs_log_ratio", "depth_abs_rel_0_80")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    run, output = Path(args.run_dir), Path(args.out)
    archive = run / "reporting_corrections/strict_sign"
    archive.mkdir(parents=True, exist_ok=True)
    audit = {"source_revision": code_revision()[0], "metrics_recomputed": False, "variants": []}
    for folder in sorted((run / "tables").iterdir()):
        if not folder.is_dir():
            continue
        protected = ("summary.json", "clips.csv", "splits.csv", "manifest.json")
        before = {name: sha256(folder / name) for name in protected}
        backup = archive / (folder.name + "_extremes_original.json")
        if not backup.exists():
            shutil.copy2(folder / "extremes.json", backup)
        with (folder / "clips.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        for row in rows:
            for name in list(row):
                if name in ("scale_tiers", "evaluation_set", "partial_cohort"):
                    row.pop(name)
                elif name.endswith(("_0", "_1")) or name in ("dynamic_share", "ref_dynamic_share", "ego_speed"):
                    row[name] = int(row[name]) if name.startswith("depth_n_") else float(row[name])
        extremes, counts = {}, {}
        for metric in METRICS:
            extremes[metric], counts[metric] = signed_extremes(rows, metric)
        json_write(folder / "extremes.json", extremes)
        json_write(folder / "extremes_counts.json", counts)
        destination = output / folder.name
        destination.mkdir(parents=True, exist_ok=True)
        for name in ("extremes.json", "extremes_counts.json"):
            shutil.copy2(folder / name, destination / name)
        after = {name: sha256(folder / name) for name in protected}
        assert before == after
        audit["variants"].append({"variant": folder.name, "protected_sha256_before": before,
                                  "protected_sha256_after": after, "unchanged": True, "counts": counts})
    json_write(archive / "audit.json", audit)
    json_write(output / "gallery_correction_audit.json", audit)
    print(len(audit["variants"]), "gallery indices corrected; measured files unchanged")


if __name__ == "__main__":
    main()
