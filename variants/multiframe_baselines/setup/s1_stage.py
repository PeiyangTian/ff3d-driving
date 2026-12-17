"""Run detached, auditable S1 stages against an immutable clip list and source snapshot.

Usage (after sourcing $P/envs/activate_ff3d.sh and ff3d_set val|traincal):
  python setup/s1_stage.py recon --run-dir $P/runs/s1/batches/val_001 --clips /batch/clips.json
  python setup/s1_stage.py lift --run-dir ... --clips ... --workers 24
  python setup/s1_stage.py tables --run-dir ... --clips ...
The caller detaches this command. Every subprocess writes a log, command, environment, revision,
elapsed time and return code. This driver never publishes a readiness gate.
"""
import argparse
import concurrent.futures
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import time
import zipfile

import numpy as np

from lift_shard import variants

CODE = Path(__file__).resolve().parents[1]
UTC8 = timezone(timedelta(hours=8))
ENV_KEYS = ("FF3D_ROOT", "FF3D_NUSC_VERSION", "FF3D_DATAROOT", "FF3D_OUTPUT_SET", "FF3D_CLIPS",
            "FF3D_SEED", "PYTHONHASHSEED", "FF3D_SHARDS", "FF3D_SHARD", "CUDA_VISIBLE_DEVICES",
            "CUDA_DEVICE_ORDER", "VRAM_FRACTION", "HF_HOME", "HF_HUB_OFFLINE", "TRANSFORMERS_OFFLINE",
            "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "FF3D_BOOTSTRAP_UNIT",
            "FF3D_EVAL_NAME", "FF3D_DEPTH_NAME", "FF3D_FIGURE_DIR", "FF3D_CV_THREADS")


def now():
    return datetime.now(UTC8).isoformat(timespec="seconds")


def file_hash(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def dump(path, value):
    path = Path(path)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2) + "\n")
    temp.replace(path)


def command(name, argv, folder, env, gpu=False):
    started, tick = time.time(), time.monotonic()
    cmd = [sys.executable, str(CODE / "setup/run_seeded.py"), *argv]
    record = dict(name=name, command=cmd, cwd=str(CODE), start=now(), start_epoch=started, gpu=0 if gpu else None,
                  environment={k: env[k] for k in ENV_KEYS if k in env})
    target = folder / (name + ".json")
    dump(target, record)
    print(now(), "START", name, shlex.join(cmd), flush=True)
    with (folder / (name + ".log")).open("w") as log:
        result = subprocess.run(cmd, cwd=CODE, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
    record.update(end=now(), end_epoch=time.time(), seconds=time.monotonic() - tick, returncode=result.returncode)
    dump(target, record)
    print(now(), "END", name, result.returncode, record["seconds"], flush=True)
    return record


def jobs(commands, folder, env, workers, gpu=False):
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(command, name, argv, folder, dict(env, **extra), gpu)
                   for name, argv, extra in commands]
        results = [f.result() for f in concurrent.futures.as_completed(futures)]
    failed = [r["name"] for r in results if r["returncode"]]
    if failed:
        raise RuntimeError(f"Stage jobs failed: {failed}; successful jobs remain cached")
    return results


def audit_caches(clips, out, sources, workers):
    models = ("vggt", "cut3r", "mast3r", "monst3r", "dav2_metric")

    def one(item):
        kind, name, clip = item
        path = out / kind / name / (clip["clip_id"] + ".npz")
        if kind == "recon":
            with np.load(path) as data:
                depth = data["depth"]
                if depth.ndim != 2 or not np.isfinite(depth).all() or not (depth > 0).any():
                    raise ValueError(f"Invalid depth: {path}")
                if "cam_to_world" in data and data["cam_to_world"].shape != (len(clip["sample_data_tokens"]), 4, 4):
                    raise ValueError(f"Invalid pose shape: {path}")
                return kind, name, tuple(depth.shape), dict(pixels=int(depth.size), nonpositive=int((depth <= 0).sum()),
                                                           clip_id=clip["clip_id"], minimum=float(depth.min()))
        with zipfile.ZipFile(path) as container, container.open("masks.npy") as array:
            version = np.lib.format.read_magic(array)
            shape, _, dtype = np.lib.format._read_array_header(array, version)
            if len(shape) != 4 or shape[0] != len(clip["sample_data_tokens"]) or dtype != np.dtype(bool):
                raise ValueError(f"Invalid mask header: {path}: {shape}, {dtype}")
        return kind, name, tuple(shape[-2:]), None

    items = [(kind, name, c) for kind, names in (("recon", models), ("masks", sources)) for name in names for c in clips]
    summary = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for kind, name, shape, quality in pool.map(one, items):
            row = summary.setdefault(f"{kind}/{name}", dict(clips=0, shapes=set()))
            row["clips"] += 1
            row["shapes"].add(shape)
            if quality is not None:
                row["pixels"] = row.get("pixels", 0) + quality["pixels"]
                row["nonpositive_pixels"] = row.get("nonpositive_pixels", 0) + quality["nonpositive"]
                invalid = row.setdefault("clips_with_nonpositive_depth", [])
                if quality["nonpositive"]:
                    invalid.append(quality)
    return {k: dict(v, shapes=sorted(v["shapes"])) for k, v in summary.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stage", choices=("recon", "lift", "tables", "audit"))
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--clips", required=True)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--gpu-workers", type=int, default=4)
    ap.add_argument("--tag", help="unique report tag; defaults to the run directory name")
    args = ap.parse_args()
    folder = Path(args.run_dir) / args.stage
    folder.mkdir(parents=True, exist_ok=True)
    clips_path = Path(args.clips).resolve()
    clips = json.loads(clips_path.read_text())
    if not clips:
        ap.error("Refusing to run/report an empty available clip list")
    env = dict(os.environ, FF3D_CLIPS=str(clips_path), FF3D_SEED="543", PYTHONHASHSEED="543",
               CUDA_VISIBLE_DEVICES="0", CUDA_DEVICE_ORDER="PCI_BUS_ID", VRAM_FRACTION="0.3",
               HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
               MKL_NUM_THREADS="1", WANDB_MODE="disabled", DO_NOT_TRACK="1", HF_HUB_DISABLE_TELEMETRY="1")
    env["FF3D_CV_THREADS"] = "1"
    env.pop("FF3D_SHARDS", None)
    env.pop("FF3D_SHARD", None)
    output_set = env.get("FF3D_OUTPUT_SET", "")
    if output_set not in ("val", "traincal"):
        ap.error("Select val or traincal with ff3d_set first")
    project = Path(env["FF3D_ROOT"]).parent
    if not (project / "gates/s1_env_ready").is_file():
        ap.error("G0 environment gate is not ready")
    if env.get("FF3D_NUSC_VERSION") != "v1.0-trainval":
        ap.error("Full-set stages require v1.0-trainval metadata")
    out = Path(env["FF3D_ROOT"]) / "outputs" / output_set
    tag = args.tag or Path(args.run_dir).name
    if not tag or any(not (c.isalnum() or c in "_-") for c in tag):
        ap.error("Report tags may contain letters, numbers, underscores and hyphens")
    names = {key: f"{key}_{tag}" for key in ("localization", "localization_scales", "depth", "scale", "pose", "coordinate_control")}
    reports = dict(oracle=str(out / f"eval/oracle_gt/{names['localization']}.md"),
                   detector=str(out / f"eval/gdino_sam2/{names['localization']}.md"),
                   paired_scales=str(out / f"eval/oracle_gt/{names['localization_scales']}.md"),
                   depth=str(out / f"eval/oracle_gt/{names['depth']}.md"),
                   depth_json=str(out / f"eval/oracle_gt/{names['depth']}.json"),
                   scale=str(out / f"eval/oracle_gt/{names['scale']}.md"),
                   scale_json=str(out / f"eval/oracle_gt/{names['scale']}.json"),
                   pose=str(out / f"eval/{names['pose']}.md"),
                   control=str(out / f"eval/oracle_gt/{names['coordinate_control']}.md"),
                   rows_oracle=str(out / f"eval/oracle_gt/rows/{names['localization']}"),
                   rows_detector=str(out / f"eval/gdino_sam2/rows/{names['localization']}"),
                   figures=str(out / f"eval/oracle_gt/figures/{tag}"))
    sources = ["oracle_gt", "gdino_sam2"] if output_set == "val" else ["oracle_gt"]
    revision_file = CODE / "REVISION"
    if revision_file.exists():
        revision, dirty = revision_file.read_text().strip(), False
    else:
        revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
        dirty = bool(subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True).strip())
    metadata = dict(stage=args.stage, start=now(), git_revision=revision, dirty=dirty, clips=len(clips), tag=tag, reports=reports,
                    scenes=len({c["scene"] for c in clips}), clip_list=str(clips_path), clip_list_sha256=file_hash(clips_path),
                    seed=543, bootstrap_seed=0, ground_plane_ransac_seed=0, cut3r_demo_python_seed=42,
                    pnp_seed_rule="SHA256('543:<clip_id>') first 4 bytes big endian masked to 31 bits; add frame index modulo 2^31",
                    environment={k: env[k] for k in ENV_KEYS if k in env},
                    dependency_freeze=str(project / "envs/ff3d.freeze.txt"),
                    dependency_freeze_sha256=file_hash(project / "envs/ff3d.freeze.txt"),
                    weights_manifest=str(project / "runs/s1/manifest.json"),
                    weights_manifest_sha256=file_hash(project / "runs/s1/manifest.json"))
    dump(folder / "run.json", metadata)
    if args.stage == "recon":
        specs = [("oracle_masks", ["perception/export_masks.py", "oracle_gt"], {}),
                 ("vggt", ["geometry/recon_vggt.py"], {}), ("cut3r", ["geometry/recon_cut3r.py"], {}),
                 ("mast3r", ["geometry/recon_pairs.py", "mast3r"], {}),
                 ("monst3r", ["geometry/recon_pairs.py", "monst3r"], {}),
                 ("dav2_metric", ["geometry/recon_monodepth.py"], {})]
        if "gdino_sam2" in sources:
            specs.append(("detector_masks", ["perception/export_masks.py", "gdino_sam2"], {}))
        pending, reused = [], {}
        for name, argv, extra in specs:
            kind, cache_name = (("masks", "oracle_gt") if name == "oracle_masks" else
                                ("masks", "gdino_sam2") if name == "detector_masks" else ("recon", name))
            cache_dir = out / kind / cache_name
            if all((cache_dir / (c["clip_id"] + ".npz")).is_file() for c in clips):
                reused[name] = dict(directory=str(cache_dir), clips=len(clips))
                print(now(), "REUSE_COMPLETE_CACHE", name, len(clips), flush=True)
            else:
                pending.append((name, argv, extra))
        metadata["reused_complete_outputs"] = reused
        dump(folder / "run.json", metadata)
        jobs(pending, folder, env, args.gpu_workers, gpu=True)
        specs = [(f"inputs_{i:02d}", ["setup/cache_inputs.py"], dict(FF3D_SHARDS=str(args.workers), FF3D_SHARD=str(i)))
                 for i in range(args.workers)]
        jobs(specs, folder, env, args.workers)
        dump(folder / "cache_audit.json", audit_caches(clips, out, sources, args.workers))
        jobs([("coordinate_control", ["setup/audit_s1.py", "control"], {})], folder, env, 1)
    elif args.stage == "lift":
        for source in sources:
            specs = [(f"{source}_{i:02d}", ["setup/lift_shard.py", source],
                      dict(FF3D_SHARDS=str(args.workers), FF3D_SHARD=str(i))) for i in range(args.workers)]
            jobs(specs, folder, env, args.workers)
    elif args.stage == "tables":
        runs = variants()
        models = ["vggt", "cut3r", "mast3r", "monst3r", "dav2_metric"]
        specs = [("oracle_main", ["eval/localization.py", "oracle_gt", *runs, "--unit", "scene", "--name", names["localization"]], {}),
                 ("coordinate_control", ["eval/localization.py", "oracle_gt", "gt_control/native",
                                         "--unit", "scene", "--name", names["coordinate_control"]], {}),
                 ("oracle_scales_paired", ["eval/localization.py", "oracle_gt", *runs, "--unit", "scene",
                                           "--pairs", "scale", "--name", names["localization_scales"]], {}),
                 ("scale_accuracy", ["eval/scale.py", *models, "--unit", "scene", "--name", names["scale"]], {}),
                 ("depth", ["eval/depth.py", "oracle_gt", *[r for r in runs if not r.startswith("lidar_oracle/")],
                            "--name", names["depth"]], {}),
                 ("pose", ["eval/pose.py", *models, "--name", names["pose"]], {})]
        if "gdino_sam2" in sources:
            specs.append(("end_to_end", ["eval/localization.py", "gdino_sam2", *runs, "--unit", "scene",
                                        "--name", names["localization"]], {}))
        jobs(specs, folder, env, min(args.workers, 4))
        jobs([("figures", ["eval/plot_summary.py"], dict(FF3D_BOOTSTRAP_UNIT="scene", FF3D_EVAL_NAME=names["localization"],
               FF3D_DEPTH_NAME=names["depth"], FF3D_FIGURE_DIR=reports["figures"]))], folder, env, 1)
    else:
        dump(folder / "cache_audit.json", audit_caches(clips, out, sources, args.workers))
    metadata["end"] = now()
    metadata["completed"] = True
    dump(folder / "run.json", metadata)


if __name__ == "__main__":
    main()
