"""One LiDAR-free scale per clip from several sources (stream S2, E3), and the scale-accuracy table.
Sources are the per-clip scales that lift.py already wrote for the same model (`lifted/<mask>/<model>/<source>/`):
  ego         ego_motion (dataset ego poses) or ego_motion_can (wheel odometry); none while the car stands still
  mono        mono_depth_focal (or another metric depth source, mono_depth.<name>)
  ground      ground_plane, with its RANSAC inlier share
  size        class_size: class-mean object heights against the masks' heights (exists while the car stands still)
Fusion rules (lift.py scale methods):
  fused_median[_can]    median of the available sources (geometric mean of two)
  fused_weighted[_can]  each source is first divided by its median ratio to the LiDAR scale on train scenes
                        (its bias), then the sources that pass their gate are averaged in log space with
                        weights 1 / (robust variance of the source's log ratio to LiDAR on train scenes). Gates:
                        ground plane only with an inlier share of at least t_ground, ego motion only with an ego
                        speed of at least v_ego. With no source left the ungated median is used.
                        t_ground and v_ego are chosen on train scenes by a grid search that minimises the median
                        absolute log ratio of the fused scale to the LiDAR scale.
  _can: wheel odometry (ego_motion_can) replaces the dataset's ego poses as the ego source, and the ego-speed gate
        uses the wheel speed too. The dataset's ego poses come from LiDAR-map localisation, so only the _can
        variants are LiDAR-free; the others are an odometry upper bound.
  .<name> (for example fused_weighted_can.unidepth_v2): the mono source is mono_depth.<name> instead of
        mono_depth_focal (Depth Anything V2 Metric with the focal correction).
Usage: python geometry/scale_fusion.py fit <model> [...] --split train --params <out.json>
           [--mask-source oracle_gt] [--clips clips.json] [--mono NAME] [--constant-only]
  fit     also writes `constant`: the median LiDAR scale of the train clips (lift.py scale method `constant`)
       python geometry/scale_fusion.py report <model> [...] [--methods ego_motion,...] [--unit scene] [--name scale]
  report  per model and scale method: clips with a scale, median ratio to the LiDAR scale, share within 5% and
          10% with a cluster-bootstrap interval. Writes outputs/eval/<mask_source>/<name>.md
       python geometry/scale_fusion.py choose <model> [...] --split train [--methods ...]
  choose  per model, the method with the most train clips within 10% of the LiDAR scale (no scale = miss):
          prints "<model> <method>" lines, the scores of every method on stderr"""
import argparse
import json
import os
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARAMS_PATH = os.environ.get("FF3D_FUSION_PARAMS")  # no default: fused_weighted needs the file named explicitly
GROUND_GRID = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8)
EGO_GRID = (0.0, 0.5, 1.0, 2.0, 3.0, 5.0)  # m/s


FUSED = ("fused_median", "fused_weighted", "fused_median_can", "fused_weighted_can")
# Scale methods that use neither LiDAR nor the dataset's ego poses (LiDAR-map localisation); the LiDAR-free scale
# of the headline tables is chosen among these (plus mono_depth.<name> and fused_*_can.<name>)
LIDAR_FREE = ("ego_motion_can", "fused_median_can", "fused_weighted_can", "mono_depth_focal", "ground_plane",
              "class_size")


def is_lidar_free(method):
    """Uses neither LiDAR nor the dataset's ego poses (which come from LiDAR-map localisation)."""
    base = method[:-3] if method.endswith("_rc") else method
    return (base in LIDAR_FREE or base in ("native", "mono_depth", "constant") or base.startswith("mono_depth.")
            or (base.startswith("fused_") and uses_can(base)))


def tier(method):
    if method.startswith("lidar"):
        return "LiDAR"
    if method.startswith("constant"):
        return "LiDAR-free (constant calibrated on train)"
    return "LiDAR-free" if is_lidar_free(method) else "odometry upper bound (dataset poses)"


def selection_score(lidar, scales):
    """Train-only ranking on a fixed cohort; unavailable estimates count as misses, never shrink the denominator."""
    valid = [i for i, s in enumerate(lidar) if s is not None and np.isfinite(s) and s > 0]
    logs, hits = [], 0
    for i in valid:
        s = scales[i]
        if s is None or not np.isfinite(s) or s <= 0:
            continue
        ratio = s / lidar[i]
        hits += abs(ratio - 1) <= 0.10
        logs.append(abs(np.log(ratio)))
    return (hits / len(valid) if valid else -np.inf,
            -float(np.median(logs)) if logs else -np.inf, len(valid))


def split_method(method):
    """(fusion rule, mono source) of fused_<rule>[_can][.<name>]."""
    rule, _, name = method.partition(".")
    assert rule in FUSED, method
    return rule, f"mono_depth.{name}" if name else "mono_depth_focal"


def uses_can(method):
    return split_method(method)[0].endswith("_can")


def sources_of(method):
    rule, mono = split_method(method)
    return {"ego": "ego_motion_can" if rule.endswith("_can") else "ego_motion", "mono": mono,
            "ground": "ground_plane", "size": "class_size"}


def can_speed(clip):
    """Mean wheel speed (m/s) over the clip from the CAN bus, or None without CAN data there."""
    from can_odometry import travelled, wheel_series
    from nuscenes_io import frame, nusc
    t0, t1 = (frame(clip["sample_data_tokens"][i])["timestamp"] for i in (0, -1))
    series = wheel_series(clip["scene"], nusc().dataroot)
    d = None if series is None or t1 <= t0 else travelled(*series, t0, t1)
    return None if d is None else d / ((t1 - t0) / 1e6)


def fuse_median(scales):
    v = [s for s in scales.values() if s is not None and s > 0]
    return float(np.exp(np.median(np.log(v)))) if v else None


def fuse_weighted(scales, info, p):
    """scales: {role: scale or None}; info: ground_inlier_share, ego_speed; p: per-role bias and weight, gates."""
    gate = {"ground": (info.get("ground_inlier_share") or 0) >= p["t_ground"],
            "ego": (info.get("ego_speed") or 0) >= p["v_ego"], "mono": True, "size": True}
    num = den = 0.0
    for role, s in scales.items():
        if s is None or s <= 0 or not gate[role] or role not in p["bias"]:
            continue
        num += p["weight"][role] * (np.log(s) - p["bias"][role])
        den += p["weight"][role]
    if den > 0:
        return float(np.exp(num / den))
    return fuse_median(scales)


def clip_records(model, mask_source, clips, method):
    """Per clip: the source scales (by role), the LiDAR scale, gate inputs, scene."""
    from nuscenes_io import OUT, clip_info
    roles = sources_of(method)
    out = []
    for clip in clips:
        # the speed gate of the _can variants must not use the dataset's (LiDAR-localised) ego poses either
        speed = can_speed(clip) if uses_can(method) else clip_info(clip)["ego_speed"]
        rec = dict(clip=clip["clip_id"], scene=clip["scene"], scales={}, ego_speed=speed)
        for role, src in list(roles.items()) + [("lidar", "lidar")]:
            path = f"{OUT}/lifted/{mask_source}/{model}/{src}/{clip['clip_id']}.json"
            r = read_json(path) if os.path.exists(path) else {}
            if role == "lidar":
                rec["lidar"] = r.get("scale")
            else:
                rec["scales"][role] = r.get("scale")
            if role == "ground":
                rec["ground_inlier_share"] = r.get("ground_inlier_share")
        out.append(rec)
    return out


def fit(records):
    """Bias and weight per source, then the gates by grid search (all on the given, train-scene records)."""
    recs = [r for r in records if r["lidar"]]
    p = dict(bias={}, weight={}, n={})
    for role in ("ego", "mono", "ground", "size"):
        lr = np.array([np.log(r["scales"][role] / r["lidar"]) for r in recs if r["scales"].get(role)])
        if len(lr) < 5:
            continue
        p["bias"][role] = float(np.median(lr))
        mad = 1.4826 * np.median(np.abs(lr - np.median(lr)))
        p["weight"][role] = float(1 / max(mad, 1e-3) ** 2)
        p["n"][role] = int(len(lr))
    best = None
    for tg in GROUND_GRID:
        for ve in EGO_GRID:
            q = dict(p, t_ground=tg, v_ego=ve)
            err = [abs(np.log(f / r["lidar"])) for r in recs
                   if (f := fuse_weighted(r["scales"], r, q)) is not None]
            score = (np.median(err), -len(err)) if err else (np.inf, 0)
            if best is None or score < best[0]:
                best = (score, tg, ve)
    p.update(t_ground=best[1], v_ego=best[2], train_median_abs_log=float(best[0][0]), n_clips=len(recs),
             n_scenes=len({r["scene"] for r in recs}))
    return p


def fused_scale(method, model, mask_source, clip, params=None):
    """The fused scale of one clip for lift.py (None when no source has a scale), and its diagnostics."""
    rec = clip_records(model, mask_source, [clip], method)[0]
    if method.startswith("fused_median"):
        return fuse_median(rec["scales"]), dict(fusion_inputs=rec["scales"])
    p = (params or load_params()).get(model, {}).get(method)
    assert p is not None, f"no fitted fusion parameters for {model} {method}: run scale_fusion.py fit"
    return fuse_weighted(rec["scales"], rec, p), dict(fusion_inputs=rec["scales"])


def read_json(path):
    with open(path) as fh:
        return json.load(fh)


def load_params(path=PARAMS_PATH):
    if not path or not os.path.exists(path):
        return {}
    with open(path) as fh:
        return json.load(fh)


if __name__ == "__main__":
    sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval"]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=("fit", "report", "choose"))
    ap.add_argument("models", nargs="+")
    ap.add_argument("--split")
    ap.add_argument("--params", default=PARAMS_PATH)
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--clips")
    ap.add_argument("--methods", help="report: default all sources and fusions (with --mono, also its variants); "
                                      "choose: default the LiDAR-free ones")
    ap.add_argument("--mono", help="a metric depth cache (recon/<name>): fit and report the fused_*.<name> variants")
    ap.add_argument("--constant-only", action="store_true", help="fit: only the constant scale (models without poses)")
    ap.add_argument("--unit", default="scene", choices=("clip", "scene"))
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--name", default="scale_accuracy")
    args = ap.parse_args()
    mono = [f"mono_depth.{args.mono}"] if args.mono else []
    with_mono = (lambda rules: [f"{r}.{args.mono}" for r in rules]) if args.mono else (lambda rules: [])
    if args.methods:
        methods = args.methods.split(",")
    elif args.action == "choose":
        methods = list(LIDAR_FREE) + mono + with_mono(("fused_median_can", "fused_weighted_can"))
    else:
        methods = (["ego_motion", "ego_motion_can", "mono_depth_focal"] + mono + ["ground_plane", "class_size",
                   "ego_or_ground"] + list(FUSED) + with_mono(FUSED) + ["constant"])
    from nuscenes_io import OUT, load_clips
    clips = load_clips(args.clips)
    if args.action == "fit":
        assert args.split and "val" not in args.split, "fusion is fitted on train scenes only"
        assert args.params, "name the output file with --params (or FF3D_FUSION_PARAMS)"
        from fit_center import git_commit
        from nuscenes.utils.splits import create_splits_scenes
        allowed = set(create_splits_scenes()[args.split])
        clips = [c for c in clips if c["scene"] in allowed]
        params = load_params(args.params)
        for model in args.models:
            # `constant` (lift.py): one scale for every clip, the median LiDAR scale of the train clips. It shows how
            # much the per-clip scale is worth in the error budget
            lidar = [read_json(p)["scale"] for c in clips
                     if os.path.exists(p := f"{OUT}/lifted/{args.mask_source}/{model}/lidar/{c['clip_id']}.json")]
            lidar = [s for s in lidar if s]
            params.setdefault(model, {})["constant"] = dict(
                scale=float(np.median(lidar)) if lidar else None, n_clips=len(lidar), split=args.split,
                clips=args.clips or f"{OUT}/clips.json", commit=git_commit())
            rules = [] if args.constant_only else (
                ["fused_weighted", "fused_weighted_can"] + with_mono(("fused_weighted", "fused_weighted_can")))
            params[model].update(
                {m: dict(fit(clip_records(model, args.mask_source, clips, m)), split=args.split,
                         clips=args.clips or f"{OUT}/clips.json", commit=git_commit()) for m in rules})
            print(model, json.dumps(params[model], indent=1), flush=True)
        os.makedirs(os.path.dirname(os.path.abspath(args.params)), exist_ok=True)
        with open(args.params, "w") as fh:
            json.dump(params, fh, indent=1)
    elif args.action == "choose":
        # The LiDAR-free scale used for the headline tables, chosen on train scenes only: the most clips within
        # 10% of the LiDAR scale, a clip without a scale counting as a miss; ties by the median |log ratio|.
        assert args.split and "val" not in args.split, "the scale method is chosen on train scenes only"
        from nuscenes.utils.splits import create_splits_scenes
        allowed = set(create_splits_scenes()[args.split])
        clips = [c for c in clips if c["scene"] in allowed]
        assert all(map(is_lidar_free, methods)), f"not LiDAR-free: {[m for m in methods if not is_lidar_free(m)]}"
        for model in args.models:
            scores = {}
            lidar = [read_json(p).get("scale") if os.path.exists(p) else None for c in clips
                     for p in [f"{OUT}/lifted/{args.mask_source}/{model}/lidar/{c['clip_id']}.json"]]
            for method in methods:
                scales = [read_json(p).get("scale") if os.path.exists(p) else None for c in clips
                          for p in [f"{OUT}/lifted/{args.mask_source}/{model}/{method}/{c['clip_id']}.json"]]
                score = selection_score(lidar, scales)
                if score[2]:
                    scores[method] = score
            assert scores, f"no train LiDAR reference scales for {model}"
            best = max(scores, key=lambda m: scores[m][:2])
            print(model, best, flush=True)
            for m, (share, neg, n) in sorted(scores.items(), key=lambda kv: kv[1][:2], reverse=True):
                print(f"#   {model} {m}: within 10% {share:.3f} of {n} clips, median |log ratio| {-neg:.3f}",
                      file=sys.stderr)
    else:
        from metrics import cluster_bootstrap
        md = [f"# Scale accuracy against the LiDAR-fitted scale, masks = {args.mask_source}, {len(clips)} clips from "
              f"{len({c['scene'] for c in clips})} scenes", "",
              "Ratio = scale / LiDAR-fitted scale of the same clip and model. `clips`: clips where the method gives a "
              "scale (of those with a LiDAR scale). Shares are over those clips; 95% intervals from "
              f"{args.boot} bootstrap resamples of {args.unit}s. `within 10%, all`: over all clips with a LiDAR "
              "scale, a clip without a scale counting as a miss (the criterion of `choose`). Tier: the dataset's ego "
              "poses come from LiDAR-map localisation, so methods that use them are an odometry upper bound, not "
              "LiDAR-free.", "",
              "| model / method | tier | clips | median ratio | within 5% | within 10% | within 10%, all |",
              "|---|---|---|---|---|---|---|"]
        for model in args.models:
            for method in methods:
                ratios, units, n_lidar = [], [], 0
                for clip in clips:
                    paths = [f"{OUT}/lifted/{args.mask_source}/{model}/{m}/{clip['clip_id']}.json" for m in ("lidar", method)]
                    if not all(os.path.exists(p) for p in paths):
                        continue
                    lid, s = (read_json(p)["scale"] for p in paths)
                    if lid is None:
                        continue
                    n_lidar += 1
                    if s is not None:
                        ratios.append(s / lid)
                        units.append(clip["scene" if args.unit == "scene" else "clip_id"])
                if not ratios:
                    continue
                r, units = np.array(ratios), np.array(units)
                deviation = [np.abs(r[units == u] - 1) for u in np.unique(units)]
                cells = []
                for tol in (0.05, 0.10):
                    lo, hi = cluster_bootstrap(deviation, lambda x, t=tol: np.mean(x <= t), args.boot)
                    cells.append(f"{np.mean(np.abs(r - 1) <= tol):.0%} [{lo:.0%}, {hi:.0%}]")
                cells.append(f"{np.sum(np.abs(r - 1) <= 0.10) / n_lidar:.0%}")
                md.append(f"| {model} / {method} | {tier(method)} | {len(r)} of {n_lidar} | {np.median(r):.3f} | "
                          + " | ".join(cells) + " |")
        os.makedirs(f"{OUT}/eval/{args.mask_source}", exist_ok=True)
        with open(f"{OUT}/eval/{args.mask_source}/{args.name}.md", "w") as fh:
            fh.write("\n".join(md) + "\n")
        print("\n".join(md))
