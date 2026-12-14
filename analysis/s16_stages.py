"""File-based S16 CPU stages. Usage: python analysis/s16_stages.py STAGE [MODEL...].

The controller supplies FF3D_OUTPUT_SET/FF3D_CLIPS before imports. Model/member
selection consumes traincal OOF predictions only; validation is reporting only.
"""
import argparse
import csv
import hashlib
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
sys.path[:0] = [str(W / p) for p in ("geometry", "datasets", "eval", "training", "analysis")]
from gt_filter import scored
from lift_head import GBTHead, columns, decode, encode
from lift_head_features import load
from lift_head_train import GBT_GRID, cross_validate, folds_of, score
from nuscenes_io import OUT, frame, ground_truth, lidar_in_camera, load_clips
from s16_math import BINS, Bootstrap, align_indices, cell, log_median, range_median


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=1, default=lambda x: x.item() if isinstance(x, np.generic) else str(x))+"\n")
    temp.replace(path)


def save(path, **arrays):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp.npz")
    np.savez_compressed(temp, **arrays)
    temp.replace(path)


def subset(d, keep):
    return {k: v if k in ("names", "s2_keys") else v[keep] for k, v in d.items()}


def data(model, kind=None):
    out = ROOT / f"outputs/s16_{kind}" if kind else Path(OUT)
    d = load(f"{model}/native", out=str(out))
    return subset(d, np.isin(d["label"], ["car", "pedestrian"]) & (d["ann_token"] != ""))


def ids(d):
    return d["clip"], d["ann_token"]


def xz_to_xy(d, xz):
    return np.einsum("nij,nj->ni", d["bev_basis"], xz) + d["bev_offset"]


def full_cohort():
    rows = []
    for clip in load_clips():
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        for gt in scored(ground_truth(f["token"])):
            rows.append(dict(clip=clip["clip_id"], ann=gt["ann_token"], scene=clip["scene"],
                             label=gt["label"], range=gt["range"], truth=gt["center"][:2]))
    return dict(clip=np.array([r["clip"] for r in rows]), ann=np.array([r["ann"] for r in rows]),
                scene=np.array([r["scene"] for r in rows]), label=np.array([r["label"] for r in rows]),
                range=np.array([r["range"] for r in rows]), truth=np.array([r["truth"] for r in rows]))


def fit_head(d, cols, X, path):
    from nuscenes.utils.splits import train, val
    keep = np.isfinite(d["target"]).all(1) & np.isfinite(d["anchor"]).all(1)
    d, X = subset(d, keep), X[keep]
    assert set(d["scene"]) <= set(train) and not set(d["scene"]) & set(val)
    fold = folds_of(d["scene"], 5)
    grid = []
    for params in GBT_GRID:
        pred = cross_validate(lambda: GBTHead(cols, seed=543, **params), X, d["target"], fold)
        err = score(pred, d)[0]
        grid.append((float(np.median(err)), params, pred))
    _, params, oof = min(grid, key=lambda g: g[0])
    head = GBTHead(cols, seed=543, **params).fit(X, d["target"])
    meta = dict(seed=543, cols=cols, params=params, grid=[dict(median=g[0], params=g[1]) for g in grid],
                objects=len(X), scenes=sorted(set(d["scene"])), split="traincal", folds=5,
                feature_recipe="S10 primary LiDAR-free features, same GBT_GRID/folds/score/GBTHead; no MLP or ablations")
    meta["parameter_sha256"] = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((RUN / "params").glob("*.json"))}
    meta["scientific_code_sha256"] = {str(p.relative_to(W)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in (Path(__file__), W / "geometry/lift_head.py", W / "training/lift_head_features.py", W / "training/lift_head_train.py")}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(pickle.dumps(dict(head=head, meta=meta)))
    put(path.with_suffix(".json"), dict(meta, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    pred_xz = decode(d["anchor"][:, [0, 2]], oof)
    truth_xz = decode(d["anchor"][:, [0, 2]], d["target"])
    control = np.linalg.norm(xz_to_xy(d, truth_xz)-d["true_xy"], axis=1)
    assert np.max(control) < 1e-5, f"truth conversion failed: {np.max(control)}"
    save(path.with_suffix(".oof.npz"), clip=d["clip"], ann=d["ann_token"], scene=d["scene"],
         label=d["label"], range=d["range"], xz=pred_xz, xy=xz_to_xy(d, pred_xz), fold=fold)
    put(path.with_suffix(".control.json"), dict(max_error_m=float(np.max(control)), objects=len(control), synthetic=False))
    return head


def fit(model):
    d = data(model)
    names = list(d["names"])
    cols = columns("all", "lidar_free")
    fit_head(d, cols, d["X"][:, [names.index(c) for c in cols]], RUN / f"heads/{model}.pkl")


def predictions(model, kind):
    if kind == "traincal":
        with np.load(RUN / f"heads/{model}.oof.npz") as f:
            return dict(f)
    d = data(model, kind)
    bundle = pickle.loads((RUN / f"heads/{model}.pkl").read_bytes())
    assert not set(d["scene"]) & set(bundle["meta"]["scenes"])
    head = bundle["head"]
    X = d["X"][:, [list(d["names"]).index(c) for c in head.cols]]
    xz = decode(d["anchor"][:, [0, 2]], head.predict(X))
    return dict(clip=d["clip"], ann=d["ann_token"], xz=xz, xy=xz_to_xy(d, xz))


def pixel_ensemble(name, members, kind):
    out = ROOT / f"outputs/s16_{kind}/recon/{name}"
    out.mkdir(parents=True, exist_ok=True)
    for clip in load_clips():
        path = out / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        maps = []
        for member in members:
            with np.load(ROOT / f"outputs/s16_{kind}/recon/{member}/{clip['clip_id']}.npz") as d:
                maps.append(cv2.resize(d["depth"], f["size"], interpolation=cv2.INTER_NEAREST))
        save(path, depth=log_median(maps), seconds=0., vram_mb=0.,
             metadata_json=json.dumps(dict(members=members, rule="per-pixel median log z; strict valid majority", seed=543)))


def depth_metrics(model, kind):
    pooled = {(where, lo, hi): [] for where in ("all", "objects") for lo, hi in (*BINS, (20, 50))}
    counts = {k: 0 for k in pooled}
    # Store paired scalar errors, never dense images, for exact pooled medians.
    for clip in load_clips():
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        uv, xyz = lidar_in_camera(f["token"])
        u, v = np.round(uv).astype(int).T
        z = xyz[:, 2]
        with np.load(Path(OUT) / f"masks/oracle_gt/{clip['clip_id']}.npz") as m:
            union = m["masks"][clip["ref_index"]].any(0)
        with np.load(Path(OUT) / f"recon/{model}/{clip['clip_id']}.npz") as cache:
            pred = cv2.resize(cache["depth"], f["size"], interpolation=cv2.INTER_NEAREST)[v, u]
        valid = np.isfinite(pred) & (pred > 0) & (z > 0)
        for key in pooled:
            where, lo, hi = key
            keep = (z >= lo) & (z < hi) & (union[v, u] if where == "objects" else True)
            counts[key] += int(keep.sum())
            use = keep & valid
            if use.any():
                pooled[key].append(np.stack([pred[use], z[use]], axis=1).astype(np.float32))
    result = {}
    md = [f"Depth {model}, {kind}; native z metres, occlusion-filtered LiDAR; bins use true camera z.", "",
          "| pixels / z m | total N | valid N | AbsRel | RMSE m | delta1 % | median pred/true |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    for key, parts in pooled.items():
        where, lo, hi = key
        arr = np.concatenate(parts) if parts else np.empty((0, 2))
        p, t = arr.T
        values = dict(total=counts[key], valid=len(p), abs_rel=float(np.mean(np.abs(p-t)/t)) if len(p) else np.nan,
                      rmse=float(np.sqrt(np.mean((p-t)**2))) if len(p) else np.nan,
                      delta1=float(np.mean(np.maximum(p/t, t/p) < 1.25)) if len(p) else np.nan,
                      median_ratio=float(np.median(p/t)) if len(p) else np.nan)
        tag = f"{where}/{lo}-{hi:g}"
        result[tag] = values
        md.append(f"| {tag} | {values['total']} | {values['valid']} | {values['abs_rel']:.4f} | "
                  f"{values['rmse']:.3f} | {values['delta1']*100:.2f} | {values['median_ratio']:.4f} |")
    put(RUN / f"depth/{kind}/{model}.json", result)
    (RUN / f"depth/{kind}/{model}.md").write_text("\n".join(md)+"\n")


def rows(model, kind):
    cohort = full_cohort()
    pred = predictions(model, kind)
    ix = align_indices(cohort["clip"], cohort["ann"], pred["clip"], pred["ann"])
    xy = np.full((len(ix), 2), np.nan)
    xy[ix >= 0] = pred["xy"][ix[ix >= 0]]
    error = np.linalg.norm(xy - cohort["truth"], axis=1)
    error[~np.isfinite(error)] = np.inf
    save(RUN / f"rows/{kind}/{model}__head.npz", **cohort, err=error)
    for key in ("center", "center_prior"):
        errors = []
        for clip in load_clips():
            f = frame(clip["sample_data_tokens"][clip["ref_index"]])
            lifted = json.loads((Path(OUT) / f"lifted/oracle_gt/{model}/native/{clip['clip_id']}.json").read_text())
            by = {o.get("gt_ann_token"): o[key][:2] for o in lifted["objects"] if key in o}
            for gt in scored(ground_truth(f["token"])):
                errors.append(np.linalg.norm(np.asarray(by.get(gt["ann_token"], [np.inf]*2))-gt["center"][:2]))
        save(RUN / f"rows/{kind}/{model}__{key}.npz", **cohort, err=np.asarray(errors))


def combined_features(members, kind):
    ds = [data(m, kind) for m in members]
    base = ds[0]
    arrays, cols = [], []
    wanted = columns("all", "lidar_free")
    for member, d in zip(members, ds):
        ix = align_indices(*ids(base), *ids(d))
        X = np.full((len(ix), len(wanted)), np.nan)
        X[ix >= 0] = d["X"][ix[ix >= 0]][:, [list(d["names"]).index(c) for c in wanted]]
        arrays.append(X)
        cols.extend(f"{member}:{c}" for c in wanted)
    return base, np.concatenate(arrays, axis=1), cols


def object_ensembles(members, kind):
    d, X, cols = combined_features(members, kind)
    path = RUN / "heads/E3.pkl"
    if kind == "traincal":
        fit_head(d, cols, X, path)
        e3 = dict(np.load(path.with_suffix(".oof.npz")))
    else:
        head = pickle.loads(path.read_bytes())["head"]
        xz = decode(d["anchor"][:, [0, 2]], head.predict(X))
        e3 = dict(clip=d["clip"], ann=d["ann_token"], xz=xz, xy=xz_to_xy(d, xz))
    preds = [predictions(m, kind) for m in members]
    seed = preds[0]
    all_xz = []
    for pred in preds:
        ix = align_indices(seed["clip"], seed["ann"], pred["clip"], pred["ann"])
        xz = np.full((len(ix), 2), np.nan)
        xz[ix >= 0] = pred["xz"][ix[ix >= 0]]
        all_xz.append(xz)
    median = range_median(all_xz)
    dix = align_indices(seed["clip"], seed["ann"], *ids(d))
    assert (dix >= 0).all()
    dd = subset(d, dix)
    e2 = dict(clip=seed["clip"], ann=seed["ann"], xz=median, xy=xz_to_xy(dd, median))
    cohort = full_cohort()
    for name, pred in (("E2", e2), ("E3", e3)):
        ix = align_indices(cohort["clip"], cohort["ann"], pred["clip"], pred["ann"])
        xy = np.full((len(ix), 2), np.nan)
        xy[ix >= 0] = pred["xy"][ix[ix >= 0]]
        error = np.linalg.norm(xy - cohort["truth"], axis=1)
        error[~np.isfinite(error)] = np.inf
        save(RUN / f"rows/{kind}/{name}__head.npz", **cohort, err=error)


def table(kind, selected):
    paths = sorted((RUN / f"rows/{kind}").glob("*.npz"))
    allowed = {*selected["singles"], selected["e1"], "E1", "E2", "E3", "PGD", "FCOS3D"}
    if kind == "traincal":
        allowed.update(h["e1_name"] for h in selected["history"])
    paths = [p for p in paths if p.stem.rsplit("__", 1)[0] in allowed]
    base = dict(np.load(RUN / f"rows/{kind}/unidepth_v2__head.npz"))
    units = sorted({c["scene"] for c in load_clips()})
    boot = Bootstrap(base["scene"], units)
    output, summary = [], {}
    for path in paths:
        d = dict(np.load(path))
        assert np.array_equal(d["clip"], base["clip"]) and np.array_equal(d["ann"], base["ann"])
        # PGD/FCOS3D recall uses independently rematched thresholds; median is 4-m-match conditional.
        for label in ("all", "car", "pedestrian"):
            for lo, hi in ((0, np.inf), *BINS):
                keep = (d["range"] >= lo) & (d["range"] < hi) & ((d["label"] == label) if label != "all" else True)
                h1 = d.get("hit1", d["err"] < 1)
                h2 = d.get("hit2", d["err"] < 2)
                metrics = dict(n=int(keep.sum()), finite=int((keep & np.isfinite(d["err"])).sum()),
                               r1=boot.mean(h1, keep), r2=boot.mean(h2, keep), median=boot.median(d["err"], keep),
                               delta1=boot.mean(h1.astype(float)-(base["err"] < 1), keep),
                               delta2=boot.mean(h2.astype(float)-(base["err"] < 2), keep),
                               delta_median=boot.median_difference(d["err"], base["err"], keep))
                tag = f"{path.stem}/{label}/{lo}-{hi:g}"
                summary[tag] = metrics
                output.append(f"| {path.stem} | {label} | {lo}-{hi:g} | {metrics['n']} | {metrics['finite']} | "
                              f"{cell(metrics['r1'], True)} | {cell(metrics['r2'], True)} | "
                              f"{cell(metrics['median'])} | {cell(metrics['delta1'], True)} | {cell(metrics['delta2'], True)} | "
                              f"{cell(metrics['delta_median'])} |")
    header = [f"# {kind} object localization", "", "R@1/R@2 and paired delta R@2 are percentage points; 95% whole-scene intervals, 1000 draws, seed 0.",
              "Missing predictions are misses; medians use all finite errors (detectors: 4 m match conditional).",
              "Traincal head rows are scene OOF; fitted S2 priors are shared traincal constants, matching S10 rather than nested upstream fits.", "",
              "| model / estimator | class | range m | N | finite N | R@1 [CI] | R@2 [CI] | median m [CI] | delta R@1 [CI] | delta R@2 [CI] | delta median m [CI] |",
              "|---|---|---|---:|---:|---|---|---|---|---|---|"]
    (RUN / f"{kind}_table.md").write_text("\n".join(header+output)+"\n")
    put(RUN / f"{kind}_metrics.json", summary)
    if kind == "val":
        headline = header[:2] + header[-2:]
        headline += [line for line in output if "| 0-inf |" in line and "| all |" not in line and
                     any(f"| {m}__head |" in line for m in [*selected["singles"], "E1", "E2", "E3", "PGD", "FCOS3D"])]
        (RUN / "final_tables.md").write_text("\n".join(headline)+"\n")


def detectors():
    base = dict(np.load(RUN / "rows/val/unidepth_v2__head.npz"))
    for model in ("pgd", "fcos3d"):
        source = ROOT / f"outputs/val/eval/det3d/s4/{model}_native__center_prior.csv"
        raw = list(csv.DictReader(source.open()))
        lookup = {(r["clip"], r["ann_token"]): r for r in raw}
        aligned = [lookup[(c, a)] for c, a in zip(base["clip"], base["ann"])]
        def truth(v):
            return v.lower() in ("true", "1", "1.0")
        save(RUN / f"rows/val/{model.upper()}__head.npz", **{k: v for k, v in base.items() if k != "err"},
             err=np.array([float(r["err"]) for r in aligned]),
             hit1=np.array([truth(r["hit@1"]) for r in aligned]), hit2=np.array([truth(r["hit@2"]) for r in aligned]))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("stage")
    ap.add_argument("models", nargs="*")
    ap.add_argument("--kind", default="traincal")
    args = ap.parse_args()
    if args.stage == "fit":
        fit(args.models[0])
    elif args.stage == "depth":
        depth_metrics(args.models[0], args.kind)
    elif args.stage == "rows":
        rows(args.models[0], args.kind)
    elif args.stage == "pixel":
        pixel_ensemble(args.models[0], args.models[1:], args.kind)
    elif args.stage == "objects":
        object_ensembles(args.models, args.kind)
    elif args.stage == "detectors":
        detectors()
    elif args.stage == "table":
        table(args.kind, json.loads((RUN / "selection.json").read_text()))
    else:
        raise ValueError(args.stage)


if __name__ == "__main__":
    main()
