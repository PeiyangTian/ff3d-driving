"""Freeze S7 final checkpoints and execute the shared val recon -> lift -> scorer path exactly once.

Called by post_s7.sh after both 20,000-step runs finish. Every completed stage has a marker; model inference
skips existing atomic per-clip outputs. No stage reads val metrics to choose checkpoints, centre constants,
scale methods or hyperparameters. Missing prerequisites return 75 for the ten-minute supervisor retry.
S2's traincal VGGT centre/fusion constants are transferred unchanged to the adapted model names so the
centre estimators and scale rules remain fixed in the paired experiment; this is recorded explicitly.
"""
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

P = Path(os.environ["P"])
W, RUNS, ROOT = Path(os.environ["W"]), Path(os.environ["RUNS"]), Path(os.environ["FF3D_ROOT"])
PY = W / ".venv/bin/python"
MODELS = ("vggt", "vggt_ft_metric", "vggt_ft_shape")
KEYS = "center,center_prior,surface_bbox,center_prior_fit,center_bbox_ray,center_extent,center_lshape,surface_q,center_q,surface_core,center_core"
RUNS.joinpath("phases").mkdir(exist_ok=True)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(obj, indent=1) + "\n")
    temp.replace(path)


def stage(name, command, env, gpu=None):
    marker = RUNS / "phases" / f"{name}.json"
    if marker.exists():
        return
    inventory = None
    if gpu is not None:
        candidates = (gpu,) if env.get("S7_EXACT_GPU") == "1" else (gpu, 1 - gpu)
        available = [g for g in candidates if int(subprocess.check_output(
            ["nvidia-smi", f"--id={g}", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], text=True)) >= 23 * 1024]
        if not available:
            print(f"{name}: waiting for GPU room", flush=True)
            raise SystemExit(75)
        gpu = available[0]
        env = dict(env, CUDA_VISIBLE_DEVICES=str(gpu))
        inventory = {p.name: p.read_text() for p in (P / "gpu").glob("*.txt")}
        (P / "gpu" / (env.get("S7_GPU_MARKER", "s7") + ".txt")).write_text(f"{datetime.now().astimezone().isoformat()} S7 {name} GPU{gpu}; allocator <=21 GiB.\n")
    start = datetime.now().astimezone().isoformat()
    t0 = time.monotonic()
    with open(RUNS / "logs" / f"{name}.log", "a") as log:
        result = subprocess.run(command, cwd=W, env=env, stdout=log, stderr=subprocess.STDOUT)
    elapsed = time.monotonic() - t0
    rec = dict(start=start, end=datetime.now().astimezone().isoformat(), command=list(map(str, command)),
               gpu=gpu, elapsed_seconds=elapsed, allocated_gpu_hours=elapsed / 3600 if gpu is not None else 0,
               exit_code=result.returncode,
               gpu_markers_at_launch=inventory,
               environment={k: v for k, v in env.items() if k.startswith("FF3D_") or k in
                            ("CUDA_VISIBLE_DEVICES", "VRAM_FRACTION", "VGGT_WEIGHTS", "CKPT", "PYTHONHASHSEED")})
    with open(RUNS / "reporting_stages.jsonl", "a") as fh:
        import fcntl
        fcntl.flock(fh, fcntl.LOCK_EX)
        fh.write(json.dumps(rec) + "\n")
    if gpu is not None:
        (P / "gpu" / (env.get("S7_GPU_MARKER", "s7") + ".txt")).write_text(f"{datetime.now().astimezone().isoformat()} S7 released {name}; no active GPU child for this marker.\n")
    if result.returncode:
        raise RuntimeError(f"{name} failed: see logs/{name}.log")
    write(marker, rec)


def link(path, target):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.symlink_to(target, target_is_directory=target.is_dir())


def env_for(set_name, clips):
    env = dict(os.environ, FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=os.environ["FULL"],
               FF3D_OUTPUT_SET=set_name, FF3D_CLIPS=str(clips), FF3D_SEED="543", PYTHONHASHSEED="543",
               OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    for key in ("FF3D_SHARDS", "FF3D_SHARD", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS", "CKPT"):
        env.pop(key, None)
    return env


def main():
    # Metadata-only construction of the complete intended val list, never a staged partial gate list.
    clips_file = RUNS / "clips/val_final.json"
    env = env_for("s7_val", clips_file)
    stage("val_list", [str(PY), "datasets/make_clips.py", "--split", "val", "--every", "2", "--out", str(clips_file)], env)
    clips = json.loads(clips_file.read_text())
    source = ROOT / "outputs/val"
    params_source = P / "runs/s2/params/center_traincal.json"
    if not (P / "gates/s1_val_recon_ready").exists():
        print("Reporting waits for S1 val inputs", flush=True)
        return 75
    for clip in clips:
        cid = clip["clip_id"]
        if not all((source / part / f"{cid}.npz").exists() for part in
                   ("recon/vggt", "recon/dav2_metric", "masks/oracle_gt")):
            print("Reporting waits for complete shared val inputs:", cid, flush=True)
            return 75
    if len({c["scene"] for c in clips}) != 150:
        raise ValueError("final val list must contain all 150 official val scenes")
    if not params_source.exists():
        # S7's core result must not depend on another stream remaining online. Fit only class dimensions
        # from train annotations, retain the original fixed priors, and use median depth for every model.
        params_source = RUNS / "frozen/center_train_dims_fixed.json"
        if not params_source.exists():
            raw_params = RUNS / "frozen/center_train_dims_raw.json"
            stage("fallback_train_dims", [str(PY), "geometry/fit_center.py", str(raw_params),
                                           "--split", "train", "--dims-only"], env)
            params = json.loads(raw_params.read_text())
            params["offsets"] = {c: dict(center_prior_fit=v, center_bbox_ray=v) for c, v in
                                 (("car", 0.98), ("pedestrian", 0.34))}
            params["s7_fallback"] = "S2 traincal file absent: train-only mean dimensions, original fixed priors, median depth; same recipe for zero-shot and adapted models"
            write(params_source, params)
    gpu = next((g for g in (0, 1) if int(subprocess.check_output(
        ["nvidia-smi", f"--id={g}", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], text=True)) >= 23 * 1024), None)
    if gpu is None:
        return 75
    write(RUNS / "reporting_gpu_inventory.json", dict(time=datetime.now().astimezone().isoformat(),
          gpu=gpu, markers={p.name: p.read_text() for p in (P / "gpu").glob("*.txt")},
          nvidia_smi=subprocess.check_output(["nvidia-smi"], text=True)))
    (P / "gpu/s7.txt").write_text(f"{datetime.now().astimezone().isoformat()} S7 final reconstruction/heldout/KITTI GPU{gpu}; cap 21 GiB; sequential, no training active.\n")
    freeze_file = RUNS / "frozen/final.json"
    if not freeze_file.exists():
        frozen = dict(clips=str(clips_file), clips_sha256=sha(clips_file), n_clips=len(clips),
                      n_scenes=150, n_clip_frame_slots=8 * len(clips),
                      n_unique_images=len({t for c in clips for t in c["sample_data_tokens"]}), checkpoints={},
                      evaluation=dict(time=datetime.now().astimezone().isoformat(),
                          revision=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
                          dirty=subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True).strip(),
                          command=sys.argv, executable=sys.executable, python=sys.version,
                          dependencies={d.metadata["Name"]: d.version for d in importlib.metadata.distributions()},
                          bootstrap=dict(standard_seed=0, detailed_seed=543, scene_resamples=1000)),
                      training_manifests={})
        gate = P / "gates/s1_val_recon_ready"
        frozen["shared_zero_shot_inputs"] = dict(gate=str(gate), gate_sha256=sha(gate),
                                                 gate_record=json.loads(gate.read_text()), output_root=str(source))
        for variant in ("ft_metric", "ft_shape"):
            manifest_path = RUNS / variant / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            frozen["training_manifests"][variant] = dict(path=str(manifest_path), sha256=sha(manifest_path),
                configuration=manifest["configuration"], numerics=manifest["numerics"],
                base_weights=manifest["base_weights"], base_sha256=manifest["base_sha256"],
                resume_manifests={str(p): sha(p) for p in sorted((RUNS / variant).glob("manifest_resume_*.json"))})
            exposure = json.loads((RUNS / variant / "exposure.json").read_text())
            assert exposure["steps"] == 20000
            checkpoint = ROOT / "weights/ft" / variant / f"step_{exposure['best']['step']:06d}.pt"
            frozen["checkpoints"][f"vggt_{variant}"] = dict(path=str(checkpoint), sha256=sha(checkpoint),
                                                            step=exposure["best"]["step"], criterion=exposure["best"])
        params = json.loads(params_source.read_text())
        params["name"] = "s7_fixed_zero_shot_traincal"
        params["s7_transfer"] = dict(source=str(params_source), source_sha256=sha(params_source),
                                     rule="Same constants for zero-shot and adapted models; VGGT quantiles transferred unchanged when present; no fitting or selection on val")
        for key in ("depth_quantile", "depth_quantile_fit"):
            if "vggt" in params.get(key, {}):
                for model in MODELS[1:]:
                    params[key][model] = params[key]["vggt"]
        params_file = RUNS / "frozen/center_fixed.json"
        write(params_file, params)
        frozen["center_params"] = str(params_file)
        frozen["center_params_sha256"] = sha(params_file)
        scales = ["lidar", "ego_or_ground", "mono_depth_focal", "ground_plane", "ego_motion_can", "class_size"]
        if all((source / "recon/unidepth_v2" / f"{c['clip_id']}.npz").exists() for c in clips):
            scales.append("mono_depth.unidepth_v2")
        frozen["scales"] = scales
        frozen["keys"] = KEYS
        write(freeze_file, frozen)
    frozen = json.loads(freeze_file.read_text())
    assert sha(frozen["clips"]) == frozen["clips_sha256"], "val clip list changed after freeze"
    assert sha(frozen["center_params"]) == frozen["center_params_sha256"], "centre constants changed after freeze"
    for data in frozen["checkpoints"].values():
        assert sha(data["path"]) == data["sha256"], "selected checkpoint changed after val freeze"
    env.update(FF3D_CENTER_PARAMS=frozen["center_params"], CUDA_VISIBLE_DEVICES=str(gpu), VRAM_FRACTION="0.26")
    out = ROOT / "outputs/s7_val"
    out.mkdir(exist_ok=True)
    link(out / "masks", source / "masks")
    for model in ("vggt", "dav2_metric", "unidepth_v2"):
        if (source / "recon" / model).exists():
            link(out / "recon" / model, source / "recon" / model)
    for model in MODELS[1:]:
        model_env = dict(env, CKPT=frozen["checkpoints"][model]["path"])
        stage(f"val_recon_{model}", [str(PY), "geometry/recon_vggt_ft.py", model], model_env, gpu)
    runs = []
    for model in (*MODELS, "lidar_oracle"):
        scales = (["native"] if model == "lidar_oracle" else ["lidar", "native"] if model == "vggt_ft_metric" else
                  list(frozen["scales"]) + (["native"] if model == "vggt" else []))
        for scale in scales:
            lift_marker = RUNS / "phases" / f"val_lift_{model}_{scale}.json"
            if lift_marker.exists():
                runs.append(f"{model}/{scale}")
                continue
            jobs = []
            for i in range(8):
                shard_env = dict(env, FF3D_SHARDS="8", FF3D_SHARD=str(i))
                # Separate processes, with every exit code checked before the stage is accepted.
                log = open(RUNS / "logs" / f"val_lift_{model}_{scale}_{i}.log", "a")
                jobs.append((subprocess.Popen([str(PY), "geometry/lift.py", model, scale, "oracle_gt"], cwd=W,
                                              env=shard_env, stdout=log, stderr=subprocess.STDOUT), log))
            codes = []
            for process, log in jobs:
                codes.append(process.wait())
                log.close()
            if any(codes):
                raise RuntimeError(f"lift {model}/{scale} failed: {codes}")
            write(lift_marker, dict(model=model, scale=scale, n_clips=len(clips), params_sha256=frozen["center_params_sha256"]))
            runs.append(f"{model}/{scale}")
    stage("val_localization", [str(PY), "eval/localization.py", "oracle_gt", *runs, "--unit", "scene", "--pairs", "model",
                               "--keys", frozen["keys"], "--name", "s7_final"], env)
    depth_runs = [r for r in runs if not r.startswith("lidar_oracle/")]
    stage("val_depth", [str(PY), "eval/depth.py", "oracle_gt", *depth_runs], dict(env, FF3D_EVAL_NAME="s7_depth"))
    stage("val_pose", [str(PY), "eval/pose.py", *MODELS], dict(env, FF3D_EVAL_NAME="s7_pose"))
    # Targets for reporting only. They are never passed to train.py.
    target_val = ROOT / "outputs/s7_training/targets/val"
    stage("val_targets", [str(PY), "training/make_targets.py", "--version", "v1.0-trainval", "--dataroot", os.environ["FULL"],
                          "--split", "val", "--out", str(target_val), "--workers", "12"], env)
    stage("val_cache_monitor", [str(PY), "training/cache_scores.py", "--targets", str(target_val), "--clips", str(clips_file),
                                "--models", *MODELS, "--out", str(RUNS / "score/val_cached.json")], env)
    for model in MODELS:
        ckpt = ["--ckpt", frozen["checkpoints"][model]["path"]] if model in frozen["checkpoints"] else []
        stage(f"heldout_{model}", [str(PY), "training/score_depth.py", "--weights", os.environ["VGGT_WEIGHTS"], *ckpt,
                                   "--targets", os.environ["TGT_FULL"], "--dataroot", os.environ["FULL"],
                                   "--scenes-from", str(RUNS / "ft_metric/heldout_scenes.txt"), "--every", "2",
                                   "--out", str(RUNS / f"score/{model}_heldout.json")], env, gpu)
    stage("training_curves", [str(PY), "training/s7_curves.py", "--runs", str(RUNS), "--out", "docs/results/s7"], env)
    docs = W / "docs/results/s7"
    for name in ("s7_final.md", "s7_depth.md", "s7_depth.json"):
        shutil.copy2(out / "eval/oracle_gt" / name, docs / name)
    legend = ("Scale tiers apply to every table below: `lidar` and `lidar_oracle/native` = LiDAR; "
              "`ego_or_ground` = odometry upper bound (dataset LiDAR-map poses); `native` for a network, "
              "`ego_motion_can`, `mono_depth_focal`, `mono_depth.unidepth_v2`, `ground_plane`, `class_size` "
              "= LiDAR-free scale at inference. Fine-tuned models use LiDAR supervision in training. "
              "Oracle masks are a controlled geometry diagnostic, not a deployed detector.\n\n")
    for name in ("s7_final.md", "s7_depth.md"):
        path = docs / name
        path.write_text(legend + path.read_text())
    shutil.copy2(out / "eval/s7_pose.md", docs / "s7_pose.md")
    pose_path = docs / "s7_pose.md"
    pose_path.write_text("Evaluation reference: dataset ego poses (LiDAR-map localization / odometry upper bound). "
                        "This standard pose table is descriptive; it reports sample counts without bootstrap intervals.\n\n" + pose_path.read_text())
    shutil.copy2(freeze_file, docs / "provenance.json")
    shutil.copy2(frozen["center_params"], docs / "center_fixed.json")
    # Detailed scene tables, handback, commits and KITTI are produced by the final reporting stage.
    report = W / "training/finalize_s7.py"
    if not report.exists():
        print("Standard final val stages complete; detailed final report script is not installed", flush=True)
        return 75
    stage("final_report", [str(PY), str(report)], env)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
