"""Add the digest protocol's tiers/coverage to archived E4 reports without recomputing any metric.

Usage: python setup/s9_relabel.py --run-dir /P/runs/s9/mini --out docs/results/s9/mini
Numerical payloads are hashed before and after; original evaluator revisions remain in manifests.
"""
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from s9_reporting import TIER_NOTE, annotate_rows, coverage_info, render_tables
from s9_utils import code_revision, json_write

STAT_FIELDS = ("split", "metric", "unit", "n", "scenes", "scenes_with_data", "baseline", "masked", "delta", "ci")


def numerical_hash(rows):
    payload = [{k: r.get(k) for k in STAT_FIELDS} for r in rows]
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    run, output = Path(args.run_dir), Path(args.out)
    run_manifest = json.loads((run / "manifest.json").read_text())
    label = "mini smoke" if run_manifest["config"]["arguments"]["set"] == "mini" else "val"
    audit = []
    for folder in sorted((run / "tables").iterdir()):
        if not folder.is_dir():
            continue
        rows = json.loads((folder / "summary.json").read_text())
        before = numerical_hash(rows)
        annotate_rows(rows)
        after = numerical_hash(rows)
        assert before == after
        manifest = json.loads((folder / "manifest.json").read_text())
        coverage = coverage_info(manifest["config"]["clips"], {"set": label})
        manifest["config"].update(coverage=coverage, scale_tier_note=TIER_NOTE)
        manifest["reporting_update"] = {"source_revision": code_revision()[0], "numeric_payload_sha256": before,
                                        "metrics_recomputed": False}
        json_write(folder / "summary.json", rows)
        json_write(folder / "manifest.json", manifest)
        render_tables(folder, rows, manifest)
        with (folder / "splits.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        with (folder / "clips.csv").open(newline="") as f:
            reader = csv.DictReader(f)
            fields, clips = list(reader.fieldnames), list(reader)
        for field in ("scale_tiers", "evaluation_set", "partial_cohort"):
            if field not in fields:
                fields.append(field)
        for row in clips:
            row.update(scale_tiers="pose/ego: odometry upper bound; depth: LiDAR; ground: LiDAR-free; scale ratios: LiDAR reference",
                       evaluation_set=label, partial_cohort=str(coverage["partial"]))
        with (folder / "clips.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(clips)
        audit.append({"variant": folder.name, "numeric_payload_sha256_before": before,
                      "numeric_payload_sha256_after": after, "unchanged": True})
    json_write(run / "reporting_protocol_audit.json", audit)
    import subprocess
    subprocess.run([sys.executable, str(CODE / "setup/s9_summary.py"), "--run-dir", str(run), "--out", str(output)],
                   check=True)
    json_write(output / "reporting_protocol_audit.json", audit)
    print(len(audit), "tables relabeled; all numerical payloads unchanged")


if __name__ == "__main__":
    main()
