"""Coordinate independent S3-transfer sources through the existing bounded CPU slots.

All numerical phases/outputs are those of lift_head_transfer.py. Per-source workers
can overlap; extended native transfer runs once after every primary worker succeeds.
"""
import argparse
import json
import subprocess
import time
from pathlib import Path

from lift_head_transfer import configured_models, ready
from lift_head_workflow import Workflow, write


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--secondary", action="store_true")
    args = ap.parse_args()
    flow = Workflow(args.project, "detector_transfer_secondary" if args.secondary else "detector_transfer")
    flow.wait_p1()
    p = flow.p
    if args.secondary:
        while not all((p / f"runs/s10/{name}/complete.done").exists() for name in ("secondary", "detector_transfer")):
            flow.status("Secondary transfer coordinator yields to priority/native transfers; no resources held")
            time.sleep(600)
    models = configured_models(p, args.secondary)
    extra = ["--secondary"] if args.secondary else []
    cohorts = {s: json.loads((p / f"runs/s1/lists/{s}.json").read_text()) for s in ("traincal", "val")}
    while not ready(flow, cohorts):
        flow.status("Final S3 mask cohorts incomplete; transfer coordinator holds no CPU/GPU resources")
        time.sleep(600)
    children, logs = [], []
    for model in models:
        log = (flow.r / f"worker_{model}.log").open("a")
        argv = [flow.python, "-u", "training/lift_head_transfer.py", "--project", str(p), "--models", model, "--primary-only", *extra]
        child = subprocess.Popen(argv, cwd=flow.w, stdin=subprocess.DEVNULL, stdout=log, stderr=log)
        write(flow.r / f"worker_{model}.json", {"pid": child.pid, "argv": argv})
        children.append(child)
        logs.append(log)
    codes = [child.wait() for child in children]
    for log in logs:
        log.close()
    assert not any(codes), f"Source transfer workers failed: {dict(zip(models, codes))}; see worker logs"
    subprocess.run([flow.python, "-u", "training/lift_head_transfer.py", "--project", str(p), "--skip-primary", *extra],
                   cwd=flow.w, check=True)


if __name__ == "__main__":
    main()
