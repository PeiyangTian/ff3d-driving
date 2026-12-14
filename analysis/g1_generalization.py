"""Unattended G1 transfer experiment. --smoke: two real images; --run: complete fixed protocol.

Uses the frozen shared NAS environment. No polling, queues, package changes, or tracking.
All four target inference cohorts run sequentially on one GPU; heads fit on CPU.
"""
import argparse
import csv
import hashlib
import importlib.metadata
import json
import os
import pickle
import subprocess
import sys
import time
import traceback
import zipfile
from pathlib import Path

P = Path(os.environ.get("FF3D_PROJECT_ROOT", "/mnt/workspace/users/tianjun/research/cs543"))
R = P.parent
W = Path(__file__).resolve().parents[1]
RUN = P / "runs/g1"
OUT = P / "root/outputs/g1_1"
DOC = W / "docs/results/g1"
for key, value in dict(
    FF3D_ROOT=str(P / "root"), FF3D_OUTPUT_SET="g1_1",
    FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(R / "shared/data/nuscenes/full"),
    OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="4",
    WANDB_MODE="disabled", HF_HUB_DISABLE_TELEMETRY="1", DO_NOT_TRACK="1",
    HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
).items():
    os.environ.setdefault(key, value)
sys.path[:0] = [str(W / d) for d in ("geometry", "datasets", "eval", "training")]
import cv2
import numpy as np

from g1_transfer import (FEATURES, THRESHOLDS, errors, kitti_center, portable_features,
                         project, projected_box, truth_controls)
from lift import ERODE_PX, MIN_PIXELS, robust_center, unproject
from lift_head import GBTHead, bev_target, decode, encode
from lift_head_features import load
from nuscenes_io import frame, ground_truth, nusc
from gt_filter import EVAL_RANGE, scored


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024**2), b""):
            digest.update(block)
    return digest.hexdigest()


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=1, default=lambda x:
                              x.item() if isinstance(x, np.generic) else str(x)) + "\n")
    temp.replace(path)


def versions(packages):
    result = {}
    for package in packages:
        try:
            result[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            result[package] = None
    return result


def event(message):
    with (RUN / "STATUS.md").open("a") as f:
        f.write(f"- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} {message}\n")


def source_paths(name):
    return P / "root/outputs" / name


def subset(data, keep):
    return {k: v[keep] for k, v in data.items()}


def source_data(kind, extended=False):
    name = "s10_train700" if extended else f"s10_p1_unidepth_v2_{kind}"
    raw = load("unidepth_v2/native", out=str(source_paths(name)))
    names = list(raw["names"])
    data = {"X": raw["X"][:, [names.index(c) for c in FEATURES]],
            "target": raw["target"],
            "anchor": raw["anchor"], "label": raw["label"], "image": raw["clip"],
            "cluster": raw["scene"], "ann": raw["ann_token"]}
    truth, m0, m1, primary = [], [], [], []
    # Scoring uses true camera centres; supervision retains S10's exact ego target.
    if extended:
        clips = json.loads((P / "runs/s10/extended/train700_all.json").read_text())
    else:
        clips = json.loads((P / f"runs/s1/lists/{kind}.json").read_text())
    by_id = {c["clip_id"]: c for c in clips}
    contexts = {}
    for image, ann, anch in zip(data["image"], data["ann"], data["anchor"]):
        if image not in contexts:
            clip = by_id[image]
            f = frame(clip["sample_data_tokens"][clip["ref_index"]])
            gts = {g["ann_token"]: g for g in ground_truth(f["token"])}
            lifted_path = source_paths(name) / f"lifted/oracle_gt/unidepth_v2/native/{image}.json"
            lifted = ({o["gt_ann_token"]: o for o in json.loads(lifted_path.read_text())["objects"]}
                      if lifted_path.exists() else {})
            contexts[image] = (f, gts, lifted)
        f, gts, lifted = contexts[image]
        g = gts.get(ann)
        truth.append(g["center_cam"][::2] if g else [np.nan, np.nan])
        def to_cam(value):
            return (np.asarray(value) - f["T_ego_sensor"][:3, 3]) @ f["T_ego_sensor"][:3, :3]
        obj = lifted.get(ann, {})
        m0.append(to_cam(obj["center"])[[0, 2]] if "center" in obj else [np.nan]*2)
        m1.append(to_cam(obj["center_prior_fit"])[[0, 2]] if "center_prior_fit" in obj else [np.nan]*2)
        primary.append([np.nan]*2)
    data.update(truth=np.array(truth), m0=np.array(m0), m1=np.array(m1), primary=np.array(primary))
    data["range"] = np.linalg.norm(data["truth"], axis=1)
    keep = np.isfinite(data["truth"]).all(1) & np.array([
        r <= EVAL_RANGE[c] for r, c in zip(data["range"], data["label"])])
    if kind == "val" and not extended:
        head_path = source_paths("s10_p1_unidepth_v2_traincal") / "heads/oracle_gt/unidepth_v2__native/heads.pkl"
        head = pickle.loads(head_path.read_bytes())["heads"]["center_head"]
        idx = [names.index(c) for c in head.cols]
        xz = decode(raw["anchor"][:, [0, 2]], head.predict(raw["X"][:, idx]))
        data["primary"] = xz
    paths = sorted((source_paths(name) / "features/oracle_gt/unidepth_v2__native").glob("shard*.npz"))
    put(RUN / f"source_{'700' if extended else kind}.json", {
        "features": {str(p): sha(p) for p in paths}, "n_before": len(keep), "n_after": int(keep.sum()),
        "clips": str(P / ("runs/s10/extended/train700_all.json" if extended else f"runs/s1/lists/{kind}.json")),
        "features_predeclared": FEATURES})
    return subset(data, keep), clips


def fit(data, name, params):
    keep = (np.isfinite(data["anchor"]).all(1) & np.isfinite(data["truth"]).all(1)
            & np.isfinite(data["target"]).all(1))
    d = subset(data, keep)
    assert len(d["X"]) >= 40, f"too little training support: {name}"
    y = d["target"]
    h = GBTHead(FEATURES, seed=543, **params).fit(d["X"], y)
    path = RUN / f"heads/{name}.pkl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(pickle.dumps(h))
    put(path.with_suffix(".json"), {"params": h.params, "seed": 543, "features": FEATURES,
                                  "n_objects": len(y), "images": len(set(d["image"])),
                                  "training_clusters": sorted(set(d["cluster"])), "sha256": sha(path)})
    return h


def select_source_params(data):
    scenes = np.random.default_rng(543).permutation(sorted(set(data["cluster"])))
    folds = {s: i % 5 for i, s in enumerate(scenes)}
    fold = np.array([folds[s] for s in data["cluster"]])
    y = data["target"]
    scores = []
    for n in (100, 300):
        for leaves in (7, 15):
            params = dict(max_iter=n, max_leaf_nodes=leaves)
            prediction = np.full_like(y, np.nan)
            for f in range(5):
                tr = fold != f
                head = GBTHead(FEATURES, seed=543, **params).fit(data["X"][tr], y[tr])
                prediction[~tr] = head.predict(data["X"][~tr])
            value = float(np.median(errors(decode(data["anchor"][:, [0, 2]], prediction), data["truth"])))
            scores.append(dict(params=params, median=value))
    best = min(scores, key=lambda s: s["median"])["params"]
    put(RUN / "source_cv.json", {"grid": scores, "chosen": best, "folds": folds, "seed": 543})
    return best


class Inference:
    def __init__(self):
        import torch
        # The required shared interpreter lacks timm. Reuse already frozen NAS
        # dependencies read-only; shared torch/numpy and installed packages win.
        overlays = sorted((P / "wt/s10/.venv-unidepth/lib").glob("python*/site-packages"))
        sys.path.extend(str(p) for p in overlays)
        from sam2.build_sam import build_sam2
        from sam2.sam2_image_predictor import SAM2ImagePredictor
        sys.path.insert(0, str(P / "root/repos/s5_unidepth"))
        from unidepth.models import UniDepthV2
        assert torch.cuda.is_available() and torch.version.cuda.startswith("12.")
        torch.manual_seed(543)
        torch.set_num_threads(4)
        torch.cuda.set_per_process_memory_fraction(12e9 / torch.cuda.get_device_properties(0).total_memory)
        self.depth = UniDepthV2.from_pretrained(str(P / "root/weights/s5_unidepth_v2"), strict=True).eval().cuda()
        self.depth.resolution_level = 9
        self.sam = SAM2ImagePredictor(build_sam2("configs/sam2.1/sam2.1_hiera_l.yaml",
                                              str(P / "root/weights/sam2.1_hiera_large.pt"), device="cuda"))
        self.sam.model.eval()
        put(RUN / "inference_environment.json", {
            "python": sys.executable, "fallback_site_packages": list(map(str, overlays)),
            "torch": torch.__version__, "cuda": torch.version.cuda,
            "dependencies": versions(("timm", "numpy", "torch", "torchvision", "huggingface-hub")),
            "note": "Read-only fallback for absent dependencies; no environment changed"})
        self.seconds = 0.
        params = json.loads((P / "runs/s10/priority/unidepth_v2/center_traincal.json").read_text())
        self.push = {c: params["offsets"][c]["center_prior_fit"] for c in EVAL_RANGE}
        put(RUN / "pushes.json", {"source": str(P / "runs/s10/priority/unidepth_v2/center_traincal.json"),
                                 "source_sha256": sha(P / "runs/s10/priority/unidepth_v2/center_traincal.json"),
                                 "push_metres": self.push})

    def image(self, item, destination, persist=True):
        import torch
        from PIL import Image
        if persist:
            destination.parent.mkdir(parents=True, exist_ok=True)
        if persist and destination.exists():
            return dict(np.load(destination))
        gts = item["gts"]
        count = len(gts)
        data = dict(X=np.full((count, len(FEATURES)), np.nan, np.float32),
                    target=np.full((count, 2), np.nan),
                    anchor=np.full((count, 3), np.nan), truth=np.array([g["truth"] for g in gts]).reshape(-1, 2),
                    m0=np.full((count, 2), np.nan), m1=np.full((count, 2), np.nan),
                    label=np.array([g["label"] for g in gts], str), ann=np.array([g["ann"] for g in gts], str),
                    image=np.full(count, item["id"]), cluster=np.full(count, item["cluster"]),
                    range=np.array([g["range"] for g in gts]))
        with Image.open(item["path"]) as im:
            rgb = np.array(im.convert("RGB"))
        h, w = rgb.shape[:2]
        boxes = np.array([g["box"] for g in gts], np.float32).reshape(-1, 4)
        masks = np.zeros((count, h, w), bool)
        if count:
            start = time.monotonic()
            with torch.inference_mode():
                self.sam.set_image(rgb)
                masks = self.sam.predict(box=boxes, multimask_output=False)[0].reshape(count, h, w).astype(bool)
                pred = self.depth.infer(torch.from_numpy(rgb).permute(2, 0, 1).cuda(),
                                        torch.tensor(item["K"], dtype=torch.float32, device="cuda"))
                depth = pred["depth"].squeeze().float().cpu().numpy()
            torch.cuda.synchronize()
            self.seconds += time.monotonic() - start
            assert depth.shape == (h, w) and np.isfinite(depth).all() and (depth > 0).any()
            union = masks.any(0)
            for i, mask in enumerate(masks):
                if not mask.any():
                    continue
                eroded = cv2.erode(mask.astype(np.uint8), np.ones((2*ERODE_PX+1,)*2, np.uint8)).astype(bool)
                if eroded.sum() < MIN_PIXELS:
                    eroded = mask
                pts = unproject(eroded, depth, item["K"])
                pts = pts[np.isfinite(pts).all(1)]
                if not len(pts):
                    continue
                c, _, _ = robust_center(pts)
                cols = np.flatnonzero(mask.any(0))
                K = item["K"]
                anchor = np.array([((cols[0]+cols[-1])/2-K[0, 2])/K[0, 0]*c[2], c[1], c[2]])
                feats = portable_features(mask, eroded, union & ~mask, depth, anchor, K, gts[i]["label"])
                if feats is not None:
                    data["X"][i], data["anchor"][i] = feats, anchor
                    target_xz = (bev_target(anchor, item["T_ego_sensor"], gts[i]["ego_xy"])[0]
                                 if "T_ego_sensor" in item else gts[i]["truth"])
                    data["target"][i] = encode(anchor[[0, 2]], target_xz)
                    data["m0"][i] = c[[0, 2]]
                    data["m1"][i] = (c + self.push[gts[i]["label"]] * c/np.linalg.norm(c))[[0, 2]]
            del pred, depth
        # Pack masks, retain exact prompts/calibration and hashes; depth statistics are stored in X.
        data.update(mask_hw=np.array([h, w]), prompt_boxes=boxes, K=item["K"], image_sha256=np.array(sha(item["path"])))
        if not persist:
            return data
        data["masks_packbits"] = np.packbits(masks.reshape(count, -1), axis=1) if count else np.empty((0, 0), np.uint8)
        temp = destination.with_suffix(".tmp.npz")
        np.savez_compressed(temp, **data)
        temp.replace(destination)
        return data


def ns_items(kind, camera, clips=None):
    if clips is None:
        clips = json.loads((P / f"runs/s1/lists/{kind}.json").read_text())
    for clip in clips:
        front = frame(clip["sample_data_tokens"][clip["ref_index"]])
        token = nusc().get("sample", front["sample_token"])["data"][camera]
        f = frame(token)
        gt = []
        for g in scored(ground_truth(token)):
            truth = np.array(g["center_cam"])[[0, 2]]
            r = np.linalg.norm(truth)
            if r <= EVAL_RANGE[g["label"]] and g["box2d"][2] > g["box2d"][0] and g["box2d"][3] > g["box2d"][1]:
                gt.append(dict(truth=truth, ego_xy=g["center"][:2], label=g["label"], ann=g["ann_token"], range=r, box=g["box2d"]))
        yield dict(id=f"{clip['clip_id']}__{camera}", cluster=clip["scene"], path=f["path"], K=f["K"],
                   T_ego_sensor=f["T_ego_sensor"], gts=gt)


def collect(inference, items, target, kind):
    parts, images, clusters = [], [], []
    fields = ("X", "target", "anchor", "truth", "m0", "m1", "label", "ann", "image", "cluster", "range")
    for item in items:
        d = inference.image(item, OUT / target / kind / f"{item['id']}.npz")
        images.append(item["id"])
        clusters.append(item["cluster"])
        parts.append({k: d[k] for k in fields})
    assert parts, f"empty image cohort {target}/{kind}"
    result = {k: np.concatenate([p[k] for p in parts]) for k in fields}
    put(RUN / f"cohorts/{target}_{kind}.json", {"images": images, "clusters": clusters,
                                             "n_objects": len(result["X"])})
    return result, images, sorted(set(clusters))


def fetch(url, path):
    import requests
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return
    partial = path.with_suffix(path.suffix + ".part")
    offset = partial.stat().st_size if partial.exists() else 0
    with requests.get(url, stream=True, timeout=(30, 180), headers={"Range": f"bytes={offset}-"} if offset else {}) as r:
        r.raise_for_status()
        if offset:
            assert r.status_code == 206 and r.headers["Content-Range"].startswith(f"bytes {offset}-")
        with partial.open("ab" if offset else "wb") as f:
            for chunk in r.iter_content(8*1024**2):
                f.write(chunk)
    partial.replace(path)


def prepare_kitti():
    root = R / "shared/data/kitti_object"
    records = {}
    for name in ("data_object_calib.zip", "data_object_label_2.zip", "devkit_object.zip", "data_object_image_2.zip"):
        url = f"https://s3.eu-central-1.amazonaws.com/avg-kitti/{name}"
        path = root / "archives" / name
        fetch(url, path)
        records[name] = {"url": url, "sha256": sha(path), "bytes": path.stat().st_size}
        marker = root / f"{name}.extracted"
        if not marker.exists():
            with zipfile.ZipFile(path) as archive:
                for member in archive.infolist():
                    name_in = member.filename
                    if member.is_dir() or name_in.startswith("testing/") or "velodyne" in name_in:
                        continue
                    dest = (root / name_in).resolve()
                    assert dest.is_relative_to(root.resolve()), name_in
                    if dest.exists() and dest.stat().st_size == member.file_size:
                        continue
                    archive.extract(member, root)
            marker.write_text(records[name]["sha256"] + "\n")
    splits = {}
    for kind, count in (("train", 3712), ("val", 3769)):
        url = f"https://raw.githubusercontent.com/open-mmlab/OpenPCDet/master/data/kitti/ImageSets/{kind}.txt"
        path = root / f"ImageSets/{kind}.txt"
        fetch(url, path)
        splits[kind] = path.read_text().split()
        assert len(splits[kind]) == count and len(set(splits[kind])) == count
        records[kind] = {"url": url, "sha256": sha(path), "n": count}
    assert not set(splits["train"]) & set(splits["val"])
    assert len(set(splits["train"] + splits["val"])) == 7481
    mapping = list(root.rglob("train_mapping.txt"))
    rand = list(root.rglob("train_rand.txt"))
    drives = {}
    if mapping and rand:
        rows = [r.split() for r in mapping[0].read_text().strip().splitlines()]
        permutation = [int(x) for x in rand[0].read_text().replace(",", " ").split()]
        assert len(rows) == len(permutation) == 7481
        assert sorted(permutation) == list(range(1, 7482))
        drives = {f"{i:06d}": "_".join(rows[j-1][:2]) for i, j in enumerate(permutation)}
        records["bootstrap"] = {"unit": "raw_drive", "mapping_sha256": sha(mapping[0]),
                                 "permutation_sha256": sha(rand[0]),
                                 "train_val_drive_overlap": len({drives[i] for i in splits["train"]} &
                                                                {drives[i] for i in splits["val"]})}
    else:
        records["bootstrap"] = {"unit": "image", "reason": "devkit contains no train_mapping/train_rand pair"}
    put(RUN / "kitti_data.json", records)
    return root, splits, drives


def kitti_items(root, ids, drives):
    from PIL import Image
    for image in ids:
        path = root / f"training/image_2/{image}.png"
        with Image.open(path) as im:
            wh = im.size
        lines = (root / f"training/calib/{image}.txt").read_text().splitlines()
        P2 = np.array([float(x) for x in next(s for s in lines if s.startswith("P2:")).split()[1:]]).reshape(3, 4)
        gt = []
        for idx, line in enumerate((root / f"training/label_2/{image}.txt").read_text().splitlines()):
            words = line.split()
            if words[0] not in ("Car", "Pedestrian"):
                continue
            values = np.array([float(x) for x in words[1:]])
            trunc, occ = values[0], int(values[1])
            hwl, loc, yaw = values[7:10], values[10:13], values[13]
            if min(hwl) <= 0 or not (0 <= trunc <= 1 and 0 <= occ <= 3):
                continue
            center = kitti_center(loc, hwl[0], P2)
            uv, z = project((loc - [0, hwl[0]/2, 0])[None], P2)
            label = words[0].lower()
            distance = np.linalg.norm(center[[0, 2]])
            if z[0] <= 0 or distance > EVAL_RANGE[label] or not (0 <= uv[0, 0] < wh[0] and 0 <= uv[0, 1] < wh[1]):
                continue
            box = projected_box(loc, hwl, yaw, P2, wh)
            if box is None or box[2] <= box[0] or box[3] <= box[1]:
                continue
            gt.append(dict(truth=center[[0, 2]], label=label, ann=f"{image}:{idx}", range=distance, box=box))
        yield dict(id=f"kitti_{image}", cluster=drives.get(image, f"image_{image}"), path=str(path), K=P2[:, :3], gts=gt)


def predict(head, data):
    valid = np.isfinite(data["anchor"]).all(1)
    out = np.full((len(data["X"]), 2), np.nan)
    if valid.any():
        out[valid] = decode(data["anchor"][valid][:, [0, 2]], head.predict(data["X"][valid]))
    return out


class Bootstrap:
    def __init__(self, data, units):
        self.units = units
        self.index = np.array([units.index(s) for s in data["cluster"]])
        rng = np.random.default_rng(0)
        self.weights = rng.multinomial(len(units), np.full(len(units), 1/len(units)), size=1000)

    def mean(self, values, keep):
        if not keep.any():
            return (np.nan, np.nan, np.nan)
        count = np.bincount(self.index[keep], minlength=len(self.units))
        total = np.bincount(self.index[keep], weights=values[keep], minlength=len(self.units))
        denominator = self.weights @ count
        samples = np.divide(self.weights @ total, denominator, out=np.full(1000, np.nan), where=denominator > 0)
        return float(np.mean(values[keep])), *np.nanpercentile(samples, [2.5, 97.5])

    def median(self, values, keep):
        finite = keep & np.isfinite(values)
        if not finite.any():
            return (np.nan, np.nan, np.nan)
        order = np.flatnonzero(finite)[np.argsort(values[finite])]
        samples = []
        # Weighted order statistics exactly preserve repeated objects, without giant resample arrays.
        for weight in self.weights:
            weights = weight[self.index[order]]
            n = weights.sum()
            if not n:
                samples.append(np.nan)
                continue
            cum = np.cumsum(weights)
            lo, hi = np.searchsorted(cum, [(n-1)//2+1, n//2+1])
            samples.append((values[order[lo]] + values[order[hi]]) / 2)
        return float(np.median(values[finite])), *np.nanpercentile(samples, [2.5, 97.5])


def cell(values, percent=True):
    if not np.isfinite(values[0]):
        return "--"
    scale, digits = (100, 1) if percent else (1, 3)
    return f"{scale*values[0]:.{digits}f} [{scale*values[1]:.{digits}f}, {scale*values[2]:.{digits}f}]"


def table(header, rows):
    return "| " + " | ".join(header) + " |\n|" + "---|" * len(header) + "\n" + "\n".join(
        "| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"


def report(target, data, images, units, heads, target_head=None):
    predictions = {"M0": data["m0"], "M1": data["m1"], **{k: predict(v, data) for k, v in heads.items()}}
    if target_head is not None:
        predictions["M3"] = predict(target_head, data)
    if "primary" in data:
        predictions["primary_S10"] = data["primary"]
    boot = Bootstrap(data, units)
    rows, ranges, controls, differences, anatomy, json_rows = [], [], [], [], [], []
    all_errors = {}
    for method, pred in predictions.items():
        err = errors(pred, data["truth"])
        all_errors[method] = err
        for label in ("car", "pedestrian", "overall"):
            keep = np.ones(len(err), bool) if label == "overall" else data["label"] == label
            stats = [boot.mean((err < t).astype(float), keep) for t in THRESHOLDS]
            med = boot.median(err, keep)
            trained = "none" if method == "M0" else "target train boxes" if method == "M3" else "nuScenes CAM_FRONT boxes"
            nimg = len(set(data["image"][keep]))
            rows.append([method, trained, label, len(images), nimg, int(keep.sum()),
                         *[cell(s) for s in stats], cell(med, False)])
            json_rows.append(dict(method=method, label=label, n_images=len(images), n_images_with_objects=nimg,
                                  n_objects=int(keep.sum()), recall=dict(zip(map(str, THRESHOLDS), stats)), median=med))
            for low, high, name in ((0, 10, "0-10"), (10, 20, "10-20"), (20, 30, "20-30"),
                                    (30, 40, "30-40"), (40, np.inf, "40+")):
                chosen = keep & (data["range"] >= low) & (data["range"] < high)
                ranges.append([method, label, name, len(images), len(set(data["image"][chosen])), int(chosen.sum()),
                               *[cell(boot.mean((err < t).astype(float), chosen)) for t in THRESHOLDS],
                               cell(boot.median(err, chosen), False)])
            range_fixed, bearing_fixed = truth_controls(pred, data["truth"])
            for name, e in (("true range / predicted bearing", range_fixed), ("predicted range / true bearing", bearing_fixed)):
                controls.append([method, label, name, len(images), nimg, int(keep.sum()),
                                 *[cell(boot.mean((e < t).astype(float), keep)) for t in THRESHOLDS],
                                 cell(boot.median(e, keep), False)])
            miss = keep & (err >= 2)
            finite = np.isfinite(pred).all(1)
            rescue_r, rescue_b = range_fixed < 2, bearing_fixed < 2
            anatomy.append([method, label, len(images), nimg, int(keep.sum()), int(miss.sum()), int((miss & ~finite).sum()),
                            int((miss & rescue_r & ~rescue_b).sum()), int((miss & rescue_b & ~rescue_r).sum()),
                            int((miss & rescue_r & rescue_b).sum()), int((miss & finite & ~rescue_r & ~rescue_b).sum())])
    if "M3" in all_errors:
        for m in heads:
            for label in ("car", "pedestrian", "overall"):
                keep = data["label"] == label if label != "overall" else np.ones(len(data["X"]), bool)
                delta = (all_errors["M3"] < 2).astype(float) - (all_errors[m] < 2).astype(float)
                result = boot.mean(delta, keep)
                differences.append([f"M3 minus {m}", label, len(images), len(set(data["image"][keep])), int(keep.sum()), cell(result)])
    header = ["method", "trained with", "class", "N images", "N images with objects", "N objects",
              "R@0.5 % [95%]", "R@1", "R@2", "R@4", "median m [95%]"]
    note = (f"{target}: {len(images)} images; {len(units)} bootstrap clusters. LiDAR-free inference; oracle SAM 2 masks; "
            "fixed annotation identities; camera x-z errors, finite unconditional medians, missing predictions stay misses. "
            "1000 paired cluster draws, seed 0.\n\n")
    text = f"# {target}\n\n" + note + table(header, rows)
    text += "\n## Transfer cost\n\n" + table(["difference", "class", "N images", "N images with objects", "N objects", "R@2 points [95%]"], differences)
    (DOC / f"{target}.md").write_text(text)
    (DOC / f"{target}_range.md").write_text(note + table(["method", "class", "range m", *header[3:]], ranges))
    (DOC / f"{target}_truth.md").write_text(note + table(["method", "class", "control", *header[3:]], controls))
    (DOC / f"{target}_misses.md").write_text(note + table(
        ["method", "class", "N images", "N images with objects", "N objects", "misses@2", "missing input", "range alone rescues",
         "bearing alone rescues", "either rescues", "both needed"], anatomy))
    put(RUN / f"tables/{target}.json", {"rows": json_rows, "differences": differences, "anatomy": anatomy})
    with (RUN / f"tables/{target}_objects.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["image", "cluster", "ann", "class", "range", *all_errors])
        writer.writerows(zip(data["image"], data["cluster"], data["ann"], data["label"], data["range"], *all_errors.values()))
    return differences


def manifest():
    weights = [P / "root/weights/sam2.1_hiera_large.pt"]
    weights += sorted((P / "root/weights/s5_unidepth_v2").glob("*.safetensors"))
    weights += sorted((P / "root/weights/s5_unidepth_v2").glob("*.bin"))
    weights += sorted((P / "root/weights/s5_unidepth_v2").glob("*.pth"))
    weights += sorted((P / "root/weights/s5_unidepth_v2").glob("*.json"))
    weights += [source_paths("s10_p1_unidepth_v2_traincal") / "heads/oracle_gt/unidepth_v2__native/heads.pkl"]
    put(RUN / "manifest.json", {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
        "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
        "configuration": {"features": FEATURES, "train_seed": 543, "bootstrap_seed": 0, "draws": 1000,
                          "GPU": os.environ.get("CUDA_VISIBLE_DEVICES"), "memory_GB": 12, "resolution_level": 9,
                          "protocol_sha256": sha(DOC / "PROTOCOL.md"), "command": sys.argv},
        "dependencies": versions(("numpy", "torch", "torchvision", "scikit-learn", "nuscenes-devkit", "opencv-python", "opencv-python-headless", "pillow")),
        "weights": {str(p): sha(p) for p in weights},
        "lists": {str(p): sha(p) for p in (P / "runs/s1/lists/traincal.json", P / "runs/s1/lists/val.json")},
        "metadata": {str(p): sha(p) for p in sorted((R / "shared/data/nuscenes/full/v1.0-trainval").glob("*.json"))},
        "scientific_code": {str(p.relative_to(W)): sha(p) for p in (Path(__file__), W / "geometry/g1_transfer.py", W / "geometry/lift.py", W / "geometry/lift_head.py")}})


def main(smoke):
    RUN.mkdir(parents=True, exist_ok=True)
    DOC.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    if smoke:
        all_clips = json.loads((P / "runs/s1/lists/traincal.json").read_text())
        clips = all_clips[::max(1, len(all_clips)//5)][:5]
        model = Inference()
        for camera in ("CAM_BACK", "CAM_FRONT_LEFT"):
            # An empty driving view cannot exercise lifting; this training-only
            # smoke chooses the first nonempty view, without computing accuracy.
            item = next(i for i in ns_items("traincal", camera, clips) if i["gts"])
            d, images, _ = collect(model, [item], "SMOKE_v3_" + camera, "train")
            assert len(images) == 1
            valid = np.isfinite(d["anchor"]).all(1)
            assert valid.any(), "no usable masks/depth in smoke view"
            assert np.isfinite(d["X"][valid, :19]).all()
        put(RUN / "SMOKE.json", {"synthetic": False, "scientific_results": False, "images": 2,
                                  "inference_seconds": model.seconds, "feature_count": len(FEATURES)})
        print("G1 smoke passed on two traincal camera images; no scientific metrics reported")
        return
    started = time.monotonic()
    failures, completed, differences = {}, [], {}
    (RUN / "COMMANDS.md").write_text(
        "# G1 commands\n\nRun from `$P/wt/g1`, with repro/env.sh and envs/activate_ff3d.sh sourced.\n\n"
        "```bash\n$P/envs/ff3d/bin/python tests/test_g1_transfer.py\n"
        "CUDA_VISIBLE_DEVICES=1 $P/envs/ff3d/bin/python analysis/g1_generalization.py --smoke\n"
        "nohup bash scripts/g1_run_1.sh >$P/runs/g1/driver_1.log 2>&1 </dev/null &\n```\n"
        "The driver has a 20-hour hard timeout, 12 GB torch allocation cap, four CPU threads, "
        "and sequential image inference. No target selection or long training sweep.\n")
    manifest()
    event("Started fixed run 1")
    train, train_clips = source_data("traincal")
    from nuscenes.utils.splits import train as official_train, val as official_val
    assert set(train["cluster"]) <= set(official_train)
    assert not set(train["cluster"]) & set(official_val)
    params = select_source_params(train)
    heads = {"M2": fit(train, "M2_traincal150", params)}
    extended = source_paths("s10_train700") / "features/oracle_gt/unidepth_v2__native/shard000of001.npz"
    if extended.exists():
        extra, _ = source_data("traincal", True)
        assert set(extra["cluster"]) <= set(official_train)
        heads["M2_700"] = fit(extra, "M2_train700", params)
    val, val_clips = source_data("val")
    assert set(val["cluster"]) <= set(official_val)
    report("CAM_FRONT_reference", val, [c["clip_id"] for c in val_clips], sorted({c["scene"] for c in val_clips}), heads)
    completed.append("CAM_FRONT_reference")
    model = Inference()
    for camera in ("CAM_BACK", "CAM_FRONT_LEFT"):
        try:
            tr, _, tr_units = collect(model, ns_items("traincal", camera), camera, "traincal")
            va, images, units = collect(model, ns_items("val", camera), camera, "val")
            assert set(tr_units) <= set(official_train) and set(units) <= set(official_val)
            assert not set(tr_units) & set(units)
            h = fit(tr, f"M3_{camera}", params)
            differences[camera] = report(camera, va, images, units, heads, h)
            completed.append(camera)
            event(f"Completed {camera}")
        except Exception:
            failures[camera] = traceback.format_exc()
            put(RUN / f"{camera}_FAILED.json", failures[camera])
    try:
        root, splits, drives = prepare_kitti()
        tr, _, _ = collect(model, kitti_items(root, splits["train"], drives), "KITTI", "train")
        va, images, units = collect(model, kitti_items(root, splits["val"], drives), "KITTI", "val")
        h = fit(tr, "M3_KITTI", params)
        differences["KITTI"] = report("KITTI", va, images, units, heads, h)
        completed.append("KITTI")
        event("Completed KITTI")
    except Exception:
        failures["KITTI"] = traceback.format_exc()
        put(RUN / "KITTI_FAILED.json", failures["KITTI"])
    put(RUN / "final.json", {"completed": completed, "failures": failures, "elapsed_seconds": time.monotonic()-started,
                              "inference_GPU_hours": model.seconds/3600, "paired_differences": differences})
    text = "# G1 zero-shot generalization\n\nFixed protocol: [PROTOCOL.md](PROTOCOL.md). "
    text += "All inference rows are LiDAR-free; masks use privileged GT 3D box prompts. "
    text += "M0 is unfitted; M1/M2/primary use nuScenes CAM_FRONT training boxes; M3 uses only target training boxes. "
    text += "Head settings are selected once by source traincal grouped CV and frozen for every target.\n\n"
    text += "D1: camera x-z scoring/range limits replace ego BEV for transfer; nuScenes also retains the project's ego-range/point-count/centre-in-image filters. "
    text += "D2: KITTI retains all valid occlusion/truncation levels, lacks the nuScenes point-count filter, and excludes Van/Person_sitting/DontCare. "
    text += "D3: source/nuScenes supervision retains S10's exact anchor-height ego-BEV encoding, while all reported errors use true camera x-z; primary is recomputed with its frozen prediction in the same scoring protocol and oracle identity. "
    text += "D4: portable 700 copy uses the 150-scene selected setting to isolate training support. "
    text += "D5: the shared interpreter lacks timm; absent imports fall back read-only to S10's frozen UniDepth site-packages, with shared torch/numpy taking priority (exact versions recorded).\n\n"
    if (RUN / "kitti_data.json").exists():
        unit = json.loads((RUN / "kitti_data.json").read_text())["bootstrap"]["unit"]
        text += f"KITTI bootstrap unit: {unit}; mapping/split source URLs and SHA-256 are in `runs/g1/kitti_data.json`. "
        text += "Zero-shot describes transfer of the lifting pipeline; UniDepth is frozen throughout.\n\n"
    for target in completed:
        text += (DOC / f"{target}.md").read_text() + "\n"
        text += f"[By range]({target}_range.md), [truth controls]({target}_truth.md), [miss decomposition]({target}_misses.md).\n\n"
    text += "## Three-sentence findings\n\n"
    for target in ("KITTI", "CAM_BACK", "CAM_FRONT_LEFT"):
        if target in failures:
            text += f"{target} did not complete; no transfer result is claimed. "
        else:
            dd = [r for r in differences[target] if r[0] == "M3 minus M2" and r[1] != "overall"]
            text += f"{target} M3−M2 R@2 transfer costs (points, 95% interval) are " + "; ".join(f"{r[1]} {r[-1]}" for r in dd)
            data = json.loads((RUN / f"tables/{target}.json").read_text())
            a = [r for r in data["anatomy"] if r[0] == "M2" and r[1] == "overall"][0]
            repeats = "yes" if a[7]+a[9] == a[5]-a[6] else "no"
            text += (f", with {a[7]+a[9]} of {a[5]} M2 misses rescued by true range and {a[6]} missing inputs "
                     f"(all finite misses explained by range: {repeats}). ")
    text += "\n\nFailures and exact deviations limit these findings; intervals condition on fitted heads. "
    text += "Run provenance, data/model hashes and object rows: `$P/runs/g1/`; cached features/masks: `$P/root/outputs/g1_1/`.\n"
    (DOC / "README.md").write_text(text)
    (RUN / "README.md").write_text(text)
    event("Finished run 1" if not failures else "Finished with failed targets")
    if failures:
        raise RuntimeError("Incomplete targets: " + ", ".join(failures))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--run", action="store_true")
    args = ap.parse_args()
    assert args.smoke != args.run
    try:
        main(args.smoke)
    except Exception:
        put(RUN / "last_failure.json", {"smoke": args.smoke, "traceback": traceback.format_exc()})
        raise
