"""Run the preferred six-camera PGD check within a strict bounded runtime.

Usage: .venv/bin/python setup/s4-literature-job.py --project /.../cs543
Waits without using a GPU until the main inference and all six-camera images are
complete. Remaining five views and the official evaluator have one shared budget
(default 6000 s, at most 7200 s). A timeout is recorded, never reported as a result.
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
parser.add_argument("--budget-seconds", type=float, default=6000)
args = parser.parse_args()
assert 0 < args.budget_seconds <= 7200
project = args.project
code = project / "wt/s4"
sys.path.insert(0, str(code / "perception"))
from mono3d import complete_image

root = project / "root"
run = project / "runs/s4"
data = project.parent / "shared/data/nuscenes/full"
output = root / "outputs/s4_literature"
output.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, CUDA_DEVICE_ORDER="PCI_BUS_ID", CUDA_VISIBLE_DEVICES="1", OMP_NUM_THREADS="4",
           OPENBLAS_NUM_THREADS="4", WANDB_MODE="disabled", HF_HUB_DISABLE_TELEMETRY="1", DO_NOT_TRACK="1")


def status(message):
    stamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
    line = stamp + " " + message
    print(line, flush=True)
    with (run / "STATUS.md").open("a") as stream:
        stream.write(line + "\n")


status(f"Six-camera literature verification queued with a {args.budget_seconds}-second runtime budget; waiting for main inference.")
while not (project / "gates/s4_inference_ready").exists():
    time.sleep(45)
from nuscenes.nuscenes import NuScenes
from nuscenes.utils.splits import create_splits_scenes

nusc = NuScenes("v1.0-trainval", dataroot=str(data), verbose=False)
val = set(create_splits_scenes()["val"])
scenes = {s["token"] for s in nusc.scene if s["name"] in val}
samples = [s for s in nusc.sample if s["scene_token"] in scenes]
cameras = ("CAM_FRONT_RIGHT", "CAM_FRONT_LEFT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT")
images = [data / nusc.get("sample_data", s["data"][camera])["filename"] for s in samples for camera in cameras]
while not all(complete_image(path) for path in images):
    status("Six-camera check waiting for missing sensor images; no GPU work started.")
    time.sleep(45)
started = time.time()
deadline = time.monotonic() + args.budget_seconds
record = {"budget_seconds": args.budget_seconds, "started_unix": started, "completed": False, "stages": []}
try:
    for camera in cameras:
        status("Literature PGD inference: " + camera)
        (project / "gpu/s4.txt").write_text(f"GPU1; S4 PGD literature check; <=20 GB; budget {args.budget_seconds} s\n")
        command = [sys.executable, str(code / "perception/mono3d.py"), "--model", "pgd", "--camera", camera,
                   "--repo", str(root / "repos/mmdetection3d-s4-hopper"),
                   "--weights", str(root / "weights/mono3d/pgd.pth"), "--data-root", str(data),
                   "--version", "v1.0-trainval", "--split", "val", "--output", str(output / "pgd_raw" / camera)]
        tick = time.time()
        with (run / f"literature-{camera}.log").open("a") as stream:
            subprocess.run(command, cwd=code, env=env, stdout=stream, stderr=subprocess.STDOUT,
                           timeout=max(0.01, deadline - time.monotonic()), check=True)
        record["stages"].append({"camera": camera, "seconds": time.time() - tick})
    status("Run the unmodified MMDetection3D six-camera formatter and official nuScenes evaluator.")
    command = [sys.executable, str(code / "eval/det3d_official.py"), "--data-root", str(data),
               "--front", str(root / "outputs/s4_raw/pgd"), "--other", str(output / "pgd_raw"),
               "--output", str(output / "official_pgd")]
    with (run / "literature-official.log").open("a") as stream:
        subprocess.run(command, cwd=code, env=env, stdout=stream, stderr=subprocess.STDOUT,
                       timeout=max(0.01, deadline - time.monotonic()), check=True)
    record["completed"] = True
    status("Official six-camera PGD check completed.")
except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as error:
    record["failure"] = str(error)
    status("Official six-camera check stopped: " + str(error))
finally:
    record["wall_seconds"] = time.time() - started
    (run / "literature-budget.json").write_text(json.dumps(record, indent=2) + "\n")
    (project / "gpu/s4.txt").write_text("GPU1; S4 literature job ended; no GPU process in this stage\n")
