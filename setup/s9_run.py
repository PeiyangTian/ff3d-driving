"""Detached, resumable E4 coordinator. Never mutates baseline outputs or publishes upstream gates.

Usage: python setup/s9_run.py --set mini|val --run-dir /P/runs/s9/mini|val --clips /list.json
       --mean-json /P/runs/s9/mean_train_mini.json [--wait-gates]
Run in nohup/tmux after shared environment activation. Uses four CPU shards; one mini GPU worker
or up to two val GPU workers share one device.
Val requires certified upstream inputs and >=25 GB free (23842 MiB); S9 stays within 20 GB. Mini only uses
idle GPU0 and <15 GiB. A local STOP file prevents new stages. Every subprocess records its command,
environment, return code and elapsed time. The checkout must remain at its launch revision.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from s9_reporting import coverage_info
from s9_utils import code_revision, json_write, metadata, sha256

VARIANTS = (("det", "movable_union_gdino_v1", "all", "mean"),
            ("det", "movable_union_gdino_v1", "ctx", "mean"),
            ("det", "movable_union_gdino_v1", "all", "blur"),
            ("oracle", "s9_oracle_moving_v1", "ctx", "mean"),
            ("oracle", "s9_oracle_moving_v1", "all", "mean"))
MIN_VAL_FREE_MIB = (25_000_000_000 + 2**20 - 1) // 2**20


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


def paired_evaluations(names, run, command, workers=4):
    """Each independent variant retains its complete cohort and scene bootstrap in one process."""
    def evaluate(item):
        model, name, variant_path = item
        command(f"eval_{name}", ["eval/mask_dynamic.py", model, name, "--unit", "scene",
                                "--out", str(run / "tables" / name)], {"FF3D_CLIPS": str(variant_path)})
        command(f"examples_{name}", ["eval/mask_dynamic_examples.py", model, name,
                                    "--table-dir", str(run / "tables" / name),
                                    "--out", str(run / "examples" / name)], {"FF3D_CLIPS": str(variant_path)})

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(evaluate, names))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--set", choices=("mini", "val"), required=True)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--clips", required=True)
    ap.add_argument("--mean-json", required=True)
    ap.add_argument("--wait-gates", action="store_true")
    ap.add_argument("--eval-workers", type=int, choices=range(1, 5), default=4)
    args = ap.parse_args()
    run = Path(args.run_dir)
    run.mkdir(parents=True, exist_ok=True)
    project = Path(os.environ["FF3D_ROOT"]).parent
    out = Path(os.environ["FF3D_ROOT"]) / "outputs"
    if args.set == "val":
        out /= "val"
    root_record = project / "runs/s9"
    marker = project / "gpu/s9.txt"
    env = dict(os.environ, FF3D_CLIPS=str(Path(args.clips).resolve()), FF3D_SEED="543", PYTHONHASHSEED="543",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", HF_HUB_OFFLINE="1",
               TRANSFORMERS_OFFLINE="1", WANDB_MODE="disabled", CUDA_DEVICE_ORDER="PCI_BUS_ID")
    # E4 isolates input masking; fitted centre/range/fusion changes belong to separate experiments.
    for k in ("FF3D_SHARDS", "FF3D_SHARD", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        env.pop(k, None)
    if args.set == "val":
        env.update(FF3D_OUTPUT_SET="val", FF3D_NUSC_VERSION="v1.0-trainval",
                   FF3D_DATAROOT="/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full")
    else:
        env.pop("FF3D_OUTPUT_SET", None)
        env.update(FF3D_NUSC_VERSION="v1.0-mini",
                   FF3D_DATAROOT="/mnt/workspace/users/tianjun/research/shared/data/nuscenes/mini")
    revision, dirty = code_revision()
    if dirty:
        raise RuntimeError("Commit the source before launching E4")

    def status(message):
        line = f"- {now()}: {message}\n"
        with (root_record / "STATUS.md").open("a") as f:
            f.write(line)
        print(line.strip(), flush=True)

    def check():
        if (run / "STOP").exists():
            raise RuntimeError("S9 STOP requested; cached work preserved")
        current, _ = code_revision()
        if current != revision:
            raise RuntimeError("Checkout revision changed; restart coordinator explicitly")

    def command(name, argv, extra=None, gpu=None):
        check()
        cmd = [sys.executable, str(CODE / "setup/run_seeded.py"), *argv]
        worker_env = dict(env, **(extra or {}))
        # runpy does not add the stage's directory as direct Python execution does. S2 lift imports
        # sibling modules, so supply the same import path while retaining the seed wrapper.
        worker_env["PYTHONPATH"] = os.pathsep.join(filter(None, (str((CODE / argv[0]).parent),
                                                               worker_env.get("PYTHONPATH"))))
        info = {"command": cmd, "cwd": str(CODE), "start": now(), "git_revision": revision,
                "environment": {k: v for k, v in worker_env.items() if k.startswith("FF3D_") or k in
                                ("CUDA_VISIBLE_DEVICES", "VRAM_FRACTION", "PYTHONHASHSEED", "PYTHONPATH")}, "gpu": gpu}
        json_write(run / (name + ".json"), info)
        with (root_record / "COMMANDS.md").open("a") as f:
            f.write(f"\n{now()} `{name}`: `{json.dumps(cmd)}`; env in `{run / (name + '.json')}`.\n")
        tick = time.monotonic()
        with (run / (name + ".log")).open("a") as log:
            result = subprocess.run(cmd, cwd=CODE, env=worker_env, stdout=log, stderr=subprocess.STDOUT,
                                    stdin=subprocess.DEVNULL, check=False)
        info.update(end=now(), seconds=time.monotonic()-tick, returncode=result.returncode)
        json_write(run / (name + ".json"), info)
        if result.returncode:
            status(f"BLOCKER {name}: exit {result.returncode}; evidence {run / (name + '.log')}")
            raise RuntimeError(name)
        return info

    def shards(name, argv, extra=None):
        with ThreadPoolExecutor(max_workers=4) as pool:
            futures = [pool.submit(command, f"{name}_{i}", argv,
                                   dict(extra or {}, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
            return [f.result() for f in futures]

    def gpu_claim():
        while True:
            check()
            data = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.used,memory.free",
                                            "--format=csv,noheader,nounits"], text=True)
            entries = [tuple(int(x.strip()) for x in row.split(",")) for row in data.splitlines()]
            # Save all stream declarations for audit; S1/S7 may have claims not yet reflected in VRAM.
            declarations = {p.name: p.read_text() for p in (project / "gpu").glob("*.txt")}
            json_write(run / "last_gpu_inventory.json", {"time": now(), "nvidia_smi": data, "markers": declarations})
            candidates = [(i, free) for i, used, free in entries
                          if (args.set == "mini" and i == 0 and used < 512) or
                          (args.set == "val" and free >= MIN_VAL_FREE_MIB)]
            if candidates:
                # Prefer GPU1 for val to leave GPU0 to S1/S7 when both have enough room.
                candidates.sort(key=lambda item: (item[0] == 1, item[1]), reverse=True)
                gpu = candidates[0][0]
                marker.write_text(f"GPU{gpu}; S9 {args.set} E4 {'one' if args.set == 'mini' else 'up to two sharded'} workers; expected <={'15' if args.set == 'mini' else '20'} GB total; "
                                  f"start {now()}; release at each model completion; logs {run}\n")
                return gpu
            marker.write_text(f"S9 idle, no GPU process; waiting for capacity; {now()}\n")
            time.sleep(30)

    try:
        if args.wait_gates:
            status("Waiting for s1_val_recon_ready and s3_video_masks_ready; no GPU reserved")
            while not all((project / "gates" / g).exists() for g in ("s1_val_recon_ready", "s3_video_masks_ready")):
                check()
                time.sleep(600)
            status("Both validation gates observed")
        if not Path(args.clips).is_file():
            raise FileNotFoundError(args.clips)
        clips = json.loads(Path(args.clips).read_text())
        if not clips:
            raise ValueError("No declared clips")
        if args.set == "val":
            from nuscenes.utils.splits import create_splits_scenes
            official_val = set(create_splits_scenes()["val"])
            if any(c["scene"] not in official_val for c in clips):
                raise ValueError("Validation list contains a scene outside official val")
        if any(len(c["sample_data_tokens"]) != 8 or c["ref_index"] != 7 or c.get("camera") != "CAM_FRONT" for c in clips):
            raise ValueError("E4 requires causal 8-frame CAM_FRONT clips with last-frame reference")
        json_write(run / "clips.json", clips)
        env["FF3D_CLIPS"] = str(run / "clips.json")
        coverage = coverage_info(clips)
        json_write(run / "coverage.json", coverage)
        env["FF3D_S9_COHORT_META"] = str(run / "coverage.json")
        json_write(run / "manifest.json", metadata({"arguments": vars(args), "clips_sha256": sha256(run / "clips.json"),
                                                   "mean_sha256": sha256(args.mean_json),
                                                   "center_key": "center_prior", "fitted_parameters": None, "coverage": coverage,
                                                   "weights_manifest": str(project / "runs/s1/manifest.json"),
                                                   "freeze_sha256": sha256(project / "envs/ff3d.freeze.txt")}))
        shards("oracle", ["perception/oracle_moving.py"])
        # Three scenes, including stationary crossing traffic; render all 8 frames (non-keyframes too).
        previews = [next(c for c in clips if c["scene"] == s) for s in
                    list(dict.fromkeys(c["scene"] for c in clips))[:3]]
        json_write(run / "preview_clips.json", previews)
        command("oracle_previews", ["perception/oracle_moving.py", "--clips", str(run / "preview_clips.json"),
                                    "--preview-dir", str(run / "oracle_previews")])
        status(f"Oracle all-frame masks ready for {len(clips)} {args.set} clips")
        names = []
        for model in ("vggt", "cut3r"):
            # S1's mini regression has only lidar lifting. Reuse its immutable reconstructions through
            # our own alias, and write all scale/lifting diagnostics in our namespace.
            unmasked = f"{model}_s9_unmasked"
            alias = out / "recon" / unmasked
            if not alias.exists():
                alias.symlink_to(out / "recon" / model, target_is_directory=True)
            for scale in ("lidar", "ego_motion", "ground_plane"):
                shards(f"lift_{unmasked}_{scale}", ["geometry/lift.py", unmasked, scale, "oracle_gt"])
            # Oracle context is the primary oracle test. The extra oracle-all run is mini-only;
            # blur is a prespecified first-clip-per-scene sensitivity check on val, keeping the
            # full primary comparisons within the six-hour launch budget without selecting on outcomes.
            variants = [("zero", "zero", "all", "mean"), *VARIANTS] if args.set == "mini" else VARIANTS[:4]
            for source, mask_source, mode, fill in variants:
                variant_clips, variant_path = clips, run / "clips.json"
                if args.set == "val" and fill == "blur":
                    first_per_scene = {}
                    for c in clips:
                        first_per_scene.setdefault(c["scene"], c)
                    variant_clips = list(first_per_scene.values())
                    variant_path = run / "blur_first_per_scene.json"
                    json_write(variant_path, variant_clips)
                extra = {"FF3D_CLIPS": str(variant_path)}
                name = f"{model}_s9_{source}_{mode}_{fill}"
                if source == "zero":
                    name = f"{model}_s9_zero_memory_all_mean"
                recon_argv = ["geometry/recon_masked.py", model, "--mode", mode, "--fill", fill,
                              "--mask-source", mask_source, "--mean-json", args.mean_json, "--output-name", name]
                if source == "zero":
                    recon_argv.append("--compare-baseline")
                # Finished jobs do not claim GPU simply to load a model and skip everything.
                if not all((out / "recon" / name / (c["clip_id"] + ".npz")).exists() for c in variant_clips):
                    gpu = gpu_claim()
                    if args.set == "mini":
                        records = [command(name, recon_argv, dict(extra, CUDA_VISIBLE_DEVICES=str(gpu), VRAM_FRACTION=".17"), gpu)]
                    else:
                        # Mini's measured VGGT peak is 7668.18798828125 MiB. Two 0.105 allocator caps
                        # plus CUDA contexts fit the 20 GB stream budget; only one model family at a time.
                        workers = min(2, len(variant_clips))
                        with ThreadPoolExecutor(max_workers=workers) as pool:
                            jobs = [pool.submit(command, f"{name}_{i}", recon_argv,
                                                dict(extra, CUDA_VISIBLE_DEVICES=str(gpu), VRAM_FRACTION=".105",
                                                     FF3D_SHARDS=str(workers), FF3D_SHARD=str(i)), gpu) for i in range(workers)]
                            records = [job.result() for job in jobs]
                    status(f"Completed {name}; GPU{gpu}; GPU process wall seconds {sum(r['seconds'] for r in records)}")
                    marker.write_text(f"S9 released GPU{gpu}, no GPU process; {now()}\n")
                if source != "zero":
                    names.append((unmasked, name, variant_path))
                    for scale in ("lidar", "ego_motion", "ground_plane"):
                        shards(f"lift_{name}_{scale}", ["geometry/lift.py", name, scale, "oracle_gt"], extra)
        paired_evaluations(names, run, command, args.eval_workers)
        status(f"Completed {args.set} E4 pipeline; tables at {run / 'tables'}")
        (run / "COMPLETE").write_text(now() + "\n")
    finally:
        marker.write_text(f"S9 released, no GPU process; {now()}\n")


if __name__ == "__main__":
    main()
