"""Describe paired changes between frozen native UniDepth scene budgets; no refits.

Reports every adjacent budget and 700 versus 150 for both predeclared real heads.
These report-only contrasts do not select a budget, head or training configuration.
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from lift_head_workflow import sha, write
from s2_stats import SceneBootstrap, cell, interval

BUDGETS = (10, 30, 75, 150, 300, 700)
PAIRS = tuple(zip(BUDGETS[1:], BUDGETS[:-1])) + ((700, 150),)
HEADS = ("center_head", "center_head_mlp")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    clips_path = args.project / "runs/s4/val-clips.json"
    clips = json.loads(clips_path.read_text())
    scenes = sorted({c["scene"] for c in clips})
    assert len(clips) == 2887 and len(scenes) == 150
    boot = SceneBootstrap(scenes, 1000, seed=0)
    values, hashes, counts = {}, {str(clips_path): sha(clips_path)}, {}
    for budget in BUDGETS:
        root = args.project / f"runs/s10/learning_curve/n{budget:03d}"
        metric = json.loads((root / "s4_metrics.json").read_text())
        meta = metric["head_provenance"]["unidepth_v2/native"]["own"]
        counts[budget] = {"selected_scenes": budget, "supervised_scenes": meta["n_scenes"],
                          "training_objects": meta["n_objects"], "heads_sha256": meta["sha256"]}
        hashes[str(root / "s4_metrics.json")] = sha(root / "s4_metrics.json")
        for head in HEADS:
            path = root / f"s4_rows/unidepth_v2_native__{head}__s10_s4.csv"
            hashes[str(path)] = sha(path)
            with path.open() as stream:
                rows = list(csv.DictReader(stream))
            for label, n in (("car", 5767), ("pedestrian", 2143)):
                selected = [r for r in rows if r["label"] == label]
                assert len(selected) == n
                values[budget, head, label] = selected
    result = {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "cohort": {"clips": 2887, "scenes": 150, "cars": 5767, "pedestrians": 2143},
              "bootstrap": {"unit": "scene", "draws": 1000, "seed": 0},
              "tier": "lidar_free", "mask_source": "oracle_gt", "training_counts": counts,
              "input_sha256": hashes, "rows": []}
    md = ["# Paired native UniDepth learning-curve contrasts", "",
          ("Descriptive changes between all adjacent frozen scene budgets, plus 700 versus 150. "
           "Both GBT and MLP are retained; GBT remains the predeclared primary head. Nothing is fitted or "
           "selected here. All points use oracle masks, native metric depth, CAN speed and no S2-fitted "
           "features. These are LiDAR-free test-time inputs with supervised official-train head fitting."), "",
          ("Each contrast uses identical GT identities under S4's frozen detection matching on 2,887 val clips. "
           "All 5,767 cars and 2,143 pedestrians remain in recall denominators. Intervals are paired 95% "
           "scene-bootstrap intervals: 1,000 draws of all 150 val scenes, seed 0, including empty scenes. "
           "They condition on the frozen fits and one nested training order, and do not measure variation "
           "across training seeds/subsets. They are individual descriptive intervals without a simultaneous "
           "multiplicity adjustment. No configuration or budget is chosen using these contrasts."), "",
          "| larger minus smaller selected train scenes | head | class | N val GT | R@2 change, points [95%] |",
          "|---|---|---|---|---|"]
    for larger, smaller in PAIRS:
        for head in HEADS:
            for label in ("car", "pedestrian"):
                a, b = values[larger, head, label], values[smaller, head, label]
                assert [(r["clip"], r["ann_token"], r["scene"]) for r in a] == [
                    (r["clip"], r["ann_token"], r["scene"]) for r in b]
                delta = 100 * np.array([int(r["hit@2"] == "True") - int(q["hit@2"] == "True")
                                        for r, q in zip(a, b)])
                estimate = interval(*boot.samples(delta, [r["scene"] for r in a], "mean"))
                result["rows"].append({"larger": larger, "smaller": smaller, "head": head,
                                       "class": label, "n": len(a), "R@2_points": estimate})
                md.append(f"| {larger} minus {smaller} | {head} | {label} | {len(a)} | "
                          f"{cell(estimate, signed=True)} |")
    args.out.mkdir(parents=True, exist_ok=True)
    write(args.out / "paired_budget_comparison.json", result)
    (args.out / "paired_budget_comparison.md").write_text("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
