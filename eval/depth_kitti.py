"""Depth of the reference frame against the labelled SemanticKITTI scan: static background, static objects of
the classes that can move (parked cars, standing people), and moving objects, by range.

Reads $FF3D_ROOT/outputs/kitti/clips.json (datasets/make_kitti_clips.py), the cached depth $FF3D_ROOT/outputs/kitti/recon/<run>/<clip_id>.npz,
and the scan of the reference frame projected into camera 2 with the occlusion filter (datasets/kitti_io.py;
cached in $FF3D_ROOT/outputs/kitti/lidar/). Each LiDAR pixel takes the depth of the model pixel it falls on (nearest), with the
model's own resize and crop undone (see model_pixels). Points beyond 80 m are left out everywhere.

Scale, one per clip (`--fits`):
  static        median LiDAR / predicted over the static points (background and static objects); the main fit
  all           the same over every projected point, moving ones included
  background    over the background points only, so neither object group helps set its own scale
  native        no scaling (CUT3R, MASt3R and Depth Anything V2 Metric claim metres)
  ground_plane  no LiDAR: KITTI's camera height of 1.65 m / camera height above the predicted road plane
  ego_motion    no LiDAR: ground-truth camera-2 poses / predicted poses (geometry/lift.py), clips that moved
  <fit>_rc      the fit, then the model's range correction from --depth-params (geometry/depth_calib.py, fitted
                on nuScenes and applied unchanged: a transfer test). Added for every fit when --depth-params is given
Per instance (static objects and moving objects with at least --min-points returns): the median signed relative
error (pred - LiDAR) / LiDAR of its points, its median LiDAR depth, its class group and whether it moves.
Moving and static instances of a group are compared within range bins, weighted to the moving instances' range
mix (eval/kitti_metrics.py). Intervals: block bootstrap over blocks of --block consecutive frames per sequence.

Per clip (fits static and all): the share of the image covered by moving objects (their LiDAR points splatted
with the occlusion filter's footprint, kitti_io.SPLAT_HALF, over the image area), the share of in-image LiDAR
points that move, and the AbsRel of the clip's background points; background error is compared between clips
with and without moving objects within each sequence.

Writes $FF3D_ROOT/outputs/kitti/eval/depth_kitti/<run>.json (all numbers), instances_<run>.csv, clips_<run>.csv
and summary.md.
Usage: FF3D_OUTPUT_SET=kitti python eval/depth_kitti.py vggt vggt_n1 cut3r ... [--fits static all ...] [--clips ...]
           [--depth-params depth_traincal.json]"""
import argparse
import csv
import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "datasets"), os.path.join(HERE, "..", "geometry")]
import kitti_io  # noqa: E402
from kitti_metrics import PointStats, instance_summary, multiplicities, paired_difference, range_matched_gap  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402

RANGE_BINS = ((0, 10), (10, 20), (20, 30), (30, 50), (50, 80))
CATEGORIES = ("background", "static_object", "moving")
# SemanticKITTI labels stop near 50 m (beyond that every point is unlabeled), so the 50-80 m bin exists only
# for all points together, labelled or not; that is what the far-range compression table uses.
ALL_POINTS = "all_points"
FITS = ("static", "all", "background", "native", "ground_plane", "ego_motion")
CAMERA_HEIGHT = 1.65  # m, KITTI's camera height above the road
DUST3R_FAMILY = ("cut3r", "mast3r", "monst3r")  # loaders that resize the long side to 512 and centre-crop to /16
SPEED_BINS = ((0, 1), (1, 5), (5, 10), (10, 40))  # m/s
SHARE_BINS = ((0, 0), (0, 0.01), (0.01, 0.05), (0.05, 1.0))  # share of the image covered by moving objects
CLIP_FITS = ("static", "all")
FRAME_SERIES = {"vggt": ("vggt_n1", "vggt_n2", "vggt_n4", "vggt"), "pi3": ("pi3_n1", "pi3_n2", "pi3_n4", "pi3")}


def scale_tier(fit):
    base = fit.removesuffix("_rc")
    return ("LiDAR" if base in ("static", "all", "background") else
            "odometry upper bound" if base == "ego_motion" else "LiDAR-free")


def bin_name(z):
    for lo, hi in RANGE_BINS:
        if lo <= z < hi:
            return f"{lo}-{hi}"
    return None


def model_pixels(run, shape, size, uv):
    """Model-resolution pixel of every LiDAR pixel, a validity mask, and the camera matrix scale/offset.
    VGGT (`crop` mode keeps the full height of a wide image) and Depth Anything resize the whole image, so the
    two axes scale independently. The DUSt3R-family loaders resize the long side to 512 px (rounding the other)
    and centre-crop both sides down to a multiple of 16: dust3r/utils/image.py load_images."""
    h, w = shape
    W, H = size
    if run.split("_")[0] in DUST3R_FAMILY:
        S = max(W, H)
        W1, H1 = int(round(W * 512 / S)), int(round(H * 512 / S))
        cx, cy = W1 // 2, H1 // 2
        halfw, halfh = ((2 * cx) // 16) * 8, ((2 * cy) // 16) * 8
        assert (w, h) == (2 * halfw, 2 * halfh), f"{run}: depth {w}x{h}, loader rule gives {2 * halfw}x{2 * halfh}"
        sx, sy, x0, y0 = W1 / W, H1 / H, cx - halfw, cy - halfh
    else:
        sx, sy, x0, y0 = w / W, h / H, 0, 0
    x = (uv[:, 0] + 0.5) * sx - 0.5 - x0
    y = (uv[:, 1] + 0.5) * sy - 0.5 - y0
    xi, yi = np.round(x).astype(int), np.round(y).astype(int)
    ok = (xi >= 0) & (xi < w) & (yi >= 0) & (yi < h)
    return np.clip(xi, 0, w - 1), np.clip(yi, 0, h - 1), ok, (sx, sy, x0, y0)


def lidar(clip):
    """Cached projected scan of the reference frame: uv, z, semantic id, instance id."""
    path = f"{OUT}/lidar/{clip['clip_id']}.npz"
    if not os.path.exists(path):
        uv, xyz, sem, inst = kitti_io.lidar_in_camera(clip["sample_data_tokens"][clip["ref_index"]])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        np.savez_compressed(path, uv=uv.astype(np.float32), z=xyz[:, 2].astype(np.float32), sem=sem, inst=inst)
    d = np.load(path)
    return d["uv"], d["z"].astype(float), d["sem"], d["inst"]


def share_bin(a):
    for lo, hi in SHARE_BINS:
        if (a == 0 if hi == 0 else lo < a <= hi):
            return "0" if hi == 0 else f"{100 * lo:g}-{100 * hi:g}%"
    return None


def moving_cover(uv, z, sem, size):
    """Share of the image covered by moving objects and share of in-image LiDAR points (< 80 m) that move."""
    from scipy.ndimage import binary_dilation
    W, H = size
    keep = z < 80
    mov = keep & (sem >= 252)
    mask = np.zeros((H, W), bool)
    u, v = np.round(uv[mov]).astype(int).T
    mask[np.clip(v, 0, H - 1), np.clip(u, 0, W - 1)] = True
    hx, hy = kitti_io.SPLAT_HALF
    if mask.any():
        mask = binary_dilation(mask, np.ones((2 * hy + 1, 2 * hx + 1), bool))
    return float(mask.mean()), float(mov.sum() / max(keep.sum(), 1))


def clip_speed(clip):
    """Ego speed over the clip (m/s) from the ground-truth poses."""
    f0, f1 = (kitti_io.frame(clip["sample_data_tokens"][i]) for i in (0, clip["ref_index"]))
    dt = f1["timestamp"] - f0["timestamp"]
    return float(np.linalg.norm(f1["T_world_cam"][:3, 3] - f0["T_world_cam"][:3, 3]) / dt) if dt > 0 else 0.0


def fit_scale(fit, run, rec, z, pred, cat, clip, cam_scale):
    from lift import ego_motion_scale, ground_plane_height
    if fit in ("static", "all", "background"):
        use = {"static": (cat == "background") | (cat == "static_object"), "all": np.ones(len(z), bool),
               "background": cat == "background"}[fit]
        return float(np.median(z[use] / pred[use])) if use.sum() >= 100 else None
    if fit == "native":
        return 1.0
    if fit == "ground_plane":
        K = kitti_io.frame(clip["sample_data_tokens"][clip["ref_index"]])["K"]
        sx, sy, x0, y0 = cam_scale
        Km = np.array([[K[0, 0] * sx, 0, (K[0, 2] + 0.5) * sx - 0.5 - x0],
                       [0, K[1, 1] * sy, (K[1, 2] + 0.5) * sy - 0.5 - y0], [0, 0, 1]])
        height, _ = ground_plane_height(rec["depth"], Km, np.zeros(rec["depth"].shape, bool))
        return None if height is None else CAMERA_HEIGHT / height
    if fit == "ego_motion":
        if "cam_to_world" not in rec:
            return None
        true = np.stack([kitti_io.frame(t)["T_world_cam"] for t in clip["sample_data_tokens"]])
        return ego_motion_scale(rec["cam_to_world"], true, clip["ref_index"])[0]
    raise ValueError(fit)


def curve_for(run, path):
    """The run's range-correction curve from a depth_calib.py parameter file (vggt_n4 uses vggt's)."""
    from depth_calib import load_curve
    curve = load_curve(run, path) or load_curve(run.split("_n")[0], path)
    assert curve is not None, f"{path} has no curve for {run}"
    return curve


def evaluate(run, clips, fits, min_points, block, depth_params=None):
    points = {(f, c, b): PointStats() for f in fits for c in CATEGORIES + (ALL_POINTS,) for b in ["0-80"] + [bin_name(lo) for lo, _ in RANGE_BINS]}
    rows, scales, missing, clip_rows = [], {f: [] for f in fits}, 0, []
    if any(f.endswith("_rc") for f in fits):
        from depth_calib import correct
        curve = curve_for(run, depth_params)
    for clip in clips:
        path = f"{OUT}/recon/{run}/{clip['clip_id']}.npz"
        if not os.path.exists(path):
            missing += 1
            continue
        rec = dict(np.load(path))
        ref = int(clip["sample_data_tokens"][clip["ref_index"]].split("/")[1])
        blk = f"{clip['scene']}:{ref // block}"
        uv, z, sem, inst = lidar(clip)
        size = kitti_io.frame(clip["sample_data_tokens"][clip["ref_index"]])["size"]
        area, point_share = moving_cover(uv, z, sem, size)
        xi, yi, ok, cam_scale = model_pixels(run, rec["depth"].shape, size, uv)
        pred = rec["depth"][yi, xi].astype(float)
        ok &= np.isfinite(pred) & (pred > 0) & (z < 80)
        z, pred, sem, inst = z[ok], pred[ok], sem[ok], inst[ok]
        cat = kitti_io.category(sem)
        speed = clip_speed(clip)
        base_scale = {}
        for fit in fits:
            base = fit[:-3] if fit.endswith("_rc") else fit
            if base not in base_scale:
                base_scale[base] = fit_scale(base, run, rec, z, pred, cat, clip, cam_scale)
            s = base_scale[base]
            scales[fit].append(dict(clip_id=clip["clip_id"], scale=s))
            if s is None or not np.isfinite(s) or s <= 0:
                continue
            p = pred * s if base == fit else correct(pred * s, curve)
            if fit in CLIP_FITS:
                bg = cat == "background"
                clip_rows.append(dict(fit=fit, clip_id=clip["clip_id"], block=blk, seq=clip["scene"], ref=ref,
                                      moving_area=area, moving_point_share=point_share, share_bin=share_bin(area),
                                      n_background=int(bg.sum()), ego_speed=speed,
                                      background_abs_rel=float(np.mean(np.abs(p[bg] - z[bg]) / z[bg])) if bg.sum() >= 100 else None))
            for c in CATEGORIES + (ALL_POINTS,):
                m = cat == c if c != ALL_POINTS else np.ones(len(z), bool)
                points[(fit, c, "0-80")].add(blk, p[m], z[m])
                for lo, hi in RANGE_BINS:
                    mb = m & (z >= lo) & (z < hi)
                    points[(fit, c, f"{lo}-{hi}")].add(blk, p[mb], z[mb])
            obj = ((cat == "static_object") | (cat == "moving")) & (inst > 0)
            for sid, iid in set(zip(sem[obj].tolist(), inst[obj].tolist())):
                m = (sem == sid) & (inst == iid)
                if m.sum() < min_points:
                    continue
                zr = float(np.median(z[m]))
                err = float(np.median((p[m] - z[m]) / z[m]))
                base = int(kitti_io.base_class(np.array([sid]))[0])
                rows.append(dict(fit=fit, clip_id=clip["clip_id"], block=blk, seq=clip["scene"], ref=ref, semantic=sid,
                                 instance=iid, group=kitti_io.GROUP[base], moving=sid >= 252, n_points=int(m.sum()),
                                 range=zr, range_bin=bin_name(zr), signed_err=err, abs_err=abs(err), ego_speed=speed))
    return points, rows, scales, missing, clip_rows


def fmt(s, key, pct=False):
    if not s.get("n"):
        return "–"
    v, (lo, hi) = s[key], s[key + "_ci"]
    return f"{v:.1%} [{lo:.1%}, {hi:.1%}]" if pct else f"{v:.3f} [{lo:.3f}, {hi:.3f}]"


def fmt_i(s):
    if not s.get("n"):
        return "–"
    return f"{s['value']:.1%} [{s['ci'][0]:.1%}, {s['ci'][1]:.1%}] (n={s['n']})"


def fmt_gap(g):
    if not np.isfinite(g["value"]):
        return "–"
    return f"{g['value']:+.1%} [{g['ci'][0]:+.1%}, {g['ci'][1]:+.1%}]"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--fits", nargs="+", default=list(FITS))
    ap.add_argument("--clips")
    ap.add_argument("--min-points", type=int, default=10)
    ap.add_argument("--block", type=int, default=100, help="frames per bootstrap block")
    ap.add_argument("--n-boot", type=int, default=1000)
    ap.add_argument("--out", default=f"{OUT}/eval/depth_kitti")
    ap.add_argument("--depth-params", help="depth_calib.py parameter file: adds a <fit>_rc for every fit")
    args = ap.parse_args()
    if args.depth_params:
        args.fits += [f + "_rc" for f in args.fits if not f.endswith("_rc")]
    clips = load_clips(args.clips)
    keys = sorted({f"{c['scene']}:{int(c['sample_data_tokens'][c['ref_index']].split('/')[1]) // args.block}" for c in clips})
    M = multiplicities(len(keys), args.n_boot)
    os.makedirs(args.out, exist_ok=True)
    with open(f"{args.out}/manifest.json", "w") as fh:
        json.dump(dict(started_utc=datetime.now(timezone.utc).isoformat(), command=sys.argv,
                       commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
                       git_status=subprocess.check_output(["git", "status", "--porcelain"], text=True),
                       seed=0, configuration=vars(args), clip_ids=[c["clip_id"] for c in clips],
                       clips_content_sha256=hashlib.sha256(json.dumps(clips, sort_keys=True).encode()).hexdigest(),
                       depth_params_sha256=(hashlib.sha256(open(args.depth_params, "rb").read()).hexdigest()
                                            if args.depth_params else None),
                       dependencies={d.metadata["Name"]: d.version for d in importlib.metadata.distributions()}), fh, indent=2)
    results, gaps = {}, {}
    for run in args.runs:
        points, rows, scales, missing, clip_rows = evaluate(run, clips, args.fits, args.min_points, args.block, args.depth_params)
        res = dict(run=run, clips=len(clips), missing=missing, depth_params=args.depth_params, blocks=len(keys), points={}, instances={}, gaps={},
                   scales={f: dict(n=sum(x["scale"] is not None for x in v), failed=sum(x["scale"] is None for x in v))
                           for f, v in scales.items()})
        for (fit, c, b), st in points.items():
            res["points"][f"{fit}/{c}/{b}"] = st.summary(keys, M)
        res["correction_effects"] = {
            f"{fit[:-3]}/{c}/{b}": st.abs_rel_difference(points[(fit[:-3], c, b)], keys, M)
            for (fit, c, b), st in points.items() if fit.endswith("_rc") and fit[:-3] in args.fits}
        with open(f"{args.out}/instances_{run}.csv", "w", newline="") as fh:
            if rows:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
        with open(f"{args.out}/clips_{run}.csv", "w", newline="") as fh:
            if clip_rows:
                w = csv.DictWriter(fh, fieldnames=list(clip_rows[0]))
                w.writeheader()
                w.writerows(clip_rows)
        gaps[run] = {}
        for fit in [f for f in CLIP_FITS if f in args.fits]:
            C = [r for r in clip_rows if r["fit"] == fit and r["background_abs_rel"] is not None]
            for lo, hi in SHARE_BINS:
                b = share_bin(hi if hi else 0)
                S = [r for r in C if r["share_bin"] == b]
                res["instances"][f"clips/{fit}/background_abs_rel/{b}"] = instance_summary(
                    [r["background_abs_rel"] for r in S], [r["block"] for r in S], keys, M)
                if hi:
                    S = [r for r in C if r["share_bin"] in ("0", b)]
                    g = range_matched_gap([r["background_abs_rel"] for r in S], [r["share_bin"] == b for r in S],
                                          [r["seq"] for r in S], [r["block"] for r in S], keys, M)
                    gaps[run][f"clips/{fit}/{b}"] = g
                    res["gaps"][f"clips/{fit}/{b}"] = {k: v for k, v in g.items() if not k.startswith("_")}
            S = [r for r in C if r["share_bin"] in ("0", "1-5%", "5-100%")]
            g = range_matched_gap([r["background_abs_rel"] for r in S], [r["share_bin"] != "0" for r in S],
                                  [r["seq"] for r in S], [r["block"] for r in S], keys, M)
            gaps[run][f"clips/{fit}/>1%"] = g
            res["gaps"][f"clips/{fit}/>1%"] = {k: v for k, v in g.items() if not k.startswith("_")}
        for fit in args.fits:
            R = [r for r in rows if r["fit"] == fit and r["range_bin"]]
            for group in sorted({r["group"] for r in R}) + ["all"]:
                G = [r for r in R if group in ("all", r["group"])]
                if not G:
                    continue
                for moving in (False, True):
                    for b in ["0-80"] + [bin_name(lo) for lo, _ in RANGE_BINS]:
                        S = [r for r in G if r["moving"] == moving and b in ("0-80", r["range_bin"])]
                        k = f"{fit}/{group}/{'moving' if moving else 'static'}/{b}"
                        res["instances"][k + "/abs"] = instance_summary([r["abs_err"] for r in S], [r["block"] for r in S], keys, M)
                        res["instances"][k + "/signed"] = instance_summary([r["signed_err"] for r in S], [r["block"] for r in S], keys, M, stat="median")
                # "all" compares within class group and range bin, so the class mix (moving people and cyclists,
                # static parked cars) does not enter the gap
                strata = [f"{r['group']}|{r['range_bin']}" for r in G]
                for what in ("abs_err", "signed_err"):
                    g = range_matched_gap([r[what] for r in G], [r["moving"] for r in G], strata,
                                          [r["block"] for r in G], keys, M)
                    gaps[run][f"{fit}/{group}/{what}"] = g
                    res["gaps"][f"{fit}/{group}/{what}"] = {k: v for k, v in g.items() if not k.startswith("_")}
                for lo, hi in SPEED_BINS:
                    S = [r for r in G if lo <= r["ego_speed"] < hi]
                    if S:
                        g = range_matched_gap([r["abs_err"] for r in S], [r["moving"] for r in S],
                                              [f"{r['group']}|{r['range_bin']}" for r in S],
                                              [r["block"] for r in S], keys, M)
                        res["gaps"][f"{fit}/{group}/abs_err/speed_{lo}-{hi}"] = {k: v for k, v in g.items() if not k.startswith("_")}
        results[run] = res
        with open(f"{args.out}/{run}.json", "w") as fh:
            json.dump(res, fh, indent=1)
        print(run, "done:", len(clips) - missing, "clips,", len(rows), "instance rows", flush=True)

    md = [f"# KITTI depth: static background, static objects, moving objects ({len(clips)} reference frames, "
          f"sequences {', '.join(sorted({c['scene'] for c in clips}))})", "",
          f"Intervals: 95% block bootstrap over {len(keys)} blocks of {args.block} consecutive frames, {args.n_boot} resamples. "
          "Points beyond 80 m are left out. `ratio` is the median of predicted / LiDAR depth."
          + (f" `_rc` fits: range correction from {args.depth_params}, applied unchanged." if args.depth_params else ""), "",
          "Scale tiers: `static`, `all`, `background` = **LiDAR**; `ego_motion` = **odometry upper bound** "
          "(dataset poses); `ground_plane`, `native` = **LiDAR-free**. Native arbitrary-unit models have no "
          "metric-scale claim. `_rc` retains its base scale tier and uses LiDAR-fitted traincal parameters.", ""]
    fit0 = "static" if "static" in args.fits else args.fits[0]
    if args.depth_params:
        md += ["## Frozen nuScenes traincal range correction: KITTI background AbsRel", "",
               "Difference is corrected minus original, paired on the same points and bootstrap blocks. "
               "Parameters are applied unchanged after the stated scale fit; no KITTI fitting or selection.", "",
               "| run | fit | scale tier | clips | points | original AbsRel | corrected AbsRel | change (pp) |",
               "|---|---|---|---|---|---|---|---|"]
        for run, res in results.items():
            for fit in args.fits:
                key = f"{fit}/background/0-80"
                effect = res["correction_effects"].get(key, {})
                if effect.get("n"):
                    md.append(f"| {run} | {fit} | {scale_tier(fit)} | {res['scales'][fit]['n']} | {effect['n']} | "
                              f"{fmt(res['points'][key], 'abs_rel')} | "
                              f"{fmt(res['points'][f'{fit}_rc/background/0-80'], 'abs_rel')} | {fmt_gap(effect)} |")
        md.append("")
    for fit in args.fits:
        md += [f"## Scale fit `{fit}`: AbsRel by category (all ranges; tier: {scale_tier(fit)})", "",
               "| run | clips scaled | background | static objects | moving objects | background ratio | static obj. ratio | moving ratio |",
               "|---|---|---|---|---|---|---|---|"]
        for run, res in results.items():
            p = res["points"]
            md.append(f"| {run} | {res['scales'][fit]['n']} | " + " | ".join(fmt(p[f'{fit}/{c}/0-80'], 'abs_rel') for c in CATEGORIES)
                      + " | " + " | ".join(fmt(p[f'{fit}/{c}/0-80'], 'median_ratio') for c in CATEGORIES) + " |")
        md.append("")
    for run, res in results.items():
        p = res["points"]
        md += [f"## {run}, fit `{fit0}`: by category and range (tier: {scale_tier(fit0)})", "",
               "| category | range (m) | points | AbsRel | δ<1.25 | ratio |", "|---|---|---|---|---|---|"]
        for c in CATEGORIES + (ALL_POINTS,):
            for b in ["0-80"] + [bin_name(lo) for lo, _ in RANGE_BINS]:
                s = p[f"{fit0}/{c}/{b}"]
                if s.get("n"):
                    md.append(f"| {c} | {b} | {s['n']} | {fmt(s, 'abs_rel')} | {fmt(s, 'delta1', True)} | {fmt(s, 'median_ratio')} |")
        md.append("")
    md += [f"## Per instance, fit `{fit0}`: mean absolute relative error, moving vs static, by range (tier: {scale_tier(fit0)})", "",
           "Per instance: |median over its points of (pred − LiDAR) / LiDAR|; cells are means over instances. Gap: moving − "
           "static, compared within range bins (and class groups for `all`) and weighted to the moving instances' mix.", ""]
    for run, res in results.items():
        instance_stats = res["instances"]
        md += [f"### {run}", "", "| group | motion | " + " | ".join(["0-80"] + [bin_name(lo) for lo, _ in RANGE_BINS]) + " | range-matched gap |",
               "|---|---|" + "---|" * (len(RANGE_BINS) + 2)]
        for group in ("car", "person", "two-wheeler", "large-vehicle", "all"):
            for mv in ("static", "moving"):
                cells = [instance_stats.get(f"{fit0}/{group}/{mv}/{b}/abs", {}) for b in ["0-80"] + [bin_name(lo) for lo, _ in RANGE_BINS]]
                if not cells[0].get("n"):
                    continue
                gap = res["gaps"].get(f"{fit0}/{group}/abs_err", {}) if mv == "moving" else {}
                md.append(f"| {group} | {mv} | " + " | ".join(fmt_i(c) for c in cells) + " | "
                          + (fmt_gap(gap) if gap else "") + " |")
        md.append("")
    md += [f"## Range-matched gap (moving − static) in instance error, fit `{fit0}` (tier: {scale_tier(fit0)})", "",
           "| run | car abs | car signed | person abs | person signed | all abs | all signed |", "|---|---|---|---|---|---|---|"]
    for run, res in results.items():
        G = res["gaps"]
        md.append(f"| {run} | " + " | ".join(fmt_gap(G.get(f"{fit0}/{g}/{w}", dict(value=float("nan"))))
                                           for g in ("car", "person", "all") for w in ("abs_err", "signed_err")) + " |")
    md.append("")
    for base, series in FRAME_SERIES.items():
        vg = [r for r in series if r in gaps]
        if len(vg) < 2 or base not in gaps:
            continue
        md += [f"## {base} input frames: gap in mean absolute error, paired with 8 frames on the same blocks (tier: {scale_tier(fit0)})", "",
               "| frames | gap (all groups) | gap − gap with 8 frames | car gap | car gap − gap with 8 frames | person gap |",
               "|---|---|---|---|---|---|"]
        for r in vg:
            g, gc = gaps[r][f"{fit0}/all/abs_err"], gaps[r].get(f"{fit0}/car/abs_err")
            d = paired_difference(g, gaps[base][f"{fit0}/all/abs_err"]) if r != base else None
            dc = (paired_difference(gc, gaps[base][f"{fit0}/car/abs_err"])
                  if gc and r != base and f"{fit0}/car/abs_err" in gaps[base] else None)
            md.append(f"| {r.split('_n')[-1] if '_n' in r else 8} | {fmt_gap(g)} | {fmt_gap(d) if d else '–'} | "
                      f"{fmt_gap(gc) if gc else '–'} | {fmt_gap(dc) if dc else '–'} | "
                      f"{fmt_gap(gaps[r].get(f'{fit0}/person/abs_err', dict(value=float('nan'))))} |")
        md.append("")
    if "dav2_metric" in gaps:
        md += [f"## Gap minus the single-image Depth Anything V2 gap, paired on the same blocks (fit `{fit0}`, tier: {scale_tier(fit0)})", "",
               "A single-image model supplies a comparison without multi-view inconsistency. Its errors also "
               "depend on appearance, pose and training data; subtracting its gap is descriptive and does not "
               "identify a causal motion effect.", "", "| run | car | person | two-wheeler | all |", "|---|---|---|---|---|"]
        for r in gaps:
            if r == "dav2_metric":
                continue
            cells = []
            for grp in ("car", "person", "two-wheeler", "all"):
                k = f"{fit0}/{grp}/abs_err"
                cells.append(fmt_gap(paired_difference(gaps[r][k], gaps["dav2_metric"][k]))
                             if k in gaps[r] and k in gaps["dav2_metric"] else "–")
            md.append(f"| {r} | " + " | ".join(cells) + " |")
        md.append("")
    for fit in [f for f in CLIP_FITS if f in args.fits]:
        bins = [share_bin(hi if hi else 0) for _, hi in SHARE_BINS]
        md += [f"## Does a moving object degrade the rest of the scene? Per-clip background AbsRel by the image share "
               f"covered by moving objects (fit `{fit}`, tier: {scale_tier(fit)})", "",
               "Coverage is a sparse-LiDAR proxy: visible moving returns below 80 m splatted over 5×9 image pixels. "
               "It is not a dense segmentation area; unlabelled or unsampled moving regions are absent.", "",
               "Cells: mean over clips of the clip's background AbsRel (n clips). Differences: clips with moving objects "
               "minus clips without, compared within each sequence and weighted to the first group's sequence mix; "
               "the last column subtracts the same difference for the single-image Depth Anything V2 (paired).", "",
               "| run | " + " | ".join(f"share {b}" for b in bins) + " | " + " | ".join(f"{b} − 0" for b in bins[1:])
               + " | >1% − 0 | >1% − 0, minus DAv2 |", "|---|" + "---|" * (2 * len(bins) + 1)]
        for run, res in results.items():
            cells = [fmt_i(res["instances"][f"clips/{fit}/background_abs_rel/{b}"]) for b in bins]
            cells += [fmt_gap(res["gaps"][f"clips/{fit}/{b}"]) for b in bins[1:] + [">1%"]]
            dv = (paired_difference(gaps[run][f"clips/{fit}/>1%"], gaps["dav2_metric"][f"clips/{fit}/>1%"])
                  if "dav2_metric" in gaps and run != "dav2_metric" else None)
            md.append(f"| {run} | " + " | ".join(cells) + f" | {fmt_gap(dv) if dv else '–'} |")
        md.append("")
    md += [f"## Gap by ego speed (all groups, fit `{fit0}`, tier: {scale_tier(fit0)})", "",
           "| run | " + " | ".join(f"{lo}-{hi} m/s" for lo, hi in SPEED_BINS) + " |", "|---|" + "---|" * len(SPEED_BINS)]
    for run, res in results.items():
        cells = []
        for lo, hi in SPEED_BINS:
            g = res["gaps"].get(f"{fit0}/all/abs_err/speed_{lo}-{hi}")
            cells.append(f"{fmt_gap(g)} (m={g['n_moving']}, s={g['n_static']})" if g else "–")
        md.append(f"| {run} | " + " | ".join(cells) + " |")
    md.append("")
    md += ["## Static background only: median predicted / LiDAR by range (same bins as the nuScenes depth table)", "",
           "With the `static` or `background` fit the ratio is near 1 overall by construction; compression shows as a "
           "fall from near to far bins.", "",
           "| run | fit | scale tier | " + " | ".join(bin_name(lo) for lo, _ in RANGE_BINS[:4]) + " |", "|---|---|---|" + "---|" * 4]
    for run, res in results.items():
        for fit in [f + rc for f in ("static", "background", "native", "ego_motion", "ground_plane") for rc in ("", "_rc")
                    if f + rc in args.fits]:
            md.append(f"| {run} | {fit} | {scale_tier(fit)} | " + " | ".join(fmt(res["points"][f"{fit}/background/{bin_name(lo)}"], "median_ratio")
                                                    for lo, _ in RANGE_BINS[:4]) + " |")
    md.append("")
    md += ["## Ratio by range over all points, labelled or not (far-range compression), per fit", "",
           "| run | fit | scale tier | " + " | ".join(bin_name(lo) for lo, _ in RANGE_BINS) + " |", "|---|---|---|" + "---|" * len(RANGE_BINS)]
    for run, res in results.items():
        for fit in args.fits:
            md.append(f"| {run} | {fit} | {scale_tier(fit)} | " + " | ".join(fmt(res["points"][f"{fit}/{ALL_POINTS}/{bin_name(lo)}"], "median_ratio")
                                                    for lo, _ in RANGE_BINS) + " |")
    md.append("")
    with open(f"{args.out}/summary.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
