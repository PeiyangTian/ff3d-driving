"""Detached S7 training supervisor, replacing the handover's launch-once watcher.

Run after sourcing runs/s7/scripts/vars.sh:
  tmux new-session -d -s s7_launcher '$PY $W/training/manage_s7.py >> $RUNS/logs/supervisor.log 2>&1'
Polls data/GPU readiness every ten minutes. A per-run flock and tmux check prevent duplicate training;
the worker records each process's measured elapsed seconds, exit code and exact command. It never changes
the recommended 20,000-step training configuration or uses val for selection. Completed training is followed
by training/post_s7.sh when that script exists. This supervisor is Linux/server-only.
"""
import argparse
import fcntl
import json
import os
import shlex
import signal
import subprocess
import time
from datetime import datetime
from pathlib import Path

from audit import scene_target_count
from nuscenes.utils.splits import create_splits_scenes

P = Path(os.environ.get("P", "/mnt/workspace/users/tianjun/research/cs543"))
W, RUNS = P / "wt/s7", P / "runs/s7"
PY = W / ".venv/bin/python"
ROOT = P / "root"
FULL = P.parent / "shared/data/nuscenes/full"
TARGETS = ROOT / "outputs/s7_training/targets/trainval"
WEIGHTS = P.parent / "shared/models/ff3d/hf-cache/hub/models--facebook--VGGT-1B/snapshots/860abec7937da0a4c03c41d3c269c366e82abdf9"
MODELS = ("ft_metric", "ft_shape")
TRAIN_SCENES = create_splits_scenes()["train"]


def stamp():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def append(path, record):
    with open(path, "a") as fh:
        fh.write(json.dumps(record) + "\n")


def status(message):
    line = f"- {stamp()} {message}"
    print(line, flush=True)
    with open(RUNS / "STATUS.md", "a") as fh:
        fh.write(line + "\n")


def lock(path):
    handle = open(path, "a")
    fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    return handle


def session(name):
    return subprocess.run(["tmux", "has-session", "-t", f"s7_{name}"], capture_output=True).returncode == 0


def completed(name):
    path = RUNS / name / "exposure.json"
    return path.exists() and json.loads(path.read_text()).get("steps") == 20000


def owned_training_alive(name):
    path = RUNS / name / "child_pid.json"
    if not path.exists():
        return False
    pid = json.loads(path.read_text())["pid"]
    try:
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")
    except FileNotFoundError:
        return False
    return str(RUNS / name).encode() in cmd and str(W / "training/train.py").encode() in cmd


def gpu_free(gpu):
    value = subprocess.check_output(["nvidia-smi", f"--id={gpu}", "--query-gpu=memory.free",
                                     "--format=csv,noheader,nounits"], text=True)
    return int(value.strip())


def marker():
    running = [f"{name}: GPU{(RUNS / name / 'gpu.txt').read_text().strip()}, allocator <=21 GiB"
               for name in MODELS if (session(name) or owned_training_alive(name)) and (RUNS / name / "gpu.txt").exists()]
    (P / "gpu/s7.txt").write_text(f"{stamp()} S7 " + ("; ".join(running) if running else
        "no GPU process; waiting for data/resources or post-training phase") + "\n")


def worker(name, gpu):
    run = RUNS / name
    run.mkdir(exist_ok=True)
    guard = lock(run / "worker.lock")
    if completed(name):
        return
    if gpu_free(gpu) < 23 * 1024:
        return
    (run / "launch_gpu_inventory.json").write_text(json.dumps(dict(time=stamp(),
        markers={p.name: p.read_text() for p in (P / "gpu").glob("*.txt")},
        nvidia_smi=subprocess.check_output(["nvidia-smi"], text=True)), indent=1))
    (run / "gpu.txt").write_text(str(gpu) + "\n")
    marker()
    cmd = [str(PY), str(W / "training/train.py"), "--variant", name, "--trainable", "lora_head",
           "--weights", str(WEIGHTS), "--targets", str(TARGETS), "--dataroot", str(FULL),
           "--split", "train", "--heldout", "30", "--heldout-every", "2", "--run-dir", str(run),
           "--ckpt-dir", str(ROOT / "weights/ft" / name), "--steps", "20000", "--warmup", "500",
           "--eval-every", "1000", "--ckpt-every", "250", "--log-every", "20", "--frames-per-batch", "32",
           "--vram-gb", "21", "--workers", "10", "--seed", "0", "--metric-loss", "l1"]
    env = dict(os.environ, CUDA_VISIBLE_DEVICES=str(gpu), OMP_NUM_THREADS="4", MKL_NUM_THREADS="4",
               OPENBLAS_NUM_THREADS="1", PYTORCH_ALLOC_CONF="expandable_segments:True", WANDB_MODE="disabled",
               HF_HUB_DISABLE_TELEMETRY="1", DO_NOT_TRACK="1", CUDA_DEVICE_ORDER="PCI_BUS_ID")
    (run / "code_commit.txt").write_text(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True))
    start = stamp()
    append(run / "attempts.jsonl", dict(event="start", time=start, gpu=gpu, command=shlex.join(cmd)))
    status(f"START/RESUME {name} GPU{gpu}; 20000 steps, <=21 GiB allocator; command in {run}/attempts.jsonl")
    t0 = time.monotonic()
    with open(RUNS / "logs" / f"{name}.log", "a") as log:
        process = subprocess.Popen(cmd, cwd=W, env=env, stdout=log, stderr=subprocess.STDOUT)
        (run / "child_pid.json").write_text(json.dumps(dict(pid=process.pid, command=cmd, start=start)))
        def forward_signal(signum, _frame):
            if process.poll() is None:
                process.send_signal(signum)
        for signum in (signal.SIGHUP, signal.SIGTERM, signal.SIGINT):
            signal.signal(signum, forward_signal)
        result_code = process.wait()
    elapsed = time.monotonic() - t0
    append(run / "attempts.jsonl", dict(event="end", start=start, time=stamp(), gpu=gpu,
                                      exit_code=result_code, elapsed_seconds=elapsed,
                                      allocated_gpu_hours=elapsed / 3600))
    status(f"EXIT {name} code={result_code}; process wall={elapsed:.6f}s, GPU-hours={elapsed / 3600:.9f}")
    guard.close()


def launch(name, gpu):
    command = shlex.join([str(PY), str(W / "training/manage_s7.py"), "--worker", name, "--gpu", str(gpu)])
    log = RUNS / "logs" / f"supervisor_{name}.log"
    prelude = f"source {shlex.quote(str(RUNS / 'scripts/vars.sh'))}; exec "
    subprocess.run(["tmux", "new-session", "-d", "-s", f"s7_{name}", f"{prelude}{command} >> {shlex.quote(str(log))} 2>&1"],
                   check=True)


def main():
    guard = lock(RUNS / "supervisor.lock")
    status("S7 successor supervisor active; ten-minute readiness polling, full train scene check, restart support")
    while True:
        marker()
        archives = len(list((P.parent / "shared/data/nuscenes/raw").glob("v1.0-trainval*_blobs.tgz.ok")))
        targets = scene_target_count(TARGETS, TRAIN_SCENES)
        print(f"{stamp()} archives={archives}/10 target_files={targets}/700 "
              + " ".join(f"{n}:running={session(n)},done={completed(n)}" for n in MODELS), flush=True)
        for name in MODELS:
            manifest_path = RUNS / name / "manifest.json"
            counts_marker = RUNS / name / "counts_recorded"
            if manifest_path.exists() and not counts_marker.exists():
                manifest = json.loads(manifest_path.read_text())
                train, held = manifest["train"], manifest["heldout"]
                status(f"{name} DATA: train {train['n_scenes']} scenes, {train['n_clips']} clips, "
                       f"{train['n_unique_images']} unique images, {train['n_clip_frame_slots']} clip-frame slots; "
                       f"held-out {held['n_scenes']} scenes/{held['n_clips']} clips. Exact configuration in manifest.json.")
                counts_marker.write_text(stamp() + "\n")
            progress = RUNS / name / "progress.txt"
            if progress.exists():
                print(progress.read_text(), flush=True)
            eval_path = RUNS / name / "eval.jsonl"
            noted_path = RUNS / name / "monitor_noted_step"
            if eval_path.exists():
                lines = eval_path.read_text().splitlines()
                if lines:
                    rec = json.loads(lines[-1])
                    noted = int(noted_path.read_text()) if noted_path.exists() else -1
                    if rec["step"] > noted:
                        m = rec["metrics"]
                        status(f"HELD-OUT TRAIN MONITOR {name} step={rec['step']}, n={rec['n_clips']} clips/30 scenes; "
                               f"raw AbsRel={m['raw/all/abs_rel']!r}, aligned AbsRel={m['aligned/all/abs_rel']!r}, "
                               f"aligned ratio30-50={m['aligned/all/ratio_30-50']!r}, ego/LiDAR={m['ego_over_lidar_median']!r}. "
                               "Descriptive monitor only; scene intervals are in the final report.")
                        noted_path.write_text(str(rec["step"]) + "\n")
        if archives >= 10 and targets < 700 and not session("targets"):
            # The inherited target loop may stop with missing scenes after its final extraction pass.
            with open(RUNS / "logs/targets_repair.log", "a") as target_log:
                subprocess.run([str(PY), str(W / "training/make_targets.py"), "--version", "v1.0-trainval",
                                "--dataroot", str(FULL), "--split", "train", "--out", str(TARGETS),
                                "--workers", "12"], cwd=W, stdout=target_log, stderr=subprocess.STDOUT)
            targets = scene_target_count(TARGETS, TRAIN_SCENES)
        if archives >= 10 and targets == 700:
            phase = RUNS / "training_revision.txt"
            if not phase.exists() and not any(session(n) or owned_training_alive(n) for n in MODELS):
                with open(RUNS / "logs/pretrain_merge.log", "a") as merge_log:
                    merged = subprocess.run(["git", "pull", "--no-rebase", "--no-edit", str(P / "ff3d.git"), "final"], cwd=W,
                                            stdout=merge_log, stderr=subprocess.STDOUT)
                if merged.returncode:
                    (RUNS / "BLOCKED.md").write_text(f"{stamp()} Pre-training final merge needs resolution; logs/pretrain_merge.log. Targets can continue.\n")
                    time.sleep(600)
                    continue
                phase.write_text(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True))
                subprocess.run(["git", "push", str(P / "ff3d.git"), "HEAD:s/s7"], cwd=W, check=True)
            for name in MODELS:
                if session(name) or owned_training_alive(name) or completed(name):
                    continue
                # Four recorded failures need diagnosis; never spin an OOM/nonfinite loop unattended.
                attempts = RUNS / name / "attempts.jsonl"
                records = [json.loads(r) for r in attempts.read_text().splitlines()] if attempts.exists() else []
                failures = [r for r in records if r.get("event") == "end" and r["exit_code"] != 0]
                if len(failures) >= 4:
                    (RUNS / "BLOCKED.md").write_text(f"{stamp()} {name}: four failed attempts. See {attempts} and logs/{name}.log.\n")
                    continue
                if name == "ft_metric" and gpu_free(0) >= 23 * 1024:
                    launch(name, 0)
                elif name == "ft_shape":
                    if gpu_free(1) >= 25 * 1024:
                        launch(name, 1)
                    elif completed("ft_metric") and not session("ft_metric") and gpu_free(0) >= 23 * 1024:
                        launch(name, 0)
        if all(completed(n) for n in MODELS) and not any(session(n) or owned_training_alive(n) for n in MODELS):
            if not (RUNS / "TRAINING_COMPLETE").exists():
                (RUNS / "TRAINING_COMPLETE").write_text(stamp() + "\n")
                status("Both recommended 20000-step runs complete; checkpoint selection frozen before val reporting")
            post = W / "training/post_s7.sh"
            if post.exists():
                # The phase script itself enforces GPU checks and records measured stage runtimes.
                result = subprocess.run(["bash", str(post)], cwd=W)
                if result.returncode == 0:
                    status("S7 post-training reporting completed; GPU share released")
                    (P / "gpu/s7.txt").write_text(f"{stamp()} S7 RELEASED; training and reporting complete.\n")
                    break
        time.sleep(600)
    guard.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--worker", choices=MODELS)
    ap.add_argument("--gpu", type=int, default=0)
    args = ap.parse_args()
    worker(args.worker, args.gpu) if args.worker else main()
