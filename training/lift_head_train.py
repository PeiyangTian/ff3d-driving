"""Fit the learned lifting head (geometry/lift_head.py) on train scenes; choose its settings by cross-validation
grouped by scene. Reads $OUT/features/<mask_source>/<run>/ (training/lift_head_features.py) and keeps the objects
with a scored ground-truth box in the scenes of --split (an official train split; val scenes are refused).
  1. a small grid of GBT and MLP settings on all features, k-fold CV over scenes; the setting with the lowest
     pooled median BEV error of the held-out objects wins (one per regressor)
  2. with the chosen GBT setting: the feature-set ablations of lift_head.FEATURE_SETS, and the shuffled-target
     control (targets permuted across the training objects), cross-validated on the same folds
  3. training (in-sample) against cross-validated error; permutation importance of the GBT on the held-out folds,
     per feature and per feature group (increase of the median BEV error)
  4. every head refitted on all training objects
The training-free estimates (anchor and geometry/center.py) are scored on the same objects for reference.
Writes $OUT/heads/<mask_source>/<run>/heads.pkl, cv.md, cv.json and oof.npz (out-of-fold predictions).
Usage: python training/lift_head_train.py <model>/<scale_method> --split train|mini_train [--folds 5]
           [--mask-source oracle_gt] [--features-from <output set>]"""
import argparse
import glob
import hashlib
import importlib.metadata
import json
import os
import pickle
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval", f"{CODE}/geometry", f"{CODE}/training"]
from lift_head import FEATURE_SETS, GROUPS, GBTHead, MLPHead, columns, decode, tier_of
from lift_head_features import load, run_dir
from nuscenes_io import OUT, ROOT

SEED = int(os.environ.get("FF3D_SEED", "543"))
GBT_GRID = [{"max_iter": n, "max_leaf_nodes": leaves} for n in (100, 300) for leaves in (7, 15)]
MLP_GRID = [{"epochs": e, "weight_decay": wd} for e in (60, 150) for wd in (1e-3, 1e-2)]
CLASSES = ("car", "pedestrian")
THRESHOLDS = (0.5, 1.0, 2.0, 4.0)


def errors(pred_xz, true_xz, origin=0):
    """BEV error and its radial part (along the camera-to-truth ray, < 0: too near) in camera BEV."""
    e = pred_xz - true_xz
    ray = true_xz - origin
    ray = ray / np.linalg.norm(ray, axis=1, keepdims=True)
    return np.linalg.norm(e, axis=1), np.sum(e * ray, 1)


def summary(err, radial):
    ok = np.isfinite(err)
    out = {"n": len(err), "lifted": float(ok.mean()) if len(err) else np.nan}
    out.update({f"R@{t:g}": float(np.mean(err < t)) if len(err) else np.nan for t in THRESHOLDS})
    out["median_err"] = float(np.median(err[ok])) if ok.any() else np.nan
    out["median_radial"] = float(np.median(radial[ok])) if ok.any() else np.nan
    return out


def folds_of(scenes, k):
    """Scene-grouped folds: scenes in a fixed shuffled order, dealt round robin (balanced scene counts)."""
    order = np.random.default_rng(SEED).permutation(sorted(set(scenes)))
    fold_of = {s: i % k for i, s in enumerate(order)}
    return np.array([fold_of[s] for s in scenes])


def cross_validate(make, X, y, fold, shuffled=False):
    pred = np.full_like(y, np.nan)
    for i in np.unique(fold):
        tr = fold != i
        target = y[tr]
        if shuffled:
            target = target[np.random.default_rng(SEED + int(i)).permutation(len(target))]
        pred[~tr] = make().fit(X[tr], target).predict(X[~tr])
    return pred


def score(pred_t, d):
    xz = decode(d["anchor"][:, [0, 2]], pred_t)
    if "bev_basis" in d:
        xy = np.einsum("nij,nj->ni", d["bev_basis"], xz) + d["bev_offset"]
        return errors(xy, d["true_xy"], d["camera_xy"])
    return errors(xz, d["true_xz"])


def permutation_importance(make, X, y, fold, d, cols, repeats=3):
    """Increase of the pooled median BEV error on the held-out folds when one feature (or one group) is permuted."""
    rng = np.random.default_rng(SEED)
    base, groups = {}, {f"group:{g}": [c for c in names if c in cols] for g, names in GROUPS.items()}
    items = {c: [c] for c in cols} | {g: v for g, v in groups.items() if v}
    shuffled = {name: np.full_like(y, np.nan) for name in items}
    base_pred = np.full_like(y, np.nan)
    for i in np.unique(fold):
        tr, te = fold != i, fold == i
        model = make().fit(X[tr], y[tr])
        base_pred[te] = model.predict(X[te])
        for name, cs in items.items():
            idx = [cols.index(c) for c in cs]
            reps = []
            for _ in range(repeats):
                Xp = X[te].copy()
                Xp[:, idx] = Xp[rng.permutation(te.sum())][:, idx]
                reps.append(model.predict(Xp))
            shuffled[name][te] = np.median(np.stack(reps), 0)  # per object, the median over repeats
    base = np.median(score(base_pred, d)[0])
    return {name: float(np.median(score(p, d)[0]) - base) for name, p in shuffled.items()}


def table(results, title):
    md = [f"### {title}", "", "| variant | class | N | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for name, by_class in results.items():
        for label, s in by_class.items():
            md.append(f"| {name} | {label} | {s['n']} | " + " | ".join(f"{s[f'R@{t:g}']:.0%}" for t in THRESHOLDS)
                      + f" | {s['median_err']:.2f} | {s['median_radial']:+.2f} |")
    return md + [""]


def by_class(err, radial, d):
    out = {label: summary(err[d["label"] == label], radial[d["label"] == label]) for label in CLASSES}
    out["all"] = summary(err, radial)
    return out


def git_commit():
    try:
        return subprocess.run(["git", "-C", CODE, "rev-parse", "HEAD"], capture_output=True, text=True,
                              check=False).stdout.strip()
    except OSError:
        return None


if __name__ == "__main__":
    if os.path.exists(os.path.join(os.path.dirname(ROOT), "runs/s10/BUDGET_ACTIVE")) and "gdino2_sam2" in sys.argv:
        from lift_head_budget import fit_existing
        fit_existing(sys.argv[1], "gdino2_sam2")
        raise SystemExit(0)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run")
    ap.add_argument("--split", required=True)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--features-from", help="output set holding the features (default: this one)")
    ap.add_argument("--scene-list", help="JSON list of allowed training scenes for a predeclared learning curve")
    ap.add_argument("--out-dir", help="separate output directory for a learning-curve head")
    ap.add_argument("--without-s2", action="store_true", help="exclude fitted S2 features for honest scene-budget curves")
    ap.add_argument("--primary-only", action="store_true", help="curve run: fit primary heads and shuffle control; use P1 ablations")
    args = ap.parse_args()
    start_commit = git_commit()
    start_dirty = subprocess.check_output(["git", "-C", CODE, "status", "--porcelain"], text=True)
    scientific_files = [Path(__file__), Path(CODE) / "geometry/lift_head.py"]
    start_hashes = {str(p.relative_to(CODE)): hashlib.sha256(p.read_bytes()).hexdigest() for p in scientific_files}
    from nuscenes.utils.splits import create_splits_scenes
    splits = create_splits_scenes()
    assert args.split in ("train", "mini_train"), "the head is fitted on train scenes only"
    feat_out = f"{ROOT}/outputs/{args.features_from}" if args.features_from else OUT
    d = load(args.run, args.mask_source, feat_out)
    keep = np.isin(d["scene"], splits[args.split]) & np.isfinite(d["target"]).all(1)
    if args.scene_list:
        selected_scenes = json.loads(Path(args.scene_list).read_text())
        assert set(selected_scenes) <= set(splits[args.split])
        keep &= np.isin(d["scene"], selected_scenes)
    # mini_train holds scenes of the official val split: on mini the held-out check is mini_val (smoke tests only)
    assert not np.isin(d["scene"][keep], splits["val" if args.split == "train" else "mini_val"]).any()
    d = {k: v[keep] if k not in ("names", "s2_keys") else v for k, v in d.items()}
    names = list(d["names"])
    X_all, y = d["X"].astype(float), d["target"]
    fold = folds_of(d["scene"], min(args.folds, len(set(d["scene"]))))
    n_scenes, n_clips = len(set(d["scene"])), len(set(d["clip"]))
    assert n_scenes >= 2, "scene-grouped CV requires at least two training scenes"
    print(f"{args.run}: {len(y)} objects ({dict(zip(*np.unique(d['label'], return_counts=True)))}) in {n_clips} clips, "
          f"{n_scenes} scenes, {len(np.unique(fold))} folds", flush=True)

    tier = tier_of(args.run)

    def Xof(fs):
        cols = columns(fs, tier)
        if args.without_s2:
            cols = [c for c in cols if c not in GROUPS["s2"]]
        return X_all[:, [names.index(c) for c in cols]], cols

    t0 = time.time()
    results, cv, oof = {}, {}, {}
    for i, key in enumerate(("anchor",) + tuple(d["s2_keys"])):
        xz = d["anchor"][:, [0, 2]] if key == "anchor" else d["s2_xz"][:, i - 1]
        if "bev_basis" in d:
            xy = (np.einsum("nij,nj->ni", d["bev_basis"], xz) + d["bev_offset"] if key == "anchor"
                  else d["s2_xy"][:, i - 1])
            err = errors(xy, d["true_xy"], d["camera_xy"])
        else:
            err = errors(xz, d["true_xz"])
        results[f"`{key}` (training-free)"] = by_class(*err, d)

    X, cols = Xof("all")
    grid = {}
    for kind, Head, settings in (("gbt", GBTHead, GBT_GRID), ("mlp", MLPHead, MLP_GRID)):
        for s in settings:
            pred = cross_validate(lambda Head=Head, s=s: Head(cols, seed=SEED, **s), X, y, fold)
            err, radial = score(pred, d)
            grid[kind, json.dumps(s)] = (float(np.median(err)), pred)
            results[f"{kind} {json.dumps(s)}"] = by_class(err, radial, d)
            print(f"{kind} {s}: CV median err {np.median(err):.3f} m ({time.time() - t0:.0f} s)", flush=True)
    best = {kind: min(((json.loads(s), v) for (k, s), v in grid.items() if k == kind), key=lambda t: t[1][0])
            for kind in ("gbt", "mlp")}
    gbt_s, mlp_s = best["gbt"][0], best["mlp"][0]
    oof["center_head"], oof["center_head_mlp"] = best["gbt"][1][1], best["mlp"][1][1]

    def gbt(cols_):
        return lambda: GBTHead(cols_, seed=SEED, **gbt_s)

    for fs in FEATURE_SETS:
        if fs == "all" or args.primary_only:
            continue
        Xf, cf = Xof(fs)
        oof[f"center_head_{fs}"] = cross_validate(gbt(cf), Xf, y, fold)
    perm = np.random.default_rng(SEED).permutation(len(y))
    oof["center_head_shuffled"] = cross_validate(gbt(cols), X, y, fold, shuffled=True)
    cv_table = {k: by_class(*score(p, d), d) for k, p in oof.items()}
    print(f"ablations and control done ({time.time() - t0:.0f} s)", flush=True)

    heads, train_table = {}, {}
    for key, (Head, fs, s, target) in {
            "center_head": (GBTHead, "all", gbt_s, y), "center_head_mlp": (MLPHead, "all", mlp_s, y),
            **({f"center_head_{fs}": (GBTHead, fs, gbt_s, y) for fs in FEATURE_SETS if fs != "all"}
               if not args.primary_only else {}),
            "center_head_shuffled": (GBTHead, "all", gbt_s, y[perm])}.items():
        Xf, cf = Xof(fs)
        heads[key] = Head(cf, seed=SEED, **s).fit(Xf, target)
        train_table[key] = by_class(*score(heads[key].predict(Xf), d), d)
    importance = {} if args.primary_only else permutation_importance(gbt(cols), X, y, fold, d, cols)
    print(f"refit and importance done ({time.time() - t0:.0f} s)", flush=True)

    out_dir = args.out_dir or f"{OUT}/heads/{args.mask_source}/{run_dir(args.run)}"
    os.makedirs(out_dir, exist_ok=True)
    meta = {"run": args.run, "tier": tier, "split": args.split, "features_from": feat_out, "n_objects": len(y),
                "n_by_class": {k: int(v) for k, v in zip(*np.unique(d["label"], return_counts=True))},
                "n_clips": n_clips, "n_scenes": n_scenes, "folds": len(np.unique(fold)), "seed": SEED, "gbt": gbt_s, "mlp": mlp_s,
                "scenes": sorted(set(d["scene"])), "commit": start_commit, "feature_sets": FEATURE_SETS,
                "dirty": start_dirty, "commit_end": git_commit(), "scientific_code_sha256": start_hashes,
                "command": sys.argv, "python": sys.version,
                "dependencies": {p: importlib.metadata.version(p) for p in
                              ("numpy", "scipy", "scikit-learn", "torch", "nuscenes-devkit")}}
    meta["feature_sha256"] = {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in
                              sorted(glob.glob(f"{feat_out}/features/{args.mask_source}/{run_dir(args.run)}/shard*.npz"))}
    meta["parameter_sha256"] = {k: hashlib.sha256(Path(os.environ[k]).read_bytes()).hexdigest() for k in
                                ("FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS")
                                if os.path.isfile(os.environ.get(k, ""))}
    meta["without_s2"] = args.without_s2
    meta["mask_source"] = args.mask_source
    meta["primary_only"] = args.primary_only
    meta["scene_list"] = args.scene_list
    meta["target_space"] = "ego_bev_anchor_height_v2" if "bev_basis" in d else "legacy_camera_xz"
    with open(f"{out_dir}/heads.pkl", "wb") as fh:
        pickle.dump({"meta": meta, "heads": heads}, fh)
    with open(f"{out_dir}/heads.pkl", "rb") as fh:
        meta["sha256"] = hashlib.sha256(fh.read()).hexdigest()
    np.savez_compressed(f"{out_dir}/oof.npz", **{k: v for k, v in oof.items()}, anchor=d["anchor"], true_xz=d["true_xz"],
                        target=y, label=d["label"], scene=d["scene"], clip=d["clip"], ann_token=d["ann_token"],
                        range=d["range"], fold=fold,
                        **{k: d[k] for k in ("true_xy", "bev_basis", "bev_offset", "camera_xy") if k in d})
    with open(f"{out_dir}/cv.json", "w") as fh:
        json.dump({"meta": meta, "grid": results, "cv": cv_table, "train": train_table, "importance": importance}, fh, indent=1)
    md = [f"# Lifting head, {args.run} (tier {tier}), masks = {args.mask_source}, fitted on split {args.split}", "",
          (f"{len(y)} objects with a scored ground-truth box ({meta['n_by_class']}) in {n_clips} clips from {n_scenes} "
           f"scenes; {meta['folds']}-fold cross-validation over scenes. All numbers are out-of-fold (held-out scenes) "
           "unless marked as training error. Metric frame: " + meta["target_space"] + ". Commit "
           f"{meta['commit']}, seed {SEED}, heads sha256 {meta['sha256']}."), "",
          f"Chosen settings (lowest pooled CV median error): GBT {json.dumps(gbt_s)}, MLP {json.dumps(mlp_s)}.", ""]
    md += table(results, "Training-free estimates and the settings grid (all features)")
    md += table(cv_table, "Chosen heads, feature-set ablations and the shuffled-target control (cross-validated)")
    md += table(train_table, "Training error of the heads refitted on all objects (in-sample)")
    top = sorted(importance.items(), key=lambda t: -t[1])
    md += ["### Permutation importance of the GBT (increase of the pooled CV median error, m)", "",
           "| feature or group | Δ median err (m) |", "|---|---|"] + [f"| {k} | {v:+.3f} |" for k, v in top[:40]] + [""]
    with open(f"{out_dir}/cv.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))
