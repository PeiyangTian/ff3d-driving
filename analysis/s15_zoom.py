"""S15 unattended zoom-depth experiment. --smoke uses two traincal images only.

Run with the frozen $P/envs/ff3d Python. The shell driver writes the terminal
marker on success/failure, never polls, pulls, merges or installs dependencies.
"""
import argparse
import csv
import gc
import hashlib
import importlib.metadata
import json
import os
import pickle
import subprocess
import sys
import time
import traceback
from pathlib import Path

P = Path("/mnt/workspace/users/tianjun/research/cs543")
W = Path(__file__).resolve().parents[1]
R = P / "runs/s15"
O = P / "root/outputs"
D = W / "docs/results/s15"
for key, value in dict(
    FF3D_ROOT=str(P / "root"), FF3D_OUTPUT_SET="traincal",
    FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(P.parent / "shared/data/nuscenes/full"),
    FF3D_SEED="543", PYTHONHASHSEED="543", OMP_NUM_THREADS="4",
    MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="4", WANDB_MODE="disabled",
    HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
).items():
    os.environ.setdefault(key, value)
sys.path[:0] = [str(W / x) for x in ("geometry", "datasets", "training", "eval", "analysis")]
import numpy as np

from zoom_depth import cluster_samples, shape_record, tile_boxes

BINS = [(0, 10, "0-10"), (10, 20, "10-20"), (20, 30, "20-30"),
        (30, 40, "30-40"), (40, np.inf, "40+")]
RULE = ("Choose the smallest pooled pixel-weighted AbsRel on traincal oracle car/pedestrian "
        "mask LiDAR pixels at ego ground range [20,50) m among Z1(=Z0), Z2, Z3; "
        "ties prefer Z1, then Z2, then Z3. No validation enters selection. "
        "Run conditional KITTI only if the overall S4 head R@2 paired 95% lower bound versus Z0 is >0.")


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=1, default=lambda x:
        x.item() if isinstance(x, np.generic) else str(x)) + "\n")
    temporary.replace(path)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def link(path, target):
    path, target = Path(path), Path(target)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.symlink_to(target, target_is_directory=True)
    assert path.resolve() == target.resolve(), (path, target)


def output(variant, split):
    return O / f"s15_{variant.lower()}_{split}"


def prepare(variant, split):
    dest, source = output(variant, split), O / split
    dest.mkdir(parents=True, exist_ok=True)
    for sub in ("masks", "cache"):
        link(dest / sub, source / sub)
    if variant in ("Z0", "Z1"):
        link(dest / "recon/unidepth_v2", source / "recon/unidepth_v2")
    return dest


def select_gpu(smoke=False):
    text = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free,memory.total",
                                   "--format=csv,noheader,nounits"], text=True)
    choices = [tuple(map(int, line.split(","))) for line in text.strip().splitlines()]
    eligible = [x for x in choices if x[1] >= 30000]
    assert eligible, "No GPU has the required 30 GB free; fail immediately without polling"
    index = max(eligible, key=lambda x: x[1])[0]
    os.environ["CUDA_VISIBLE_DEVICES"] = str(index)
    put(R / ("smoke_gpu.json" if smoke else "gpu_start.json"), {"snapshot": choices, "chosen": index})
    (P / "gpu/s15.txt").write_text(f"GPU{index}, <=27 GB torch allocations, frozen UniDepth crops; "
        "sequential image inference, then release; bounded driver <=24 hours.\n")


def release_gpu():
    (P / "gpu/s15.txt").write_text("Released S15 GPU allocation; no active inference.\n")


def base_depth(clip, split):
    with np.load(O / split / "recon/unidepth_v2" / (clip["clip_id"] + ".npz")) as data:
        return data["depth"].astype(np.float32)


def infer(model, clips, split, variants, smoke=False):
    from PIL import Image
    from nuscenes_io import frame
    from recon_zoom_depth import save

    for variant in variants:
        prepare(variant, split)
    summaries = []
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        with Image.open(f["path"]) as image:
            rgb = np.array(image.convert("RGB"))
        base = base_depth(clip, split)
        for variant in variants:
            path = ((R / "smoke_schema2" / variant) if smoke else
                    output(variant, split) / "recon/unidepth_v2") / (clip["clip_id"] + ".npz")
            if path.exists():
                continue
            depth, meta = model.image(rgb, f["K"], variant, base)
            meta.update(clip_id=clip["clip_id"], split=split, scientific_results=not smoke)
            save(path, depth, meta)
            if smoke:
                summaries.append(meta)
    return summaries


def weights(units):
    rng = np.random.default_rng(0)
    draws = rng.integers(0, len(units), size=(1000, len(units)))
    return np.array([np.bincount(row, minlength=len(units)) for row in draws])


def interval(point, samples):
    finite = np.asarray(samples)[np.isfinite(samples)]
    lo, hi = np.percentile(finite, [2.5, 97.5]) if len(finite) else (np.nan, np.nan)
    return dict(value=float(point), low=float(lo), high=float(hi))


def cell(value, percent=False):
    factor, digits = (100, 2) if percent else (1, 4)
    return " / ".join(format(factor * value[k], f".{digits}f") for k in ("value", "low", "high"))


def table(header, rows):
    return "| " + " | ".join(header) + " |\n|" + "---|" * len(header) + "\n" + "\n".join(
        "| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"


def collect_depth(clips):
    from nuscenes_io import cam_to_ego, frame, lidar_in_camera

    by_scene = {}
    for clip in clips:
        by_scene.setdefault(clip["scene"], []).append(clip)
    for scene, members in by_scene.items():
        path = R / "depth_pixels" / (scene + ".npz")
        if path.exists():
            continue
        chunks = []
        for clip in members:
            f = frame(clip["sample_data_tokens"][clip["ref_index"]])
            uv, xyz = lidar_in_camera(f["token"])
            u, v = np.rint(uv).astype(int).T
            h, w = f["size"][::-1]
            valid = (u >= 0) & (u < w) & (v >= 0) & (v < h) & (xyz[:, 2] > 0)
            u, v, xyz = u[valid], v[valid], xyz[valid]
            with np.load(O / "traincal/masks/oracle_gt" / (clip["clip_id"] + ".npz")) as m:
                target = np.isin(m["labels"], ["car", "pedestrian"])
                union = m["masks"][clip["ref_index"]][target].any(0)
            row = dict(z=xyz[:, 2].astype(np.float32),
                       range=np.linalg.norm(cam_to_ego(f, xyz)[:, :2], axis=1).astype(np.float32),
                       object=union[v, u])
            for variant in ("Z0", "Z2", "Z3"):
                with np.load(output(variant, "traincal") / "recon/unidepth_v2" /
                             (clip["clip_id"] + ".npz")) as data:
                    row[variant] = data["depth"][v, u].astype(np.float32)
                    assert np.isfinite(row[variant]).all() and (row[variant] > 0).all()
            chunks.append(row)
        path.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(path, **{k: np.concatenate([r[k] for r in chunks]) for k in chunks[0]})
    return sorted(by_scene)


def depth_report(units):
    parts = [dict(np.load(R / "depth_pixels" / (s + ".npz"))) for s in units]
    data = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    codes = np.concatenate([np.full(len(p["z"]), i, int) for i, p in enumerate(parts)])
    boot = weights(units)
    rows, records, selection = [], [], {}
    for kind in ("all", "object"):
        for lo, hi, name in BINS + [(20, 50, "selection20-50")]:
            keep = (data["range"] >= lo) & (data["range"] < hi)
            if kind == "object":
                keep &= data["object"]
            c, z = codes[keep], data["z"][keep]
            base = data["Z0"][keep]
            for variant in ("Z0", "Z1", "Z2", "Z3"):
                pred = data["Z0" if variant == "Z1" else variant][keep]
                stats, differences = {}, {}
                for metric, a, b, estimator in (
                    ("AbsRel", np.abs(pred / z - 1), np.abs(base / z - 1), "mean"),
                    ("log(pred/GT)", np.log(pred / z), np.log(base / z), "median"),
                ):
                    point, samples = cluster_samples(a, c, boot, estimator)
                    base_point, base_samples = cluster_samples(b, c, boot, estimator)
                    stats[metric] = interval(point, samples)
                    differences[metric] = interval(point - base_point, samples - base_samples)
                rows.append([kind, name, variant, len(z), cell(stats["AbsRel"]),
                             cell(stats["log(pred/GT)"]), cell(differences["AbsRel"]),
                             cell(differences["log(pred/GT)"])])
                records.append(dict(scope=kind, range=name, variant=variant, n=len(z),
                                    metrics=stats, paired_to_Z0=differences))
                if kind == "object" and name == "selection20-50" and variant != "Z0":
                    selection[variant] = stats["AbsRel"]["value"]
    assert all(np.isfinite(list(selection.values()))), selection
    chosen = min(selection, key=lambda x: (selection[x], ("Z1", "Z2", "Z3").index(x)))
    put(R / "depth_table.json", records)
    put(R / "selection.json", dict(rule=RULE, scores=selection, chosen=chosen,
        time=time.strftime("%Y-%m-%dT%H:%M:%S%z"), val_opened=False))
    (D / "depth.md").write_text("# Traincal LiDAR depth\n\nValues are estimate / 95% lower / upper; "
        "paired 1,000 scene draws, seed 0. LiDAR is used only for traincal scoring/selection. "
        "Range is LiDAR point ego-ground range; depth is camera z. "
        "Object pixels are inside car/pedestrian oracle masks; official occlusion-filtered projection.\n\n" +
        table(["pixels", "range m", "variant", "N pixels", "AbsRel", "median log(pred/GT)",
               "delta AbsRel", "delta median log"], rows))
    return chosen


def command(tag, argv, env):
    log_path = R / "logs" / (tag + ".log")
    log_path.parent.mkdir(exist_ok=True)
    start = time.monotonic()
    with log_path.open("w") as log:
        result = subprocess.run(argv, cwd=W, env=env, stdout=log, stderr=subprocess.STDOUT, check=False)
    put(R / "commands" / (tag + ".json"), dict(argv=argv, seconds=time.monotonic() - start,
        returncode=result.returncode, env={k: v for k, v in env.items() if k.startswith("FF3D_")}))
    if result.returncode:
        raise RuntimeError(f"{tag} failed with exit {result.returncode}; log {log_path}")


def stage_env(variant, split):
    env = dict(os.environ, FF3D_OUTPUT_SET=output(variant, split).name,
        FF3D_CLIPS=str(P / f"runs/s1/lists/{split}.json"),
        FF3D_CENTER_PARAMS=str(R / "center_traincal.json"), CUDA_VISIBLE_DEVICES="")
    for key in ("FF3D_SHARDS", "FF3D_SHARD", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        env.pop(key, None)
    return env


def features(variant, split):
    env = stage_env(variant, split)
    if variant in ("Z0", "Z1"):
        source = O / f"s10_p1_unidepth_v2_{split}"
        for sub in ("lifted/oracle_gt/unidepth_v2/native", "features/oracle_gt/unidepth_v2__native"):
            link(output(variant, split) / sub, source / sub)
        return
    command(f"{variant}_{split}_lift", [sys.executable, "geometry/lift.py", "unidepth_v2", "native", "oracle_gt"], env)
    # Finite independent partitions, no monitor or status loop.
    workers = []
    for shard in range(4):
        e = dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(shard))
        path = R / "logs" / f"{variant}_{split}_features{shard}.log"
        log = path.open("w")
        argv = [sys.executable, "training/lift_head_features.py", "unidepth_v2/native",
                "--src", output(variant, split).name]
        workers.append((subprocess.Popen(argv, cwd=W, env=e, stdout=log, stderr=subprocess.STDOUT), log, argv, e))
    failures = []
    for i, (process, log, argv, e) in enumerate(workers):
        status = process.wait()
        log.close()
        put(R / "commands" / f"{variant}_{split}_features{i}.json", dict(argv=argv,
            returncode=status, env={k: v for k, v in e.items() if k.startswith("FF3D_")}))
        if status:
            failures.append(i)
    assert not failures, f"Failed feature shards: {variant}/{split}/{failures}; see logs"


def fit_head(variant):
    from lift_head import GBTHead, columns
    from lift_head_features import load
    from lift_head_train import cross_validate, folds_of, score
    from nuscenes.utils.splits import train, val

    data = load("unidepth_v2/native", out=str(output(variant, "traincal")))
    keep = np.isfinite(data["target"]).all(1)
    data = {k: v[keep] if k not in ("names", "s2_keys") else v for k, v in data.items()}
    assert set(data["scene"]) <= set(train) and not set(data["scene"]) & set(val)
    parent_path = O / "s10_p1_unidepth_v2_traincal/heads/oracle_gt/unidepth_v2__native/heads.pkl"
    parent = pickle.loads(parent_path.read_bytes())
    params = parent["heads"]["center_head"].params
    cols = columns("all", "lidar_free")
    assert cols == parent["heads"]["center_head"].cols
    X = data["X"][:, [list(data["names"]).index(c) for c in cols]].astype(float)
    fold = folds_of(data["scene"], 5)
    oof = cross_validate(lambda: GBTHead(cols, seed=543, **params), X, data["target"], fold)
    head = GBTHead(cols, seed=543, **params).fit(X, data["target"])
    folder = output(variant, "traincal") / "heads/oracle_gt/unidepth_v2__native"
    folder.mkdir(parents=True, exist_ok=True)
    meta = dict(run="unidepth_v2/native", tier="lidar_free", split="train", n_objects=len(X),
        n_scenes=len(set(data["scene"])), scenes=sorted(set(data["scene"])), seed=543,
        commit=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
        recipe="S10 primary GBT and features; frozen S10 train-CV configuration; 5 grouped folds then refit",
        params=params, parent=str(parent_path), parent_sha256=sha(parent_path),
        center_params_sha256=sha(R / "center_traincal.json"),
        oof_median_error=float(np.median(score(oof, data)[0])))
    (folder / "heads.pkl").write_bytes(pickle.dumps(dict(meta=meta, heads={"center_head": head})))
    np.savez_compressed(folder / "oof.npz", prediction=oof, fold=fold, clip=data["clip"],
                        ann=data["ann_token"], scene=data["scene"])
    put(R / f"head_{variant}.json", meta)


def apply_and_score(variant):
    env = stage_env(variant, "val")
    command(variant + "_apply", [sys.executable, "training/lift_head_apply.py", "unidepth_v2/native",
        "--src", output(variant, "val").name, "--heads", output(variant, "traincal").name,
        "--positive-control"], env)
    command(variant + "_score", [sys.executable, "training/lift_head_compare.py", "unidepth_v2/native",
        "--project", str(P), "--out", str(R / "scoring" / variant), "--keys",
        "center", "center_prior", "center_head"], env)
    command(variant + "_truth", [sys.executable, "training/lift_head_score.py", "oracle_gt",
        "unidepth_v2/native+head", "--keys", "control_truth", "--split", "val", "--name", "s15_control"], env)


def localization_report(chosen):
    units = sorted({c["scene"] for c in json.loads((P / "runs/s1/lists/val.json").read_text())})
    boot = weights(units)
    records, headlines, geometric = [], [], []
    trigger = None
    for source, protocol in (("s10_s4", "S4 detection"), ("oracle_gt", "oracle identity")):
        rows_out = []
        for key in ("center", "center_prior", "center_head"):
            all_rows = {}
            for variant in ("Z0", chosen):
                path = R / "scoring" / variant / "s4_rows" / f"unidepth_v2_native__{key}__{source}.csv"
                with path.open() as f:
                    all_rows[variant] = list(csv.DictReader(f))
            a, b = all_rows[chosen], all_rows["Z0"]
            assert [(r["clip"], r["ann_token"]) for r in a] == [(r["clip"], r["ann_token"]) for r in b]
            codes = np.array([units.index(r["scene"]) for r in a])
            ranges = np.array([float(r["range"]) for r in a])
            labels = np.array([r["label"] for r in a])
            for cls in ("car", "pedestrian", "overall"):
                for lo, hi, name in [(0, np.inf, "overall")] + BINS:
                    keep = (ranges >= lo) & (ranges < hi)
                    if cls != "overall":
                        keep &= labels == cls
                    stats, pair, finite_counts = {}, {}, {}
                    paired_median_count = 0
                    for metric in ("R@1", "R@2", "median_error"):
                        kind = "median" if metric == "median_error" else "mean"
                        vals = {}
                        for variant in ("Z0", chosen):
                            rr = all_rows[variant]
                            vals[variant] = (np.array([float(r["err"]) for r in rr]) if kind == "median" else
                                np.array([float(r["hit@" + metric[2:]] in ("True", "1.0", "1")) for r in rr]))
                            stats[variant, metric] = interval(*cluster_samples(vals[variant][keep], codes[keep], boot, kind))
                            if kind == "median":
                                finite_counts[variant] = int((keep & np.isfinite(vals[variant])).sum())
                        common = keep & np.isfinite(vals[chosen]) & np.isfinite(vals["Z0"])
                        if kind == "median":
                            paired_median_count = int(common.sum())
                        p1, s1 = cluster_samples(vals[chosen][common], codes[common], boot, kind)
                        p0, s0 = cluster_samples(vals["Z0"][common], codes[common], boot, kind)
                        pair[metric] = interval(p1 - p0, s1 - s0)
                    for variant in ("Z0", chosen):
                        row = [key, cls, name, variant, int(keep.sum()), finite_counts[variant], paired_median_count,
                            cell(stats[variant, "R@1"], True), cell(stats[variant, "R@2"], True),
                            cell(stats[variant, "median_error"]), cell(pair["R@1"], True) if variant != "Z0" else "--",
                            cell(pair["R@2"], True) if variant != "Z0" else "--",
                            cell(pair["median_error"]) if variant != "Z0" else "--"]
                        rows_out.append(row)
                        if source == "s10_s4" and name == "overall":
                            (headlines if key == "center_head" else geometric).append(row)
                    records.append(dict(protocol=protocol, key=key, label=cls, range=name, n=int(keep.sum()),
                        n_finite=finite_counts, n_paired_median=paired_median_count,
                        baseline={k: stats["Z0", k] for k in ("R@1", "R@2", "median_error")},
                        chosen={k: stats[chosen, k] for k in ("R@1", "R@2", "median_error")}, paired=pair))
                    if source == "s10_s4" and key == "center_head" and cls == "overall" and name == "overall":
                        trigger = pair["R@2"]["low"] > 0
        (D / ("localization_s4.md" if source == "s10_s4" else "localization_identity.md")).write_text(
            f"# Validation localization: {protocol}\n\n" + localization_note(source) + "\n\n" + table(localization_header(), rows_out))
    # The existing S10 positive control exercises encoding and image-time frames.
    with (output(chosen, "val") / "eval/oracle_gt/rows/s15_control/unidepth_v2_native+head__control_truth.csv").open() as f:
        control = [float(r["err"]) for r in csv.DictReader(f)]
    assert max(x for x in control if np.isfinite(x)) < 1e-4
    put(R / "localization.json", records)
    put(R / "kitti_trigger.json", dict(rule=RULE, triggered=bool(trigger)))
    return bool(trigger), headlines, geometric, records


def localization_header():
    return ["key", "class", "range", "variant", "N GT", "N finite", "N paired median", "R@1 %", "R@2 %", "median m",
            "delta R@1 pp", "delta R@2 pp", "delta median m"]


def localization_note(source):
    return ("Values are estimate / 95% lower / upper; 1,000 paired scene draws seed 0; all GT in recall denominators. "
        "Oracle masks are privileged and inference is LiDAR-free. " +
        ("Frozen S4 detection reassignment, with prediction range filters; medians condition on 4 m matches. "
         if source == "s10_s4" else "Fixed oracle annotation identity; unconditional finite-error medians. ") +
        "Median paired differences use the common finite-error cohort. Bins use true ego-ground object range.")


def kitti(chosen):
    """Reuse G1 masks/protocol read-only; fit portable source head on selected traincal features."""
    import cv2
    from PIL import Image
    from g1_generalization import kitti_items
    from g1_transfer import FEATURES, portable_features
    from lift import ERODE_PX, MIN_PIXELS, robust_center, unproject
    from lift_head import GBTHead, decode
    from lift_head_features import load
    from recon_zoom_depth import ZoomDepth

    gpu = os.environ["CUDA_VISIBLE_DEVICES"]
    free = int(subprocess.check_output(["nvidia-smi", "--id=" + gpu, "--query-gpu=memory.free",
                                       "--format=csv,noheader,nounits"], text=True).strip())
    put(R / "kitti_gpu_start.json", dict(gpu=gpu, free_MiB=free))
    assert free >= 30000, "Conditional KITTI GPU share unavailable; fail this item without waiting"
    (P / "gpu/s15.txt").write_text(f"GPU{gpu}, <=27 GB torch allocations, conditional KITTI frozen crop inference.\n")
    raw = load("unidepth_v2/native", out=str(output(chosen, "traincal")))
    cols = [list(raw["names"]).index(c) for c in FEATURES]
    keep = np.isfinite(raw["target"]).all(1)
    params = json.loads((P / "runs/g1/heads/M2_traincal150.json").read_text())["params"]
    head = GBTHead(FEATURES, seed=543, **params).fit(raw["X"][keep][:, cols], raw["target"][keep])
    (R / "kitti_head.pkl").write_bytes(pickle.dumps(head))
    cohort = json.loads((P / "runs/g1/cohorts/KITTI_val.json").read_text())
    ids = [s.removeprefix("kitti_") for s in cohort["images"]]
    root = P.parent / "shared/data/kitti_object"
    model = ZoomDepth(P)
    pushes = json.loads((R / "center_traincal.json").read_text())["offsets"]
    chunks = []
    for item in kitti_items(root, ids, {}):
        path = R / "kitti" / (item["id"] + ".npz")
        if path.exists():
            chunks.append(dict(np.load(path)))
            continue
        with np.load(O / "g1_1/KITTI/val" / (item["id"] + ".npz")) as cached:
            count = len(cached["label"])
            h, w = cached["mask_hw"]
            masks = (np.unpackbits(cached["masks_packbits"], axis=1, count=int(h*w)).reshape(count, h, w).astype(bool)
                     if count else np.empty((0, h, w), bool))
            data = {k: cached[k] for k in ("label", "ann", "image", "cluster", "range", "truth")}
            assert list(data["ann"]) == [g["ann"] for g in item["gts"]]
        data.update(M0=np.full((count, 2), np.nan), M1=np.full((count, 2), np.nan), M2=np.full((count, 2), np.nan))
        if count:
            with Image.open(item["path"]) as im:
                rgb = np.array(im.convert("RGB"))
            import torch
            torch.cuda.synchronize()
            base_start = time.monotonic()
            base = model.single(rgb, item["K"])
            torch.cuda.synchronize()
            model.seconds += time.monotonic() - base_start
            depth, _ = model.image(rgb, item["K"], chosen, base)
            union = masks.any(0)
            for i, mask in enumerate(masks):
                if not mask.any():
                    continue
                eroded = cv2.erode(mask.astype(np.uint8), np.ones((2*ERODE_PX+1,)*2, np.uint8)).astype(bool)
                if eroded.sum() < MIN_PIXELS:
                    eroded = mask
                pts = unproject(eroded, depth, item["K"])
                if not len(pts):
                    continue
                c, _, _ = robust_center(pts)
                xs = np.flatnonzero(mask.any(0))
                K = item["K"]
                anchor = np.array([((xs[0]+xs[-1])/2-K[0, 2])/K[0, 0]*c[2], c[1], c[2]])
                label = str(data["label"][i])
                X = portable_features(mask, eroded, union & ~mask, depth, anchor, K, label)
                if X is None:
                    continue
                data["M0"][i] = c[[0, 2]]
                data["M1"][i] = (c + pushes[label]["center_prior_fit"] * c / np.linalg.norm(c))[[0, 2]]
                data["M2"][i] = decode(anchor[None, [0, 2]], head.predict(X[None]))[0]
        path.parent.mkdir(exist_ok=True)
        np.savez_compressed(path, **data)
        chunks.append(data)
    put(R / "kitti_gpu.json", dict(crop_inference_seconds=model.seconds))
    del model
    gc.collect()
    release_gpu()
    data = {k: np.concatenate([p[k] for p in chunks]) for k in chunks[0]}
    units = sorted(set(cohort["clusters"]))
    codes = np.array([units.index(s) for s in data["cluster"]])
    boot = weights(units)
    rows = []
    for method in ("M0", "M1", "M2"):
        err = np.linalg.norm(data[method] - data["truth"], axis=1)
        for label in ("car", "pedestrian", "overall"):
            keep = np.ones(len(err), bool) if label == "overall" else data["label"] == label
            rows.append([method, label, int(keep.sum()),
                *[cell(interval(*cluster_samples((err[keep] < t).astype(float), codes[keep], boot, "mean")), True)
                  for t in (1, 2)], cell(interval(*cluster_samples(err[keep], codes[keep], boot, "median")))])
    (D / "kitti.md").write_text("# Conditional zero-shot KITTI val\n\nG1 protocol, cached oracle masks, "
        "raw-drive clusters including empty images. Portable 22-feature M2 fitted on nuScenes traincal only, "
        "G1's frozen configuration; no KITTI labels fit or choose anything. M1 uses the frozen source push.\n\n" +
        table(["method", "class", "N GT", "R@1 %", "R@2 %", "finite median m"], rows))
    return "Conditional KITTI rows M0-M2 completed under the frozen G1 protocol."


def manifest():
    dependencies = {}
    for name in ("numpy", "scipy", "scikit-learn", "torch", "torchvision", "nuscenes-devkit", "timm", "huggingface-hub"):
        dependencies[name] = importlib.metadata.version(name)
    record = dict(revision=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
        dirty=subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
        seed=543, bootstrap_seed=0, bootstrap_draws=1000, selection_rule=RULE,
        dependencies=dependencies, python=sys.executable, command=sys.argv,
        weights=json.loads((P / "root/weights/s5_unidepth_v2/verified_manifest.json").read_text()),
        lists={s: dict(path=str(P / f"runs/s1/lists/{s}.json"), sha256=sha(P / f"runs/s1/lists/{s}.json"))
               for s in ("traincal", "val")},
        config=dict(level=9, Z1="alias of Z0: adapter already at largest supported resolution level",
                    Z2="half width/height; 3x3; 50% overlap", Z3="third width/height; five tiles; cy band",
                    head="S10 primary all LiDAR-free columns; same frozen source CV setting and S2 constants"),
        upstream_code=dict(path=str(P / "root/repos/s5_unidepth"), revision="8d8cfe4c7ee15297099983607febf0d4f32eb3d6"),
        started=time.strftime("%Y-%m-%dT%H:%M:%S%z"))
    put(R / "manifest.json", record)
    return record


def main(smoke):
    R.mkdir(parents=True, exist_ok=True)
    D.mkdir(parents=True, exist_ok=True)
    np.random.seed(543)
    select_gpu(smoke)
    from nuscenes_io import frame
    from recon_zoom_depth import ZoomDepth

    clips = json.loads((P / "runs/s1/lists/traincal.json").read_text())
    model = ZoomDepth(P)
    if smoke:
        from lift_head_features import load
        cached_rows = load("unidepth_v2/native", out=str(O / "s10_p1_unidepth_v2_traincal"))
        # Choose two nonempty training images by mask-row availability only;
        # empty views cannot exercise the lifting/feature interface.
        selected_ids = []
        selected_scenes = set()
        for name, scene in zip(cached_rows["clip"], cached_rows["scene"]):
            if scene not in selected_scenes:
                selected_ids.append(name)
                selected_scenes.add(scene)
            if len(selected_ids) == 2:
                break
        selected = [next(c for c in clips if c["clip_id"] == name) for name in selected_ids]
        summaries = infer(model, selected, "traincal", ["Z0", "Z2", "Z3"], True)
        previous_hours = 0.
        previous = R / "SMOKE.json"
        if previous.exists():
            previous_hours = json.loads(previous.read_text())["GPU_hours"]
            (R / f"SMOKE_previous_{time.time_ns()}.json").write_bytes(previous.read_bytes())
        smoke_out = O / "s15_smoke_schema2"
        for sub in ("masks", "cache"):
            link(smoke_out / sub, O / "traincal" / sub)
        link(smoke_out / "recon/unidepth_v2", R / "smoke_schema2/Z2")
        put(R / "smoke_clips.json", selected)
        env = dict(os.environ, FF3D_OUTPUT_SET=smoke_out.name, FF3D_CLIPS=str(R / "smoke_clips.json"),
            FF3D_CENTER_PARAMS=str(P / "runs/s10/priority/unidepth_v2/center_traincal.json"), CUDA_VISIBLE_DEVICES="")
        command("smoke_lift", [sys.executable, "geometry/lift.py", "unidepth_v2", "native", "oracle_gt"], env)
        command("smoke_features", [sys.executable, "training/lift_head_features.py", "unidepth_v2/native",
            "--src", smoke_out.name], env)
        from lift_head import columns
        features_smoke = load("unidepth_v2/native", out=str(smoke_out))
        assert len(features_smoke["X"]) > 0 and set(columns("all", "lidar_free")) <= set(features_smoke["names"])
        smoke_hours = 0.
        for folder in (R / "smoke", R / "smoke_schema2"):
            for path in folder.glob("*/*.npz"):
                with np.load(path) as cache:
                    smoke_hours += float(cache["seconds"]) / 3600
        put(R / "SMOKE.json", dict(scientific_results=False, n_images=2, records=summaries,
            feature_rows=len(features_smoke["X"]), python=sys.executable, fallback_site_packages=model.overlays,
            previous_GPU_hours=previous_hours, GPU_hours=smoke_hours))
        release_gpu()
        print("S15 smoke passed: 2 traincal images, Z0/Z2/Z3, observed encoder shapes and positive original-size depth.")
        return
    start = time.monotonic()
    record = manifest()
    put(R / "inference_environment.json", dict(python=sys.executable, fallback_site_packages=model.overlays,
        model_source=str(P / "root/repos/s5_unidepth"), eval=True, requires_grad=False,
        precision="official fp16 autocast", camera_axes="OpenCV right/down/forward", depth="z in metres"))
    from nuscenes.utils.splits import train, val
    val_clips = json.loads((P / "runs/s1/lists/val.json").read_text())
    assert len(clips) == 2898 and len(val_clips) == 2887
    assert {c["scene"] for c in clips} <= set(train)
    assert {c["scene"] for c in val_clips} <= set(val)
    assert not {c["scene"] for c in clips} & {c["scene"] for c in val_clips}
    put(R / "protocol_before_val.json", dict(rule=RULE, timestamp=time.strftime("%Y-%m-%dT%H:%M:%S%z")))
    (R / "center_traincal.json").write_bytes((P / "runs/s10/priority/unidepth_v2/center_traincal.json").read_bytes())
    prepare("Z0", "traincal")
    infer(model, clips, "traincal", ["Z2", "Z3"])
    chosen = depth_report(collect_depth(clips))
    for variant in ("Z0", chosen):
        prepare(variant, "val")
        prepare(variant, "traincal")
    if chosen in ("Z2", "Z3"):
        infer(model, val_clips, "val", [chosen])
    f = frame(clips[0]["sample_data_tokens"][clips[0]["ref_index"]])
    sizing = shape_record((900, 1600), f["K"], model.model.shape_constraints)
    sizing["Z1"] = "same as Z0; resolution_level=9 already largest accepted (0..9)"
    for variant in ("Z2", "Z3"):
        box = tile_boxes((900, 1600), f["K"], variant)[0]
        rec = shape_record((box[3]-box[1], box[2]-box[0]), f["K"], model.model.shape_constraints)
        sizing[variant] = dict(crop_wh=[box[2]-box[0], box[3]-box[1]], model_hw=rec["model_hw"],
            effective_zoom_xy=[rec["actual_xy_scale"][i]/sizing["actual_xy_scale"][i] for i in (0, 1)])
    put(R / "input_size.json", sizing)
    gpu_seconds = model.seconds
    del model
    gc.collect()
    import torch
    torch.cuda.empty_cache()
    release_gpu()
    for variant in ("Z0", chosen):
        for split in ("traincal", "val"):
            features(variant, split)
        fit_head(variant)
        apply_and_score(variant)
    trigger, headline, geometric, results = localization_report(chosen)
    transfer = "Conditional KITTI not triggered: pooled S4 head R@2 paired lower bound is not positive."
    transfer_failed = False
    if trigger:
        try:
            transfer = kitti(chosen)
        except Exception:
            transfer_failed = True
            transfer = "Conditional KITTI failed; no transfer result is claimed (runs/s15/kitti_failure.json)."
            put(R / "kitti_failure.json", dict(traceback=traceback.format_exc()))
            release_gpu()
    smoke_record = json.loads((R / "SMOKE.json").read_text())
    extra_seconds = (json.loads((R / "kitti_gpu.json").read_text())["crop_inference_seconds"]
                     if (R / "kitti_gpu.json").exists() else 0)
    hours = (gpu_seconds + extra_seconds) / 3600 + smoke_record["GPU_hours"]
    put(R / "resources.json", dict(inference_GPU_hours=hours, dense_inference_seconds=gpu_seconds,
        kitti_crop_seconds=extra_seconds, smoke_GPU_hours=smoke_record["GPU_hours"],
        elapsed_seconds=time.monotonic()-start, note="Sequential synchronized inference wall time; head fits on CPU"))
    focus = [r for r in results if r["protocol"] == "S4 detection" and r["key"] == "center_head" and r["range"] == "overall"]
    findings = (f"The current adapter already uses {sizing['model_hw'][1]}x{sizing['model_hw'][0]} pixels at its maximum supported level. "
        f"Traincal-only object-depth AbsRel selected {chosen}. "
        "The validation head paired R@2 changes (percentage points, estimate / 95% lower / upper) are " +
        "; ".join(f"{r['label']} {cell(r['paired']['R@2'], True)}" for r in focus) + ". " + transfer)
    text = "# S15: frozen UniDepth zoom depth\n\n" + findings + "\n\n" + localization_note("s10_s4") + "\n\n"
    text += table(localization_header(), headline) + "\n" + table(localization_header(), geometric)
    text += "\n[Full range tables](localization_s4.md), [oracle identity](localization_identity.md), [traincal depth](depth.md).\n\n"
    text += "## Frozen protocol and actual sampling\n\n" + RULE + "\n\n"
    text += (f"For the first traincal camera, original 1600x900 -> encoder {sizing['model_hw']}; mean horizontal/vertical "
        f"pixels per degree {sizing['mean_pixels_per_degree']}; optical-axis rates {sizing['axis_pixels_per_degree']}. "
        "The exact calibration and all encoder hooks/crop intrinsics are in input_size.json and smoke caches.\n\n")
    text += table(["variant", "crop", "encoder H,W", "effective zoom x,y"], [
        ["Z0/Z1", "full", sizing["model_hw"], "1,1 (Z1 is identical)"],
        *[[v, sizing[v]["crop_wh"], sizing[v]["model_hw"], sizing[v]["effective_zoom_xy"]] for v in ("Z2", "Z3")]])
    text += ("\nZ2 has nine half-size crops with 50% overlap. Z3 has five third-size crops in the calibration-only band "
        "cy +/- H/6, with Z0 elsewhere; sine-squared border weights blend log z-depth and Z3 fades to Z0 at the band border. "
        "Official infer scales the crop K internally; crop shifts do not rotate axes or rescale z.\n\n"
        "D1: Z1 aliases Z0 because the current adapter already uses the largest supported level; no unsupported shape override. "
        "D2: the horizon band is defined by calibrated cy, assuming a roughly level driving camera; it is not estimated from labels. "
        "D3: both primary GBTs reuse S10's frozen train-CV hyperparameters and train-fitted S2 constants, then refit on the same "
        "150 traincal scenes; five grouped OOF folds are recorded, with no new feature or setting selection. "
        "D4: absent UniDepth dependencies use the existing frozen S10 site-packages read-only, with shared Python/torch/numpy first. "
        "Intervals condition on the fitted heads; crop depth is training-free, lifting heads use training boxes.\n\n")
    if trigger:
        text += "[Conditional G1 KITTI M0-M2](kitti.md).\n\n"
    text += f"Code {record['revision']}; seed 543; bootstrap scene seed 0, 1000 draws. Measured synchronized inference GPU-hours {hours:.6f}. "
    text += "Lists, exact weights/hashes, dependency versions, commands, dirty state and resource timing: `$P/runs/s15/`. "
    text += "Dense caches and derived stages: `$P/root/outputs/s15_*`; smoke results are separate and never enter scientific tables.\n"
    (D / "README.md").write_text(text)
    (R / "README.md").write_text(text)
    handback = (f"S15 complete: {chosen} selected by traincal object-pixel [20,50)m AbsRel. "
        "All 2898 traincal / 2887 val clips; Z0, chosen crop depth, center/center_prior and primary S10 GBT.\n" +
        "\n".join(f"Head {r['label']} R@2 Z0 {cell(r['baseline']['R@2'], True)}; {chosen} {cell(r['chosen']['R@2'], True)}; "
                  f"paired pp {cell(r['paired']['R@2'], True)} (N={r['n']})." for r in focus) +
        f"\n{transfer}\nD1 Z1=Z0 max input; D2 cy horizon band; D3 frozen S10 train priors/config; D4 frozen read-only dependencies. "
        f"GPU-hours {hours:.6f}; released. Tables docs/results/s15/README.md; records {R}; outputs {O}/s15_*. "
        "All inference LiDAR-free; oracle masks privileged. Branch s/s15; commit/push on wake.\n")
    assert len(handback) <= 1500
    (R / "HANDBACK_1.md").write_text(handback)
    (R / "STATUS.md").write_text(f"Finished {time.strftime('%Y-%m-%dT%H:%M:%S%z')}; selected {chosen}; GPU released.\n")
    if transfer_failed:
        raise RuntimeError("nuScenes complete; conditional KITTI failed; see kitti_failure.json")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--run", action="store_true")
    args = ap.parse_args()
    assert args.smoke != args.run
    try:
        main(args.smoke)
    except Exception:
        put(R / ("smoke_failure.json" if args.smoke else "failure.json"), dict(traceback=traceback.format_exc()))
        release_gpu()
        raise
