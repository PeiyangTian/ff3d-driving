"""Range-dependent depth correction (stream S2, E2). After one scale per clip, VGGT and CUT3R still compress far
depth (predicted / LiDAR about 1.04 at 0-10 m, 0.8 at 30-50 m on mini). This fits one monotone curve per model
that maps metric depth (after scaling) to corrected depth. The curve is fitted with LiDAR once per model on
train scenes; at test time it needs no LiDAR and is applied on top of any scale source (lift.py, `<scale>_rc`).
  measure  per clip, region (background / objects) and range bin (by LiDAR depth and by predicted depth): the
           median of predicted / LiDAR depth for every listed scale source, plus a per-clip sample of
           background points with the `lidar` scale for fitting.
           Writes <out>/<mask_source>/<model>.csv and <model>_points.npz
  fit      on the background sample: a power law d' = d (d / d0)^(g - 1), d0 the median predicted depth of the
           sample, and an isotonic piecewise-linear curve (median log ratio in predicted-depth bins, made monotone
           in d'). Both and no correction are scored by 5-fold cross-validation over scenes (background AbsRel);
           the best of the three is the model's curve. Writes or updates the JSON that lift.py reads (FF3D_DEPTH_PARAMS)
  summary  markdown tables from measure's CSV: ratio by range, spread across scenes, by ego speed / night /
           rain, and per scale source
Bins are by predicted depth for fitting (that is what is known at test time) and by LiDAR depth for reporting.
Usage: python geometry/depth_calib.py measure <model> [--sources lidar,ego_motion,mono_depth_focal,ground_plane]
           [--mask-source oracle_gt] [--clips clips.json] [--out dir]
       python geometry/depth_calib.py fit <model> [...] --params <out.json> --split train
       python geometry/depth_calib.py summary <model> [...] [--out dir]"""
import argparse
import csv
import json
import os
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARAMS_PATH = os.environ.get("FF3D_DEPTH_PARAMS")  # no default: `_rc` runs need the file named explicitly
RANGE_BINS = ((0, 10), (10, 20), (20, 30), (30, 50), (50, 80))
KNOTS = (2.0, 4.0, 6.0, 8.0, 10.0, 13.0, 16.0, 20.0, 25.0, 30.0, 35.0, 40.0, 50.0, 60.0, 80.0)  # m, predicted depth
MIN_BIN_POINTS = 200
POINTS_PER_CLIP = 2000
MARGIN_PX = 5  # same margin around the masks as lift.py keeps out of the scale fit


# ---- the correction (no dataset access; tests/test_depth_calib.py) -------------------------------------------

def correct(depth, curve):
    """Corrected metric depth. `curve` is a dict from fit(): kind power (gamma, d0) or isotonic (knots, log_ratio:
    log(d' / d) at the knots, linear in log d between them and constant beyond). Zeros (no depth) stay zero."""
    given = np.asarray(depth)
    d = given.astype(np.float64)
    out = np.zeros_like(d)
    ok = d > 0
    if curve is None or curve["kind"] == "none":
        out[ok] = d[ok]
    elif curve["kind"] == "power":
        out[ok] = d[ok] * (d[ok] / curve["d0"]) ** (curve["gamma"] - 1)
    elif curve["kind"] == "isotonic":
        out[ok] = d[ok] * np.exp(np.interp(np.log(d[ok]), np.log(curve["knots"]), curve["log_ratio"]))
    else:
        raise ValueError(curve["kind"])
    return out.astype(given.dtype) if given.dtype.kind == "f" else out


def load_curve(model, path=PARAMS_PATH):
    """The fitted curve of a model, or None."""
    if not path or not os.path.exists(path):
        return None
    with open(path) as fh:
        return json.load(fh).get(model)


def fit_power(pred, true):
    """gamma for d' = d (d / d0)^(gamma - 1), d0 the median of pred: least absolute deviations of the log ratio,
    which for a line through the origin is the weighted median of slope estimates."""
    d0 = float(np.median(pred))
    x, y = np.log(pred / d0), np.log(true / pred)
    keep = np.abs(x) > 1e-6
    if not keep.any():
        return dict(kind="power", gamma=1.0, d0=d0)
    s, w = y[keep] / x[keep], np.abs(x[keep])
    order = np.argsort(s)
    cum = np.cumsum(w[order])
    slope = float(s[order][np.searchsorted(cum, cum[-1] / 2)])
    return dict(kind="power", gamma=max(1 + slope, 1e-3), d0=d0)


def pav(y, w):
    """Weighted isotonic (non-decreasing) regression by pool-adjacent-violators."""
    blocks = []  # [value, weight, count]
    for v, wt in zip(y, w):
        blocks.append([v, wt, 1])
        while len(blocks) > 1 and blocks[-2][0] > blocks[-1][0]:
            v2, w2, n2 = blocks.pop()
            v1, w1, n1 = blocks.pop()
            blocks.append([(v1 * w1 + v2 * w2) / (w1 + w2), w1 + w2, n1 + n2])
    return np.concatenate([[v] * n for v, _, n in blocks])


def fit_isotonic(pred, true, knots=KNOTS, min_points=MIN_BIN_POINTS):
    """Median log ratio in predicted-depth bins centred on the knots (bins with too few points dropped), then
    the corrected depth at the knots is made non-decreasing so that the curve preserves depth order."""
    x, y = np.log(pred), np.log(true / pred)
    lk = np.log(knots)
    edges = np.r_[-np.inf, (lk[1:] + lk[:-1]) / 2, np.inf]
    idx = np.digitize(x, edges) - 1
    ks, rs, ns = [], [], []
    for i, k in enumerate(knots):
        sel = idx == i
        if sel.sum() >= min_points:
            ks.append(k)
            rs.append(float(np.median(y[sel])))
            ns.append(int(sel.sum()))
    ks, rs, ns = np.array(ks), np.array(rs), np.array(ns, float)
    if not len(ks):
        return dict(kind="none", reason="insufficient points per isotonic bin")
    corrected = pav(np.log(ks) + rs, ns)
    corrected = corrected + 1e-6 * np.arange(len(ks))  # strictly increasing, so no two depths merge
    return dict(kind="isotonic", knots=ks.tolist(), log_ratio=(corrected - np.log(ks)).tolist(), n=ns.astype(int).tolist())


def abs_rel(pred, true):
    return float(np.mean(np.abs(pred - true) / true))


def cross_validate(pred, true, scene, folds=5, seed=0):
    """Background AbsRel of no correction, the power law and the isotonic curve, each fitted on the other folds
    (folds are sets of scenes). Returns {kind: AbsRel over all held-out points}."""
    names = np.unique(scene)
    fold_of = dict(zip(names, np.random.default_rng(seed).permutation(len(names)) % folds))
    f = np.array([fold_of[s] for s in scene])
    out = {"none": [], "power": [], "isotonic": []}
    for k in range(folds):
        tr, te = f != k, f == k
        if not te.any() or not tr.any():
            continue
        for kind, fitter in (("power", fit_power), ("isotonic", fit_isotonic)):
            out[kind].append(np.abs(correct(pred[te], fitter(pred[tr], true[tr])) - true[te]) / true[te])
        out["none"].append(np.abs(pred[te] - true[te]) / true[te])
    if not out["none"]:  # a single scene: nothing held out, so no curve can show that it helps
        return {"none": abs_rel(pred, true), "power": float("inf"), "isotonic": float("inf")}
    return {k: float(np.mean(np.concatenate(v))) for k, v in out.items()}


# ---- measurement on cached reconstructions -----------------------------------------------------------------

def binned(ratio_pred, depth, bins=RANGE_BINS):
    """(bin, n, median ratio) for each range bin of `depth`."""
    out = []
    for lo, hi in bins:
        sel = (depth >= lo) & (depth < hi)
        out.append((f"{lo}-{hi}", int(sel.sum()), float(np.median(ratio_pred[sel])) if sel.any() else float("nan")))
    return out


def measure(model, sources, mask_source, clips, out_dir, seed=0):
    import cv2
    from nuscenes_io import OUT, clip_info, frame, lidar_in_camera
    rng = np.random.default_rng(seed)
    kernel = np.ones((2 * MARGIN_PX + 1,) * 2, np.uint8)
    rows, sample = [], dict(pred=[], lidar=[], scene=[], clip=[])
    for clip in clips:
        scales, curves = {}, {}
        for src in sources:
            path = f"{OUT}/lifted/{mask_source}/{model}/{src}/{clip['clip_id']}.json"
            if os.path.exists(path):
                with open(path) as fh:
                    lifted = json.load(fh)
                    scales[src] = lifted["scale"]
                    curves[src] = lifted.get("depth_correction")
        if scales.get("lidar") is None:
            continue
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        W, H = f["size"]
        uv, xyz = lidar_in_camera(f["token"])
        lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
        depth = cv2.resize(np.load(f"{OUT}/recon/{model}/{clip['clip_id']}.npz")["depth"], (W, H),
                           interpolation=cv2.INTER_NEAREST)[lv, lu]
        covered = np.load(f"{OUT}/masks/{mask_source}/{clip['clip_id']}.npz")["masks"][clip["ref_index"]].any(0)
        on_object = covered[lv, lu]
        background = ~cv2.dilate(covered.astype(np.uint8), kernel).astype(bool)[lv, lu]
        ok = depth > 0
        info = clip_info(clip)
        base = dict(clip=clip["clip_id"], scene=clip["scene"], ego_speed=info["ego_speed"], night=info["night"],
                    rain=info["rain"])
        for src, s in scales.items():
            if s is None:
                continue
            pred = depth * s
            if curves[src]:
                pred = correct(pred, curves[src])
            for region, sel in (("background", background & ok), ("objects", on_object & ok)):
                r = pred[sel] / xyz[sel, 2]
                for by, d in (("lidar", xyz[sel, 2]), ("pred", pred[sel])):
                    bins = ((0, 80),) + RANGE_BINS
                    for (lo, hi), (b, n, med) in zip(bins, binned(r, d, bins)):
                        values = r[(d >= lo) & (d < hi)]
                        rows.append(dict(base, source=src, region=region, binned_by=by, bin=b, n=n,
                                         median_ratio=med, abs_rel=float(np.mean(np.abs(values - 1))) if n else np.nan))
        sel = np.flatnonzero(background & ok)
        sel = rng.choice(sel, min(len(sel), POINTS_PER_CLIP), replace=False)
        sample["pred"].append(depth[sel] * scales["lidar"])
        sample["lidar"].append(xyz[sel, 2])
        sample["scene"].append(np.full(len(sel), clip["scene"]))
        sample["clip"].append(np.full(len(sel), clip["clip_id"]))
    os.makedirs(out_dir, exist_ok=True)
    assert rows, f"no clips with a LiDAR scale measured for {model}"
    with open(f"{out_dir}/{model}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    np.savez_compressed(f"{out_dir}/{model}_points.npz", **{k: np.concatenate(v) for k, v in sample.items()})
    print(model, len({r["clip"] for r in rows}), "clips measured", flush=True)


# ---- summary tables ----------------------------------------------------------------------------------------

def summary(model, out_dir, min_points=20):
    with open(f"{out_dir}/{model}.csv") as fh:
        rows = [r for r in csv.DictReader(fh) if int(r["n"]) >= min_points]
    bins = [f"{lo}-{hi}" for lo, hi in RANGE_BINS]

    def table(title, groups, region="background", by="lidar", source="lidar"):
        """Per group and range bin: median over scenes of each scene's median clip ratio, [IQR over scenes], scenes."""
        md = [f"### {title}", "", "| group | " + " | ".join(f"{b} m" for b in bins) + " |", "|---|" + "---|" * len(bins)]
        for name, keep in groups:
            cells = []
            for b in bins:
                per_scene = {}
                for r in rows:
                    if r["region"] == region and r["binned_by"] == by and r["source"] == source and r["bin"] == b and keep(r):
                        per_scene.setdefault(r["scene"], []).append(float(r["median_ratio"]))
                v = np.array([np.median(x) for x in per_scene.values()])
                cells.append(f"{np.median(v):.3f} [{np.percentile(v, 25):.3f}, {np.percentile(v, 75):.3f}] ({len(v)})"
                             if len(v) else "–")
            md.append(f"| {name} | " + " | ".join(cells) + " |")
        return md + [""]

    md = [f"## {model}: predicted / LiDAR depth by range", "",
          "Each cell: median over scenes of the scene's median per-clip ratio, [interquartile range over scenes], "
          f"(number of scenes). Bins with fewer than {min_points} LiDAR points in a clip are dropped.", ""]
    everything = [("all clips", lambda r: True)]
    md += table("Background pixels, `lidar` scale, binned by LiDAR depth", everything)
    md += table("Object pixels, `lidar` scale, binned by LiDAR depth", everything, region="objects")
    md += table("Background pixels, `lidar` scale, binned by predicted depth (what a correction can use)", everything, by="pred")
    md += table("Background, `lidar` scale, by ego speed and condition", [
        ("ego under 0.5 m/s", lambda r: float(r["ego_speed"]) < 0.5),
        ("ego 0.5-5 m/s", lambda r: 0.5 <= float(r["ego_speed"]) < 5),
        ("ego 5 m/s and more", lambda r: float(r["ego_speed"]) >= 5),
        ("night", lambda r: r["night"] == "True"), ("rain", lambda r: r["rain"] == "True"),
        ("day, no rain", lambda r: r["night"] == "False" and r["rain"] == "False")])
    # One scalar per clip cancels in any normalised curve, so the shape cannot depend on the scale source; what
    # does depend on it is the level, which is what a fixed curve fitted with the LiDAR scale will see.
    md += ["### Background, binned by LiDAR depth, per scale source", "",
           "Median over clips of the clip's median ratio (number of clips). A source without a scale on a clip leaves "
           "it out, so the rows cover different clips.", "",
           "| source | " + " | ".join(f"{b} m" for b in bins) + " |", "|---|" + "---|" * len(bins)]
    for src in sorted({r["source"] for r in rows}):
        cells = []
        for b in bins:
            v = [float(r["median_ratio"]) for r in rows if r["source"] == src and r["region"] == "background"
                 and r["binned_by"] == "lidar" and r["bin"] == b]
            cells.append(f"{np.median(v):.3f} ({len(v)})" if v else "–")
        md.append(f"| {src} | " + " | ".join(cells) + " |")
    return md + [""]


if __name__ == "__main__":
    sys.path[:0] = [f"{CODE}/datasets"]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=("measure", "fit", "summary"))
    ap.add_argument("models", nargs="+")
    ap.add_argument("--sources", default="lidar,ego_motion,mono_depth_focal,ground_plane")
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--clips")
    ap.add_argument("--out")
    ap.add_argument("--params", default=PARAMS_PATH)
    ap.add_argument("--split", help="fit: only the scenes of this nuScenes split (train or mini_train)")
    args = ap.parse_args()
    from nuscenes_io import OUT, load_clips
    out_dir = args.out or f"{OUT}/depth_calib/{args.mask_source}"
    if args.action == "measure":
        clips = load_clips(args.clips)
        for model in args.models:
            measure(model, args.sources.split(","), args.mask_source, clips, out_dir)
    elif args.action == "fit":
        assert args.split and "val" not in args.split, "curves are fitted on train scenes only"
        assert args.params, "name the output file with --params (or FF3D_DEPTH_PARAMS)"
        from fit_center import git_commit
        from nuscenes.utils.splits import create_splits_scenes
        allowed = set(create_splits_scenes()[args.split])
        params = {}
        if os.path.exists(args.params):
            with open(args.params) as fh:
                params = json.load(fh)
        for model in args.models:
            s = np.load(f"{out_dir}/{model}_points.npz")
            keep = np.isin(s["scene"], list(allowed)) & (s["lidar"] > 0) & (s["pred"] > 0)
            pred, true, scene = s["pred"][keep], s["lidar"][keep], s["scene"][keep]
            cv = cross_validate(pred, true, scene)
            curves = dict(none=dict(kind="none"), power=fit_power(pred, true), isotonic=fit_isotonic(pred, true))
            best = min(curves, key=lambda k: cv[k])  # no correction stays when neither curve helps held-out scenes
            params[model] = dict(curves[best], cv_abs_rel=cv, alternatives=curves, split=args.split,
                                 n_points=int(keep.sum()), n_scenes=len(set(scene)), n_clips=len(set(s["clip"][keep])),
                                 source=os.path.abspath(f"{out_dir}/{model}_points.npz"), commit=git_commit())
            print(model, best, json.dumps(cv), flush=True)
        os.makedirs(os.path.dirname(os.path.abspath(args.params)), exist_ok=True)
        with open(args.params, "w") as fh:
            json.dump(params, fh, indent=1)
    else:
        md = [f"# Depth ratio by range, masks = {args.mask_source}", ""]
        for model in args.models:
            md += summary(model, out_dir)
        with open(f"{out_dir}/summary.md", "w") as fh:
            fh.write("\n".join(md) + "\n")
        print("\n".join(md))
