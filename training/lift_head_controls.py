"""Audit the predeclared shuffled-target expectation using frozen P1 S4 rows; no refitting.

Usage: python training/lift_head_controls.py --project /.../cs543 --out docs/results/s10/controls
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from lift_head import tier_of
from lift_head_priority import MODELS
from lift_head_workflow import sha, write
from s2_stats import SceneBootstrap, cell, interval


def rows(path, label):
    with path.open() as f:
        return [r for r in csv.DictReader(f) if r["label"] == label]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    clips = json.loads((args.project / "runs/s4/val-clips.json").read_text())
    scenes = sorted({c["scene"] for c in clips})
    assert len(clips) == 2887 and len(scenes) == 150
    boot = SceneBootstrap(scenes, 1000, seed=0)
    result = {"cohort": {"clips": 2887, "scenes": 150, "cars": 5767, "pedestrians": 2143},
              "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "bootstrap": {"unit": "scene", "draws": 1000, "seed": 0}, "rows": [], "input_sha256": {}}
    md = ["# Shuffled-target expectation audit", "",
          ("The brief expected the shuffled-target head to do no better than the constant push. This table "
           "checks that expectation with the already frozen P1 fits and S4 detection-mode rows. Nothing is "
           "refitted or selected. All eligible GT objects remain in recall denominators. Differences use "
           "1,000 paired draws of all 150 val scenes, seed 0, including empty clusters."), "",
          ("Targets were shuffled jointly across training objects with seed 543; each training CV fold shuffles "
           "only its own training targets. Shuffling leaves the depth anchor and target marginal distribution "
           "intact. A learned near-constant correction can therefore beat a poorly calibrated fixed push; this "
           "is not a guarantee of useful object-conditioned learning. The fitted head must also be compared "
           "with shuffle, and control success must not be asserted for every source/class."), "",
          "| source / scale | tier | class | N GT | fixed push R@2 [95%] | shuffled R@2 [95%] | GBT R@2 [95%] | shuffle minus push points [95%] | GBT minus shuffle points [95%] |",
          "|---|---|---|---|---|---|---|---|---|"]
    for model, runs in MODELS.items():
        root = args.project / f"runs/s10/priority/{model}"
        for run in runs:
            for label, expected in (("car", 5767), ("pedestrian", 2143)):
                selections, summaries = {}, {}
                for key in ("center_prior", "center_head_shuffled", "center_head"):
                    path = root / f"s4_rows/{run.replace('/', '_')}__{key}__s10_s4.csv"
                    selected = rows(path, label)
                    result["input_sha256"][str(path)] = sha(path)
                    assert len(selected) == expected
                    selections[key] = selected
                    values = [float(r["hit@2"] == "True") for r in selected]
                    summaries[key] = interval(*boot.samples(values, [r["scene"] for r in selected], "mean"))
                differences = {}
                for a, b in (("center_head_shuffled", "center_prior"), ("center_head", "center_head_shuffled")):
                    ra, rb = selections[a], selections[b]
                    assert [(r["clip"], r["ann_token"], r["scene"]) for r in ra] == [
                        (r["clip"], r["ann_token"], r["scene"]) for r in rb]
                    delta = 100 * np.array([int(r["hit@2"] == "True") - int(q["hit@2"] == "True") for r, q in zip(ra, rb)])
                    differences[f"{a}_minus_{b}"] = interval(*boot.samples(delta, [r["scene"] for r in ra], "mean"))
                record = {"run": run, "tier": tier_of(run), "class": label, "n": expected,
                          "R@2": summaries, "paired_R@2_points": differences}
                result["rows"].append(record)
                md.append(f"| {run} | {tier_of(run)} | {label} | {expected} | " +
                          " | ".join(cell(summaries[k], True) for k in selections) + " | " +
                          " | ".join(cell(v, signed=True) for v in differences.values()) + " |")
    positive = [r for r in result["rows"] if r["paired_R@2_points"]["center_head_shuffled_minus_center_prior"]["low"] > 0]
    md += ["", "The shuffled head exceeds the fixed push with a positive paired interval in: " +
           "; ".join(f"{r['run']} / {r['class']}" for r in positive) + ".", "",
           ("The exact-target positive control and its available-anchor coverage are reported in the primary "
            "overview. Those check coordinate conversion only. This shuffle audit checks a different claim; "
            "it does not establish absence of dataset bias or pretraining overlap."), ""]
    args.out.mkdir(parents=True, exist_ok=True)
    write(args.out / "metrics.json", result)
    (args.out / "README.md").write_text("\n".join(md))


if __name__ == "__main__":
    main()
