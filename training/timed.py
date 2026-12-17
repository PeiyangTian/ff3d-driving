"""Run one command and append measured process wall time (and allocated GPU time) to a local JSONL.
Usage: python training/timed.py --record stages.jsonl [--gpu 1] -- python geometry/recon_vggt_ft.py NAME
GPU-hours mean elapsed process hours occupying the specified shared GPU, not utilisation-adjusted hours.
"""
import argparse
import json
import os
import subprocess
import time
from datetime import datetime
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--record", type=Path, required=True)
ap.add_argument("--gpu", type=int)
ap.add_argument("command", nargs=argparse.REMAINDER)
args = ap.parse_args()
cmd = args.command[1:] if args.command[0] == "--" else args.command
env = dict(os.environ)
if args.gpu is not None:
    env["CUDA_VISIBLE_DEVICES"] = str(args.gpu)
start = datetime.now().astimezone().isoformat()
t0 = time.monotonic()
result = subprocess.run(cmd, env=env)
elapsed = time.monotonic() - t0
args.record.parent.mkdir(parents=True, exist_ok=True)
with args.record.open("a") as fh:
    fh.write(json.dumps(dict(start=start, end=datetime.now().astimezone().isoformat(), command=cmd,
                             gpu=args.gpu, exit_code=result.returncode, elapsed_seconds=elapsed,
                             allocated_gpu_hours=elapsed / 3600 if args.gpu is not None else 0)) + "\n")
raise SystemExit(result.returncode)
