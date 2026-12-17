"""Convert and score the exact committed S1 cohort once both detector runs finish.

Usage: .venv/bin/python setup/s4-score-ready.py --project /.../cs543
Only S4 output/cache folders are written. S1's checkout and its available-only
clip list are read-only; the intended committed list is snapshotted for audit.
"""
import argparse
import datetime
import json
import os
import subprocess
import sys
import time
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--project", type=Path, required=True)
args = parser.parse_args()
project = args.project
code = project / "wt/s4"
run = project / "runs/s4"
output = project / "root/outputs/val"
data = project.parent / "shared/data/nuscenes/full"


def status(message):
    stamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
    line = stamp + " " + message
    print(line, flush=True)
    with (run / "STATUS.md").open("a") as stream:
        stream.write(line + "\n")


while not (project / "wt/s1/datasets/lists/val.json").exists():
    time.sleep(45)
source_revision = subprocess.check_output(["git", "-C", str(project / "wt/s1"), "rev-parse", "HEAD"], text=True).strip()
content = subprocess.check_output(["git", "-C", str(project / "wt/s1"), "show",
                                   source_revision + ":datasets/lists/val.json"])
clips_path = run / "val-clips.json"
clips_path.write_bytes(content)
clips = json.loads(content)
assert len({c["scene"] for c in clips}) == 150
scorer = subprocess.check_output(["bash", str(code / "setup/s4-freeze-scorer.sh"), source_revision], text=True).strip()
(run / "scorer-path.txt").write_text(scorer + "\n")
status(f"Scoring cohort frozen from S1 {source_revision}: {len(clips)} clips, 150 scenes; waiting for detections.")
while not (project / "gates/s4_inference_ready").exists():
    time.sleep(45)
env = dict(os.environ, FF3D_SCORER_DIR=scorer, FF3D_ROOT=str(project / "root"),
           FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(data), FF3D_OUTPUT_SET="val",
           OMP_NUM_THREADS="4", OPENBLAS_NUM_THREADS="4", WANDB_MODE="disabled")
for key in ("FF3D_SHARDS", "FF3D_SHARD"):
    env.pop(key, None)
for model in ("pgd", "fcos3d"):
    command = [sys.executable, str(code / "geometry/det3d.py"), "--raw",
               str(project / "root/outputs/s4_raw" / model), "--clips", str(clips_path), "--output", str(output)]
    subprocess.run(command, cwd=code, env=env, check=True)
status("Start full intended S1 val-cohort scoring, 1000 scene resamples, seed 0.")
command = [sys.executable, str(code / "eval/det3d_score.py"), "--data-root", str(data), "--clips", str(clips_path),
           "--output", str(output), "--report", str(output / "eval/det3d/s4"), "--boot", "1000", "--seed", "0"]
with (run / "score.log").open("w") as stream:
    subprocess.run(command, cwd=code, env=env, stdout=stream, stderr=subprocess.STDOUT, check=True)
stamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
(project / "gates/s4_val_tables_ready").write_text(stamp + "\n")
status("S4 full val tables and per-object CSVs are ready: " + str(output / "eval/det3d/s4"))
