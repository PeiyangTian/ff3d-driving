"""Refresh presentation/provenance from frozen P1 heads and rows, without refitting.

Also repairs the legacy command-record/metric JSON filename collision. Existing
Markdown S4 numbers must remain byte-identical when summaries use cached rows.
"""
import argparse
import json
import shutil
from pathlib import Path

from lift_head_priority import MODELS
from lift_head_workflow import Workflow, sha, write


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--models", nargs="+", default=list(MODELS))
    args = ap.parse_args()
    flow = Workflow(args.project, "presentation_audit")
    p, w = flow.p, flow.w
    for model in args.models:
        record = p / f"runs/s10/priority/{model}"
        assert (record / "published.done").exists()
        env = flow.env(f"s10_p1_{model}_val", record / "val.json", record / "center_traincal.json")
        flow.command(f"{model}_figures", [flow.python, "training/lift_head_report.py", *MODELS[model], "--heads",
                     f"s10_p1_{model}_traincal", "--out", str(record / "report_refreshed"), "--label", "REAL FULL VAL"], env)
        if not (record / "s4_metrics.json").exists():
            old = (record / "s4_comparison.md").read_text()
            if (record / "s4_comparison.json").exists():
                shutil.copy2(record / "s4_comparison.json", record / "s4_comparison.legacy.json")
            flow.command(f"{model}_metrics", [flow.python, "training/lift_head_compare.py", *MODELS[model],
                         "--project", str(p), "--out", str(record), "--cached-rows"], env)
            assert (record / "s4_comparison.md").read_text() == old, "cached-row summaries changed displayed numbers"
        target = w / f"docs/results/s10/priority/{model}"
        for name in ("importance.png", "importance.pdf", "calibration.png", "calibration.pdf", "headline.md", "tables.md"):
            shutil.copy2(record / "report_refreshed" / name, target / name)
        shutil.copy2(record / "s4_metrics.json", target / "s4_metrics.json")
        shutil.copy2(record / "s4_metrics.json", target / "s4_comparison.json")
        hashes = {str(f): sha(f) for f in sorted((record / "s4_rows").glob("*.csv"))}
        write(target / "presentation_audit.json", {"refit": False, "frozen_scored_rows_sha256": hashes,
              "comparison_display_unchanged": True, "source_record": str(record),
              "fit_artifacts": {run: json.loads((p / f"root/outputs/s10_p1_{model}_traincal/heads/oracle_gt/{run.replace('/', '__')}/cv.json").read_text())["meta"]
                                for run in MODELS[model]}})
    flow.status(f"Refreshed presentation/provenance without refitting: {args.models}")


if __name__ == "__main__":
    main()
