"""Tables of experiment E8 (stream S12) from the shards of analysis/parallax_collect.py.

  depth     Part A: depth after each run's per-clip LiDAR scale, on the points every listed run covers (paired):
            mean |log(pred / LiDAR)| and AbsRel on background and object pixels by range, and the per-clip spread
            of the scale fit (`log_ratio_iqr`, median over clips)
  parallax  Part B: on static background points (outside every mask and annotated box), mean |log ratio| of a
            single-frame run and a multi-frame run on the same points, and their paired difference (multi minus
            single; < 0 means the context frames help), by available parallax x depth, by camera travel x depth
            and by angle to the focus of expansion x depth. Reference lines: the single-image models
  moving    Part C: measured median log ratio of each moving object's LiDAR points against the log ratio a
            static-scene triangulation would give it; OLS slope (0: the model ignores the motion, 1: naive
            static-scene triangulation), by motion direction and ego speed; static objects as the reference
Every interval is a 95% percentile interval over 1000 bootstrap resamples of scenes (seed 0); a scene with no
points in a cell still counts as a drawn cluster.
Writes outputs/<set>/s12/report/<tag>/<table>.md and .json.
Usage: python analysis/parallax_report.py <collect tag> depth --runs vggt_n1 vggt_n2 ... [--name NAME]
       python analysis/parallax_report.py <collect tag> parallax --single vggt_n1 --multi vggt [--stride 1]
                                                            [--reference dav2_metric unidepth_v2] [--name NAME]
       python analysis/parallax_report.py <collect tag> moving --runs vggt_n1 vggt [--stride 1] [--name NAME]"""
import argparse
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "datasets")]
from nuscenes_io import OUT
from parallax import (
    DEPTH_BINS,
    FOE_BINS,
    PARALLAX_BINS,
    RATIO_CLIP,
    TRANSLATION_BINS,
    bin_index,
    bin_label,
)

RANGE_BINS = (0, 10, 20, 30, 50, 80)  # metres, eval/depth.py's bins plus 50-80
N_BOOT, SEED = 1000, 0
MOVING = 0.5
PRED_BINS = (-np.inf, -0.3, -0.1, 0.1, 0.3, np.inf)  # predicted log ratio, for the binned summary
# sensitivity row, fixed before any val result: near the focus of expansion a static point shows almost no
# parallax, so a few centimetres of annotation error decide the predicted bias; keep objects where a static point
# at the same place would move at least this far in the image
MIN_STATIC_PAR = 4.0


def load(tag):
    stems = sorted(glob.glob(f"{OUT}/s12/collect/{tag}/shard*of*.json"))
    assert stems, f"no shards under {OUT}/s12/collect/{tag}"
    counts = {int(s.rsplit("of", 1)[1].split(".")[0]) for s in stems}
    assert len(counts) == 1 and len(stems) == counts.pop(), "incomplete or mixed shard sets"
    cols, clips, objects, offset = {}, [], [], 0
    for s in stems:
        with open(s) as fh:
            meta = json.load(fh)
        with np.load(s.replace(".json", ".npz")) as d:
            for k in d.files:
                v = d[k] + offset if k == "clip" else d[k]
                cols.setdefault(k, []).append(v)
        clips.extend(meta["clips"])
        objects.extend(meta["objects"])
        offset += len(meta["clips"])
    cols = {k: np.concatenate(v) for k, v in cols.items()}
    scenes = sorted({c["scene"] for c in clips})
    scene_of_clip = np.array([scenes.index(c["scene"]) for c in clips])
    cols["scene"] = scene_of_clip[cols["clip"].astype(int)]
    return cols, clips, objects, scenes


def boot_weights(n_scenes, n_boot=N_BOOT, seed=SEED):
    """How often each scene is drawn in each bootstrap resample, (n_boot, n_scenes)."""
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, n_scenes, (n_boot, n_scenes))
    return np.stack([np.bincount(d, minlength=n_scenes) for d in draws]).astype(float)


def cell_sums(scene, cell, n_scenes, n_cells, *values):
    """Per (scene, cell) sums of each value array and the counts; cell -1 is dropped."""
    ok = cell >= 0
    key = scene[ok] * n_cells + cell[ok]
    out = [np.bincount(key, minlength=n_scenes * n_cells).reshape(n_scenes, n_cells)]
    for v in values:
        out.append(np.bincount(key, weights=v[ok], minlength=n_scenes * n_cells).reshape(n_scenes, n_cells))
    return out


def mean_ci(count, total, W):
    """Pooled mean per cell and its scene-bootstrap interval."""
    with np.errstate(invalid="ignore", divide="ignore"):
        est = total.sum(0) / count.sum(0)
        boot = (W @ total) / (W @ count)
    lo, hi = np.nanpercentile(boot, [2.5, 97.5], axis=0) if len(boot) else (np.nan, np.nan)
    return est, lo, hi


def fmt(est, lo, hi, digits=3, sign=False):
    if not np.isfinite(est):
        return "–"
    f = f"{{:{'+' if sign else ''}.{digits}f}}"
    return f"{f.format(est)} [{f.format(lo)}, {f.format(hi)}]"


def write(tag, name, md, data):
    tier = ("LiDAR-free (metric monocular depth scale)" if "mono_depth" in name else
            "odometry upper bound (dataset ego-pose reference); LiDAR for depth-scale consistency" if name == "pose" else
            "LiDAR (per-clip background scale fit)")
    md[2:2] = [f"Scale tier: **{tier}**. Mini is smoke only; val is reporting only.", ""]
    out = f"{OUT}/s12/report/{tag}"
    os.makedirs(out, exist_ok=True)
    with open(f"{out}/{name}.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    with open(f"{out}/{name}.json", "w") as fh:
        json.dump(data, fh, indent=1)
    print("\n".join(md))
    print("wrote", f"{out}/{name}.md")


def header(cols, clips, scenes, extra=""):
    return [f"{len(clips)} clips from {len(scenes)} scenes, {len(cols['z'])} LiDAR points in the reference images. "
            f"95% intervals: {N_BOOT} bootstrap resamples of scenes." + extra, ""]


# ---- Part A: depth by range ------------------------------------------------------------------------------------

def depth_table(tag, cols, clips, scenes, runs, name):
    W = boot_weights(len(scenes))
    valid = np.all([np.isfinite(cols[f"e:{r}"]) for r in runs], 0)
    rng_bin = bin_index(cols["z"], RANGE_BINS)
    md = [f"# Depth after the per-clip LiDAR scale, paired over {', '.join(runs)}", ""] + header(cols, clips, scenes,
          f" Only the {valid.sum()} points where every listed run has a positive depth.")
    md += [("Mean |log(pred / LiDAR)| per point, pooled; AbsRel = mean |pred / LiDAR − 1|. Background: more than 5 px "
           "from every mask; objects: inside a mask."), "",
           "| run | where | " + " | ".join(f"{RANGE_BINS[k]:g}–{RANGE_BINS[k + 1]:g} m" for k in range(len(RANGE_BINS) - 1))
           + " | all | AbsRel, all |", "|---|---|" + "---|" * (len(RANGE_BINS) + 1)]
    data = {}
    for run in runs:
        e = cols[f"e:{run}"]
        for where in ("background", "on_object"):
            sel = valid & cols[where].astype(bool)
            cell = np.where(sel, rng_bin, -1)
            cnt, tot, rel = cell_sums(cols["scene"], cell, len(scenes), len(RANGE_BINS) - 1,
                                      np.abs(np.nan_to_num(e)), np.abs(np.exp(np.nan_to_num(e)) - 1))
            est, lo, hi = mean_ci(cnt, tot, W)
            a_est, a_lo, a_hi = mean_ci(cnt.sum(1, keepdims=True), tot.sum(1, keepdims=True), W)
            r_est, r_lo, r_hi = mean_ci(cnt.sum(1, keepdims=True), rel.sum(1, keepdims=True), W)
            data[f"{run}/{where}"] = {"bins": list(RANGE_BINS), "n": cnt.sum(0).tolist(), "mean_abs_log": est.tolist(),
                                          "lo": lo.tolist(), "hi": hi.tolist(), "all": [a_est[0], a_lo[0], a_hi[0]],
                                          "abs_rel": [r_est[0], r_lo[0], r_hi[0]]}
            md.append(f"| {run} | {where.replace('on_object', 'objects')} | "
                      + " | ".join(fmt(est[k], lo[k], hi[k]) for k in range(len(est)))
                      + f" | {fmt(a_est[0], a_lo[0], a_hi[0])} | {fmt(r_est[0], r_lo[0], r_hi[0])} |")
    md += ["", "Points per range bin (background, objects): " + "; ".join(
        f"{RANGE_BINS[k]:g}–{RANGE_BINS[k + 1]:g} m: {data[f'{runs[0]}/background']['n'][k]}, {data[f'{runs[0]}/on_object']['n'][k]}"
        for k in range(len(RANGE_BINS) - 1)), ""]

    # the spread of the scale fit, per clip, and paired differences against the first run
    md += ["## Spread of the per-clip LiDAR fit (`log_ratio_iqr`)", "",
           ("IQR of log(LiDAR / predicted) over the background points of a clip: how well one scale explains the clip, "
           "independent of the scale. Median over the clips where every listed run has a fit; difference against the "
           f"first run ({runs[0]}) is the median of the per-clip differences."), "",
           "| run | clips | median IQR | median difference to " + runs[0] + " |", "|---|---|---|---|"]
    have = [all(c["log_ratio_iqr"].get(r) is not None for r in runs) for c in clips]
    kept = [c for c, h in zip(clips, have) if h]
    sc = np.array([scenes.index(c["scene"]) for c in kept])
    groups = [np.flatnonzero(sc == s) for s in range(len(scenes))]
    rng = np.random.default_rng(SEED)
    draws = rng.integers(0, len(scenes), (N_BOOT, len(scenes)))
    for run in runs:
        x = np.array([c["log_ratio_iqr"][run] for c in kept])
        d = x - np.array([c["log_ratio_iqr"][runs[0]] for c in kept])
        cells = []
        for v in (x, d):
            boot = [np.median(v[np.concatenate([groups[s] for s in dr])]) for dr in draws]
            cells.append(fmt(np.median(v), *np.percentile(boot, [2.5, 97.5]), sign=v is d))
        data[f"{run}/log_ratio_iqr"] = {"median": float(np.median(x)), "diff_median": float(np.median(d)), "n": len(x),
                                             "median_ci": cells[0], "diff_ci": cells[1]}
        md.append(f"| {run} | {len(x)} | {cells[0]} | {cells[1]} |")
    md += ["", f"## Paired mean-error difference against {runs[0]}", "",
           "Same valid points and range 0–80 m as the depth table; negative means lower error.", "",
           "| run | where | points | difference [95%] |", "|---|---|---|---|"]
    for run in runs[1:]:
        for where in ("background", "on_object"):
            sel = valid & cols[where].astype(bool) & (rng_bin >= 0)
            delta = np.nan_to_num(np.abs(cols[f"e:{run}"]) - np.abs(cols[f"e:{runs[0]}"]))
            cnt, tot = cell_sums(cols["scene"], np.where(sel, 0, -1), len(scenes), 1, delta)
            est, lo, hi = mean_ci(cnt, tot, W)
            data[f"{run}/diff_{where}"] = {"n": int(cnt.sum()), "diff": [float(est[0]), float(lo[0]), float(hi[0])]}
            md.append(f"| {run} | {where} | {int(cnt.sum())} | {fmt(est[0], lo[0], hi[0], sign=True)} |")
    write(tag, name, md, data)


# ---- Part B: gain against parallax -----------------------------------------------------------------------------

def paired_grid(cols, W, n_scenes, sel, rows, row_edges, single, multi, refs):
    """Table cells: for each row bin x depth stratum, n, mean |e| of single, multi, refs, and multi - single."""
    depth_bin = bin_index(cols["z"], DEPTH_BINS)
    n_d = len(DEPTH_BINS) - 1
    n_cells = (len(row_edges) - 1) * n_d
    cell = np.where(sel & (rows >= 0) & (depth_bin >= 0), rows * n_d + depth_bin, -1)
    a, b = np.abs(cols[f"e:{single}"]), np.abs(cols[f"e:{multi}"])
    cnt, sa, sb = cell_sums(cols["scene"], cell, n_scenes, n_cells, np.nan_to_num(a), np.nan_to_num(b))
    out = {"n": cnt.sum(0), "clips": None, "single": mean_ci(cnt, sa, W), "multi": mean_ci(cnt, sb, W),
               "diff": mean_ci(cnt, sb - sa, W), "refs": {}}
    out["scenes_with_points"] = (cnt > 0).sum(0)
    for r in refs:
        e = np.abs(cols[f"e:{r}"])
        ok = cell >= 0
        ok &= np.isfinite(e)
        c2, s2 = cell_sums(cols["scene"], np.where(ok, cell, -1), n_scenes, n_cells, np.nan_to_num(e))
        out["refs"][r] = mean_ci(c2, s2, W)
    return out


def grid_md(title, row_edges, unit, grid, single, multi, refs):
    n_d = len(DEPTH_BINS) - 1
    md = [f"### {title}", "", f"| bin | depth (m) | points | scenes | {single} | {multi} | {multi} − {single} | "
          + " | ".join(refs) + (" |" if refs else "|"),
          "|---|---|---|---|---|---|---|" + "---|" * len(refs)]
    rows_json = []
    for i in range(len(row_edges) - 1):
        for j in range(n_d):
            k = i * n_d + j
            if grid["n"][k] == 0:
                continue
            ref_cells = [fmt(*(x[k] for x in grid["refs"][r])) for r in refs]
            md.append(f"| {bin_label(row_edges, i, unit)} | {bin_label(DEPTH_BINS, j)} | {int(grid['n'][k])} | "
                      f"{int(grid['scenes_with_points'][k])} | {fmt(*(x[k] for x in grid['single']))} | "
                      f"{fmt(*(x[k] for x in grid['multi']))} | {fmt(*(x[k] for x in grid['diff']), sign=True)} | "
                      + " | ".join(ref_cells) + (" |" if refs else ""))
            rows_json.append({"row": i, "depth": j, "n": int(grid["n"][k]),
                                  "single": [float(x[k]) for x in grid["single"]], "multi": [float(x[k]) for x in grid["multi"]],
                                  "diff": [float(x[k]) for x in grid["diff"]],
                                  "refs": {r: [float(x[k]) for x in grid["refs"][r]] for r in refs}})
    return md + [""], rows_json


def parallax_table(tag, cols, clips, scenes, single, multi, stride, refs, name):
    W = boot_weights(len(scenes))
    refs = [r for r in refs if f"e:{r}" in cols]
    sel = cols["static_bg"].astype(bool) & np.isfinite(cols[f"e:{single}"]) & np.isfinite(cols[f"e:{multi}"])
    travel = np.array([c[f"travel{stride}"] for c in clips])[cols["clip"].astype(int)]
    md = [f"# Is the gain of {multi} over {single} where two-view geometry predicts it?", ""] + header(
        cols, clips, scenes, f" Static background points (outside every mask and every annotated box enlarged by 20%) "
        f"where both runs have a depth: {sel.sum()}.")
    md += [(f"Cells: mean |log(pred / LiDAR)| after each run's own per-clip LiDAR scale, on the same points. Parallax: "
           f"the largest angle at the point between the reference ray and the ray from a context camera of the "
           f"{['', '12 Hz', '6 Hz', '', '3 Hz'][stride]} clip, times the focal length. A negative difference means the context "
           f"frames reduce the error. The single-image models ({', '.join(refs) or 'none'}) are scored on the same "
           "cells (their own valid points) as reference lines."), ""]
    data = {"single": single, "multi": multi, "stride": stride, "refs": refs, "depth_bins": list(DEPTH_BINS)}
    par = bin_index(cols[f"par{stride}"], PARALLAX_BINS)
    g = paired_grid(cols, W, len(scenes), sel, par, PARALLAX_BINS, single, multi, refs)
    lines, data["parallax"] = grid_md("By available parallax (px) and depth", PARALLAX_BINS, " px", g, single, multi, refs)
    md += lines
    trb = bin_index(travel, TRANSLATION_BINS)
    g = paired_grid(cols, W, len(scenes), sel, trb, TRANSLATION_BINS, single, multi, refs)
    lines, data["travel"] = grid_md("By camera travel over the clip (m) and depth", TRANSLATION_BINS, " m", g, single, multi, refs)
    md += lines
    foe = bin_index(cols["foe"], FOE_BINS)
    g = paired_grid(cols, W, len(scenes), sel & (travel >= 0.2), foe, FOE_BINS, single, multi, refs)
    lines, data["foe"] = grid_md("By angle to the focus of expansion (deg; clips where the camera moved 0.2 m or more) "
                                 "and depth", FOE_BINS, "°", g, single, multi, refs)
    md += lines
    # trend test within depth strata: the slope of the paired difference over log2 parallax bins, per stratum
    md += ["### Trend of the difference with parallax at fixed depth", "",
           ("Within each depth stratum, the least-squares slope of the per-bin difference (multi − single) against the "
           "bin index (one step = twice the parallax), bins weighted by their points; scene bootstrap. A model that "
           "triangulates should show a negative slope (the gain grows with parallax)."), "",
           "| depth (m) | bins used | slope per parallax doubling |", "|---|---|---|"]
    depth_bin = bin_index(cols["z"], DEPTH_BINS)
    n_d = len(DEPTH_BINS) - 1
    data["trend"] = []
    for j in range(n_d):
        cell = np.where(sel & (depth_bin == j), par, -1)
        cnt, sa, sb = cell_sums(cols["scene"], cell, len(scenes), len(PARALLAX_BINS) - 1,
                                np.nan_to_num(np.abs(cols[f"e:{single}"])), np.nan_to_num(np.abs(cols[f"e:{multi}"])))
        def slope(c, d):
            ok = c > 0
            if ok.sum() < 2:
                return np.nan
            x, y, w = np.arange(len(c))[ok], d[ok] / c[ok], c[ok]
            xm = (w * x).sum() / w.sum()
            return float((w * (x - xm) * (y - (w * y).sum() / w.sum())).sum() / (w * (x - xm) ** 2).sum())
        est = slope(cnt.sum(0), (sb - sa).sum(0))
        boot = [slope(w @ cnt, w @ (sb - sa)) for w in W]
        lo, hi = np.nanpercentile(boot, [2.5, 97.5])
        data["trend"].append([est, lo, hi])
        md.append(f"| {bin_label(DEPTH_BINS, j)} | {int((cnt.sum(0) > 0).sum())} | {fmt(est, lo, hi, 4, sign=True)} |")
    md.append("")
    write(tag, name, md, data)


# ---- Part C: moving objects against the static-scene prediction ------------------------------------------------

def category(o):
    h = o.get("motion_heading_deg")
    if h is None:
        return None
    h = abs(h)
    return "lead" if h <= 45 else "oncoming" if h >= 135 else "crossing"


def weighted_ols(x, y, w):
    """Slope and intercept of y on x with weights; NaN if x does not vary."""
    sw = w.sum(-1, keepdims=True)
    xm, ym = (w * x).sum(-1, keepdims=True) / sw, (w * y).sum(-1, keepdims=True) / sw
    sxx = (w * (x - xm) ** 2).sum(-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        slope = (w * (x - xm) * (y - ym)).sum(-1) / sxx
    return slope, (ym[..., 0] - slope * xm[..., 0])


def moving_table(tag, cols, clips, scenes, objects, runs, stride, name):
    W = boot_weights(len(scenes))
    md = [f"# Moving objects against the static-scene prediction ({['', '12 Hz', '6 Hz', '', '3 Hz'][stride]} clip)", ""]
    md += header(cols, clips, scenes)
    md += [("Rules fixed before looking at any result: an object moves if its annotated speed is above 0.5 m/s; its points "
           "are the LiDAR returns inside its 3D box (enlarged by 10%) and inside its oracle mask, at least 3; measured = "
           "median over those points of log(pred / LiDAR) after the clip's background LiDAR scale; predicted = median "
           "over the same points of the log ratio a static-scene triangulation of the true rays gives, "
           f"clipped to [{RATIO_CLIP[0]}, {RATIO_CLIP[1]}] (parallel or diverging rays count as {RATIO_CLIP[1]}); no "
           "prediction from context frames less than 0.5 m from the reference camera; the per-frame predictions (exact "
           "triangulation in the epipolar plane) are combined by the median. Direction of motion in the camera frame: "
           "lead (within 45° of the optical axis, away from the camera), oncoming (within 45° of towards it), crossing "
           "(the rest). Slope: OLS of measured on predicted, scene bootstrap. 0 means no linear association with this "
           "predicted bias; 1 is the naive static-scene prediction. `diff` rows use the per-object difference of a "
           "multi-frame run and the first run (the single-frame control), which removes the object's appearance error."), ""]
    objs = [o for o in objects if o.get(f"pred{stride}") is not None and o.get("measured")]
    moving = [o for o in objs if o["speed"] is not None and o["speed"] > MOVING]
    static = [o for o in objs if o["speed"] is not None and o["speed"] <= MOVING]
    data = {"stride": stride, "runs": runs, "groups": {}}

    def group_rows(label, sel):
        rows = []
        for run in runs + [f"diff:{r}" for r in runs[1:]]:
            base = run.split(":", 1)[1] if run.startswith("diff:") else run
            ok = [o for o in sel if o["measured"].get(base) is not None and o["measured"].get(runs[0]) is not None]
            if len(ok) < 3:
                rows.append(f"| {label} | {run} | {len(ok)} | – | – | – |")
                continue
            x = np.array([o[f"pred{stride}"] for o in ok])
            y = np.array([o["measured"][base] - (o["measured"][runs[0]] if run.startswith("diff:") else 0) for o in ok])
            sc = np.array([scenes.index(o["scene"]) for o in ok])
            slope, icpt = weighted_ols(x, y, np.ones_like(x))
            bs, _ = weighted_ols(np.broadcast_to(x, (N_BOOT, len(x))), np.broadcast_to(y, (N_BOOT, len(x))), W[:, sc])
            lo, hi = np.nanpercentile(bs, [2.5, 97.5])
            data["groups"].setdefault(label, {})[run] = {"n": len(ok), "slope": [float(slope), float(lo), float(hi)],
                                                            "intercept": float(icpt), "x": x.tolist(), "y": y.tolist(),
                                                            "scenes": sorted({o["scene"] for o in ok}).__len__()}
            rows.append(f"| {label} | {run} | {len(ok)} | {fmt(slope, lo, hi, 2, sign=True)} | {icpt:+.3f} | "
                        f"{np.median(x):+.3f} / {np.median(y):+.3f} |")
        return rows

    md += ["## Regression of measured on predicted log ratio", "",
           "| objects | run | n | slope [95%] | intercept | median predicted / measured |", "|---|---|---|---|---|---|"]
    for label, sel in [("moving, all", moving)] + [(f"moving, {c}", [o for o in moving if category(o) == c])
                                                     for c in ("lead", "oncoming", "crossing")] + \
            [(f"moving, {cls}", [o for o in moving if o["label"] == cls]) for cls in ("car", "pedestrian")] + \
            [("moving, ego under 5 m/s", [o for o in moving if o["ego_speed"] < 5]),
             ("moving, ego 5 m/s and more", [o for o in moving if o["ego_speed"] >= 5]),
             (f"moving, static parallax ≥ {MIN_STATIC_PAR:g} px", [o for o in moving if o[f"static_par{stride}"] >= MIN_STATIC_PAR])]:
        md += group_rows(label, sel)
    md += ["", "## Measured error by predicted bias (moving objects)", "",
           "| predicted log ratio | n | median predicted | " + " | ".join(f"median measured, {r}" for r in runs) + " |",
           "|---|---|---|" + "---|" * len(runs)]
    pb = bin_index([o[f"pred{stride}"] for o in moving], PRED_BINS)
    data["binned"] = []
    for k in range(len(PRED_BINS) - 1):
        sel = [o for o, b in zip(moving, pb) if b == k]
        if not sel:
            continue
        meds = [np.median([o["measured"][r] for o in sel if o["measured"].get(r) is not None] or [np.nan]) for r in runs]
        data["binned"].append({"bin": k, "n": len(sel), "pred": float(np.median([o[f"pred{stride}"] for o in sel])),
                                   "measured": [float(m) for m in meds]})
        md.append(f"| {bin_label(PRED_BINS, k)} | {len(sel)} | {np.median([o[f'pred{stride}'] for o in sel]):+.3f} | "
                  + " | ".join(f"{m:+.3f}" for m in meds) + " |")
    md += ["", "## Static objects of the same classes and ranges as the reference", "",
           ("Median measured log ratio (and n) of moving and static objects with at least 3 points, by class and range; "
           "zero-motion objects have prediction 0; this static group includes speeds up to 0.5 m/s (its median prediction is "
           f"{np.median([o[f'pred{stride}'] for o in static]) if static else float('nan'):+.4f})."), "",
           "| class / range (m) | " + " | ".join(f"moving: {r} | static: {r}" for r in runs) + " |",
           "|---|" + "---|---|" * len(runs)]
    for cls in ("car", "pedestrian"):
        for lo, hi in ((0, 10), (10, 20), (20, 30), (30, 50)):
            cells = []
            for r in runs:
                for grp in (moving, static):
                    v = [o["measured"][r] for o in grp if o["label"] == cls and lo <= o["range"] < hi
                         and o["measured"].get(r) is not None]
                    if v:
                        selected = [o for o in grp if o["label"] == cls and lo <= o["range"] < hi
                                    and o["measured"].get(r) is not None]
                        sc = np.array([scenes.index(o["scene"]) for o in selected])
                        groups = [np.flatnonzero(sc == s) for s in range(len(scenes))]
                        values = np.array(v)
                        rng = np.random.default_rng(SEED)
                        boot = [np.median(values[idx]) if len(idx) else np.nan
                                for dr in rng.integers(0, len(scenes), (N_BOOT, len(scenes)))
                                for idx in [np.concatenate([groups[s] for s in dr])]]
                        ci = np.nanpercentile(boot, [2.5, 97.5])
                        cells.append(f"{fmt(np.median(v), *ci, sign=True)} ({len(v)})")
                    else:
                        cells.append("– (0)")
            md.append(f"| {cls} / {lo}–{hi} | " + " | ".join(cells) + " |")
    n_all = objects
    md += ["", (f"Objects with an oracle mask: {len(n_all)}; with at least 3 points: "
               f"{sum(o['n_points'] >= 3 for o in n_all)}; moving (speed > {MOVING} m/s) with a prediction: {len(moving)}; "
               f"static with a prediction: {len(static)}; moving without a prediction (no context frame 0.5 m away): "
               f"{sum(1 for o in n_all if o['speed'] and o['speed'] > MOVING and o['n_points'] >= 3 and o.get(f'pred{stride}') is None)}."), ""]
    write(tag, name, md, data)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tag")
    ap.add_argument("table", choices=("depth", "parallax", "moving"))
    ap.add_argument("--runs", nargs="+")
    ap.add_argument("--single")
    ap.add_argument("--multi")
    ap.add_argument("--stride", type=int, default=1)
    ap.add_argument("--reference", nargs="*", default=["dav2_metric", "unidepth_v2"])
    ap.add_argument("--name")
    args = ap.parse_args()
    cols, clips, objects, scenes = load(args.tag)
    if args.table == "depth":
        depth_table(args.tag, cols, clips, scenes, args.runs, args.name or "depth_" + args.runs[0])
    elif args.table == "parallax":
        parallax_table(args.tag, cols, clips, scenes, args.single, args.multi, args.stride, args.reference,
                       args.name or f"parallax_{args.multi}_vs_{args.single}")
    else:
        moving_table(args.tag, cols, clips, scenes, objects, args.runs, args.stride, args.name or f"moving_{'_'.join(args.runs)}")
