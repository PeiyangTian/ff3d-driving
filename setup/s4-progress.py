"""Read S4 progress without scanning thousands of files on the shared NAS.

Usage: .venv/bin/python setup/s4-progress.py --project /.../cs543
Counts use completed-pass summaries plus the current pass's incremental count.
The final completeness gate still checks individual prediction files.
"""
import argparse
import datetime
import json
from pathlib import Path


def prediction_count(path):
    if not path.exists():
        return 0
    baseline = count = 0
    with path.open(errors="replace") as stream:
        for line in stream:
            if not line.startswith("{"):
                continue
            try:
                result = json.loads(line)
            except ValueError:
                continue
            if not isinstance(result, dict) or "inferred" not in result:
                continue
            if "token" in result:
                count = baseline + result["inferred"]
            elif "wall_seconds" in result:
                baseline = count = result["existing"] + result["inferred"]
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    args = parser.parse_args()
    run = args.project / "runs/s4"
    counts = {}
    for model in ("pgd", "fcos3d"):
        counts[model] = prediction_count(run / f"inference-{model}.log")
    status = {"timestamp": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),
              "counts_from_pass_logs": counts,
              "literature_camera_counts": {camera: prediction_count(run / f"literature-{camera}.log")
                                           for camera in ("CAM_FRONT_RIGHT", "CAM_FRONT_LEFT", "CAM_BACK",
                                                          "CAM_BACK_LEFT", "CAM_BACK_RIGHT")},
              "ready_gates": [p.name for p in sorted((args.project / "gates").glob("s4_*ready"))]}
    for name in ("watch-hopper", "score-ready", "literature-job"):
        pid_file = run / f"{name}.pid"
        pid = pid_file.read_text().strip() if pid_file.exists() else ""
        proc = Path("/proc") / pid / "cmdline"
        status[name] = proc.read_bytes().replace(b"\x00", b" ").decode() if pid and proc.exists() else "ended"
    print(json.dumps(status), flush=True)


if __name__ == "__main__":
    main()
