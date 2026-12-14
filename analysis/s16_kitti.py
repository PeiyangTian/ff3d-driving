"""G1 KITTI val M0--M2 transfer for S16 traincal-selected single and ensemble.

Usage: python analysis/s16_kitti.py
Workers (--masks, --features MODEL) are finite stages launched by this controller.
No target training, tuning, polling, downloads, or writes to G1-owned artifacts.
"""
import argparse
import json
import os
import pickle
import sys
from pathlib import Path

import cv2
import numpy as np

W = Path(__file__).resolve().parents[1]
P = Path(os.environ.get("S16_PROJECT", "/mnt/workspace/users/tianjun/research/cs543"))
RUN = P / "runs/s16"
ROOT = P / "root"
OUT = ROOT / "outputs/s16_kitti_val"
sys.path[:0] = [str(W / p) for p in ("geometry", "datasets", "eval", "training", "analysis")]
from g1_transfer import FEATURES, portable_features
from lift import ERODE_PX, MIN_PIXELS, robust_center, unproject
from lift_head import GBTHead, decode
from lift_head_train import GBT_GRID, cross_validate, folds_of
from nuscenes_io import ground_truth
from s16_math import BINS, Bootstrap, align_indices, cell, log_median, range_median
from s16_stages import data, put, save, subset


def portable_source(model):
    d = data(model, "traincal")
    names = list(d["names"])
    X = d["X"][:, [names.index(c) for c in FEATURES]]
    clips = json.loads((RUN / "cohorts/traincal.json").read_text())
    by = {c["clip_id"]: c for c in clips}
    contexts, truth = {}, []
    for image, ann in zip(d["clip"], d["ann_token"]):
        if image not in contexts:
            c = by[image]
            token = c["sample_data_tokens"][c["ref_index"]]
            contexts[image] = {g["ann_token"]: np.asarray(g["center_cam"])[[0, 2]] for g in ground_truth(token)}
        truth.append(contexts[image][ann])
    d["camera_truth"] = np.asarray(truth)
    return d, X


def source_fit(model, members=None):
    parts = [portable_source(m) for m in (members or [model])]
    d = parts[0][0]
    arrays = []
    for other, X in parts:
        ix = align_indices(d["clip"], d["ann_token"], other["clip"], other["ann_token"])
        array = np.full((len(ix), len(FEATURES)), np.nan)
        array[ix >= 0] = X[ix[ix >= 0]]
        arrays.append(array)
    X = np.concatenate(arrays, axis=1)
    keep = (np.isfinite(d["target"]).all(1) & np.isfinite(d["anchor"]).all(1) &
            np.isfinite(d["camera_truth"]).all(1) &
            (np.linalg.norm(d["camera_truth"], axis=1) <= np.where(d["label"] == "car", 50, 40)))
    d, X = subset(d, keep), X[keep]
    cols = [f"{m}:{c}" for m in members for c in FEATURES] if members else FEATURES
    fold = folds_of(d["scene"], 5)
    choices = []
    for params in GBT_GRID:
        pred = cross_validate(lambda: GBTHead(cols, seed=543, **params), X, d["target"], fold)
        err = np.linalg.norm(decode(d["anchor"][:, [0, 2]], pred)-d["camera_truth"], axis=1)
        choices.append((float(np.median(err)), params))
    _, params = min(choices, key=lambda p: p[0])
    head = GBTHead(cols, seed=543, **params).fit(X, d["target"])
    path = RUN / f"kitti_heads/{model}.pkl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(pickle.dumps(head))
    put(path.with_suffix(".json"), dict(source="nuScenes traincal only", seed=543,
        grid=[dict(median_error=m, params=p) for m, p in choices], params=params,
        features=cols, training_scenes=sorted(set(d["scene"])), objects=len(X),
        protocol="G1 camera-2/camera-xz metric, exact S10 ego-anchor-plane training targets"))


def items():
    from g1_generalization import kitti_items
    root = P.parent / "shared/data/kitti_object"
    ids = (root / "ImageSets/val.txt").read_text().split()
    assert len(ids) == 3769
    drives = {}
    mappings, randoms = list(root.rglob("train_mapping.txt")), list(root.rglob("train_rand.txt"))
    if mappings and randoms:
        mapping = [r.split() for r in mappings[0].read_text().strip().splitlines()]
        order = [int(v) for v in randoms[0].read_text().replace(",", " ").split()]
        assert len(mapping) == len(order) == 7481
        drives = {f"{i:06d}": "_".join(mapping[j-1][:2]) for i, j in enumerate(order)}
    output = list(kitti_items(root, ids, drives))
    plain = []
    for item in output:
        entry = {k: v for k, v in item.items() if k != "gts"}
        entry["K"] = item["K"].tolist()
        entry["gts"] = [{k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in g.items()} for g in item["gts"]]
        plain.append(entry)
    put(RUN / "kitti_items.json", plain)
    put(RUN / "kitti_inference_items.json", [{k: i[k] for k in ("id", "path", "K")} for i in plain])
    put(RUN / "kitti_protocol.json", dict(bootstrap_unit="raw_drive" if drives else "image", n_images=len(ids),
        adapter="analysis/g1_generalization.py:kitti_items", target_training=False,
        dataset_record=str(P / "runs/g1/kitti_data.json")))
    return plain


def masks_worker():
    from recon_s16 import configure_paths
    configure_paths("unidepth_v2")
    import torch
    from PIL import Image
    from sam2.build_sam import build_sam2
    from sam2.sam2_image_predictor import SAM2ImagePredictor
    torch.set_num_threads(4)
    torch.manual_seed(543)
    torch.cuda.set_per_process_memory_fraction(20e9/torch.cuda.get_device_properties(0).total_memory)
    sam = None
    for item in json.loads((RUN / "kitti_items.json").read_text()):
        dest = OUT / f"masks/oracle_gt/{item['id']}.npz"
        if dest.exists():
            continue
        upstream = ROOT / f"outputs/g1_1/kitti/val/{item['id']}.npz"
        if upstream.exists():
            with np.load(upstream) as d:
                save(dest, masks_packbits=d["masks_packbits"], mask_hw=d["mask_hw"], ann=d["ann"],
                     prompt_boxes=d["prompt_boxes"], K=d["K"], image_sha256=d["image_sha256"])
            continue
        if sam is None:
            sam = SAM2ImagePredictor(build_sam2("configs/sam2.1/sam2.1_hiera_l.yaml",
                str(ROOT / "weights/sam2.1_hiera_large.pt"), device="cuda"))
            sam.model.eval()
        rgb = np.array(Image.open(item["path"]).convert("RGB"))
        h, w = rgb.shape[:2]
        boxes = np.array([g["box"] for g in item["gts"]], np.float32).reshape(-1, 4)
        if len(boxes):
            with torch.inference_mode():
                sam.set_image(rgb)
                mask = sam.predict(box=boxes, multimask_output=False)[0].reshape(-1, h, w).astype(bool)
            packed = np.packbits(mask.reshape(len(mask), -1), axis=1)
        else:
            packed = np.empty((0, 0), np.uint8)
        save(dest, masks_packbits=packed, mask_hw=np.array([h, w]), ann=np.array([g["ann"] for g in item["gts"]]),
             prompt_boxes=boxes, K=np.asarray(item["K"]))


def features_worker(model):
    pushes = json.loads((RUN / "params/base.json").read_text())["offsets"]
    selection = json.loads((RUN / "selection.json").read_text())
    cache_model = "E1_"+selection["e1"] if model == "E1" else model
    for item in json.loads((RUN / "kitti_items.json").read_text()):
        dest = OUT / f"portable/{cache_model}/{item['id']}.npz"
        if dest.exists():
            continue
        gt = item["gts"]
        n = len(gt)
        with np.load(OUT / f"masks/oracle_gt/{item['id']}.npz") as m:
            h, w = m["mask_hw"]
            ix = align_indices(np.full(n, item["id"]), [g["ann"] for g in gt], np.full(len(m["ann"]), item["id"]), m["ann"])
            assert (ix >= 0).all() if n else True
            packed = m["masks_packbits"][ix]
            masks = np.unpackbits(packed, axis=1, count=int(h*w)).reshape(n, h, w).astype(bool) if n else np.zeros((0, h, w), bool)
        if model == "E1":
            depths = []
            for member in selection["members"]:
                with np.load(OUT / f"recon/{member}/{item['id']}.npz") as d:
                    depths.append(d["depth"])
            depth = log_median(depths)
        else:
            with np.load(OUT / f"recon/{model}/{item['id']}.npz") as d:
                depth = d["depth"]
        assert depth.shape == (h, w)
        K = np.asarray(item["K"])
        anchor, X, m0, m1 = np.full((n, 3), np.nan), np.full((n, len(FEATURES)), np.nan), np.full((n, 2), np.nan), np.full((n, 2), np.nan)
        union = masks.any(0)
        for index, mask in enumerate(masks):
            if not mask.any():
                continue
            eroded = cv2.erode(mask.astype(np.uint8), np.ones((2*ERODE_PX+1,)*2, np.uint8)).astype(bool)
            if eroded.sum() < MIN_PIXELS:
                eroded = mask
            pts = unproject(eroded, depth, K)
            pts = pts[np.isfinite(pts).all(1)]
            if not len(pts):
                continue
            c = robust_center(pts)[0]
            cols = np.flatnonzero(mask.any(0))
            a = np.array([((cols[0]+cols[-1])/2-K[0, 2])/K[0, 0]*c[2], c[1], c[2]])
            feats = portable_features(mask, eroded, union & ~mask, depth, a, K, gt[index]["label"])
            if feats is not None:
                anchor[index], X[index], m0[index] = a, feats, c[[0, 2]]
                m1[index] = (c+pushes[gt[index]["label"]]["center_prior_fit"]*c/np.linalg.norm(c))[[0, 2]]
        save(dest, X=X, anchor=anchor, m0=m0, m1=m1, ann=np.array([g["ann"] for g in gt]))


def load_portable(model, cohort):
    if model == "E1":
        model = "E1_"+json.loads((RUN / "selection.json").read_text())["e1"]
    parts = [dict(np.load(OUT / f"portable/{model}/{i['id']}.npz")) for i in cohort]
    return {k: np.concatenate([p[k] for p in parts]) for k in ("X", "anchor", "m0", "m1", "ann")}


def predict(model, d, X=None):
    head = pickle.loads((RUN / f"kitti_heads/{model}.pkl").read_bytes())
    use = np.isfinite(d["anchor"]).all(1)
    result = np.full((len(use), 2), np.nan)
    if use.any():
        result[use] = decode(d["anchor"][use][:, [0, 2]], head.predict((d["X"] if X is None else X)[use]))
    return result


def summarize(selection, cohort):
    members, single, ensemble = selection["members"], selection["best_single"], selection["best_ensemble"]
    loaded = {m: load_portable(m, cohort) for m in dict.fromkeys([single, *members])}
    rows = {}
    for model in loaded:
        loaded[model]["m2"] = predict(model, loaded[model])
    rows[single] = {k: loaded[single][k] for k in ("m0", "m1", "m2")}
    if ensemble == "E2":
        rows["E2"] = {k: range_median([loaded[m][k] for m in members]) for k in ("m0", "m1", "m2")}
    else:
        merged = load_portable("E1", cohort)
        if ensemble == "E1":
            merged["m2"] = predict(selection["e1"], merged)
        else:
            X = np.concatenate([loaded[m]["X"] for m in members], axis=1)
            merged["m2"] = predict("E3", loaded[members[0]], X)
        rows[ensemble] = {k: merged[k] for k in ("m0", "m1", "m2")}
    labels = np.array([g["label"] for i in cohort for g in i["gts"]])
    truth = np.array([g["truth"] for i in cohort for g in i["gts"]]).reshape(-1, 2)
    ranges = np.linalg.norm(truth, axis=1)
    clusters = np.array([i["cluster"] for i in cohort for g in i["gts"]])
    boot = Bootstrap(clusters, sorted({i["cluster"] for i in cohort}))
    results = {}
    md = ["# KITTI val: frozen G1 M0–M2", "", "Frozen source choices: "+single+", "+ensemble+"; no KITTI fitting/selection.",
          "Bootstrap unit: "+json.loads((RUN / "kitti_protocol.json").read_text())["bootstrap_unit"]+"; 1000 draws, seed 0.",
          "M0 surface; M1 frozen source class push; M2 source-only portable GBT. Missing inputs count as misses.", "",
          "| method | row | class | range m | N | finite N | R@1 % [CI] | R@2 % [CI] | median m [CI] |",
          "|---|---|---|---|---:|---:|---|---|---|"]
    for method, estimates in rows.items():
        for row, pred in estimates.items():
            err = np.linalg.norm(pred-truth, axis=1)
            err[~np.isfinite(err)] = np.inf
            save(RUN / f"kitti_rows/{method}_{row}.npz", err=err, pred=pred, truth=truth, label=labels, range=ranges, scene=clusters)
            for label in ("all", "car", "pedestrian"):
                for lo, hi in ((0, np.inf), *BINS):
                    keep = (ranges >= lo) & (ranges < hi) & ((labels == label) if label != "all" else True)
                    result = dict(n=int(keep.sum()), finite=int((keep & np.isfinite(err)).sum()),
                                  r1=boot.mean(err < 1, keep), r2=boot.mean(err < 2, keep), median=boot.median(err, keep))
                    results[f"{method}/{row}/{label}/{lo}-{hi:g}"] = result
                    md.append(f"| {method} | {row.upper()} | {label} | {lo}-{hi:g} | {result['n']} | {result['finite']} | "
                              f"{cell(result['r1'], True)} | {cell(result['r2'], True)} | {cell(result['median'])} |")
    (RUN / "kitti_table.md").write_text("\n".join(md)+"\n")
    put(RUN / "kitti_metrics.json", results)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--masks", action="store_true")
    ap.add_argument("--features")
    args = ap.parse_args()
    if args.masks:
        masks_worker()
        return
    if args.features:
        features_worker(args.features)
        return
    from s16_driver import PY, attempt_tag, command, env
    selection = json.loads((RUN / "selection.json").read_text())
    members, single, ensemble = selection["members"], selection["best_single"], selection["best_ensemble"]
    needed = list(dict.fromkeys([single, *members]))
    for model in needed:
        source_fit(model)
    if ensemble == "E1" and selection["e1"] not in needed:
        source_fit(selection["e1"])
    if ensemble == "E3":
        source_fit("E3", members)
    # All source parameters are frozen before opening target images/calibration/labels.
    cohort = items()
    e = env("val")
    command("kitti_oracle_masks", [PY, "analysis/s16_kitti.py", "--masks"], e, gpu=True)
    for model in needed:
        command(f"kitti_{model}_depth", [PY, "geometry/recon_s16.py", model, "--items", str(RUN / "kitti_inference_items.json"),
                                        "--out", str(OUT)], e, gpu=True)
        command(f"kitti_{model}_features", [PY, "analysis/s16_kitti.py", "--features", model], e)
    if ensemble in ("E1", "E3"):
        command(attempt_tag("kitti_E1_features"), [PY, "analysis/s16_kitti.py", "--features", "E1"], e)
    summarize(selection, cohort)


if __name__ == "__main__":
    main()
