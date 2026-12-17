"""Score lifted 3D centres against nuScenes boxes on the reference frames.

Follows the nuScenes detection benchmark: centre distance in the ground plane, thresholds 0.5 / 1 / 2 / 4 m,
greedy matching by descending score, class range limits on ground truth and predictions, ground truth without
a LiDAR or radar return dropped. Two additions: only objects whose box centre is inside the image are
scored (we lift from one camera), and a detection that lands on an annotated but unscored object of a
compatible class is ignored rather than counted as a false positive (see gt_filter.py).

With oracle_gt masks every prediction already knows its ground-truth box: no matching, and no precision.

Reads outputs/lifted/<mask_source>/<run>/<clip_id>.json (docs/interfaces.md).
Writes outputs/eval/<mask_source>/<name>.md and, under rows/<name>/, one CSV of per-object rows per run and
centre variant.
Usage: python eval/localization.py <mask_source> <model>/<scale_method> [...] [--name localization]
           [--unit clip|scene] [--boot 1000] [--common] [--pairs model|scale] [--keys center,center_prior]
  --common  score only the clips where every listed run has a scale (some methods do not apply to every clip)
  --pairs   paired differences between models at the same scale (default) or between scales of the same model
  --keys    centre variants to score (geometry/center.py adds more); an object without the key counts as not lifted"""
import argparse
import csv
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from gt_filter import EVAL_RANGE, ignorable, scored  # noqa: E402
from metrics import THRESHOLDS, average_precision, cluster_bootstrap, match, radial_lateral  # noqa: E402
from nuscenes_io import OUT, clip_info, frame, ground_truth, load_clips  # noqa: E402

RANGE_BINS = ((0, 10), (10, 20), (20, 30), (30, 50))
KEYS = (("center", "Surface median (`center`)"),
        ("center_prior", "Surface median pushed along the ray by the class prior (`center_prior`)"))
MOVING = 0.5  # m/s, ground-truth box speed above which an object counts as moving


def context(clip):
    """Ground truth and clip-level attributes, computed once per clip and shared by all runs."""
    f = frame(clip["sample_data_tokens"][clip["ref_index"]])
    gt = ground_truth(f["token"])
    W, H = f["size"]
    moving = np.zeros((H // 4, W // 4), bool)  # 2D boxes of annotated objects that move, on a coarse grid
    for g in gt:
        if g["speed"] is not None and g["speed"] > MOVING:
            x0, y0, x1, y1 = (int(v) // 4 for v in g["box2d"])
            moving[y0:y1 + 1, x0:x1 + 1] = True
    return dict(camera_xy=f["T_ego_sensor"][:2, 3], scored=scored(gt), ignore=ignorable(gt),
                dynamic_share=float(moving.mean()), **clip_info(clip))


def evaluate(run, key, mask_source, clips, ctx):
    """One row per scored ground-truth object, and per-class detection statistics (None with oracle masks)."""
    data = []
    for clip in clips:
        c = ctx[clip["clip_id"]]
        with open(f"{OUT}/lifted/{mask_source}/{run}/{clip['clip_id']}.json") as fh:
            preds = [dict(xy=o[key][:2], label=o["label"], score=o.get("score", 1.0), token=o.get("gt_ann_token"))
                     for o in json.load(fh)["objects"] if key in o]
        if mask_source != "oracle_gt":  # the benchmark applies the class range limit to predictions too
            preds = [p for p in preds if p["label"] in EVAL_RANGE and np.hypot(*p["xy"]) <= EVAL_RANGE[p["label"]]]
        data.append(dict(preds=preds, gts=[dict(xy=g["center"][:2], label=g["label"]) for g in c["scored"]],
                         ignore=[dict(xy=g["center"][:2], label=g["label"]) for g in c["ignore"]]))

    if mask_source == "oracle_gt":
        fixed = []
        for clip, d in zip(clips, data):
            by_token = {p["token"]: i for i, p in enumerate(d["preds"])}
            fixed.append(dict(gt_to_pred={gi: by_token[g["ann_token"]] for gi, g in enumerate(ctx[clip["clip_id"]]["scored"])
                                          if g["ann_token"] in by_token}))
        matches = {tau: fixed for tau in THRESHOLDS}
    else:
        matches = {tau: match(data, tau) for tau in THRESHOLDS}

    rows = []
    for ci, (clip, d) in enumerate(zip(clips, data)):
        c = ctx[clip["clip_id"]]
        for gi, g in enumerate(c["scored"]):
            row = dict(clip=clip["clip_id"], scene=clip["scene"], ann_token=g["ann_token"], label=g["label"],
                       range=g["range"], visibility=g["visibility"], speed=g["speed"], ego_speed=c["ego_speed"],
                       dynamic_share=c["dynamic_share"], night=c["night"], rain=c["rain"],
                       condition=c["condition"], location=c["location"], err=np.inf, radial=np.nan, lateral=np.nan)
            pi = matches[THRESHOLDS[-1]][ci]["gt_to_pred"].get(gi)
            if pi is not None:
                xy = d["preds"][pi]["xy"]
                row["err"] = float(np.hypot(xy[0] - g["center"][0], xy[1] - g["center"][1]))
                row["radial"], row["lateral"] = radial_lateral(xy, g["center"][:2], c["camera_xy"])
            for tau in THRESHOLDS:
                pj = matches[tau][ci]["gt_to_pred"].get(gi)
                row[f"hit@{tau:g}"] = bool(pj is not None and np.hypot(
                    d["preds"][pj]["xy"][0] - g["center"][0], d["preds"][pj]["xy"][1] - g["center"][1]) < tau)
            rows.append(row)

    detection = None
    if mask_source != "oracle_gt":
        detection = {}
        for label in EVAL_RANGE:
            n_gt = sum(g["label"] == label for d in data for g in d["gts"])
            for tau in THRESHOLDS:
                kept = [(p["score"], s == "tp") for d, m in zip(data, matches[tau])
                        for p, s in zip(d["preds"], m["status"]) if p["label"] == label and s != "ignored"]
                ignored = sum(p["label"] == label and s == "ignored" for d, m in zip(data, matches[tau])
                              for p, s in zip(d["preds"], m["status"]))
                tp = sum(t for _, t in kept)
                detection[label, tau] = dict(
                    n_gt=n_gt, n_pred=len(kept), ignored=ignored, tp=int(tp),
                    precision=tp / len(kept) if kept else float("nan"), recall=tp / n_gt if n_gt else float("nan"),
                    ap=average_precision([s for s, _ in kept], [t for _, t in kept], n_gt))
    return rows, detection


HEAD = ("| {} | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |\n"
        "|---|---|---|---|---|---|---|---|---|---|")


def line(name, rows):
    if not rows:
        return f"| {name} | 0 |" + " – |" * 8
    err = np.array([r["err"] for r in rows])
    ok = np.isfinite(err)
    cells = [f"{len(rows)}", f"{ok.mean():.0%}"] + [f"{np.mean([r[f'hit@{t:g}'] for r in rows]):.0%}" for t in THRESHOLDS]
    cells += ([f"{np.median(err[ok]):.2f}", f"{np.nanmedian([r['radial'] for r in rows]):+.2f}",
               f"{np.nanmedian(np.abs([r['lateral'] for r in rows])):.2f}"] if ok.any() else ["–"] * 3)
    return f"| {name} | " + " | ".join(cells) + " |"


def clusters(rows, unit, *fields, unit_order=None):
    """Per-cluster arrays of the given row fields, in a fixed cluster order."""
    groups = dict.fromkeys(unit_order or [], None)
    groups = {k: [] for k in groups}
    for r in rows:
        groups.setdefault(r[unit], []).append([float(r[f]) for f in fields])
    arrays = [np.array(v, float).reshape(-1, len(fields)) for v in groups.values()]
    return [a[:, 0] for a in arrays] if len(fields) == 1 else [tuple(a[:, k] for k in range(len(fields))) for a in arrays]


def finite_median(a):
    a = a[np.isfinite(a)]
    return np.median(a) if len(a) else np.nan


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mask_source")
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--name", default="localization")
    ap.add_argument("--unit", default="clip", choices=("clip", "scene"), help="what the bootstrap resamples")
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--common", action="store_true")
    ap.add_argument("--pairs", default="model", choices=("model", "scale"))
    ap.add_argument("--keys", default=",".join(k for k, _ in KEYS))
    args = ap.parse_args()
    clips, note = load_clips(), ""
    if args.common:
        def has_scale(clip):
            for run in args.runs:
                with open(f"{OUT}/lifted/{args.mask_source}/{run}/{clip['clip_id']}.json") as fh:
                    if json.load(fh)["scale"] is None:
                        return False
            return True
        kept = [c for c in clips if has_scale(c)]
        note = f" Only the {len(kept)} of {len(clips)} clips where every listed run has a scale are scored."
        clips = kept
    ctx = {c["clip_id"]: context(c) for c in clips}
    # Include scenes with no objects of a class as empty clusters in the scene bootstrap.
    unit_order = list(dict.fromkeys(c["scene"] for c in clips)) if args.unit == "scene" else None
    out_dir = f"{OUT}/eval/{args.mask_source}"
    os.makedirs(f"{out_dir}/rows/{args.name}", exist_ok=True)
    n_units = len({c[{"clip": "clip_id", "scene": "scene"}[args.unit]] for c in clips})
    md = [f"# Localization, masks = {args.mask_source}, {len(clips)} clips from {len({c['scene'] for c in clips})} scenes", "",
          "`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come "
          "from the detector). R@t: share within t metres in the ground plane. Error statistics are over those "
          "objects only. Radial < 0 means nearer to the camera than the box centre." + note, ""]

    for key in args.keys.split(","):
        title = dict(KEYS).get(key, f"`{key}`")
        results = {run: evaluate(run, key, args.mask_source, clips, ctx) for run in args.runs}
        table = {run: rows for run, (rows, _) in results.items()}
        for run, rows in table.items():
            with open(f"{out_dir}/rows/{args.name}/{run.replace('/', '_')}__{key}.csv", "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
        md += [f"## {title}", "", HEAD.format("run / class")]
        for run, rows in table.items():
            for label in EVAL_RANGE:
                md.append(line(f"{run} / {label}", [r for r in rows if r["label"] == label]))

        md += ["", f"95% intervals from {args.boot} bootstrap resamples of the {n_units} {args.unit}s. Objects in one "
               f"{args.unit} are kept together; with clips as the unit, clips of one scene still count as "
               "independent, so the intervals are too narrow.", "",
               "| run / class | R@1 | R@2 | R@4 | median err (m) |", "|---|---|---|---|---|"]
        for run, rows in table.items():
            for label in EVAL_RANGE:
                sel, cells = [r for r in rows if r["label"] == label], []
                for tau in (1.0, 2.0, 4.0):
                    lo, hi = cluster_bootstrap(clusters(sel, args.unit, f"hit@{tau:g}", unit_order=unit_order), np.mean, args.boot)
                    cells.append(f"{np.mean([r[f'hit@{tau:g}'] for r in sel]):.0%} [{lo:.0%}, {hi:.0%}]")
                lo, hi = cluster_bootstrap(clusters(sel, args.unit, "err", unit_order=unit_order), finite_median, args.boot)
                cells.append(f"{finite_median(np.array([r['err'] for r in sel])):.2f} [{lo:.2f}, {hi:.2f}]")
                md.append(f"| {run} / {label} | " + " | ".join(cells) + " |")

        same = 1 if args.pairs == "model" else 0  # which part of "model/scale" the two runs must share
        pairs = [(a, b) for i, a in enumerate(args.runs) for b in args.runs[i + 1:]
                 if a.split("/")[same] == b.split("/")[same] and "lidar_oracle" not in (a.split("/")[0], b.split("/")[0])]
        if pairs:
            md += ["", "Paired differences (first minus second) on the same objects, same bootstrap. An interval "
                   "that excludes 0 separates the two runs.", "",
                   "| runs / class | ΔR@2 (points) | Δ median err (m) |", "|---|---|---|"]
            for a, b in pairs:
                for label in EVAL_RANGE:
                    ra, rb = ([r for r in table[x] if r["label"] == label] for x in (a, b))
                    assert [r["ann_token"] for r in ra] == [r["ann_token"] for r in rb]
                    both = [dict(r, hb=q["hit@2"], eb=q["err"]) for r, q in zip(ra, rb)]
                    d_hit = 100 * (np.mean([r["hit@2"] for r in ra]) - np.mean([r["hit@2"] for r in rb]))
                    lo, hi = cluster_bootstrap(clusters(both, args.unit, "hit@2", "hb", unit_order=unit_order),
                                               lambda x, y: 100 * (x.mean() - y.mean()), args.boot)
                    d_err = finite_median(np.array([r["err"] for r in ra])) - finite_median(np.array([r["err"] for r in rb]))
                    elo, ehi = cluster_bootstrap(clusters(both, args.unit, "err", "eb", unit_order=unit_order),
                                                 lambda x, y: finite_median(x) - finite_median(y), args.boot)
                    md.append(f"| {a} − {b} / {label} | {d_hit:+.0f} [{lo:+.0f}, {hi:+.0f}] | {d_err:+.2f} [{elo:+.2f}, {ehi:+.2f}] |")

        if args.mask_source != "oracle_gt":
            md += ["", "Detections after the range limit. `ignored` landed on an annotated object that is not scored "
                   "(out of range, no LiDAR return, centre outside the image, or a compatible class such as a truck "
                   "for \"car\") and count neither way. AP as in nuScenes.", "",
                   "| run / class | detections | ignored @2 m | precision @2 m | recall @2 m | AP @0.5 | AP @1 | AP @2 | AP @4 | mean AP |",
                   "|---|---|---|---|---|---|---|---|---|---|"]
            for run, (_, det) in results.items():
                for label in EVAL_RANGE:
                    d2, aps = det[label, 2.0], [det[label, t]["ap"] for t in THRESHOLDS]
                    md.append(f"| {run} / {label} | {d2['n_pred']} | {d2['ignored']} | {d2['precision']:.0%} | {d2['recall']:.0%} | "
                              + " | ".join(f"{a:.3f}" for a in aps) + f" | {np.mean(aps):.3f} |")

        def breakdown(name, groups):
            md.extend(["", HEAD.format(f"run / {name}")])
            for run, rows in table.items():
                for group, keep in groups:
                    md.append(line(f"{run} / {group}", [r for r in rows if keep(r)]))

        breakdown("range (m)", [(f"{lo}–{hi}", lambda r, lo=lo, hi=hi: lo <= r["range"] < hi) for lo, hi in RANGE_BINS])
        breakdown("visibility", [(n, lambda r, v=v: r["visibility"] == v)
                                 for v, n in ((1, "0–40%"), (2, "40–60%"), (3, "60–80%"), (4, "80–100%"))])
        breakdown(f"class, motion (ground-truth box speed above {MOVING} m/s = moving)",
                  [(f"{label}, {name}", lambda r, label=label, f=f: r["label"] == label and r["speed"] is not None and f(r["speed"]))
                   for label in EVAL_RANGE for name, f in (("static", lambda s: s <= MOVING), ("moving", lambda s: s > MOVING))])
        breakdown("ego speed over the clip", [("under 0.5 m/s", lambda r: r["ego_speed"] < 0.5),
                                              ("0.5–5 m/s", lambda r: 0.5 <= r["ego_speed"] < 5),
                                              ("5 m/s and more", lambda r: r["ego_speed"] >= 5)])
        breakdown("image share covered by moving objects (2D boxes)",
                  [("none", lambda r: r["dynamic_share"] == 0), ("up to 2%", lambda r: 0 < r["dynamic_share"] <= 0.02),
                   ("over 2%", lambda r: r["dynamic_share"] > 0.02)])
        breakdown("time of day", [("day", lambda r: not r["night"]), ("night", lambda r: r["night"])])
        breakdown("condition (night takes precedence over rain)",
                  [(name, lambda r, name=name: r["condition"] == name) for name in ("day_clear", "night", "rain")])
        breakdown("location", [(name, lambda r, name=name: r["location"] == name)
                               for name in sorted({c["location"] for c in ctx.values()})])
        md.append("")

    with open(f"{out_dir}/{args.name}.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))
