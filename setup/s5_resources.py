"""Audit completed S5 inference-command wall time, including overlapping batches.

Usage: python setup/s5_resources.py --project /.../cs543
This measures command windows including startup/I/O, not utilization-weighted GPU time.
Original mini and excluded mapping-v1 records remain included and separate from val.
"""
import argparse
import json
from datetime import UTC, datetime
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    run = args.project / "runs/s5"
    original = json.loads((run / "resource_accounting.json").read_text())
    paths = {Path(p) for p in original["records_included"]}
    paths.update(p for p in (run / "records").glob("*.json")
                 if p.name.startswith(("val_", "traincal_")))
    rows, unfinished, windows = [], [], []
    for path in sorted(paths):
        record = json.loads(path.read_text())
        if "elapsed_seconds" not in record:
            unfinished.append(str(path))
            continue
        seconds = record["elapsed_seconds"]
        end = datetime.fromisoformat(record["finished_utc"]).timestamp()
        windows.append((end - seconds, end))
        rows.append({"record": str(path), "seconds": seconds, "exit_code": record["exit_code"],
                     "code_revision": record["code_commit"],
                     "set": "val" if path.name.startswith("val_") else
                            "traincal" if path.name.startswith("traincal_") else "mini"})
    merged = []
    for start, end in sorted(windows):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    total = sum(r["seconds"] for r in rows)
    union = sum(end - start for start, end in merged)
    report = {"checked_utc": datetime.now(UTC).isoformat(),
              "definition": "Completed inference-command elapsed wall seconds, including startup/I/O. "
                            "Sum counts overlapping jobs separately; union counts their shared clock "
                            "windows once. Neither is utilization-weighted GPU time. Hash verification "
                            "before the child timer and unfinished commands are excluded.",
              "sum_command_wall_seconds": total, "sum_command_wall_hours": total / 3600,
              "union_command_wall_seconds": union, "union_command_wall_hours": union / 3600,
              "per_set_seconds": {s: sum(r["seconds"] for r in rows if r["set"] == s)
                                  for s in ("mini", "val", "traincal")},
              "completed_records": len(rows), "unfinished_records": unfinished,
              "failed_records": [r for r in rows if r["exit_code"]], "records": rows}
    assert abs(report["per_set_seconds"]["mini"] - original["inference_command_wall_seconds"]) < 1e-6
    (run / "resource_progressive.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "records"}, indent=2))


if __name__ == "__main__":
    main()
