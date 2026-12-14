"""Compare box-centre estimators (geometry/center.py) on the same objects: one table per run with every centre
key, split by class, range and visibility, and paired differences of each key against a reference key with a
cluster bootstrap. With --ref-run, one table per key instead, comparing runs (for example a scale with and
without the range correction) against a reference run. Uses the matching and scoring of eval/localization.py.
Writes outputs/eval/<mask_source>/<name>.md and rows/<name>/<run>__<key>.csv.
Usage: python eval/centers.py <mask_source> <model>/<scale_method> [...] [--keys center,center_prior,...]
           [--ref center_prior | --ref-run <model>/<scale_method>] [--clips clips.json] [--split val|mini_val|...]
           [--unit scene] [--boot 1000] [--name centers] [--common]
  --split  keep only the clips of the scenes in this nuScenes split (the constants are fitted on train scenes)"""
import argparse
import csv
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from localization import RANGE_BINS, clusters, context, evaluate, finite_median  # noqa: E402
from metrics import THRESHOLDS, cluster_bootstrap  # noqa: E402
from nuscenes_io import OUT, load_clips, nusc  # noqa: E402

KEYS = ("center,center_prior,center_prior_fit,center_bbox_ray,center_extent,center_lshape,surface_q,center_q,"
        "surface_core,center_core")
VISIBILITY = ((1, "0–40%"), (2, "40–60%"), (3, "60–80%"), (4, "80–100%"))
# eval/localization.py's columns plus the split of the BEV error into its radial part (along the viewing ray) and
# its tangential part (across it): medians of each, and the radial share of the summed squared error
HEAD = ("| {} | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs radial (m) | "
        "median abs tangential (m) | radial share of squared error |\n" + "|---" * 12 + "|")


def line(name, rows):
    if not rows:
        return f"| {name} | 0 |" + " – |" * 10
    err = np.array([r["err"] for r in rows])
    ok = np.isfinite(err)
    cells = [f"{len(rows)}", f"{ok.mean():.0%}"] + [f"{np.mean([r[f'hit@{t:g}'] for r in rows]):.0%}" for t in THRESHOLDS]
    if not ok.any():
        return f"| {name} | " + " | ".join(cells + ["–"] * 5) + " |"
    rad = np.array([r["radial"] for r in rows], float)
    tan = np.array([r["lateral"] for r in rows], float)
    fin = np.isfinite(rad) & np.isfinite(tan)
    share = np.sum(rad[fin] ** 2) / max(np.sum(rad[fin] ** 2 + tan[fin] ** 2), 1e-12)
    cells += [f"{np.median(err[ok]):.2f}", f"{np.nanmedian(rad):+.2f}", f"{np.nanmedian(np.abs(rad)):.2f}",
              f"{np.nanmedian(np.abs(tan)):.2f}", f"{share:.1%}"]
    return f"| {name} | " + " | ".join(cells) + " |"


def groups(rows):
    """(name, rows) per class, per class and range bin, per class and visibility bin."""
    out = []
    for label in ("car", "pedestrian"):
        sel = [r for r in rows if r["label"] == label]
        out.append((label, sel))
        out += [(f"{label}, {lo}–{hi} m", [r for r in sel if lo <= r["range"] < hi]) for lo, hi in RANGE_BINS]
        out += [(f"{label}, visibility {n}", [r for r in sel if r["visibility"] == v]) for v, n in VISIBILITY]
    return out


def paired(ra, rb, unit, boot):
    """Differences a - b on the same objects: recall points at 0.5 / 1 / 2 m and median error, with intervals."""
    assert [r["ann_token"] for r in ra] == [r["ann_token"] for r in rb]
    both = [dict(r, hb05=q["hit@0.5"], hb1=q["hit@1"], hb2=q["hit@2"], eb=q["err"]) for r, q in zip(ra, rb)]
    cells = []
    for tau, other in (("0.5", "hb05"), ("1", "hb1"), ("2", "hb2")):
        d = 100 * (np.mean([r[f"hit@{tau}"] for r in ra]) - np.mean([r[f"hit@{tau}"] for r in rb]))
        lo, hi = cluster_bootstrap(clusters(both, unit, f"hit@{tau}", other), lambda x, y: 100 * (x.mean() - y.mean()), boot)
        cells.append(f"{d:+.0f} [{lo:+.0f}, {hi:+.0f}]")
    d = finite_median(np.array([r["err"] for r in ra])) - finite_median(np.array([r["err"] for r in rb]))
    lo, hi = cluster_bootstrap(clusters(both, unit, "err", "eb"), lambda x, y: finite_median(x) - finite_median(y), boot)
    cells.append(f"{d:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    return cells


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mask_source")
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--keys", default=KEYS)
    ap.add_argument("--ref", default="center_prior")
    ap.add_argument("--ref-run", help="compare the runs against this one for every key, instead of keys within a run")
    ap.add_argument("--clips")
    ap.add_argument("--split")
    ap.add_argument("--unit", default="scene", choices=("clip", "scene"))
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--name", default="centers")
    ap.add_argument("--common", action="store_true", help="only the clips where every run has a scale")
    args = ap.parse_args()
    keys = args.keys.split(",")
    assert not args.ref_run or args.ref_run in args.runs, "--ref-run must be one of the runs"
    clips = load_clips(args.clips)
    if args.split:
        from nuscenes.utils.splits import create_splits_scenes
        keep = set(create_splits_scenes()[args.split]) & {s["name"] for s in nusc().scene}
        clips = [c for c in clips if c["scene"] in keep]
    n_all = len(clips)
    if args.common:
        def has_scale(clip):
            for run in args.runs:
                with open(f"{OUT}/lifted/{args.mask_source}/{run}/{clip['clip_id']}.json") as fh:
                    if json.load(fh)["scale"] is None:
                        return False
            return True
        clips = [c for c in clips if has_scale(c)]
    ctx = {c["clip_id"]: context(c) for c in clips}
    out_dir = f"{OUT}/eval/{args.mask_source}"
    os.makedirs(f"{out_dir}/rows/{args.name}", exist_ok=True)
    n_units = len({c[{"clip": "clip_id", "scene": "scene"}[args.unit]] for c in clips})
    md = [f"# Box-centre estimators, masks = {args.mask_source}, {len(clips)} clips from "
          f"{len({c['scene'] for c in clips})} scenes" + (f" (split {args.split})" if args.split else ""), "",
          "R@t: share of scored objects within t metres in the ground plane; an object without an estimate counts "
          "as a miss. Error statistics are over the lifted objects. Radial < 0: nearer to the camera than the box "
          "centre. Paired differences are on the same objects; 95% intervals from "
          f"{args.boot} bootstrap resamples of the {n_units} {args.unit}s."
          + (f" Only the {len(clips)} of {n_all} clips where every listed run has a scale." if args.common else ""), ""]
    rows = {}
    for run in args.runs:
        for key in keys:
            rows[run, key] = evaluate(run, key, args.mask_source, clips, ctx)[0]
            with open(f"{out_dir}/rows/{args.name}/{run.replace('/', '_')}__{key}.csv", "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[run, key][0]))
                w.writeheader()
                w.writerows(rows[run, key])
    subsets = [f"{label}{rng}" for label in ("car", "pedestrian") for rng in [""] + [f", {lo}–{hi} m" for lo, hi in RANGE_BINS]]
    # default: the keys of one run against a reference key; --ref-run: the runs against a reference run, per key
    sections = ([(f"## {key}", [(f"`{run}`", (run, key)) for run in args.runs], (args.ref_run, key)) for key in keys]
                if args.ref_run else
                [(f"## {run}", [(f"`{key}`", (run, key)) for key in keys], (run, args.ref)) for run in args.runs])
    for title, variants, ref_variant in sections:
        md += [title, "", HEAD.format("subset / variant")]
        for name, _ in groups(rows[variants[0][1]]):
            for label, v in variants:
                md.append(line(f"{name} / {label}", dict(groups(rows[v]))[name]))
        md += ["", f"Paired differences against `{'/'.join(ref_variant) if args.ref_run else ref_variant[1]}` "
               "(variant minus reference).", "",
               "| subset / variant | ΔR@0.5 (points) | ΔR@1 (points) | ΔR@2 (points) | Δ median err (m) |",
               "|---|---|---|---|---|"]
        ref = dict(groups(rows[ref_variant]))
        for name in subsets:
            for label, v in variants:
                sel = dict(groups(rows[v]))[name]
                if v != ref_variant and sel:
                    md.append(f"| {name} / {label} | " + " | ".join(paired(sel, ref[name], args.unit, args.boot)) + " |")
        md.append("")
    with open(f"{out_dir}/{args.name}.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))
