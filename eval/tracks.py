"""Score centres fused along tracks against the single-frame centres they came from (experiment E5).

Uses the scorer of eval/localization.py unchanged (its evaluate(): BEV centre error against the box centre at
that reference frame, recall at 0.5 / 1 / 2 / 4 m; oracle masks know their box). Adds what fusion needs:
by class, static / moving (ground-truth box speed above 0.5 m/s), range bin and number of observations of the
object so far (`n_obs` from geometry/track_fusion.py, this frame included: 1 means nothing earlier, so the
causal estimate equals the single frame), each with paired differences against the single-frame centre on
the same objects. Intervals: scene bootstrap. `kfs` (smoothed) uses later frames too: an offline number.
Fused runs are <model>/<scale>+<method>; the input run itself is "single".
Usage: python eval/tracks.py <mask_source> <model>/<scale> [...] [--keys center_prior ...]
           [--methods kf kfs debias kfb kfbs clipscale kfc kfcs lastk median] [--split val|mini_val|...] [--name tracks]
           [--boot 1000] [--figures]
--source-root: the single-frame runs live in another output set (S1, S2, S10); the fused ones in this one.
Writes outputs/eval/<mask_source>/<name>.md, rows/<name>/<run>__<key>__<method>.csv and with --figures
<name>_err_vs_nobs.png and <name>_track_<model>_<scale>.png."""
import argparse
import csv
import json
import os
import subprocess
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval"]
import localization  # noqa: E402
from localization import MOVING, RANGE_BINS, context, evaluate, finite_median  # noqa: E402
from nuscenes_io import OUT, frame, load_clips, nusc  # noqa: E402
from track_stats import bootstrap_values, interval, scene_draws  # noqa: E402

LABELS = ("car", "pedestrian")
NOBS_BINS = (("1", 1, 1), ("2", 2, 2), ("3–4", 3, 4), ("5+", 5, 10 ** 6))
NAMES = {"single": "single frame", "kf": "Kalman, causal", "kfs": "Kalman, smoothed (offline)",
         "debias": "single frame, debiased", "kfb": "Kalman + bias state, causal",
         "kfbs": "Kalman + bias state, smoothed (offline)", "clipscale": "single frame, clip range correction",
         "kfc": "Kalman + clip correction, causal", "kfcs": "Kalman + clip correction, smoothed (offline)",
         "lastk": "mean of last k", "median": "static median"}
COLORS = {"single": "#555555", "kf": "#1f77b4", "kfs": "#2ca02c", "debias": "#8c564b", "kfb": "#d62728",
          "kfbs": "#e377c2", "clipscale": "#17becf", "kfc": "#bcbd22", "kfcs": "#7f7f7f", "lastk": "#ff7f0e",
          "median": "#9467bd"}


SOURCE_ROOT = None  # output set folder with the single-frame runs (--source-root); None: the current set


def root(fused):
    return OUT if fused or not SOURCE_ROOT else SOURCE_ROOT


def score(run, key, mask_source, clips, ctx, fused):
    """evaluate() of eval/localization.py on a run in this output set or, single frame, in the source set."""
    localization.OUT = root(fused)
    try:
        return evaluate(run, key, mask_source, clips, ctx)[0]
    finally:
        localization.OUT = OUT


def attach(rows, mask_source, run, clips, fused=True, key="center_prior", association=None):
    """Add n_obs and track_len (0 for objects not lifted) to evaluate() rows, by clip and box token."""
    info = {}
    for clip in clips:
        with open(f"{root(fused)}/lifted/{mask_source}/{run}/{clip['clip_id']}.json") as fh:
            for o in json.load(fh)["objects"]:
                if key not in o or not np.isfinite(o[key]).all():
                    continue
                meta = o.get("fusion_by_key", {}).get(key, o)
                token = str(o["track_id"]) if association is not None else o.get("gt_ann_token")
                info[clip["clip_id"], token] = (meta.get("n_obs", 1), meta.get("track_len", 1),
                                               o.get("track", token), meta.get("fused", False))
    for r in rows:
        token = association.get(r["clip"], {}).get(r["ann_token"]) if association is not None else r["ann_token"]
        if token is not None and association is not None:
            token = str(token)
        r["n_obs"], r["track_len"], r["track"], r["fused"] = info.get((r["clip"], token), (0, 0, None, False))
    return rows


def boot(rows, field, stat, args, order, pair=None):
    """Point value and scene-bootstrap interval; with `pair`, the paired difference stat(rows) - stat(pair)."""
    if not rows:
        return np.nan, (np.nan, np.nan)
    if not hasattr(args, "_draws"):
        args._draws = scene_draws(len(order), args.boot, args.seed)
    indices = {s: i for i, s in enumerate(order)}
    sc = [indices[r["scene"]] for r in rows]
    values = np.array([float(r[field]) for r in rows])
    med = stat is finite_median
    scale = 1. if med else 100.
    samples = scale * bootstrap_values(values, sc, args._draws, median=med)
    value = stat(values)
    if pair is not None:
        assert [(r["clip"], r["ann_token"]) for r in rows] == [(r["clip"], r["ann_token"]) for r in pair]
        other = np.array([float(r[field]) for r in pair])
        if med:
            common = np.isfinite(values) & np.isfinite(other)
            values, other = values[common], other[common]
            sc = np.asarray(sc)[common]
            samples = bootstrap_values(values, sc, args._draws, median=True)
            value = stat(values)
        samples -= scale * bootstrap_values(other, sc, args._draws, median=med)
        value -= stat(other)
    return value, interval(samples)


def scale_tier(run):
    model, scale = run.split("/", 1)
    if model == "lidar_oracle" or scale.startswith("lidar"):
        return "LiDAR"
    if scale.startswith(("ego_motion", "ego_or_ground", "fused_")) and "_can" not in scale:
        return "odometry upper bound"
    return "LiDAR-free"


def method_tier(run, method):
    tier = scale_tier(run)
    return tier if method == "single" or tier == "LiDAR" else "odometry upper bound"


def summary(rows, pair, args, order):
    out = dict(n=len(rows), n_lifted=int(sum(np.isfinite(r["err"]) for r in rows)),
               n_scenes=len({r["scene"] for r in rows}),
               n_tracks=len({(r["scene"], r["track"]) for r in rows if r["track"] is not None}))
    out["n_error_pairs"] = int(sum(np.isfinite(r["err"]) and np.isfinite(q["err"]) for r, q in zip(rows, pair)))
    for tau in (0.5, 1., 2., 4.):
        name = f"r@{tau:g}"
        out[name], out[name + "_ci"] = boot(rows, f"hit@{tau:g}", recall, args, order)
    out["median"], out["median_ci"] = boot(rows, "err", finite_median, args, order)
    out["delta_r@2"], out["delta_r@2_ci"] = boot(rows, "hit@2", recall, args, order, pair)
    out["delta_median"], out["delta_median_ci"] = boot(rows, "err", finite_median, args, order, pair)
    return out


def recall(a):
    return 100 * np.mean(a) if len(a) else np.nan


def fmt(v, ci, pct=False, sign=False):
    if not np.isfinite(v):
        return "–"
    f = (lambda x: f"{x:+.0f}" if sign else f"{x:.0f}") if pct else (lambda x: f"{x:+.2f}" if sign else f"{x:.2f}")
    return f"{f(v)} [{f(ci[0])}, {f(ci[1])}]"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mask_source")
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--keys", nargs="+", default=["center_prior"])
    ap.add_argument("--methods", nargs="+",
                    default=["kf", "kfs", "debias", "kfb", "kfbs", "clipscale", "kfc", "kfcs", "lastk", "median"])
    ap.add_argument("--split", help="score only the scenes of this official split (val, mini_val, ...)")
    ap.add_argument("--name", default="tracks")
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=0, help="scene bootstrap seed")
    ap.add_argument("--tracker", default="", help="tracker suffix used by track_fusion.py, for example s3")
    ap.add_argument("--association-map", help="evaluation-only {clip_id: {GT annotation token: local track_id}}")
    ap.add_argument("--figures", action="store_true")
    ap.add_argument("--source-root", help="output set folder with the single-frame runs (default: the current set)")
    args = ap.parse_args()
    global SOURCE_ROOT
    SOURCE_ROOT = args.source_root
    clips = load_clips()
    association = None
    if args.association_map:
        with open(args.association_map) as fh:
            association = json.load(fh)
    assert args.mask_source == "oracle_gt" or association is not None, "detector strata need a fixed evaluation map"
    if args.split:
        from nuscenes.utils.splits import create_splits_scenes
        scenes = set(create_splits_scenes()[args.split])
        clips = [c for c in clips if c["scene"] in scenes]
    order = list(dict.fromkeys(c["scene"] for c in clips))
    assert clips, "no evaluation clips"
    ctx = {c["clip_id"]: context(c) for c in clips}
    out_dir = f"{OUT}/eval/{args.mask_source}"
    os.makedirs(f"{out_dir}/rows/{args.name}", exist_ok=True)
    md = [f"# Track fusion, masks = {args.mask_source}, {len(clips)} reference frames from {len(order)} scenes"
          + (f" ({args.split})" if args.split else ""), "",
          "Single: the lifted centre of that frame alone. Kalman, causal: this frame and earlier ones (online). "
          "Smoothed: the whole track (offline). Mean of last k / static median: simple baselines. "
          f"Intervals: 95%, {args.boot} bootstrap resamples of the {len(order)} scenes. Δ: fused minus single on the "
          "same objects (paired); R@2 differences in points, median errors in metres. Objects without a lifted "
          "centre count as misses in recall and are left out of error medians. n_obs: observations of the "
          f"object so far, this frame included. Moving: ground-truth box speed above {MOVING} m/s.", ""]
    md += ["Scale tiers are explicit below. All temporal methods use dataset ego poses (LiDAR-map localisation): "
           "even LiDAR-free single-frame measurements become an odometry upper bound after fusion. "
           "Total track length is an offline reporting stratum; it is not a filter input. "
           "Read paired changes: range and observation count are confounded.", ""]
    md += ["Paired median-error differences use only reference-object rows finite in both methods "
           "(`n_error_pairs` in the JSON). Detector medians condition on a standard 3D match within 4 m; "
           "recall keeps the full common GT denominator.", ""]
    all_rows = {}
    statistics = []
    suffix = f"-{args.tracker}" if args.tracker else ""
    for run in args.runs:
        for key in args.keys:
            rows = {"single": attach(score(run, key, args.mask_source, clips, ctx, False), args.mask_source, run, clips,
                                     fused=False, key=key, association=association)}
            for m in args.methods:
                fused = f"{run}+{m}{suffix}"
                rows[m] = attach(score(fused, key, args.mask_source, clips, ctx, True), args.mask_source, fused, clips,
                                 key=key, association=association)
                assert [(r["clip"], r["ann_token"]) for r in rows[m]] == [
                    (r["clip"], r["ann_token"]) for r in rows["single"]]
                if args.mask_source == "oracle_gt":
                    assert [np.isfinite(r["err"]) for r in rows[m]] == [np.isfinite(r["err"]) for r in rows["single"]]
            # n_obs comes from the fused files (one track map for all methods); the single run has none
            ref = rows[args.methods[0]] if args.methods else rows["single"]
            for r, f in zip(rows["single"], ref):
                r["n_obs"], r["track_len"], r["track"] = f["n_obs"], f["track_len"], f["track"]
            all_rows[run, key] = rows
            for m, rs in rows.items():
                with open(f"{out_dir}/rows/{args.name}/{run.replace('/', '_')}__{key}__{m}.csv", "w", newline="") as fh:
                    w = csv.DictWriter(fh, fieldnames=list(rs[0]))
                    w.writeheader()
                    w.writerows(rs)

            md += [f"## {run}, `{key}`", "",
                   "| class / method | tier | N | R@0.5 | R@1 | R@2 | R@4 | median err (m) | ΔR@2 | Δ median err |",
                   "|---|---|---|---|---|---|---|---|---|---|"]
            for label in ("all", *LABELS):
                base = [r for r in rows["single"] if label == "all" or r["label"] == label]
                for m, rs in rows.items():
                    sel = [r for r in rs if label == "all" or r["label"] == label]
                    statistics.append(dict(run=run, key=key, group=label, method=m, tier=method_tier(run, m),
                                           **summary(sel, base, args, order)))
                    cells = [str(len(sel))] + [f"{recall([r[f'hit@{t:g}'] for r in sel]):.0f}" for t in (0.5, 1.0)]
                    cells.append(fmt(*boot(sel, "hit@2", recall, args, order), pct=True))
                    cells.append(f"{recall([r['hit@4'] for r in sel]):.0f}")
                    cells.append(fmt(*boot(sel, "err", finite_median, args, order)))
                    if m == "single":
                        cells += ["", ""]
                    else:
                        cells.append(fmt(*boot(sel, "hit@2", recall, args, order, base), pct=True, sign=True))
                        cells.append(fmt(*boot(sel, "err", finite_median, args, order, base), sign=True))
                    md.append(f"| {label} / {NAMES.get(m, m)} | {method_tier(run, m)} | " + " | ".join(cells) + " |")
            md.append("")

            groups = []
            for label in LABELS:
                def known(r, lb=label):
                    return r["label"] == lb and r["speed"] is not None
                groups += [(f"{label}, static", lambda r, k=known: k(r) and r["speed"] <= MOVING),
                           (f"{label}, moving", lambda r, k=known: k(r) and r["speed"] > MOVING)]
                groups += [(f"{label}, {lo}–{hi} m",
                            lambda r, lb=label, lo=lo, hi=hi: r["label"] == lb and lo <= r["range"] < hi)
                           for lo, hi in RANGE_BINS]
                groups += [(f"{label}, n_obs {name}",
                            lambda r, lb=label, a=a, b=b: r["label"] == lb and a <= r["n_obs"] <= b)
                           for name, a, b in NOBS_BINS]
                groups += [(f"{label}, track_len {name}",
                            lambda r, lb=label, a=a, b=b: r["label"] == lb and a <= r["track_len"] <= b)
                           for name, a, b in NOBS_BINS]
            shown = [m for m in ("debias", "kf", "kfs", "kfb", "kfbs") if m in rows]
            md += ["Breakdowns. Each cell: R@2 in % / median error in m; then paired Δ median error against single "
                   "(full intervals, all methods, counts and paired R@2 differences are in the summary JSON). "
                   f"Single tier: {scale_tier(run)}; temporal tier: {method_tier(run, 'kf')}.", "",
                   "| group | N | single | " + " | ".join(NAMES[m] for m in shown) + " | "
                   + " | ".join(f"Δ median, {m}" for m in shown) + " |",
                   "|---|---|---|" + "---|" * (2 * len(shown))]
            for name, keep in groups:
                idx = [i for i, r in enumerate(rows["single"]) if keep(r)]
                if not idx:
                    md.append(f"| {name} | 0 |" + " – |" * (1 + 2 * len(shown)))
                    continue
                base = [rows["single"][i] for i in idx]
                for m, rs in rows.items():
                    sel = [rs[i] for i in idx]
                    statistics.append(dict(run=run, key=key, group=name, method=m, tier=method_tier(run, m),
                                           **summary(sel, base, args, order)))
                cells = [str(len(idx))]
                for m in ["single"] + shown:
                    sel = [rows[m][i] for i in idx]
                    med = finite_median(np.array([r["err"] for r in sel]))
                    cells.append(f"{recall([r['hit@2'] for r in sel]):.0f} / {med:.2f}")
                for m in shown:
                    sel = [rows[m][i] for i in idx]
                    cells.append(fmt(*boot(sel, "err", finite_median, args, order, base), sign=True))
                md.append(f"| {name} | " + " | ".join(cells) + " |")
            md.append("")

    path = f"{out_dir}/{args.name}.md"
    with open(path, "w") as fh:
        fh.write("\n".join(md) + "\n")
    import hashlib
    provenance = dict(commit=subprocess.check_output(["git", "-C", CODE, "rev-parse", "HEAD"], text=True).strip(),
                      dirty=subprocess.check_output(["git", "-C", CODE, "status", "--porcelain"], text=True),
                      command=sys.argv, seed=args.seed, bootstrap_unit="scene", bootstrap_draws=args.boot,
                      clips_sha256=hashlib.sha256(json.dumps(clips, sort_keys=True).encode()).hexdigest(),
                      n_clips=len(clips), scenes=order, source_root=root(False), fused_root=OUT)

    def clean(value):
        if isinstance(value, dict):
            return {k: clean(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return [clean(v) for v in value]
        if isinstance(value, (float, np.floating)) and not np.isfinite(value):
            return None
        return value

    with open(f"{out_dir}/{args.name}_summary.json", "w") as fh:
        json.dump(clean(dict(provenance=provenance, rows=statistics)), fh, indent=1, allow_nan=False)
    print("\n".join(md))
    if args.figures:
        figure_nobs(all_rows, args, f"{out_dir}/{args.name}_err_vs_nobs.png", order)
        for run in args.runs:
            if args.mask_source == "oracle_gt":
                figure_track(args.mask_source, run, args.keys[0], clips, all_rows[run, args.keys[0]],
                             f"{out_dir}/{args.name}_track_{run.replace('/', '_')}.png", suffix)


def figure_nobs(all_rows, args, path, order):
    """Median error (scene-bootstrap interval) against observations so far, per run and class."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    key = args.keys[0]
    runs = [r for r in args.runs if (r, key) in all_rows]
    fig, axes = plt.subplots(len(LABELS), len(runs), figsize=(4 * len(runs), 3.2 * len(LABELS)), squeeze=False)
    for j, run in enumerate(runs):
        rows = all_rows[run, key]
        for i, label in enumerate(LABELS):
            ax = axes[i, j]
            plotted = [m for m in ("single", "kf", "kfs", "kfb", "kfbs") if m in rows]
            for k, m in enumerate(plotted):
                xs, ys, lo, hi = [], [], [], []
                for b, (name, a, c) in enumerate(NOBS_BINS):
                    sel = [r for r in rows[m] if r["label"] == label and a <= r["n_obs"] <= c]
                    if len(sel) < 5:
                        continue
                    v, (low, high) = boot(sel, "err", finite_median, args, order)
                    xs.append(b + 0.08 * (k - len(plotted) / 2))
                    ys.append(v)
                    lo.append(max(0., v - low))
                    hi.append(max(0., high - v))
                ax.errorbar(xs, ys, yerr=[lo, hi], fmt="o-", ms=3, capsize=2, color=COLORS.get(m),
                            label=NAMES.get(m, m))
            ax.set_xticks(range(len(NOBS_BINS)), [n for n, _, _ in NOBS_BINS])
            ax.set_title(f"{run} / {label}", fontsize=9)
            ax.set_xlabel("observations so far (n_obs)")
            ax.set_ylabel("median BEV error (m)")
            ax.set_ylim(bottom=0)
            ax.grid(alpha=0.3)
    axes[0, 0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    print("saved", path)


def figure_track(mask_source, run, key, clips, rows, path, suffix=""):
    """Bird's-eye view of one track in the global frame: ground truth, single-frame centres with their rays,
    causal and smoothed estimates. Chosen by a fixed rule, not by its result: the static car with the most
    observations (ties: the one seen over the longest camera path)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    by_clip = {c["clip_id"]: c for c in clips}
    tracks = {}
    for r in rows["single"]:
        if r["label"] == "car" and r["speed"] is not None and r["speed"] <= MOVING and r["n_obs"] > 0:
            inst = nusc().get("sample_annotation", r["ann_token"])["instance_token"]
            tracks.setdefault(inst, []).append(r["clip"])
    if not tracks:
        return

    def camera(cid):
        f = frame(by_clip[cid]["sample_data_tokens"][by_clip[cid]["ref_index"]])
        return (f["T_global_ego"] @ f["T_ego_sensor"])[:2, 3]

    def path_len(cids):
        def when(c):
            return frame(by_clip[c]["sample_data_tokens"][-1])["timestamp"]
        cams = np.array([camera(c) for c in sorted(cids, key=when)])
        return float(np.linalg.norm(np.diff(cams, axis=0), axis=1).sum()) if len(cams) > 1 else 0.0

    inst = max(tracks, key=lambda i: (len(tracks[i]), path_len(tracks[i])))
    pts = {m: [] for m in ("single", "kf", "kfs", "kfb", "kfbs") if m in rows}
    cams, gts = [], []
    for cid in sorted(tracks[inst], key=lambda c: frame(by_clip[c]["sample_data_tokens"][-1])["timestamp"]):
        f = frame(by_clip[cid]["sample_data_tokens"][by_clip[cid]["ref_index"]])
        T = f["T_global_ego"]
        cams.append(camera(cid))
        for m in pts:
            name = run if m == "single" else f"{run}+{m}{suffix}"
            with open(f"{root(m != 'single')}/lifted/{mask_source}/{name}/{cid}.json") as fh:
                obj = next(o for o in json.load(fh)["objects"] if o.get("gt_ann_token")
                           and nusc().get("sample_annotation", o["gt_ann_token"])["instance_token"] == inst)
            pts[m].append((T[:3, :3] @ np.asarray(obj[key]) + T[:3, 3])[:2])
            if m == "single":
                gts.append(np.asarray(nusc().get("sample_annotation", obj["gt_ann_token"])["translation"][:2]))
    origin = gts[0]
    cams, gts = np.array(cams) - origin, np.array(gts) - origin
    fig, ax = plt.subplots(figsize=(6, 6))
    single = np.array(pts["single"]) - origin
    for c, s in zip(cams, single):
        ax.plot([c[0], s[0]], [c[1], s[1]], color="#bbbbbb", lw=0.6, zorder=1)
    ax.plot(*cams.T, "^", color="#777777", ms=4, label="camera")
    ax.plot(*single.T, "x", color="#d62728", label="single frame")
    for m in list(pts)[1:]:
        p = np.array(pts[m]) - origin
        ax.plot(*p.T, "o-", ms=3, lw=1, color=COLORS[m], label=NAMES[m])
    ax.plot(*gts.T, "k*", ms=10, label="ground truth")
    err = {m: np.median(np.linalg.norm(np.array(pts[m]) - origin - gts, axis=1)) for m in pts}
    ax.set_title(f"{run}, `{key}`, static car, {len(gts)} observations\nmedian error (m): "
                 + ", ".join(f"{m} {e:.2f}" for m, e in err.items()), fontsize=9)
    ax.set_xlabel("global x − first box centre (m)")
    ax.set_ylabel("global y − first box centre (m)")
    ax.set_aspect("equal")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    print("saved", path, "instance", inst)


if __name__ == "__main__":
    main()
