"""Unattended S14 variants: --prepare, --smoke, --worker v1 --gpu N, or full run.

No pulls, installs, merge waits or status loops. Child completion uses blocking wait().
"""
import argparse
import json
import os
import pickle
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

W = Path(__file__).resolve().parents[1]
P = Path("/mnt/workspace/users/tianjun/research/cs543")
R = P / "runs/s14/variants"
O = P / "root/outputs"
PY = P / "envs/ff3d/bin/python"
sys.path[:0] = [str(W / x) for x in ("training", "geometry", "datasets", "eval")]
from s14_train import sha256, write

VARIANTS = ("v1", "v2", "v3")
RULE = ("Choose the largest pooled 5-fold scene-grouped traincal CV head R@2, using S10's frozen "
        "primary GBT columns/hyperparameters, seed543 and all scored traincal GT in the denominator "
        "(missing feature rows are misses); ties prefer v1 then v2 then v3. "
        "Freeze the winner before any new variant val inference; report every variant regardless.")


def environment(output="traincal", gpu=""):
    env = dict(os.environ, FF3D_ROOT=str(P / "root"), FF3D_NUSC_VERSION="v1.0-trainval",
               FF3D_DATAROOT=str(P.parent / "shared/data/nuscenes/full"), FF3D_OUTPUT_SET=output,
               FF3D_SEED="543", PYTHONHASHSEED="543", CUDA_VISIBLE_DEVICES=str(gpu), CUDA_DEVICE_ORDER="PCI_BUS_ID",
               OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="1", WANDB_MODE="disabled",
               HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", DO_NOT_TRACK="1", HF_HUB_DISABLE_TELEMETRY="1",
               PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True")
    for key in ("FF3D_CLIPS", "FF3D_SHARDS", "FF3D_SHARD", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        env.pop(key, None)
    return env


def command(tag, argv, env, gpu=None):
    argv = [str(x) for x in argv]
    start = time.monotonic()
    (R / "logs").mkdir(parents=True, exist_ok=True)
    with open(R / "logs" / f"{tag}.log", "w") as log:
        rc = subprocess.run(argv, cwd=W, env=env, stdout=log, stderr=subprocess.STDOUT, check=False).returncode
    write(R / "commands" / f"{tag}.json", {"argv": argv, "exit_code": rc, "seconds": time.monotonic()-start,
                                               "gpu": gpu, "env": {k: v for k, v in env.items() if k.startswith("FF3D_")}})
    assert rc == 0, f"{tag} exit{rc}; {R}/logs/{tag}.log"


def prepare():
    R.mkdir(parents=True, exist_ok=True)
    base = json.loads((P / "runs/s14/config.json").read_text())
    splits = json.loads((P / "runs/s14/splits.json").read_text())
    write(R / "selection_rule.json", {"rule": RULE, "bootstrap": {"draws": 1000, "seed": 0}, "val_opened": False})
    for variant in VARIANTS:
        run = R / variant
        run.mkdir(exist_ok=True)
        c = dict(base, run=str(run), variant=variant, memory_gb=20 if variant == "v1" else 27,
                 train_scenes=splits["train"], traincal_scenes=splits["traincal"],
                 checkpoint=str(P / f"root/weights/ft/unidepth_v2_ft_{variant}/last.pt"),
                 teacher="frozen original UniDepth V2" if variant != "v1" else None,
                 structure_weight=1.0 if variant != "v1" else 0.0,
                 normalization="step-0 LiDAR magnitude / frozen teacher log-gradient amplitude; initial matching residual is zero",
                 object_supervision=variant == "v3", annotation_source="train scenes excluding traincal and monitor" if variant == "v3" else None)
        write(run / "config.json", c)
        write(run / "splits.json", splits)
    centre = P / "runs/s10/priority/unidepth_v2/center_traincal.json"
    (R / "center_traincal.json").write_bytes(centre.read_bytes())
    (R / "frozen_s10_head.pkl").write_bytes((O / "s10_p1_unidepth_v2_traincal/heads/oracle_gt/unidepth_v2__native/heads.pkl").read_bytes())
    write(R / "manifest.json", {"rule": RULE, "seed": 543, "bootstrap_seed": 0, "steps": 20000, "checkpoint": "last",
                                     "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
                                     "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
                                     "baseline_commit": "1c7aea0dddeed6519a547e38e1fa7e9ce3dd2bc1",
                                     "centre_params_sha256": sha256(centre), "splits_sha256": sha256(P / "runs/s14/splits.json")})
    print("Frozen S14 variants, S10 recipe source and pre-val CV selection rule")


def model_name(variant):
    return f"unidepth_v2_ft_{variant}"


def view(variant, split):
    path, source = O / f"s14fix_{variant}_{split}", O / split
    path.mkdir(exist_ok=True)
    for sub in ("masks", "cache"):
        link(path / sub, source / sub)
    model = "unidepth_v2" if variant == "zero" else model_name(variant)
    link(path / "recon/unidepth_v2", source / "recon" / model)
    (path / "clips.json").write_bytes((source / "clips.json").read_bytes())
    return path


def link(path, target):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.is_symlink() and not path.exists():
        path.symlink_to(target, target_is_directory=True)
    assert path.resolve() == target.resolve(), (path, target)


def stage_env(variant, split):
    path = view(variant, split)
    env = environment(path.name)
    env["FF3D_CLIPS"] = str(path / "clips.json")
    env["FF3D_CENTER_PARAMS"] = str(R / "center_traincal.json")
    return env


def features(variant, split):
    env = stage_env(variant, split)
    if variant == "zero":
        source = O / f"s10_p1_unidepth_v2_{split}"
        for sub in ("lifted/oracle_gt/unidepth_v2/native", "features/oracle_gt/unidepth_v2__native",
                    ):
            link(view(variant, split) / sub, source / sub)
        if split == "traincal":
            folder = view(variant, split) / "heads/oracle_gt/unidepth_v2__native"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "heads.pkl").write_bytes((R / "frozen_s10_head.pkl").read_bytes())
        return
    command(f"{variant}_{split}_lift", [PY, "geometry/lift.py", "unidepth_v2", "native", "oracle_gt"], env)
    jobs = []
    for shard in range(4):
        e = dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(shard))
        log = open(R / "logs" / f"{variant}_{split}_features{shard}.log", "w")  # noqa: SIM115 -- close after child wait
        process = subprocess.Popen([str(PY), "training/lift_head_features.py", "unidepth_v2/native", "--src",
                                    view(variant, split).name], cwd=W, env=e, stdout=log, stderr=subprocess.STDOUT)
        jobs.append((process, log))
    statuses = []
    for process, log in jobs:
        statuses.append(process.wait())
        log.close()
    assert not any(statuses), (variant, split, statuses)


def fit_head(variant):
    from gt_filter import scored
    from lift_head import GBTHead, columns
    from lift_head_features import load
    from lift_head_train import cross_validate, folds_of, score
    from nuscenes_io import frame, ground_truth
    data = load("unidepth_v2/native", out=str(view(variant, "traincal")))
    keep = np.isfinite(data["target"]).all(1)
    data = {k: v[keep] if k not in ("names", "s2_keys") else v for k, v in data.items()}
    allowed = json.loads((P / "runs/s14/splits.json").read_text())["traincal"]
    assert set(data["scene"]) <= set(allowed)
    parent_path = R / "frozen_s10_head.pkl"
    parent = pickle.loads(parent_path.read_bytes())
    assert set(parent["meta"]["scenes"]) <= set(allowed), "S10 source head must be traincal-only"
    params = parent["heads"]["center_head"].params
    cols = columns("all", "lidar_free")
    assert cols == parent["heads"]["center_head"].cols
    X = data["X"][:, [list(data["names"]).index(c) for c in cols]].astype(float)
    fold = folds_of(data["scene"], 5)
    oof = cross_validate(lambda: GBTHead(cols, seed=543, **params), X, data["target"], fold)
    errors = score(oof, data)[0]
    clips = json.loads((O / "traincal/clips.json").read_text())
    denominator = sum(sum(g["label"] in ("car", "pedestrian") for g in scored(ground_truth(
        frame(c["sample_data_tokens"][c["ref_index"]])["token"]))) for c in clips)
    assert len(errors) <= denominator
    head = GBTHead(cols, seed=543, **params).fit(X, data["target"])
    meta = {"run": "unidepth_v2/native", "tier": "lidar_free", "split": "train", "n_objects": len(X),
                "n_scenes": len(set(data["scene"])), "scenes": sorted(set(data["scene"])), "seed": 543,
                "commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
                "recipe": "S10/S15 frozen primary GBT; same columns/settings; 5 grouped folds, traincal-only refit",
                "params": params, "parent": str(parent_path), "parent_sha256": sha256(parent_path),
                "cv_r2": float((errors < 2).sum() / denominator), "n_gt": denominator, "n_oof": len(errors), "rule": RULE}
    folder = view(variant, "traincal") / "heads/oracle_gt/unidepth_v2__native"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "heads.pkl").write_bytes(pickle.dumps({"meta": meta, "heads": {"center_head": head}}))
    np.savez_compressed(folder / "oof.npz", prediction=oof, fold=fold, clip=data["clip"], ann=data["ann_token"], scene=data["scene"])
    write(R / f"head_{variant}.json", meta)


def inference(variant, split, gpu):
    c = json.loads((R / variant / "config.json").read_text())
    env = environment(split, gpu)
    command(f"{variant}_{split}_infer", [PY, "geometry/recon_unidepth_v2.py", "--repo", c["repo"], "--weights", c["weights"],
            "--dependency-path", c["dependency_fallback"], "--checkpoint", c["checkpoint"], "--name", model_name(variant),
            "--seed", "543", "--resolution-level", "9"], env, gpu)
    clips = json.loads((O / split / "clips.json").read_text())
    assert len(clips) == (2898 if split == "traincal" else 2887)
    assert all((O / split / "recon" / model_name(variant) / f"{c['clip_id']}.npz").exists() for c in clips)


def worker(variant, gpu, val_only=False):
    marker = P / "gpu" / f"s14_{variant}.txt"
    marker.write_text(f"GPU{gpu}, <=27 decimal GB torch, S14 {variant}; release after traincal/val inference\n")
    try:
        if not val_only:
            command(f"{variant}_train", [PY, "training/s14_variants_train.py", "--config", R / variant / "config.json"],
                    environment("traincal", gpu), gpu)
            complete = json.loads((R / variant / "training/complete.json").read_text())
            assert complete["step"] == 20000 and not complete["smoke_only"]
            inference(variant, "traincal", gpu)
            marker.write_text("Released; S14 traincal CPU head fitting\n")
            features(variant, "traincal")
            fit_head(variant)
        else:
            inference(variant, "val", gpu)
            marker.write_text("Released; S14 val CPU scoring\n")
            features(variant, "val")
            score_variant(variant)
    finally:
        marker.write_text("Released S14 variant GPU process\n")


def score_variant(variant):
    env = stage_env(variant, "val")
    command(f"{variant}_head_apply", [PY, "training/lift_head_apply.py", "unidepth_v2/native", "--src",
                                     view(variant, "val").name, "--heads", view(variant, "traincal").name], env)
    command(f"{variant}_score", [PY, "training/lift_head_compare.py", "unidepth_v2/native", "--project", P,
                                "--out", R / "scoring" / variant, "--keys", "center", "center_prior", "center_head"], env)


def assignment(smoke=False):
    raw = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"], text=True)
    devices = sorted([tuple(map(int, x.split(","))) for x in raw.strip().splitlines()], key=lambda x: -x[1])
    write(R / ("smoke_gpu.json" if smoke else f"gpu_{time.time_ns()}.json"), {"inventory": raw, "cap_gb": 27})
    if smoke:
        assert devices[0][1] >= 32 * 1024, "GPU smoke needs 32 GiB free; no polling"
        return {"v3": devices[0][0]}
    assert len(devices) >= 2 and devices[0][1] >= 48 * 1024 and devices[1][1] >= 32 * 1024, \
        "Concurrent 2+1 variants require >=48/32 GiB free (20+27/27 decimal-GB allocator caps); fail without polling"
    return {"v1": devices[0][0], "v2": devices[0][0], "v3": devices[1][0]}


def parallel(gpus, val_only=False):
    jobs = []
    for variant in VARIANTS:
        argv = [str(PY), "training/s14_variants.py", "--worker", variant, "--gpu", str(gpus[variant])]
        if val_only:
            argv.append("--val-only")
        log = open(R / "logs" / f"{variant}_{'val' if val_only else 'traincal'}_driver.log", "w")  # noqa: SIM115 -- close after child wait
        jobs.append((subprocess.Popen(argv, cwd=W, env=environment(), stdout=log, stderr=subprocess.STDOUT), log))
    codes = []
    for process, log in jobs:
        codes.append(process.wait())
        log.close()
    assert not any(codes), f"Variant worker failures {codes}; see per-worker logs"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--worker", choices=VARIANTS)
    ap.add_argument("--gpu", type=int)
    ap.add_argument("--val-only", action="store_true")
    args = ap.parse_args()
    R.mkdir(parents=True, exist_ok=True)
    (R / "logs").mkdir(exist_ok=True)
    os.environ.update(environment())
    if args.prepare:
        prepare()
        return
    if args.worker:
        worker(args.worker, args.gpu, args.val_only)
        return
    if args.smoke:
        gpus = assignment(True)
        command("smoke_v3", [PY, "training/s14_variants_train.py", "--config", R / "v3/config.json", "--smoke"],
                environment("traincal", gpus["v3"]), gpus["v3"])
        print("S14 V3 GPU smoke passed")
        return
    try:
        smoke = json.loads((R / "v3/smoke/complete.json").read_text())
        assert smoke["smoke_only"] and smoke["step"] == 1
        write(R / "launch.json", {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
                                   "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
                                   "rule_sha256": sha256(R / "selection_rule.json"),
                                   "normalization_deviation": "D6: matching loss is zero at identity; teacher-gradient amplitude defines its scale instead of dividing by a fabricated nonzero initial residual",
                                   "time": time.time()})
        gpus = assignment()
        parallel(gpus)
        scores = {v: json.loads((R / f"head_{v}.json").read_text())["cv_r2"] for v in VARIANTS}
        winner = max(VARIANTS, key=lambda v: (scores[v], -VARIANTS.index(v)))
        write(R / "selection.json", {"rule": RULE, "scores": scores, "chosen": winner, "val_opened": False, "time": time.time()})
        features("zero", "traincal")
        features("zero", "val")
        score_variant("zero")
        parallel(assignment(), val_only=True)
        command("tables", [PY, "training/s14_variants_report.py"], environment("val"))
        accounting = [json.loads(p.read_text()) for p in (R / "commands").glob("*.json")]
        write(R / "gpu_hours.json", {"allocated_gpu_hours": sum(x["seconds"] / 3600 for x in accounting if x["gpu"] is not None)})
        write(P / "gates/s14_done_3", {"chosen": winner, "table": "docs/results/s14/variants.md"})
    except BaseException:
        (P / "runs/s14/FAILED_3").write_text(traceback.format_exc())
        raise
    finally:
        accounting = [json.loads(p.read_text()) for p in (R / "commands").glob("*.json")]
        write(R / "gpu_hours.json", {"allocated_gpu_hours": sum(x["seconds"] / 3600 for x in accounting if x["gpu"] is not None)})


if __name__ == "__main__":
    main()
