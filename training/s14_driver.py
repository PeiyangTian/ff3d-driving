"""Unattended S14 train -> both cache sets -> tables, with terminal markers.

Source envs/activate_ff3d.sh, then:
python training/s14_driver.py --prepare   # frozen inputs and unit tests, no GPU
python training/s14_driver.py --smoke     # one backward/update, separate output
nohup python -u training/s14_driver.py > runs/s14/driver.log 2>&1 < /dev/null &
Only this detached driver waits for GPU capacity; no interactive monitoring is needed.
"""
import argparse
import fcntl
import json
import os
import shlex
import subprocess
import time
import traceback
from datetime import datetime
from pathlib import Path

from s14_train import sha256, split_record, write

P = Path("/mnt/workspace/users/tianjun/research/cs543")
W = P / "wt/s14"
RUN = P / "runs/s14"
PY = P / "envs/ff3d/bin/python"
ROOT = P / "root"


def status(message):
    with open(RUN / "STATUS.md", "a") as f:
        f.write(f"- {datetime.now().astimezone().isoformat()} {message}\n")


def command(cmd, env, label, gpu=None):
    cmd = [str(x) for x in cmd]
    with open(RUN / "COMMANDS.md", "a") as f:
        f.write(f"\n{label}:\n```bash\n" + " ".join(f"{k}={shlex.quote(env[k])}" for k in
                ("FF3D_OUTPUT_SET", "FF3D_CLIPS", "CUDA_VISIBLE_DEVICES") if k in env) +
                " " + shlex.join(cmd) + "\n```\n")
    start = time.monotonic()
    with open(RUN / f"{label}.log", "a") as log:
        rc = subprocess.run(cmd, cwd=W, env=env, stdout=log, stderr=subprocess.STDOUT, check=False).returncode
    elapsed = time.monotonic() - start
    record = {"label": label, "command": cmd, "exit_code": rc, "elapsed_seconds": elapsed,
                  "gpu": gpu, "allocated_gpu_hours": elapsed / 3600 if gpu is not None else 0}
    with open(RUN / "attempts.jsonl", "a") as f:
        f.write(json.dumps(record) + "\n")
    if rc:
        raise RuntimeError(f"{label} exited {rc}; evidence {RUN / (label + '.log')}")


def prepare():
    RUN.mkdir(parents=True, exist_ok=True)
    s7path = P / "runs/s7/ft_metric/manifest.json"
    s7 = json.loads(s7path.read_text())
    s7args = json.loads((P / "runs/s7/ft_metric/args.json").read_text())
    traincal = json.loads((ROOT / "outputs/traincal/clips.json").read_text())
    splits = split_record(s7, P / "runs/s7/ft_metric/heldout_scenes.txt", traincal)
    write(RUN / "splits.json", splits)
    c = {"seed": 543, "steps": 20000, "rank": 16, "resolution_level": 9, "memory_gb": 27,
             "batch_images": round(sum(s7args["frames_per_batch"] // n for n in range(
                 s7args["min_frames"], s7args["max_frames"] + 1)) /
                 (s7args["max_frames"] - s7args["min_frames"] + 1)), "microbatch_images": 1,
             "batch_rationale": "Nearest integer to S7 mean supervised reference images per step: mean(floor(32/n)), n=2..8; one image per reference, gradient accumulation; unchanged learning rates",
             "lr_head": s7args["lr_head"], "lr_lora": s7args["lr_lora"], "weight_decay": s7args["weight_decay"],
             "warmup": s7args["warmup"], "loss": "ft_metric l1 log-depth on valid projected LiDAR pixels, native metres",
             "heldout_every": s7args["heldout_every"], "monitor_steps": [5000, 10000, 15000, 20000],
             "checkpoint_selection": "last step only", "run": str(RUN), "repo": str(ROOT / "repos/s5_unidepth"),
             "weights": str(ROOT / "weights/s5_unidepth_v2"), "targets": s7args["targets"], "dataroot": s7args["dataroot"],
             "checkpoint": str(ROOT / "weights/ft/unidepth_v2_ft/last.pt"),
             "dependency_fallback": str(P / "wt/s5/.venv-unidepth/lib/python3.11/site-packages"),
             "s7_manifest_sha256": sha256(s7path), "s7_args": s7args}
    write(RUN / "config.json", c)
    deviations = ["## Deviations and comparability", "",
                  ("D1: The existing S7 record trains on 670 official-train scenes, including "
                  f"{len(splits['s7_traincal_overlap'])} traincal scenes. S14 follows this brief's explicit "
                  "exclusion of all 150 traincal scenes, retaining S7's exact recorded 30 monitor scenes "
                  f"({len(splits['monitor_traincal_overlap'])} overlap traincal; monitoring only, no selection). "
                  f"S14 therefore trains on {len(splits['train'])} scenes; the S7/S14 training scene cohorts differ. "
                  "No scene list was redrawn."),
                  ("D2: S14 uses S5 resolution level 9 and its original-image official bilinear restoration, "
                  "so training samples the restored depth at rounded LiDAR pixels. S7 instead trains at 518x294 "
                  "and evaluates a nearest-neighbour restoration. This preserves S5 UniDepth's input/output protocol."),
                  ("D3: Training uses bfloat16 autocast with float32 log loss and activation checkpointing; "
                  "published inference uses the unchanged official float16 adapter. LoRA rank/alpha 16 targets "
                  "all encoder qkv/proj attentions; full decoder, including camera/confidence branches, is trainable "
                  "although branches without depth-loss paths receive no gradient."),
                  ("D4: Effective batch 8 single reference images is the rounded mean of S7's floor(32/n) "
                  "supervised images for n=2..8 (53/7). Microbatch 1 with accumulation 8; head/lora learning "
                  "rates remain 2e-5/1e-4. Seed 543 follows this brief; S7's recorded training seed is 0."),
                  ("D5: The requested ff3d Python lacks timm. S14 appends S5's existing UniDepth site-packages "
                  "as a read-only fallback for missing imports, retaining ff3d's installed torch and other "
                  "packages. No environment is installed or updated; runtime versions and paths are recorded.")]
    (RUN / "DEVIATIONS.md").write_text("\n\n".join(deviations) + "\n")
    status("Frozen S7 lists, explicit traincal exclusion, configuration and deviations recorded")
    return c


def gpu_for_run(wait):
    while True:
        raw = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"], text=True)
        devices = [tuple(map(int, line.split(","))) for line in raw.strip().splitlines()]
        gpu, free = max(devices, key=lambda x: x[1])
        if free >= 32 * 1024:
            write(RUN / "launch_gpu.json", {"gpu": gpu, "free_mib": free, "inventory": raw, "time": time.time()})
            return gpu
        if not wait:
            raise RuntimeError(f"No GPU with 32 GiB free for brief smoke; inventory {raw!r}")
        # Explicit resource wait belongs to the unattended driver, never the agent.
        time.sleep(300)


def cache_complete(set_name, count):
    out = ROOT / "outputs" / set_name
    clips = json.loads((out / "clips.json").read_text())
    assert len(clips) == count, (set_name, len(clips), count)
    missing = [x["clip_id"] for x in clips if not (out / "recon/unidepth_v2_ft" / f"{x['clip_id']}.npz").exists()]
    assert not missing, (set_name, len(missing), missing[:3])
    return clips


def evaluation_view(set_name):
    source, dest = ROOT / "outputs" / set_name, ROOT / "outputs" / f"s14_{set_name}"
    dest.mkdir(exist_ok=True)
    (dest / "recon").mkdir(exist_ok=True)
    for name in ("masks", "cache"):
        target = dest / name
        if not target.exists():
            target.symlink_to(source / name, target_is_directory=True)
    for model in ("unidepth_v2", "unidepth_v2_ft"):
        target = dest / "recon" / model
        if not target.exists():
            target.symlink_to(source / "recon" / model, target_is_directory=True)
    (dest / "clips.json").write_bytes((source / "clips.json").read_bytes())
    return dest


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    RUN.mkdir(parents=True, exist_ok=True)
    os.chdir(W)
    lock = open(RUN / "driver.lock", "a")  # noqa: SIM115 -- held for the complete process lifetime
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if args.prepare:
        c = prepare()
    else:
        c = json.loads((RUN / "config.json").read_text())
    env = dict(os.environ, FF3D_ROOT=str(ROOT), FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=c["dataroot"],
               FF3D_SEED="543", PYTHONHASHSEED="543", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
               WANDB_MODE="disabled", HF_HUB_DISABLE_TELEMETRY="1", DO_NOT_TRACK="1", OMP_NUM_THREADS="4",
               OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="4", CUDA_DEVICE_ORDER="PCI_BUS_ID",
               PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True")
    for key in ("FF3D_CLIPS", "FF3D_SHARDS", "FF3D_SHARD", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        env.pop(key, None)
    if args.prepare:
        command([PY, "tests/test_s14.py"], env, "unit_tests")
        print("S14 inputs frozen; new-code unit tests passed")
        return
    full = not args.smoke
    gpu = None
    try:
        gpu = gpu_for_run(wait=full)
        env["CUDA_VISIBLE_DEVICES"] = str(gpu)
        (P / "gpu/s14.txt").write_text(f"GPU {gpu}; <=27 decimal GB torch + context, single-image S14; release at run completion\n")
        status("Smoke started" if args.smoke else "Unattended training/inference/table driver started")
        cmd = [PY, "training/s14_train.py", "--config", RUN / "config.json"]
        if args.smoke:
            cmd += ["--smoke"]
        command(cmd, env, "smoke" if args.smoke else "train", gpu)
        if args.smoke:
            print("S14 one-step GPU smoke passed")
            return
        state = json.loads((RUN / "training/complete.json").read_text())
        assert state["step"] == 20000 and not state["smoke_only"]
        status("Last-step training checkpoint frozen before val inference")
        for set_name, count in (("val", 2887), ("traincal", 2898)):
            env["FF3D_OUTPUT_SET"] = set_name
            command([PY, "geometry/recon_unidepth_v2.py", "--repo", c["repo"], "--weights", c["weights"],
                     "--dependency-path", c["dependency_fallback"],
                     "--checkpoint", c["checkpoint"], "--name", "unidepth_v2_ft", "--seed", "543",
                     "--resolution-level", "9"], env, f"infer_{set_name}", gpu)
            cache_complete(set_name, count)
        write(P / "gates/s14_recon_ready", {"model": "unidepth_v2_ft", "counts": {"val": 2887, "traincal": 2898},
                                                "checkpoint_sha256": state["checkpoint_sha256"], "seed": 543})
        (P / "gpu/s14.txt").write_text("Released GPU; S14 inference complete, CPU tables only\n")
        gpu = None
        # Private lifting variants preserve every producer's existing outputs.
        for set_name in ("val", "traincal"):
            evaluation_view(set_name)
            env["FF3D_OUTPUT_SET"] = f"s14_{set_name}"
            for model in (("unidepth_v2", "unidepth_v2_ft") if set_name == "val" else ("unidepth_v2_ft",)):
                command([PY, "geometry/lift.py", model, "native", "oracle_gt"], env, f"lift_{set_name}_{model}")
        env["FF3D_OUTPUT_SET"] = "s14_val"
        command([PY, "training/s14_report.py", "--config", RUN / "config.json"], env, "tables")
        records = [json.loads(x) for x in (RUN / "attempts.jsonl").read_text().splitlines()]
        write(RUN / "gpu_hours.json", {"allocated_gpu_hours": sum(x["allocated_gpu_hours"] for x in records), "attempts": records})
        status("Completed training, both caches and full-val paired tables")
        write(P / "gates/s14_done_1", {"time": time.time(), "report": "docs/results/s14/README.md"})
    except BaseException:
        if full:
            (RUN / "FAILED_1").write_text(traceback.format_exc())
            status("FAILED; exact exception in FAILED_1, stage command and log recorded")
        raise
    finally:
        if gpu is not None:
            (P / "gpu/s14.txt").write_text("Released S14 GPU process; see runs/s14/attempts.jsonl\n")
        records_path = RUN / "attempts.jsonl"
        if records_path.exists():
            records = [json.loads(x) for x in records_path.read_text().splitlines()]
            write(RUN / "gpu_hours.json", {"allocated_gpu_hours": sum(x["allocated_gpu_hours"] for x in records)})


if __name__ == "__main__":
    main()
