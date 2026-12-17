"""Paired LiDAR-depth perception ceiling, preserving the existing localization/ignore protocol.

Usage: python perception/report_ceiling.py --out /run/s3/ceiling_val
Uses scene bootstrap for recall, precision, AP and paired recall differences. Does not select settings.
"""
import argparse
import json
import os
import sys
from pathlib import Path

import numpy as np
from common import atomic_json, provenance

CODE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "eval")]
from gt_filter import EVAL_RANGE
from localization import context
from metrics import THRESHOLDS, average_precision, cluster_bootstrap, match
from nuscenes_io import OUT, load_clips


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sources", nargs="+", default=["gdino_nov30_s3", "gdino2_sam2_full", "gdino2_sam2", "gdino2_sam2_low"])
    ap.add_argument("--clips")
    ap.add_argument("--out", required=True)
    ap.add_argument("--boot", type=int, default=1000)
    args = ap.parse_args()
    clips = load_clips(args.clips)
    scenes = sorted({c["scene"] for c in clips})
    ctx = {c["clip_id"]: context(c) for c in clips}
    results, paired = {}, []
    # Include zero-target scenes in every resample, maintaining a common scene order for pairing.
    def interval(groups, stat):
        value = stat(*(np.concatenate([g[k] for g in groups]) for k in range(len(groups[0]))))
        lo, hi = cluster_bootstrap(groups, stat, args.boot, seed=543)
        return {"value": float(value) if np.isfinite(value) else None,
                    "ci95": [float(x) if np.isfinite(x) else None for x in (lo, hi)]}
    hit_rows = {}
    for source in args.sources:
        results[source] = {}
        for centre in ("center", "center_prior"):
            data = []
            for clip in clips:
                c = ctx[clip["clip_id"]]
                path = Path(OUT) / "lifted" / source / "lidar_oracle/native" / f"{clip['clip_id']}.json"
                objects = json.loads(path.read_text())["objects"]
                p = [{"xy": o[centre][:2], "label": o["label"], "score": o["score"]} for o in objects
                     if o["label"] in EVAL_RANGE and np.hypot(*o[centre][:2]) <= EVAL_RANGE[o["label"]]]
                data.append({"preds": p, "gts": [{"xy": g["center"][:2], "label": g["label"]} for g in c["scored"]],
                                 "ignore": [{"xy": g["center"][:2], "label": g["label"]} for g in c["ignore"]]})
            matches = {tau: match(data, tau) for tau in THRESHOLDS}
            results[source][centre] = {}
            for label in EVAL_RANGE:
                result = {}
                for tau in THRESHOLDS:
                    parts = {s: [[], [], []] for s in scenes}
                    hits = []
                    for clip, d, m in zip(clips, data, matches[tau]):
                        scores, tp, hit = parts[clip["scene"]]
                        for p, status in zip(d["preds"], m["status"]):
                            if p["label"] == label and status != "ignored":
                                scores.append(p["score"])
                                tp.append(status == "tp")
                        h = [gi in m["gt_to_pred"] for gi, g in enumerate(d["gts"]) if g["label"] == label]
                        hit.extend(h)
                        hits.extend({"clip_id": clip["clip_id"], "scene": clip["scene"], "hit": int(v)} for v in h)
                    groups = [tuple(np.asarray(x, float) for x in parts[s]) for s in scenes]
                    recall_stat = lambda score, tp, hit: hit.mean() if len(hit) else np.nan
                    precision_stat = lambda score, tp, hit: tp.mean() if len(tp) else np.nan
                    ap_stat = lambda score, tp, hit: average_precision(score, tp, len(hit))
                    result[str(tau)] = {"n_gt": sum(len(g[2]) for g in groups), "n_pred": sum(len(g[0]) for g in groups),
                                            "recall": interval(groups, recall_stat), "precision": interval(groups, precision_stat),
                                            "ap": interval(groups, ap_stat)}
                    hit_rows[source, centre, label, tau] = hits
                results[source][centre][label] = result
    for source in args.sources[1:]:
        for centre in ("center", "center_prior"):
            for label in EVAL_RANGE:
                for tau in THRESHOLDS:
                    a, b = (hit_rows[s, centre, label, tau] for s in (source, args.sources[0]))
                    assert [r["clip_id"] for r in a] == [r["clip_id"] for r in b]
                    parts = {s: [] for s in scenes}
                    for r, q in zip(a, b):
                        parts[r["scene"]].append(r["hit"] - q["hit"])
                    groups = [(np.asarray(parts[s], float),) for s in scenes]
                    paired.append({"source": source, "baseline": args.sources[0], "centre": centre, "label": label, "threshold": tau,
                                       "n": len(a), "delta_recall": interval(groups, lambda d: d.mean() if len(d) else np.nan)})
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    atomic_json(out / "results.json", {"results": results, "paired": paired, "clips": len(clips), "scenes": len(scenes),
                                           "provenance": provenance(vars(args), args.clips or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json"))})
    def cell(r, percent=False):
        if r["value"] is None:
            return "NA"
        factor = 100 if percent else 1
        return f"{factor*r['value']:.3f} [{factor*r['ci95'][0]:.3f}, {factor*r['ci95'][1]:.3f}]"
    md = ["# End-to-end ceiling: LiDAR depth in detector masks", "", f"{len(clips)} clips, {len(scenes)} scenes. Scene bootstrap, {args.boot} draws, seed 543; 95% intervals.",
          "The existing localization protocol is retained, including its compatible-unscored-object ignore rule (e.g. a truck can excuse a car prediction). 2D precision uses the stricter same-class rule, as documented in the detector table.",
          "", "| source | centre | class | threshold m | N GT | N predictions | recall % [95% CI] | precision % [95% CI] | AP [95% CI] |", "|---|---|---|---:|---:|---:|---|---|---|"]
    for source, centres in results.items():
        for centre, classes in centres.items():
            for label, thresholds in classes.items():
                for tau, r in thresholds.items():
                    md.append(f"| {source} | {centre} | {label} | {tau} | {r['n_gt']} | {r['n_pred']} | {cell(r['recall'], True)} | {cell(r['precision'], True)} | {cell(r['ap'])} |")
    md += ["", "| source minus baseline | centre | class | threshold m | N GT | paired recall delta (points) [95% CI] |", "|---|---|---|---:|---:|---|"]
    for r in paired:
        md.append(f"| {r['source']} - {r['baseline']} | {r['centre']} | {r['label']} | {r['threshold']} | {r['n']} | {cell(r['delta_recall'], True)} |")
    (out / "results.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
