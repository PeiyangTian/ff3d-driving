"""Positive control and mini regression audit; no fitted choices are made from validation scores.

Usage: python setup/audit_s1.py control
       python setup/audit_s1.py regression --name g0_regression
Control writes independent annotation-global -> camera -> ego centres for the ordinary evaluator.
Regression reads its row CSVs and compares the rounded Nov 30 table using the brief's tolerances.
"""
import argparse
import csv
import json
from pathlib import Path
import sys

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "eval")]
from gt_filter import scored  # noqa: E402
from nuscenes_io import OUT, cam_to_ego, frame, ground_truth, load_clips, nusc  # noqa: E402


def control():
    output = Path(OUT) / "lifted/oracle_gt/gt_control/native"
    output.mkdir(parents=True, exist_ok=True)
    maximum, objects = 0.0, 0
    for clip in load_clips():
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        camera_from_global = np.linalg.inv(f["T_global_ego"] @ f["T_ego_sensor"])
        preds = []
        for g in scored(ground_truth(f["token"])):
            ann = nusc().get("sample_annotation", g["ann_token"])
            xyz = camera_from_global @ np.r_[ann["translation"], 1.0]
            center = cam_to_ego(f, xyz[:3])
            maximum = max(maximum, float(np.linalg.norm(center - g["center"])))
            preds.append(dict(label=g["label"], score=1.0, center=center.tolist(), center_prior=center.tolist(),
                              gt_ann_token=g["ann_token"], track_id=len(preds)))
        objects += len(preds)
        path = output / (clip["clip_id"] + ".json")
        if not path.exists():
            temp = path.with_suffix(".tmp")
            temp.write_text(json.dumps(dict(clip_id=clip["clip_id"], model="gt_control",
                                           scale_method="native", scale=1.0, objects=preds)))
            temp.replace(path)
    result = dict(kind="coordinate_positive_control", objects=objects, max_3d_conversion_error_m=maximum)
    (output.parent / "control.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))
    if maximum > 1e-7 or not objects:
        raise RuntimeError("Coordinate positive control failed")


def regression(name):
    baseline = (CODE / "docs/results/2026-11-30/localization_oracle_gt.md").read_text(encoding="utf-8")
    section, expected = None, {}
    for line in baseline.splitlines():
        if line.startswith("## "):
            section = "center_prior" if "`center_prior`" in line else "center" if "`center`" in line else None
        if section and line.startswith("| ") and " / " in line:
            cells = [c.strip() for c in line.strip("|").split("|")]
            run, label = cells[0].rsplit(" / ", 1)
            if run in ("lidar_oracle/native", "vggt/lidar", "cut3r/lidar") and label in ("car", "pedestrian") and len(cells) == 10:
                expected[(cells[0], section)] = dict(n=int(cells[1]), r2=float(cells[5].strip("%")) / 100,
                                                    median=float(cells[7]))
    report, failed = [], False
    for (run_class, key), old in expected.items():
        run, label = run_class.split(" / ")
        path = Path(OUT) / f"eval/oracle_gt/rows/{name}/{run.replace('/', '_')}__{key}.csv"
        rows = [r for r in csv.DictReader(path.open()) if r["label"] == label]
        errors = np.array([float(r["err"]) for r in rows])
        r2 = float(np.mean([r["hit@2"] == "True" for r in rows]))
        median = float(np.median(errors[np.isfinite(errors)]))
        # Original table rounds recalls to whole percent and errors to 0.01 m.
        rt, mt = (0.0051, 0.0051) if run.startswith("lidar_oracle") else (0.0351, 0.1551)
        passed = len(rows) == old["n"] and abs(r2 - old["r2"]) <= rt and abs(median - old["median"]) <= mt
        failed |= not passed
        report.append(dict(run=run, label=label, key=key, n=len(rows), r2=r2, median_m=median,
                           baseline=old, passed=passed))
    if len(report) != 12:
        raise RuntimeError(f"Expected 12 regression comparisons, got {len(report)}")
    path = Path(OUT) / "eval/oracle_gt/g0_audit.json"
    path.write_text(json.dumps(dict(kind="mini_smoke_regression", passed=not failed, comparisons=report), indent=2) + "\n")
    print(path.read_text())
    if failed:
        raise RuntimeError("Mini regression exceeded G0 tolerances; investigate before gate")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=("control", "regression"))
    ap.add_argument("--name", default="g0_regression")
    args = ap.parse_args()
    control() if args.action == "control" else regression(args.name)
