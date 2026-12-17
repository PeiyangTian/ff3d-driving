"""Keep val inference detached while sensor archives arrive; never download data.

Usage: .venv/bin/python setup/s4-watch.py --project /.../cs543
Waits for this stream's forward gate and verified PGD checkpoint. Processes newly
available keyframes sequentially on GPU1, and records coverage after every pass.
"""
import argparse
import datetime
import json
import os
import subprocess
import sys
import time
from pathlib import Path


def timestamp():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--poll", type=int, default=45)
    parser.add_argument("--repo", type=Path, help="Pinned detector source, including any recorded compatibility patch")
    args = parser.parse_args()
    project = args.project
    run = project / "runs/s4"
    code = project / "wt/s4"
    root = project / "root"
    data = project.parent / "shared/data/nuscenes/full"
    env = dict(os.environ, CUDA_DEVICE_ORDER="PCI_BUS_ID", CUDA_VISIBLE_DEVICES="1", OMP_NUM_THREADS="4",
               OPENBLAS_NUM_THREADS="4", WANDB_MODE="disabled", HF_HUB_DISABLE_TELEMETRY="1", DO_NOT_TRACK="1")

    def status(message):
        message = f"{timestamp()} {message}"
        print(message, flush=True)
        with (run / "STATUS.md").open("a") as stream:
            stream.write(message + "\n")

    status("Val inference watcher started; waiting for environment gate and PGD checkpoint.")
    while not (project / "gates/s4_env_ready").exists() or not (root / "weights/mono3d/pgd.pth").exists():
        time.sleep(args.poll)
    from nuscenes.utils.splits import create_splits_scenes
    val = set(create_splits_scenes()["val"])
    metadata = data / "v1.0-trainval"
    scenes = {s["token"] for s in json.loads((metadata / "scene.json").read_text()) if s["name"] in val}
    samples = [s for s in json.loads((metadata / "sample.json").read_text()) if s["scene_token"] in scenes]
    tokens = {s["data"]["CAM_FRONT"] for s in samples} if samples and "data" in samples[0] else None
    if tokens is None:
        sample_tokens = {s["token"] for s in samples}
        sensors = {s["token"]: s["channel"] for s in json.loads((metadata / "sensor.json").read_text())}
        cameras = {s["token"] for s in json.loads((metadata / "calibrated_sensor.json").read_text())
                   if sensors[s["sensor_token"]] == "CAM_FRONT"}
        frames = [s for s in json.loads((metadata / "sample_data.json").read_text())
                  if s["is_key_frame"] and s["sample_token"] in sample_tokens and s["calibrated_sensor_token"] in cameras]
    else:
        frames = [s for s in json.loads((metadata / "sample_data.json").read_text()) if s["token"] in tokens]
    assert len(frames) == len(samples)
    (run / "val-front-frames.json").write_text(json.dumps(frames) + "\n")
    status(f"Indexed {len(frames)} official val CAM_FRONT keyframes from {len(scenes)} scenes.")
    last_count = -1
    while True:
        available = [frame for frame in frames if (data / frame["filename"]).is_file()]
        if len(available) != last_count:
            status(f"Sensor coverage {len(available)}/{len(frames)} CAM_FRONT keyframes.")
            last_count = len(available)
        coverage = {}
        for model in ("pgd", "fcos3d"):
            output = root / "outputs/s4_raw" / model
            missing = [f for f in available if not (output / f"{f['token']}.json").is_file()]
            if missing:
                (project / "gpu/s4.txt").write_text(f"GPU1; <=20 GB; S4 {model} val inference; {timestamp()}\n")
                status(f"Start {model} inference with {len(missing)} new available images.")
                command = [sys.executable, str(code / "perception/mono3d.py"), "--model", model,
                           "--repo", str(args.repo or root / "repos/mmdetection3d-s4"),
                           "--weights", str(root / "weights/mono3d" / f"{model}.pth"),
                           "--data-root", str(data), "--version", "v1.0-trainval", "--split", "val",
                           "--output", str(output)]
                with (run / f"inference-{model}.log").open("a") as stream:
                    job_started = time.time()
                    subprocess.run(command, cwd=code, env=env, stdout=stream, stderr=subprocess.STDOUT, check=True)
                with (run / "gpu-jobs.jsonl").open("a") as stream:
                    stream.write(json.dumps({"model": model, "start_unix": job_started, "end_unix": time.time(),
                                                 "wall_seconds": time.time() - job_started}) + "\n")
                status(f"Finished current {model} inference pass.")
            coverage[model] = sum((output / f"{f['token']}.json").is_file() for f in frames)
        available_now = sum((data / frame["filename"]).is_file() for frame in frames)
        (run / "inference-coverage.json").write_text(json.dumps({"timestamp": timestamp(), "total": len(frames),
            "available": available_now, "available_at_pass_start": len(available),
            "completed": coverage}, indent=2) + "\n")
        (project / "gpu/s4.txt").write_text(f"GPU1; S4 idle, no GPU process; waiting for sensor files; {timestamp()}\n")
        if all(count == len(frames) for count in coverage.values()):
            status("All official val CAM_FRONT keyframes inferred for both detectors.")
            (project / "gates/s4_inference_ready").write_text(timestamp() + "\n")
            return
        time.sleep(args.poll)


if __name__ == "__main__":
    main()
