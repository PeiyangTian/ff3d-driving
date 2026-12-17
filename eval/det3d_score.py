"""Score PGD/FCOS3D with localization.evaluate and scene-bootstrap intervals.

Usage: .venv/bin/python eval/det3d_score.py --data-root /.../nuscenes/full
  --clips /.../val/clips.json --output /.../val --report /.../runs/s4/val
No fitting or model selection is performed. All post-NMS scores are retained.
"""
import argparse
import csv
import json
import os
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
SCORER = Path(os.environ.get("FF3D_SCORER_DIR", str(CODE)))
sys.path[:0] = [str(SCORER / "eval"), str(SCORER / "datasets"), str(CODE / "geometry"), str(CODE / "perception")]
import localization
import nuscenes_io as io
from det3d import atomic_json
from gt_filter import EVAL_RANGE
from metrics import THRESHOLDS, average_precision, match
from mono3d import git, sha256

# Full coverage names S1's frozen cohort, rather than an image-count heuristic.
FULL_VAL_CLIP_SHA256 = "c7f3f1f37193aa0aac2efdf1740bea0d95eb929efc0c5c18b67800f616faf163"


def clean(value):
    if isinstance(value, dict):
        return {str(k): clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    if isinstance(value, (float, np.floating)) and not np.isfinite(value):
        return None
    return value


def median(values):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    return float(np.median(values)) if len(values) else float("nan")


def recall_averaged_ate(scores, tps, errors, n_gt):
    """nuScenes' confidence-interpolated cumulative TP error, above recall 0.1.

    Inputs have the shared scorer's matching and ignore protocol; therefore this
    is a CAM_FRONT diagnostic, not an official six-camera benchmark result.
    """
    if not n_gt or not np.any(tps):
        return 1.0
    recall = np.cumsum(tps) / n_gt
    confidence = np.interp(np.linspace(0, 1, 101), recall, scores, right=0)
    cumulative = np.cumsum(errors[tps]) / np.arange(1, int(tps.sum()) + 1)
    curve = np.interp(confidence[::-1], scores[tps][::-1], cumulative[::-1])[::-1]
    nonzero = np.flatnonzero(confidence)
    last = int(nonzero[-1]) if len(nonzero) else 0
    return float(curve[11:last + 1].mean()) if last >= 11 else 1.0


def summary(rows):
    return {**{f"R@{t:g}": float(np.mean([r[f"hit@{t:g}"] for r in rows])) for t in THRESHOLDS},
            "median_bev_m": median([r["err"] for r in rows]),
            "median_radial_m": median([r["radial"] for r in rows]),
            "median_abs_lateral_m": median([abs(r["lateral"]) for r in rows])}


def summarize(rows, scenes, resamples):
    if not rows:
        return {"n": 0, "matched_at4": 0, "metrics": {}}
    groups = {scene: [] for scene in scenes}
    for row in rows:
        groups[row["scene"]].append(row)
    values = summary(rows)
    boot = {key: [] for key in values}
    for indices in resamples:
        sampled = [r for i in indices for r in groups[scenes[i]]]
        if sampled:
            for key, value in summary(sampled).items():
                if np.isfinite(value):
                    boot[key].append(value)
    return {"n": len(rows), "matched_at4": int(sum(np.isfinite(r["err"]) for r in rows)),
                "metrics": {key: {"value": value, "ci95": np.percentile(boot[key], [2.5, 97.5]).tolist()
                                   if boot[key] else [float("nan")] * 2} for key, value in values.items()}}


def detection_intervals(run, clips, ctx, output, scenes, resamples):
    data = []
    for clip in clips:
        objects = json.loads((output / "lifted/det3d" / run / f"{clip['clip_id']}.json").read_text())["objects"]
        preds = [{"xy": o["center"][:2], "label": o["label"], "score": o["score"]} for o in objects
                 if o["label"] in EVAL_RANGE and np.hypot(*o["center"][:2]) <= EVAL_RANGE[o["label"]]]
        context = ctx[clip["clip_id"]]
        data.append({"preds": preds, "gts": [{"xy": g["center"][:2], "label": g["label"]} for g in context["scored"]],
                         "ignore": [{"xy": g["center"][:2], "label": g["label"]} for g in context["ignore"]]})
    scene_ids = {scene: i for i, scene in enumerate(scenes)}
    weights = np.asarray([np.bincount(indices, minlength=len(scenes)) for indices in resamples])
    result = {}
    ap_bootstrap = {label: [] for label in EVAL_RANGE}
    for tau in THRESHOLDS:
        matched = match(data, tau)
        for label in EVAL_RANGE:
            records = []
            for clip, datum, m in zip(clips, data, matched):
                inverse = {pi: gi for gi, pi in m["gt_to_pred"].items()}
                for pi, (p, status) in enumerate(zip(datum["preds"], m["status"])):
                    if p["label"] != label or status == "ignored":
                        continue
                    error = float(np.linalg.norm(np.asarray(p["xy"]) - datum["gts"][inverse[pi]]["xy"])) \
                        if status == "tp" else float("nan")
                    records.append((p["score"], status == "tp", scene_ids[clip["scene"]], error))
            records.sort(key=lambda r: -r[0])
            scores = np.asarray([r[0] for r in records])
            tps = np.asarray([r[1] for r in records])
            sids = np.asarray([r[2] for r in records], dtype=int)
            errors = np.asarray([r[3] for r in records])
            gt_counts = np.zeros(len(scenes), dtype=int)
            for clip, datum in zip(clips, data):
                gt_counts[scene_ids[clip["scene"]]] += sum(g["label"] == label for g in datum["gts"])
            n_gt = int(gt_counts.sum())

            def stat(scores, tps, errors, count):
                return {"precision": float(tps.mean()) if len(tps) else float("nan"),
                            "recall": float(tps.sum() / count) if count else float("nan"),
                            "ap": average_precision(scores, tps, count),
                            "mean_tp_bev_m": float(errors[tps].mean()) if np.any(tps) else float("nan"),
                            "recall_averaged_ate_m": recall_averaged_ate(scores, tps, errors, count)}

            point = stat(scores, tps, errors, n_gt)
            bootstrap = {key: [] for key in point}
            for weight in weights:
                mult = weight[sids]
                sampled = stat(np.repeat(scores, mult), np.repeat(tps, mult), np.repeat(errors, mult),
                               int(weight @ gt_counts))
                for key, value in sampled.items():
                    if np.isfinite(value):
                        bootstrap[key].append(value)
            result[f"{label}@{tau:g}"] = {"n_gt": n_gt, "n_predictions": len(records), "tp": int(tps.sum()),
                "mean_tp_bev_m": point["mean_tp_bev_m"],
                "metrics": {key: {"value": value, "ci95": np.percentile(bootstrap[key], [2.5, 97.5]).tolist()
                                   if bootstrap[key] else [float("nan")] * 2} for key, value in point.items()}}
            ap_bootstrap[label].append(bootstrap["ap"])
    result["mean_ap"] = {
        label: {"value": float(np.mean([result[f"{label}@{tau:g}"]["metrics"]["ap"]["value"] for tau in THRESHOLDS])),
                "ci95": np.percentile(np.mean(ap_bootstrap[label], axis=0), [2.5, 97.5]).tolist()}
        for label in EVAL_RANGE}
    return result


def paired_summary(first, second, scenes, resamples):
    """The same scene draws and GT identities must be used on both sides."""
    assert [(r["clip"], r["ann_token"]) for r in first] == [(r["clip"], r["ann_token"]) for r in second]
    groups = {scene: ([], []) for scene in scenes}
    for a, b in zip(first, second):
        groups[a["scene"]][0].append(a)
        groups[a["scene"]][1].append(b)

    def difference(a, b):
        sa, sb = summary(a), summary(b)
        return {key: sa[key] - sb[key] for key in sa}

    values = difference(first, second)
    bootstrap = {key: [] for key in values}
    for indices in resamples:
        a = [r for i in indices for r in groups[scenes[i]][0]]
        b = [r for i in indices for r in groups[scenes[i]][1]]
        if not a:
            continue
        for key, value in difference(a, b).items():
            if np.isfinite(value):
                bootstrap[key].append(value)
    return {key: {"value": value, "ci95": np.percentile(bootstrap[key], [2.5, 97.5]).tolist()
                      if bootstrap[key] else [float("nan")] * 2} for key, value in values.items()}


def fmt(metric, percent=False):
    if metric is None or metric["value"] is None:
        return "NA"
    factor, digits = (100, 2) if percent else (1, 4)
    value = metric["value"] * factor
    lo, hi = metric["ci95"]
    if lo is None or hi is None:
        return f"{value:.{digits}f} [NA]"
    return f"{value:.{digits}f} [{lo * factor:.{digits}f}, {hi * factor:.{digits}f}]"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--clips", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--runs", nargs="+", default=["pgd/native", "fcos3d/native"])
    parser.add_argument("--boot", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    from nuscenes.nuscenes import NuScenes
    from nuscenes.utils.splits import create_splits_scenes

    nusc = NuScenes("v1.0-trainval", dataroot=str(args.data_root), verbose=False)
    io.nusc = lambda: nusc
    io.OUT = localization.OUT = str(args.output)
    clips = json.loads(args.clips.read_text())
    assert all(c["scene"] in create_splits_scenes()["val"] for c in clips)
    references = [c["sample_data_tokens"][c["ref_index"]] for c in clips]
    assert len(set(references)) == len(references), "Duplicate reference frames in scoring list"
    assert len({c["clip_id"] for c in clips}) == len(clips), "Duplicate clip IDs"
    for clip, token in zip(clips, references):
        sd = nusc.get("sample_data", token)
        sample = nusc.get("sample", sd["sample_token"])
        scene = nusc.get("scene", sample["scene_token"])
        assert scene["name"] == clip["scene"] and sample["data"]["CAM_FRONT"] == token and sd["is_key_frame"]
    for run in args.runs:
        missing = [c["clip_id"] for c in clips if not
                   (args.output / "lifted/det3d" / run / f"{c['clip_id']}.json").exists()]
        if missing:
            raise RuntimeError(f"{run}: {len(missing)} missing clips; no partial set silently scored")
    args.report.mkdir(parents=True, exist_ok=True)
    # The frozen shared loader may cache GT; keep those writes in S4's own folder.
    io.CACHE = str(args.report / "nusc-cache")
    ctx = {c["clip_id"]: localization.context(c) for c in clips}
    scenes = sorted({c["scene"] for c in clips})
    clips_sha256 = sha256(args.clips)
    cohort_scope = "full planned S1 val cohort" if clips_sha256 == FULL_VAL_CLIP_SHA256 else "partial/alternate val cohort"
    resamples = np.random.default_rng(args.seed).integers(0, len(scenes), size=(args.boot, len(scenes)))
    results = {"revision": git("rev-parse", "HEAD"), "dirty": git("status", "--porcelain"),
                   "command": sys.argv, "seed": args.seed, "bootstrap_unit": "scene", "bootstrap_samples": args.boot,
                   "clips": str(args.clips), "clips_sha256": clips_sha256, "frames": len(clips), "scenes": len(scenes),
                   "split": "val", "cohort_scope": cohort_scope, "scale_tier": "LiDAR-free",
                   "scale_protocol": "Native learned metric scale; train LiDAR supervision; RGB/intrinsics and fixed camera-to-ego calibration at inference; no test-time LiDAR or dataset ego-motion input.",
                   "scorer_revision": (SCORER / "REVISION").read_text().strip() if (SCORER / "REVISION").exists()
                   else git("rev-parse", "HEAD"),
                   "scorer_files": {path: sha256(SCORER / path) for path in
                                 ("eval/localization.py", "eval/metrics.py", "eval/gt_filter.py", "datasets/nuscenes_io.py")},
                   "runs": {}}
    groups = [(label, lambda r, label=label: r["label"] == label) for label in EVAL_RANGE]
    for label in EVAL_RANGE:
        for lo, hi in ((0, 10), (10, 20), (20, 30), (30, EVAL_RANGE[label])):
            groups.append((f"{label}/range/{lo:g}-{hi:g}",
                           lambda r, label=label, lo=lo, hi=hi: r["label"] == label and lo <= r["range"] < hi))
        for vis in (1, 2, 3, 4):
            groups.append((f"{label}/visibility/{vis}",
                           lambda r, label=label, vis=vis: r["label"] == label and r["visibility"] == vis))
        for moving in (False, True):
            groups.append((f"{label}/motion/{'moving' if moving else 'static'}",
                           lambda r, label=label, moving=moving: r["label"] == label and r["speed"] is not None
                           and (r["speed"] > 0.5) == moving))
        for condition in ("day_clear", "rain", "night"):
            groups.append((f"{label}/condition/{condition}",
                           lambda r, label=label, condition=condition: r["label"] == label and r["condition"] == condition))
    markdown = ["# S4 monocular detectors on nuScenes val", "",
                f"Set: official val; {cohort_scope}. Scale tier for all detector tables: **LiDAR-free** at inference.", "",
                "Native metric scale is learned from train LiDAR-derived boxes. Predictions use RGB/intrinsics and fixed camera-to-ego calibration; dataset ego poses are evaluation metadata, not prediction or scale inputs.", "",
                (f"{len(clips)} CAM_FRONT reference images, {len(scenes)} scenes. "
                f"95% intervals: {args.boot} scene bootstrap resamples, seed {args.seed}."), "",
                ("All model-returned post-NMS detections retained. Both centre variants are the gravity centre. "
                "Errors are conditional on matching within 4 m. Detection AP and precision use localization's "
                "range limits and compatible-class ignore protocol. This is not six-camera official mAP/NDS."), ""]
    all_rows = {}
    for run in args.runs:
        rows, detection = localization.evaluate(run, "center_prior", "det3d", clips, ctx)
        for row in rows:
            context = ctx[row["clip"]]
            row["rain"] = context["rain"]
            row["condition"] = context.get("condition", "night" if context["night"] else
                                           "rain" if context["rain"] else "day_clear")
        path = args.report / f"{run.replace('/', '_')}__center_prior.csv"
        with path.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        tables = {name: summarize([r for r in rows if keep(r)], scenes, resamples) for name, keep in groups}
        det_intervals = detection_intervals(run, clips, ctx, args.output, scenes, resamples)
        for label in EVAL_RANGE:
            for tau in THRESHOLDS:
                reference = detection[label, tau]
                actual = det_intervals[f"{label}@{tau:g}"]
                assert actual["n_gt"] == reference["n_gt"] and actual["tp"] == reference["tp"]
                for key in ("precision", "recall", "ap"):
                    assert np.isclose(actual["metrics"][key]["value"], reference[key], equal_nan=True)
        results["runs"][run] = {"groups": tables, "detection": det_intervals, "per_object_rows": str(path)}
        all_rows[run] = rows
        markdown += [f"## {run}", "", "Recall in %, errors in metres. Point estimate [95% interval].", "",
                     "| group | N GT | matched @4 | R@0.5 | R@1 | R@2 | R@4 | median BEV | radial | abs lateral |",
                     "|---|---|---|---|---|---|---|---|---|---|"]
        for group, table in clean(tables).items():
            if not table["n"]:
                continue
            m = table["metrics"]
            cells = [fmt(m[f"R@{t:g}"], True) for t in THRESHOLDS]
            cells += [fmt(m[k]) for k in ("median_bev_m", "median_radial_m", "median_abs_lateral_m")]
            markdown.append(f"| {group} | {table['n']} | {table['matched_at4']} | " + " | ".join(cells) + " |")
        markdown += ["", "| class / distance m | GT | predictions | TP | precision % | recall % | AP | mean TP BEV m | recall-averaged ATE m |",
                     "|---|---|---|---|---|---|---|---|---|"]
        for key, table in clean(det_intervals).items():
            if key == "mean_ap":
                continue
            m = table["metrics"]
            markdown.append(f"| {key} | {table['n_gt']} | {table['n_predictions']} | {table['tp']} | "
                            f"{fmt(m['precision'], True)} | {fmt(m['recall'], True)} | {fmt(m['ap'])} | "
                            f"{fmt(m['mean_tp_bev_m'])} | {fmt(m['recall_averaged_ate_m'])} |")
        markdown += ["", "Mean AP across the four distances:"]
        markdown += [f"- {label}: {fmt(metric)}" for label, metric in clean(det_intervals["mean_ap"]).items()]
        print(run, "scored", len(rows), "objects", flush=True)
        atomic_json(args.report / "metrics.json", clean(results))
    if len(args.runs) == 2:
        a, b = args.runs
        results["paired_first_minus_second"] = {
            label: paired_summary([r for r in all_rows[a] if r["label"] == label],
                                  [r for r in all_rows[b] if r["label"] == label], scenes, resamples)
            for label in EVAL_RANGE}
        markdown += ["", f"## Paired differences: {a} minus {b}", "",
                     "Recall differences in percentage points; median error difference in metres.", "",
                     "| class | R@0.5 | R@1 | R@2 | R@4 | median BEV |", "|---|---|---|---|---|---|"]
        for label, metrics in clean(results["paired_first_minus_second"]).items():
            cells = [fmt(metrics[f"R@{t:g}"], True) for t in THRESHOLDS] + [fmt(metrics["median_bev_m"])]
            markdown.append(f"| {label} | " + " | ".join(cells) + " |")
        atomic_json(args.report / "metrics.json", clean(results))
    (args.report / "results.md").write_text("\n".join(markdown) + "\n")


if __name__ == "__main__":
    main()
