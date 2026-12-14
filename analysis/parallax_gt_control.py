"""Independent global-GT -> image-time ego -> localization positive control, CPU only.

Usage (private S12 output set, matching dataset variables):
  python analysis/parallax_gt_control.py --clips /path/to/clips_common.json --limit 3 --out /path/audit.json
This is a coordinate diagnostic using GT predictions, not a reconstruction result or a fitted estimator.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from pyquaternion import Quaternion

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "datasets"), str(ROOT / "eval")]
from localization import context, evaluate
from nuscenes_io import OUT, nusc


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--clips", required=True)
    ap.add_argument("--limit", type=int, default=3)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    assert os.environ.get("FF3D_OUTPUT_SET", "").startswith("s12_"), "use a private diagnostic output set"
    with open(args.clips) as fh:
        clips = json.load(fh)[:args.limit]
    n = nusc()
    contexts = {c["clip_id"]: context(c) for c in clips}
    wrong_errors, time_deltas = [], []
    for clip in clips:
        ref = n.get("sample_data", clip["sample_data_tokens"][clip["ref_index"]])
        assert ref["is_key_frame"]
        pose = n.get("ego_pose", ref["ego_pose_token"])
        lidar = n.get("sample_data", n.get("sample", ref["sample_token"])["data"]["LIDAR_TOP"])
        wrong_pose = n.get("ego_pose", lidar["ego_pose_token"])
        time_deltas.append(ref["timestamp"] - lidar["timestamp"])
        rotation = Quaternion(pose["rotation"]).rotation_matrix
        wrong_rotation = Quaternion(wrong_pose["rotation"]).rotation_matrix
        objects = []
        for gt in contexts[clip["clip_id"]]["scored"]:
            global_center = np.array(n.get("sample_annotation", gt["ann_token"])["translation"])
            # Read the camera sample_data's own pose directly, independently of nuscenes_io.frame().
            center = rotation.T @ (global_center - pose["translation"])
            wrong = wrong_rotation.T @ (global_center - wrong_pose["translation"])
            wrong_errors.append(float(np.linalg.norm(wrong[:2] - np.array(gt["center"])[:2])))
            objects.append({"label": gt["label"], "gt_ann_token": gt["ann_token"], "score": 1.0,
                            "center_prior": center.tolist()})
        dest = Path(OUT) / f"lifted/oracle_gt/s12_gt_control/native/{clip['clip_id']}.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps({"scale": 1.0, "objects": objects}) + "\n")
    rows, _ = evaluate("s12_gt_control/native", "center_prior", "oracle_gt", clips, contexts)
    assert rows and max(r["err"] for r in rows) < 1e-8
    assert all(r[f"hit@{t}"] for r in rows for t in ["0.5", "1", "2", "4"])
    report = {"purpose": "coordinate positive control; GT predictions; not an E8 scientific result",
              "git_revision": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "clips": [c["clip_id"] for c in clips], "n_objects": len(rows),
              "max_bev_error_m": max(r["err"] for r in rows), "recall_all_thresholds": 1.0,
              "camera_minus_lidar_timestamp_us": time_deltas,
              "wrong_lidar_pose_median_bev_error_m": float(np.median(wrong_errors)),
              "wrong_lidar_pose_max_bev_error_m": max(wrong_errors)}
    Path(args.out).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
