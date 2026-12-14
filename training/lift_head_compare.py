"""Compare E6 with S4 on identical GT keys using S4's frozen detection-mode scorer.

Usage: python training/lift_head_compare.py unidepth_v2/native --project /.../cs543 --out /.../record
Oracle correspondence and detection-mode results are reported separately. Neither changes model selection.
"""
import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
PROJECT = Path(os.environ.get("S10_PROJECT", "/mnt/workspace/users/tianjun/research/cs543"))
SCORER = PROJECT / "runs/s4/scorer-2bd648b552adfcbc09496bae21a02adee8c68a72"
sys.path[:0] = [str(SCORER / "eval"), str(SCORER / "datasets"), str(CODE / "geometry"), str(CODE / "training")]
import localization
import nuscenes_io as io
from lift_head import tier_of
from lift_head_features import can_speed
from lift_head_scoring_view import prepare as prepare_scoring_view
from s2_stats import SceneBootstrap, cell, interval, object_summary

KEYS = ("center", "center_prior", "center_prior_fit", "center_extent", "center_q", "center_head", "center_head_mlp",
        "center_head_shuffled")


def load_rows(path):
    with Path(path).open() as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("err", "radial", "lateral", "range"):
            r[k] = float(r[k])
        for k in list(r):
            if k.startswith("hit@"):
                r[k] = float(r[k] == "True")
    return rows


def identity(rows):
    return [(r["clip"], r["ann_token"], r["label"]) for r in rows]


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, list):
        return [clean(v) for v in value]
    if isinstance(value, (float, np.floating)) and not np.isfinite(value):
        return None
    return value


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--keys", nargs="+", default=KEYS)
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--head-suffix", default="head")
    ap.add_argument("--cached-rows", action="store_true", help="rebuild summaries from previously scored per-object CSVs")
    ap.add_argument("--detection-only", action="store_true", help="omit the additional oracle-identity diagnostic")
    args = ap.parse_args()
    if (PROJECT / "runs/s10/BUDGET_ACTIVE").exists() and args.mask_source != "oracle_gt":
        args.keys = [k for k in args.keys if k in ("center", "center_prior", "center_extent", "center_q", "center_head")]
    assert args.project == PROJECT and SCORER.is_dir()
    clips = io.load_clips()
    s4_clips = json.loads((PROJECT / "runs/s4/val-clips.json").read_text())
    assert clips == s4_clips, "S4 comparison requires exactly the frozen full-val cohort"
    scenes = sorted({c["scene"] for c in clips})
    assert len(clips) == 2887 and len(scenes) == 150
    bootstrap = SceneBootstrap(scenes, args.boot, seed=0)
    # Every comparison uses the same frozen GT recipe/cohort. Reuse S10's first
    # complete cache instead of projecting and writing all annotations per budget.
    warm = PROJECT / "runs/s10/priority/unidepth_v2/s4_gt_cache"
    warm.mkdir(parents=True, exist_ok=True)
    shared = PROJECT / "runs/s10/s4_gt_cache_2bd648b552ad"
    try:
        shared.symlink_to(warm, target_is_directory=True)
    except FileExistsError:
        assert shared.resolve() == warm.resolve()
    io.CACHE = str(shared)
    ctx = {} if args.cached_rows else {c["clip_id"]: localization.context(c) for c in clips}
    detectors = {m: load_rows(PROJECT / f"root/outputs/val/eval/det3d/s4/{m}_native__center_prior.csv")
                 for m in ("pgd", "fcos3d")}
    assert identity(detectors["pgd"]) == identity(detectors["fcos3d"])
    assert len(detectors["pgd"]) == 7910
    target = Path(io.OUT) / "lifted/s10_s4"
    if not target.exists():
        target.symlink_to(Path(io.OUT) / "lifted" / args.mask_source, target_is_directory=True)
    args.out.mkdir(parents=True, exist_ok=True)
    rows_dir = args.out / "s4_rows"
    rows_dir.mkdir(exist_ok=True)
    result = {"cohort": {"clips": 2887, "scenes": 150, "cars": 5767, "pedestrians": 2143},
              "scorer": str(SCORER), "scorer_sha256": {f: hashlib.sha256((SCORER / f).read_bytes()).hexdigest()
                  for f in ("eval/localization.py", "eval/metrics.py", "eval/gt_filter.py", "datasets/nuscenes_io.py")},
              "revision": subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip(),
              "bootstrap": {"unit": "scene", "draws": args.boot, "seed": 0},
              "gt_cache": str(shared),
              "mask_source": args.mask_source, "head_suffix": args.head_suffix, "rows": {}, "paired": {},
              "detection": {}, "cached_rows": args.cached_rows, "head_provenance": {}, "row_sha256": {},
              "scoring_views": {}}
    md = ["# E6 against PGD and FCOS3D on identical full-val GT objects", "",
          ("2,887 clips, 150 scenes; 5,767 cars and 2,143 pedestrians. Intervals use 1,000 paired scene draws, seed 0, "
          "including empty scene clusters. The primary comparison calls S4's frozen shared scorer in detection mode: "
          "score-ordered greedy matching is repeated independently at 0.5/1/2/4 m, predicted ranges are filtered, "
          "and error medians condition on matches at 4 m. Every eligible GT object remains in recall denominators. "
          "The fixed-identity oracle "
          "diagnostic is separate, and its unbounded errors must not be compared directly with S4's matched medians. "
          "LiDAR-free head rows include CAN ego speed; PGD/FCOS3D use camera/calibration inputs. "
          "All fitted choices use training scenes only."), ""]
    if args.mask_source == "oracle_gt":
        md += [("Oracle masks supply privileged detection/segmentation; these rows are not end to end detector results. "
                "Oracle scores are tied at 1 and preserve deterministic annotation order."), ""]
    else:
        md += [(f"End to end masks: `{args.mask_source}`. All final S3 detector scores are retained; no new "
               "threshold, matching rule or NMS is chosen from val. Both missed and unmatched detections remain "
                "visible in recall and detection statistics."), ""]
        md += [("A scoring-only copy removes prediction classes outside S4's two-class EVAL_RANGE before "
                "the frozen evaluator indexes centre keys. Their masks remain context during feature extraction. "
                "All car/pedestrian coordinates, scores and relative order are retained, as are all GT objects. "
                "Input hashes and excluded-class counts are recorded in scoring_views."), ""]

    def add(name, tier, protocol, rows):
        assert identity(rows) == identity(detectors["pgd"]), (name, protocol, "GT support mismatch")
        result["rows"][name + ":" + protocol] = {}
        for label in ("car", "pedestrian"):
            selected = [r for r in rows if r["label"] == label]
            stats = object_summary(selected, bootstrap)
            result["rows"][name + ":" + protocol][label] = {"n": len(selected), "tier": tier, "metrics": stats}
            md.append(f"| {name} | {tier} | {protocol} | {label} | {len(selected)} | "
                      + " | ".join(cell(stats[f"R@{t}"], True) for t in ("0.5", "1", "2", "4"))
                      + " | " + cell(stats["median_error"]) + " | " + cell(stats["radial_bias"], signed=True) + " |")

    md += ["| method/key | tier | matching | class | N GT | R@0.5 | R@1 | R@2 | R@4 | median BEV m | radial m |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, rows in detectors.items():
        add(name, "lidar_free", "S4 detection", rows)
    pair_lines = ["", "## Paired differences versus the trained detectors", "",
                  ("Recall differences use all GT observations. Error differences condition on objects with finite "
                  "4 m matched errors in both methods; N paired is reported."), "",
                  "| head / detector | class | N GT | ΔR@2 points [95%] | N error pairs | Δmedian BEV m [95%] |",
                  "|---|---|---|---|---|---|"]
    for run in args.runs:
        prediction = Path(io.OUT) / f"lifted/{args.mask_source}/{run}+{args.head_suffix}/{clips[0]['clip_id']}.json"
        result["head_provenance"][run] = json.loads(prediction.read_text()).get("head")
        speeds = {c["clip_id"]: can_speed(c) for c in clips} if tier_of(run) == "lidar_free" and not args.cached_rows else {}
        evaluation_source = "s10_s4"
        if args.mask_source != "oracle_gt" and not args.cached_rows:
            result["scoring_views"][run] = prepare_scoring_view(
                io.OUT, args.mask_source, run + "+" + args.head_suffix, clips, localization.EVAL_RANGE, args.keys,
                args.out / f"scoring_view_{run.replace('/', '_')}.json")
            evaluation_source = "s10_s4_detector"
        for key in args.keys:
            protocols = [("s10_s4", "S4 detection")]
            if args.mask_source == "oracle_gt" and not args.detection_only:
                protocols.append(("oracle_gt", "oracle identity"))
            for source, protocol in protocols:
                path = rows_dir / f"{run.replace('/', '_')}__{key}__{source}.csv"
                if args.cached_rows:
                    rows, detection = load_rows(path), None
                else:
                    rows, detection = localization.evaluate(run + "+" + args.head_suffix, key,
                                                           evaluation_source if source == "s10_s4" else source, clips, ctx)
                if detection is not None:
                    result["detection"][f"{run}/{key}"] = {f"{label}@{tau:g}": value
                                                          for (label, tau), value in detection.items()}
                if speeds:
                    for row in rows:
                        row["ego_speed"] = speeds[row["clip"]]
                        row["ego_speed_source"] = "can_bus"
                name = f"{run}/{key}"
                add(name, tier_of(run), protocol, rows)
                if not args.cached_rows:
                    with path.open("w", newline="") as f:
                        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
                        writer.writeheader()
                        writer.writerows(rows)
                result["row_sha256"][str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()
                if key not in ("center_head", "center_head_mlp") or source != "s10_s4":
                    continue
                for other, other_rows in detectors.items():
                    for label in ("car", "pedestrian"):
                        a = [r for r in rows if r["label"] == label]
                        b = [r for r in other_rows if r["label"] == label]
                        ids = [r["scene"] for r in a]
                        delta = np.array([r["hit@2"] - q["hit@2"] for r, q in zip(a, b)]) * 100
                        recall = interval(*bootstrap.samples(delta, ids, "mean"))
                        common = [i for i, (r, q) in enumerate(zip(a, b)) if np.isfinite(r["err"]) and np.isfinite(q["err"])]
                        sa = bootstrap.samples([a[i]["err"] for i in common], [ids[i] for i in common])
                        sb = bootstrap.samples([b[i]["err"] for i in common], [ids[i] for i in common])
                        error = interval(sa[0] - sb[0], sa[1] - sb[1])
                        tag = f"{name}/{other}/{label}"
                        result["paired"][tag] = {"n": len(a), "n_error_pairs": len(common), "R@2_points": recall,
                                                   "median_error_common": error}
                        pair_lines.append(f"| {name} / {other} | {label} | {len(a)} | {cell(recall, signed=True)} | "
                                          f"{len(common)} | {cell(error, signed=True)} |")
            print(run, key, "comparison scored", flush=True)
    (args.out / "s4_comparison.json").write_text(json.dumps(clean(result), indent=1) + "\n")
    # Separate immutable metrics from orchestration command records (legacy controllers
    # used the same basename for those records).
    (args.out / "s4_metrics.json").write_text(json.dumps(clean(result), indent=1) + "\n")
    (args.out / "s4_comparison.md").write_text("\n".join(md + pair_lines) + "\n")


if __name__ == "__main__":
    main()
