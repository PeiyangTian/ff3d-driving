"""Push 50 official val frames' GT camera boxes through det3d and localization.

Usage: .venv/bin/python eval/det3d_control.py --data-root /.../nuscenes/full
  --output /.../outputs/s4_positive_control --frames 50
Metadata only; image files and LiDAR point clouds are not read. This is a
conversion control, not a detector result, and uses the actual float32 MM boxes.
"""
import argparse
import importlib.metadata
import json
import os
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
SCORER = Path(os.environ.get("FF3D_SCORER_DIR", str(CODE)))
sys.path[:0] = [str(SCORER / "eval"), str(SCORER / "datasets"), str(CODE / "geometry"), str(CODE / "perception")]
import nuscenes_io as io
from det3d import CLASSES, atomic_json, camera_boxes_to_objects
from gt_filter import scored
from mono3d import git, sha256


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--frames", type=int, default=50)
    args = parser.parse_args()
    import localization
    from mmdet3d.structures import CameraInstance3DBoxes
    from nuscenes.nuscenes import NuScenes
    from nuscenes.utils.splits import create_splits_scenes

    nusc = NuScenes("v1.0-trainval", dataroot=str(args.data_root), verbose=False)
    io.nusc = lambda: nusc
    io.OUT = str(args.output)
    if hasattr(io, "CACHE"):
        io.CACHE = str(args.output / "nusc-cache")
    localization.OUT = str(args.output)
    val = set(create_splits_scenes()["val"])
    scenes = {s["token"]: s["name"] for s in nusc.scene if s["name"] in val}
    samples = sorted((s for s in nusc.sample if s["scene_token"] in scenes),
                     key=lambda s: (scenes[s["scene_token"]], s["timestamp"]))[:args.frames]
    assert len(samples) == args.frames
    clips, errors, count, prediction_count = [], [], 0, 0
    for sample in samples:
        token = sample["data"]["CAM_FRONT"]
        clip = {"clip_id": f"control_{token}", "dataset": "nuscenes", "scene": scenes[sample["scene_token"]],
                    "camera": "CAM_FRONT", "sample_data_tokens": [token], "ref_index": 0}
        clips.append(clip)
        frame = io.frame(token)
        gt = [g for g in io.ground_truth(token) if g["label"] in CLASSES]
        data = np.asarray([g["center_cam"] + [g["wlh"][1], g["wlh"][2], g["wlh"][0], 0.0]
                           for g in gt]).reshape(-1, 7)
        boxes = CameraInstance3DBoxes(data, box_dim=7, origin=(0.5, 0.5, 0.5))
        objects = camera_boxes_to_objects(boxes.tensor.numpy(), [CLASSES.index(g["label"]) for g in gt],
                                         np.ones(len(gt)), frame["T_ego_sensor"])
        errors.extend(np.linalg.norm(np.asarray(o["center"]) - g["center"]) for o, g in zip(objects, gt))
        count += len(gt)
        # Unscored GT is not a perfect-detector target. With tied scores it can
        # take a nearby eligible GT before the ignore rule is considered.
        eligible = {g["ann_token"] for g in scored(gt)}
        objects = [o for o, g in zip(objects, gt) if g["ann_token"] in eligible]
        prediction_count += len(objects)
        target = args.output / "lifted/det3d/gt_control/native" / f"{clip['clip_id']}.json"
        if not target.exists():
            atomic_json(target, {"clip_id": clip["clip_id"], "model": "gt_control", "scale_method": "native",
                                     "scale": 1.0, "objects": objects})
    atomic_json(args.output / "clips.json", clips)
    ctx = {c["clip_id"]: localization.context(c) for c in clips}
    rows, detection = localization.evaluate("gt_control/native", "center_prior", "det3d", clips, ctx)
    scored_errors = np.asarray([r["err"] for r in rows])
    result = {"type": "positive_control_not_scientific_result", "revision": git("rev-parse", "HEAD"),
                  "command": sys.argv, "seed": None,
                  "selection": f"First {args.frames} scene/timestamp-sorted val samples; no RNG",
                  "scorer_source": str(SCORER),
                  "scorer_files": {path: sha256(SCORER / path) for path in
                                   ("eval/localization.py", "eval/metrics.py", "eval/gt_filter.py", "datasets/nuscenes_io.py")},
                  "dependencies": {p: importlib.metadata.version(p) for p in ("torch", "mmcv", "mmdet3d", "nuscenes-devkit")},
                  "dirty": git("status", "--porcelain"), "frames": len(clips), "converted_boxes": count,
                  "predictions_to_scorer": prediction_count,
                  "scored_objects": len(rows), "max_3d_error_m": float(max(errors)),
                  "max_scored_bev_error_m": float(scored_errors.max()),
                  "median_scored_bev_error_m": float(np.median(scored_errors)), "tolerance_m": 1e-5,
                  "recalls": {str(t): float(np.mean([r[f"hit@{t:g}"] for r in rows])) for t in (0.5, 1, 2, 4)},
                  "classes": {label: {"n_gt": detection[label, 2.0]["n_gt"],
                                       "recall": detection[label, 2.0]["recall"],
                                       "precision": detection[label, 2.0]["precision"],
                                       "ap": detection[label, 2.0]["ap"]} for label in ("car", "pedestrian")}}
    atomic_json(args.output / "control.json", result)
    assert result["max_3d_error_m"] < 1e-5, result
    assert result["max_scored_bev_error_m"] < 1e-5, result
    assert all(value == 1 for value in result["recalls"].values()), result
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
