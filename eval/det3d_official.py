"""Format six-camera PGD predictions with MMDetection3D and run the official SDK.

Usage: .venv/bin/python eval/det3d_official.py --data-root /.../nuscenes/full
  --front /.../outputs/s4_raw/pgd --other /.../outputs/s4_literature/pgd_raw
  --output /.../outputs/s4_literature/official_pgd
This verification reproduces the model-zoo formatter, including its single
LiDAR-timestamp ego2global pose. The project comparison remains camera-timestamp
ego throughout; the two protocols must not be conflated.
"""
import argparse
import importlib.metadata
import json
import os
import pickle
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry"), str(CODE / "perception")]
from det3d import CLASSES, atomic_json
from mono3d import git, sha256
from nuscenes_io import _mat

CAMERAS = ("CAM_FRONT", "CAM_FRONT_RIGHT", "CAM_FRONT_LEFT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT")
WEIGHT_SHA = "5ec7c1cd12d34bb5cd9d3fd950204b561c78d0a6424a88bd8a11af324b559ff8"


def camera_info(nusc, sample):
    lidar = nusc.get("sample_data", sample["data"]["LIDAR_TOP"])
    ego = _mat(nusc.get("ego_pose", lidar["ego_pose_token"]))
    images = {}
    for camera in CAMERAS:
        sd = nusc.get("sample_data", sample["data"][camera])
        cs = nusc.get("calibrated_sensor", sd["calibrated_sensor_token"])
        images[camera] = {"cam2ego": _mat(cs), "cam2img": np.asarray(cs["camera_intrinsic"]),
                          "img_path": sd["filename"]}
    return {"token": sample["token"], "ego2global": ego, "images": images}


def coordinate_control(nusc, samples, infos, metric):
    """Validate the exact legacy formatter's transform independently of predictions.

    GT is expressed in the camera coordinates implied by the official info file.
    We also record the camera/LiDAR timestamp pose discrepancy rather than
    silently treating the legacy info convention as the primary project frame.
    """
    import torch
    from mmdet3d.evaluation.metrics.nuscenes_metric import (
        cam_nusc_box_to_global,
        output_to_nusc_box,
    )
    from mmdet3d.structures import CameraInstance3DBoxes
    from nuscenes.eval.detection.utils import category_to_detection_name

    errors, pose_discrepancy = [], []
    selected = np.linspace(0, len(samples) - 1, 50, dtype=int)
    for index in selected:
        sample, info = samples[index], infos[index]
        for camera in CAMERAS:
            transform = info["ego2global"] @ info["images"][camera]["cam2ego"]
            inverse = np.linalg.inv(transform)
            sd = nusc.get("sample_data", sample["data"][camera])
            actual_ego = _mat(nusc.get("ego_pose", sd["ego_pose_token"]))
            pose_discrepancy.append(float(np.linalg.norm(actual_ego[:3, 3] - info["ego2global"][:3, 3])))
            for token in sample["anns"]:
                ann = nusc.get("sample_annotation", token)
                label = category_to_detection_name(ann["category_name"])
                if label not in CLASSES:
                    continue
                centre = np.asarray(ann["translation"])
                ego_centre = np.linalg.inv(info["ego2global"]) @ np.r_[centre, 1]
                if np.linalg.norm(ego_centre[:2]) >= metric.eval_detection_configs.class_range[label] - 0.01:
                    continue
                cam_centre = (inverse @ np.r_[centre, 1])[:3]
                w, length, height = ann["size"]
                boxes = CameraInstance3DBoxes([list(cam_centre) + [length, height, w, 0, 0, 0]],
                                              box_dim=9, origin=(0.5, 0.5, 0.5))
                detection = {"bboxes_3d": boxes, "scores_3d": torch.ones(1),
                             "labels_3d": torch.tensor([CLASSES.index(label)]), "attr_labels": torch.zeros(1, dtype=torch.long)}
                converted, attrs = output_to_nusc_box(detection)
                converted, _ = cam_nusc_box_to_global(info, converted, attrs, CLASSES,
                                                     metric.eval_detection_configs, camera)
                assert len(converted) == 1
                errors.append(float(np.linalg.norm(converted[0].center - centre)))
    result = {"type": "legacy_formatter_coordinate_control", "frames": 50, "camera_observations": 300,
              "revision": git("rev-parse", "HEAD"), "dirty": git("status", "--porcelain"), "seed": 0,
              "command": sys.argv,
              "conversion_device": "cpu", "precision": "float32 MM boxes, float64 transforms",
              "selection": "50 evenly spaced indices in the scene/timestamp-sorted val sample list; no RNG",
              "formatter_sha256": sha256(sys.modules[metric.__class__.__module__].__file__),
              "dependencies": {p: importlib.metadata.version(p) for p in ("torch", "mmcv", "mmdet3d", "nuscenes-devkit")},
              "boxes": len(errors), "max_3d_error_m": max(errors), "tolerance_m": 1e-5,
              "mean_camera_lidar_pose_translation_difference_m": float(np.mean(pose_discrepancy)),
              "max_camera_lidar_pose_translation_difference_m": max(pose_discrepancy),
              "protocol": "Official common LiDAR ego pose; primary project outputs use each camera's own timestamp."}
    assert result["max_3d_error_m"] < 1e-5, result
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--front", type=Path, required=True)
    parser.add_argument("--other", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--control-only", action="store_true")
    args = parser.parse_args()
    os.environ["CUDA_DEVICE_ORDER"] = "PCI_BUS_ID"
    os.environ["CUDA_VISIBLE_DEVICES"] = "1"
    import torch
    from mmdet3d.evaluation.metrics import nuscenes_metric as formatter
    from mmdet3d.structures import CameraInstance3DBoxes
    from nuscenes.eval.detection.evaluate import NuScenesEval
    from nuscenes.nuscenes import NuScenes
    from nuscenes.utils.splits import create_splits_scenes

    torch.set_num_threads(4)
    args.output.mkdir(parents=True, exist_ok=True)
    nusc = NuScenes("v1.0-trainval", dataroot=str(args.data_root), verbose=False)
    val = set(create_splits_scenes()["val"])
    scenes = {s["token"]: s["name"] for s in nusc.scene if s["name"] in val}
    samples = sorted((s for s in nusc.sample if s["scene_token"] in scenes),
                     key=lambda s: (scenes[s["scene_token"]], s["timestamp"]))
    assert len(scenes) == 150 and len(samples) == 6019
    infos = [camera_info(nusc, sample) for sample in samples]
    info_path = args.output / "minimal_official_infos.pkl"
    if not info_path.exists():
        with info_path.open("wb") as stream:
            pickle.dump({"metainfo": {"version": "v1.0-trainval"}, "data_list": infos}, stream)
    atomic_json(args.output / "sample_tokens.json", [s["token"] for s in samples])
    metric = formatter.NuScenesMetric(data_root=str(args.data_root), ann_file=str(info_path),
                                     modality={"use_camera": True, "use_lidar": False})
    metric.data_infos = infos
    control = coordinate_control(nusc, samples, infos, metric)
    atomic_json(args.output / "coordinate_control.json", control)
    if args.control_only:
        print(json.dumps(control, indent=2))
        return
    torch.cuda.set_per_process_memory_fraction(18e9 / torch.cuda.get_device_properties(0).total_memory)
    result_path = args.output / "submission/results_nusc.json"
    if not (args.output / "submission.complete").exists():
        results = []
        for sample in samples:
            for camera in CAMERAS:
                token = sample["data"][camera]
                path = (args.front if camera == "CAM_FRONT" else args.other / camera) / f"{token}.json"
                raw = json.loads(path.read_text())
                assert raw["provenance"]["weights_sha256"] == WEIGHT_SHA and raw["sample_token"] == sample["token"]
                assert tuple(raw["classes"]) == CLASSES and raw["camera_sample_data_token"] == token
                tensor = torch.as_tensor(raw["boxes_camera_bottom"], dtype=torch.float32).reshape(-1, 9)
                results.append({"bboxes_3d": CameraInstance3DBoxes(tensor, box_dim=9),
                                "scores_3d": torch.tensor(raw["scores"], dtype=torch.float32),
                                "labels_3d": torch.tensor(raw["labels"], dtype=torch.long),
                                "attr_labels": torch.tensor(raw["attr_labels"], dtype=torch.long)})
        result_path = Path(metric._format_camera_bbox(results, list(range(len(results))), list(CLASSES),
                                                      str(args.output / "submission")))
        (args.output / "submission.complete").write_text(sha256(result_path) + "\n")
    evaluation = NuScenesEval(nusc, config=metric.eval_detection_configs, result_path=str(result_path),
                             eval_set="val", output_dir=str(args.output / "sdk"), verbose=False)
    if not (args.output / "sdk/metrics_summary.json").exists():
        evaluation.main(plot_examples=0, render_curves=False)
    summary = json.loads((args.output / "sdk/metrics_summary.json").read_text())
    record = {"type": "official_six_camera_verification", "revision": git("rev-parse", "HEAD"),
              "dirty": git("status", "--porcelain"), "command": sys.argv, "seed": 0,
              "scenes": 150, "samples": len(samples), "images": 6 * len(samples),
              "n_gt_filtered": len(evaluation.gt_boxes.all), "weights_sha256": WEIGHT_SHA,
              "formatter_sha256": sha256(formatter.__file__), "info_sha256": sha256(info_path),
              "dependencies": {p: importlib.metadata.version(p) for p in ("torch", "mmcv", "mmdet3d", "nuscenes-devkit")},
              "mAP": summary["mean_ap"], "NDS": summary["nd_score"],
              "car_ATE_m": summary["label_tp_errors"]["car"]["trans_err"],
              "pedestrian_ATE_m": summary["label_tp_errors"]["pedestrian"]["trans_err"],
              "published_mAP": 0.35842, "published_NDS": 0.42492,
              "within_0.5_points": abs(summary["mean_ap"] - 0.35842) <= 0.005
              and abs(summary["nd_score"] - 0.42492) <= 0.005,
              "coordinate_control": control, "intervals": "Not computed for this bounded verification run."}
    atomic_json(args.output / "verification.json", record)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
