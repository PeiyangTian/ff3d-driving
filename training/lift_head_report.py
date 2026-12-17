"""Tables and figures of the learned lifting head (E6) from the scorer's per-object rows (eval/centers.py, run on
<run>+head), the evaluation set's features (training/lift_head_features.py) and the heads (training/lift_head_train.py).
  tables.md      per run and class: the head against geometric centre rules, paired differences against the
                 predeclared S2 reference of the class (REF), feature-set ablations and the shuffled-target control,
                 heads trained on another run, breakdowns by range, visibility and truncation at the image border
                 (from the mask: a deployed quantity), training against cross-validated error on the fit set
  cross matrix   cars: heads trained on one run applied to every other run (median error, R@1), for all features,
                 without the scale group and without quantiles and ring: which groups make a head source-specific
  importance.png permutation importance of the GBT per feature group (cross-validated on the fit set)
  calibration.png predicted against true range correction (m, relative to the anchor) by range bin, evaluation set
All intervals: 95%, bootstrap over scenes (paired when two keys are compared on the same objects).
Usage: python training/lift_head_report.py <model>/<scale_method> [...] --heads <fit output set> --out <dir>
           [--name head] [--boot 1000] [--mask-source oracle_gt] [--label smoke]"""
import argparse
import csv
import json
import os
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval", f"{CODE}/geometry", f"{CODE}/training"]
from lift_head import polar, tier_of
from lift_head_apply import load_heads, predict
from lift_head_features import load
from nuscenes_io import OUT, ROOT
from s2_stats import SceneBootstrap

CLASSES = ("car", "pedestrian")
REF = {"car": "center_extent", "pedestrian": "center_q"}  # user-prescribed S2 references; real constants fit on traincal
BASELINES = ("center", "center_prior", "center_prior_fit", "center_bbox_ray", "center_extent", "center_q", "center_core")
HEADS = ("center_head", "center_head_mlp")
ABLATIONS = ("center_head_no_ground", "center_head_median_only", "center_head_no_ring", "center_head_no_s2",
             "center_head_no_scale", "center_head_no_depth_shape", "center_head_class_only", "center_head_shuffled")
CROSS = ("center_head", "center_head_no_scale", "center_head_no_depth_shape")
TIER_NAMES = {"lidar": "LiDAR (LiDAR depth or LiDAR scale)",
              "odometry_upper_bound": "odometry upper bound (scale or speed from the dataset's ego poses, which come from "
                                      "LiDAR-map localisation)",
              "lidar_free": "LiDAR-free (metric depth, monocular scale, wheel odometry, ground plane or class sizes; "
                            "ego speed from the CAN bus)"}
RANGE_BINS = ((0, 10), (10, 20), (20, 30), (30, 50))
VISIBILITY = ((1, "0–40%"), (2, "40–60%"), (3, "60–80%"), (4, "80–100%"))
SCENE_ORDER = []
BOOTSTRAPS = {}


def bootstrap_of(rows, boot):
    order = tuple(SCENE_ORDER or dict.fromkeys(r["scene"] for r in rows))
    key = order, boot
    if key not in BOOTSTRAPS:
        BOOTSTRAPS[key] = SceneBootstrap(order, boot, seed=0)
    return BOOTSTRAPS[key]


def samples(rows, field, boot, kind="median"):
    return bootstrap_of(rows, boot).samples([r[field] for r in rows], [r["scene"] for r in rows], kind)


def bounds(draws):
    good = np.asarray(draws)[np.isfinite(draws)]
    return np.percentile(good, [2.5, 97.5]) if len(good) else (np.nan, np.nan)


def read_rows(path):
    with open(path) as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in ("err", "radial", "lateral", "range"):
            r[k] = float(r[k])
        for k in [k for k in r if k.startswith("hit@")]:
            r[k] = float(r[k] == "True")
    return rows


def by_scene(rows, *fields):
    groups = {scene: [] for scene in SCENE_ORDER}
    for r in rows:
        groups.setdefault(r["scene"], []).append([r[f] for f in fields])
    arrays = [np.array(v, float).reshape(-1, len(fields)) for v in groups.values()]
    return [a[:, 0] for a in arrays] if len(fields) == 1 else [tuple(a[:, k] for k in range(len(fields))) for a in arrays]


def fmedian(a):
    a = a[np.isfinite(a)]
    return float(np.median(a)) if len(a) else np.nan


def stats(rows, boot):
    """N, lifted share, recall cells, median error with interval, median radial."""
    if not rows:
        return None
    err = np.array([r["err"] for r in rows])
    _, draws = samples(rows, "err", boot)
    lo, hi = bounds(draws)
    cells = [f"{len(rows)} ({len({r['scene'] for r in rows})})", f"{np.isfinite(err).mean():.0%}"]
    for t in ("0.5", "1", "2", "4"):
        _, draws = samples(rows, f"hit@{t}", boot, "mean")
        rlo, rhi = bounds(draws)
        cells.append(f"{np.mean([r[f'hit@{t}'] for r in rows]):.1%} [{rlo:.1%}, {rhi:.1%}]")
    _, draws = samples(rows, "radial", boot)
    blo, bhi = bounds(draws)
    cells += [f"{fmedian(err):.3f} [{lo:.3f}, {hi:.3f}]",
              f"{fmedian(np.array([r['radial'] for r in rows])):+.3f} [{blo:+.3f}, {bhi:+.3f}]"]
    return cells


def paired(ra, rb, boot):
    """a - b on the same objects: ΔR@1, ΔR@2 (points), Δ median error (m), with paired scene-bootstrap intervals."""
    assert [(r["clip"], r["ann_token"]) for r in ra] == [(r["clip"], r["ann_token"]) for r in rb]
    both = [dict(r, h1b=q["hit@1"], h2b=q["hit@2"], eb=q["err"]) for r, q in zip(ra, rb)]
    cells = []
    for t, other in (("1", "h1b"), ("2", "h2b")):
        d = 100 * (np.mean([r[f"hit@{t}"] for r in ra]) - np.mean([r[f"hit@{t}"] for r in rb]))
        _, a = samples(both, f"hit@{t}", boot, "mean")
        _, b = samples(both, other, boot, "mean")
        lo, hi = bounds(100 * (a - b))
        cells.append(f"{d:+.0f} [{lo:+.0f}, {hi:+.0f}]")
    common = [r for r in both if np.isfinite(r["err"]) and np.isfinite(r["eb"])]
    d = fmedian(np.array([r["err"] for r in common])) - fmedian(np.array([r["eb"] for r in common]))
    _, a = samples(common, "err", boot)
    _, b = samples(common, "eb", boot)
    lo, hi = bounds(a - b)
    return cells + [f"{d:+.2f} [{lo:+.2f}, {hi:+.2f}] (n={len(common)})"]


HEAD = ("| {} | N objects (scenes) | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) [95%] | median radial (m) | "
        "ΔR@1 vs {} | ΔR@2 vs {} | Δ median err (m) |\n|---|---|---|---|---|---|---|---|---|---|---|---|")


def section(title, rows, keys, ref_of, boot, subsets):
    """One table: for each subset (name, predicate) and key, the statistics and the paired difference to the ref."""
    md = [f"#### {title}", "", HEAD.format("subset / key", "ref", "ref")]
    for name, keep in subsets:
        for key in keys:
            if key not in rows:
                continue
            sel = [r for r in rows[key] if keep(r)]
            s = stats(sel, boot)
            if s is None:
                continue
            ref = ref_of(sel[0]["label"]) if sel else None
            diff = ["–"] * 3
            if ref in rows and ref != key:
                diff = paired(sel, [r for r in rows[ref] if keep(r)], boot)
            md.append(f"| {name} / `{key}` | " + " | ".join(s + diff) + " |")
    return md + [""]


def truncated_tokens(feat):
    names = list(feat["names"])
    cols = [names.index(f"border_{s}") for s in ("left", "right", "top", "bottom")]
    t = feat["X"][:, cols].max(1) > 0
    return {a for a, b in zip(feat["ann_token"], t) if a and b}


def cross_matrix(runs, all_rows, tiers, boot, cohorts):
    """Cars: median BEV error and R@1 of each run's heads on each run's features (diagonal: the run's own head)."""
    global SCENE_ORDER
    md = ["## Train source × test source", "",
          "Rows: the run a head was trained on; columns: the run whose features it is applied to (scored on that run's "
          "objects). Cells: N (contributing scenes) / median BEV error (m) [95% scene CI] / R@1 / R@2 [95% scene CIs]. "
          "Median errors condition on finite estimates; missing estimates count as recall misses. "
          "LiDAR-free test columns use CAN speed even for a head trained with pose speed. Tiers: "
          + ", ".join(f"{r}: {tiers[r]}" for r in runs) + ".", ""]
    for key, label in ((k, c) for k in CROSS for c in CLASSES):
        md += [f"### `{key}` / {label}", "", "| trained on (row), applied to (column) | " + " | ".join(runs) + " |",
               "|---|" + "---|" * len(runs)]
        for train in runs:
            cells = []
            for test in runs:
                SCENE_ORDER = cohorts[test]["scenes"]
                k = key if train == test else f"{key}_x_{train.replace('/', '_')}"
                rows = [r for r in all_rows[test].get(k, []) if r["label"] == label]
                if rows:
                    _, a = samples(rows, "err", boot)
                    lo, hi = bounds(a)
                    _, a = samples(rows, "hit@1", boot, "mean")
                    rlo, rhi = bounds(a)
                    _, a = samples(rows, "hit@2", boot, "mean")
                    r2lo, r2hi = bounds(a)
                    cells.append(f"{len(rows)} ({len({r['scene'] for r in rows})}) / {fmedian(np.array([r['err'] for r in rows])):.3f} "
                                 f"[{lo:.3f}, {hi:.3f}] / {np.mean([r['hit@1'] for r in rows]):.1%} "
                                 f"[{rlo:.1%}, {rhi:.1%}] / {np.mean([r['hit@2'] for r in rows]):.1%} "
                                 f"[{r2lo:.1%}, {r2hi:.1%}]")
                else:
                    cells.append("–")
            md.append(f"| {train} | " + " | ".join(cells) + " |")
        md.append("")
    return md


def figures(runs, fits, evals, out, mask_source, heads_set, label):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    groups = sorted({k for f in fits.values() for k in f["importance"] if k.startswith("group:")})
    fig, ax = plt.subplots(figsize=(8, 0.12 * len(groups) * len(runs) + 2))
    width = 0.8 / len(runs)
    for i, run in enumerate(runs):
        imp = fits[run]["importance"]
        ax.barh(np.arange(len(groups)) + i * width, [imp.get(g, np.nan) for g in groups], height=width, label=run)
    ax.set_yticks(np.arange(len(groups)) + 0.4 - width / 2, [g.split(":")[1] for g in groups])
    ax.axvline(0, color="k", lw=0.5)
    ax.set_xlabel("increase in CV median BEV error when permuted (m)")
    ax.set_title("GBT feature-group importance\nScene-grouped training CV" + (" [SMOKE]" if "SMOKE" in label else ""))
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(f"{out}/importance.png", dpi=130)
    fig.savefig(f"{out}/importance.pdf")
    plt.close(fig)

    fig, axes = plt.subplots(len(CLASSES), len(runs), figsize=(4.5 * len(runs), 7), squeeze=False)
    for j, run in enumerate(runs):
        d, pred = evals[run]
        ok = np.isfinite(d["true_xz"]).all(1)
        ra = polar(d["anchor"][:, [0, 2]])[0]
        true = polar(d["true_xz"])[0] - ra
        guess = polar(pred)[0] - ra
        for i, label_ in enumerate(CLASSES):
            ax = axes[i, j]
            for (lo, hi), c in zip(RANGE_BINS, ("C0", "C1", "C2", "C3")):
                s = ok & (d["label"] == label_) & (ra >= lo) & (ra < hi)
                if s.sum() < 3:
                    continue
                ax.scatter(guess[s], true[s], s=4, alpha=0.25, color=c)
                qt, qp = np.percentile(true[s], [25, 50, 75]), np.percentile(guess[s], [25, 50, 75])
                ax.errorbar(qp[1], qt[1], xerr=[[qp[1] - qp[0]], [qp[2] - qp[1]]], yerr=[[qt[1] - qt[0]], [qt[2] - qt[1]]],
                            fmt="o", color=c, mec="k", label=f"{lo}–{hi} m (n={s.sum()})")
            lim = (-3, 5) if label_ == "car" else (-3, 3)
            ax.plot(lim, lim, "k--", lw=0.6)
            ax.set_xlim(lim)
            ax.set_ylim(lim)
            eligible = ok & (d["label"] == label_)
            in_bins = eligible & (ra >= 0) & (ra < 50)
            clipped = in_bins & ((guess < lim[0]) | (guess > lim[1]) | (true < lim[0]) | (true > lim[1]))
            ax.text(0.02, 0.02, f"outside anchor bins: {int((eligible & ~in_bins).sum())}\n"
                    f"outside axis view: {int(clipped.sum())}", transform=ax.transAxes, fontsize=6,
                    bbox={"facecolor": "white", "alpha": 0.8, "edgecolor": "none"})
            ax.set_title(f"{run} / {label_}", fontsize=8)
            ax.legend(fontsize=6)
            if i == len(CLASSES) - 1:
                ax.set_xlabel("predicted range correction (m)")
            if j == 0:
                ax.set_ylabel("true range correction (m)")
    fig.suptitle("GBT range correction on held-out evaluation scenes\nMarkers: medians; whiskers: IQR by anchor range"
                 + (" [SMOKE]" if "SMOKE" in label else ""), fontsize=9)
    fig.tight_layout()
    fig.savefig(f"{out}/calibration.png", dpi=130)
    fig.savefig(f"{out}/calibration.pdf")
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--heads", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--name", default="head")
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--label", default="", help="for example SMOKE: written into every title")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    md = [f"# Learned lifting head (E6){' — ' + args.label if args.label else ''}", "",
          f"Evaluation set `{OUT}`, heads from `{ROOT}/outputs/{args.heads}`, masks `{args.mask_source}`. Rows from "
          "eval/centers.py (shared scorer). Reference (`ref`) per class: "
          + ", ".join(f"{c}: `{k}`" for c, k in REF.items()) + ". Paired differences are key minus ref on the same "
          f"objects; 95% intervals from {args.boot} bootstrap resamples of scenes, including empty scene clusters. "
          "N counts all scored ground-truth objects; errors condition on finite estimates, while missing estimates "
          "count as recall misses. Head CV conditions on S2 calibration and scale choices fitted on traincal; "
          "upstream calibration is not nested inside the head folds. Paired error differences use the common "
          "finite objects and report their n; recall differences retain all GT. Validation is report-only.", "",
          ("Ablation definitions: median_only removes inside/core quantiles while retaining the outside ring; "
           "no_depth_shape removes both, plus their indirect S2 cues. Feature importance permutes each held-out "
           "CV group three times, takes the per-object median predicted correction, then measures the change "
           "in pooled CV median BEV error."), ""]
    fits, evals, tiers, all_rows, all_cohorts = {}, {}, {}, {}, {}
    for run in args.runs:
        bundle = load_heads(args.heads, run, args.mask_source)
        with open(os.path.join(os.path.dirname(bundle["meta"]["path"]), "cv.json")) as fh:
            fits[run] = json.load(fh)
        feat = load(run, args.mask_source)
        tag = run.replace("/", "_") + "+head"
        rdir = f"{OUT}/eval/{args.mask_source}/rows/{args.name}_{run.replace('/', '_')}"
        with open(f"{rdir}/cohort.json") as fh:
            cohort = json.load(fh)
        all_cohorts[run] = cohort
        SCENE_ORDER = cohort["scenes"]
        rows = {os.path.basename(p)[len(tag) + 2:-4]: read_rows(os.path.join(rdir, p))
                for p in sorted(os.listdir(rdir)) if p.startswith(tag + "__")}
        trunc = truncated_tokens(feat)
        # the calibration plot uses exactly the scored objects (never those of training scenes)
        scored_tokens = {r["ann_token"] for r in next(iter(rows.values()))}
        keep = np.isin(feat["ann_token"], list(scored_tokens)) & ~np.isin(feat["scene"], bundle["meta"]["scenes"])
        feat = {k: v[keep] if k not in ("names", "s2_keys") else v for k, v in feat.items()}
        evals[run] = (feat, predict(bundle["heads"]["center_head"], feat, tier_of(run)))
        m = bundle["meta"]
        any_rows = next(iter(rows.values()))
        tier = m.get("tier", tier_of(run))
        tiers[run] = tier
        all_rows[run] = rows
        md += [f"## {run} — tier: {TIER_NAMES[tier]}", "",
               (f"Trained on {m['n_objects']} objects {m['n_by_class']} from {m['n_clips']} clips of {m['n_scenes']} "
                f"scenes (split {m['split']}), heads sha256 `{m['sha256']}`, commit `{m['commit']}`. Scored: "
                f"{len(any_rows)} objects from {len({r['clip'] for r in any_rows})} clips of "
                f"{len({r['scene'] for r in any_rows})} scenes. GBT {json.dumps(m['gbt'])}, MLP {json.dumps(m['mlp'])}."),
               ""]
        if "control_truth" in rows:
            e = np.array([r["err"] for r in rows["control_truth"]])
            md += [(f"Positive control `control_truth` (true target through the same decoding): median error "
                    f"{fmedian(e):.3f} m, max {np.nanmax(e[np.isfinite(e)]):.3f} m, lifted {np.isfinite(e).mean():.0%}."), ""]

        def ref_of(label):
            return REF[label]

        classes = [(c, lambda r, c=c: r["label"] == c) for c in CLASSES]
        md += section("Head against geometric centre rules", rows, BASELINES + HEADS, ref_of, args.boot, classes)
        md += section("Ablations and the shuffled-target control (paired against `center_head`)", rows,
                      HEADS + ABLATIONS + ("center_prior_fit",), lambda _: "center_head", args.boot, classes)
        cross = sorted(k for k in rows if "_x_" in k)
        if cross:
            md += section("Heads trained on another run, applied to this run's features (paired against `center_head`)",
                          rows, ("center_head",) + tuple(cross), lambda _: "center_head", args.boot, classes)
        subsets = []
        for c in CLASSES:
            subsets += [(f"{c}, {lo}–{hi} m", lambda r, c=c, lo=lo, hi=hi: r["label"] == c and lo <= r["range"] < hi)
                        for lo, hi in RANGE_BINS]
            subsets += [(f"{c}, visibility {n}", lambda r, c=c, v=v: r["label"] == c and int(r["visibility"]) == v)
                        for v, n in VISIBILITY]
            subsets += [(f"{c}, {'cut by the image border' if t else 'inside the image'}",
                         lambda r, c=c, t=t, cut=trunc: r["label"] == c and (r["ann_token"] in cut) == t) for t in (True, False)]
        md += section("Breakdowns (range of the ground truth, visibility, truncation of the mask)", rows,
                      ("center_extent", "center_q", "center_head"), ref_of, args.boot, subsets)
        md += ["#### Training against cross-validated error on the fit set (frame recorded in cv.json; schema 2: ego BEV)", "",
               "| key | class | N | CV R@1 | CV R@2 | CV median err (m) | train R@1 | train R@2 | train median err (m) |",
               "|---|---|---|---|---|---|---|---|---|"]
        for key in HEADS + ABLATIONS:
            for c in (*CLASSES, "all"):
                cv, tr = fits[run]["cv"].get(key, {}).get(c), fits[run]["train"].get(key, {}).get(c)
                if cv is None:
                    continue
                md.append(f"| `{key}` | {c} | {cv['n']} | {cv['R@1']:.0%} | {cv['R@2']:.0%} | {cv['median_err']:.2f} | "
                          f"{tr['R@1']:.0%} | {tr['R@2']:.0%} | {tr['median_err']:.2f} |")
        md.append("")
    md += cross_matrix(args.runs, all_rows, tiers, args.boot, all_cohorts)
    headline = ["| run | tier | class | key | N objects (scenes) | R@1 [95%] | R@2 [95%] | median BEV m [95%] |",
                "|---|---|---|---|---|---|---|---|"]
    for run in args.runs:
        SCENE_ORDER = all_cohorts[run]["scenes"]
        for label in CLASSES:
            for key in (REF[label], "center_head", "center_head_mlp", "center_head_shuffled"):
                selected = [r for r in all_rows[run].get(key, []) if r["label"] == label]
                values = stats(selected, args.boot)
                if values:
                    headline.append(f"| {run} | {tiers[run]} | {label} | {key} | {values[0]} | "
                                    f"{values[3]} | {values[4]} | {values[6]} |")
    with open(f"{args.out}/headline.md", "w") as fh:
        fh.write("\n".join(headline) + "\n")
    figures(args.runs, fits, evals, args.out, args.mask_source, args.heads, args.label)
    with open(f"{args.out}/tables.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))
