"""Convert MMDetection3D camera boxes to native gravity centres in camera-time ego.

Usage: python geometry/det3d.py --raw RAW_DIR --clips clips.json --output OUTPUTS
Raw inference is keyed by camera sample_data token; conversion can wait for S1's clip list.
"""
import argparse
import json
from pathlib import Path

import numpy as np

CLASSES = ("car", "truck", "trailer", "bus", "construction_vehicle", "bicycle",
           "motorcycle", "pedestrian", "traffic_cone", "barrier")


def camera_boxes_to_objects(boxes, labels, scores, camera_to_ego, classes=CLASSES):
    """N x >=7 bottom-centred [x,y,z,length,height,width,yaw,...] camera boxes.

    MMDetection3D v1.4.0 CameraInstance3DBoxes uses y down, yaw about +y;
    a box's forward axis is [cos(yaw), 0, -sin(yaw)]. Size is exported as
    nuScenes [width,length,height], yaw is the ego XY heading in radians.
    """
    boxes = np.asarray(boxes, dtype=np.float64)
    if boxes.size == 0:
        boxes = boxes.reshape(0, 7)
    labels, scores = np.asarray(labels), np.asarray(scores, dtype=np.float64)
    transform = np.asarray(camera_to_ego, dtype=np.float64)
    if boxes.ndim != 2 or boxes.shape[1] < 7 or transform.shape != (4, 4):
        raise ValueError("Expected N x >=7 boxes and a 4 x 4 camera-to-ego transform")
    if len(labels) != len(boxes) or len(scores) != len(boxes):
        raise ValueError("Box, label and score lengths differ")
    if not np.isfinite(boxes).all() or not np.isfinite(scores).all() or not np.isfinite(transform).all():
        raise ValueError("Nonfinite detector output or calibration")
    if (boxes[:, 3:6] <= 0).any():
        raise ValueError("Nonpositive detector box size")
    centres = boxes[:, :3].copy()
    centres[:, 1] -= boxes[:, 4] / 2
    centres = centres @ transform[:3, :3].T + transform[:3, 3]
    forward = np.stack((np.cos(boxes[:, 6]), np.zeros(len(boxes)), -np.sin(boxes[:, 6])), axis=1)
    forward = forward @ transform[:3, :3].T
    objects = []
    for i, (box, label, score, centre, heading) in enumerate(zip(boxes, labels, scores, centres, forward)):
        label = int(label)
        if not 0 <= label < len(classes):
            raise ValueError(f"Unknown detector label {label}")
        objects.append({"track_id": i, "label": classes[label], "center": centre.tolist(),
                            "center_prior": centre.tolist(), "score": float(score),
                            "size": box[[5, 3, 4]].tolist(), "yaw": float(np.arctan2(heading[1], heading[0]))})
    return objects


def atomic_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, allow_nan=False) + "\n")
    temporary.replace(path)


def convert(raw, clip_id):
    objects = camera_boxes_to_objects(raw["boxes_camera_bottom"], raw["labels"], raw["scores"],
                                      raw["T_ego_sensor"], raw["classes"])
    return {"clip_id": clip_id, "model": raw["model"], "scale_method": "native", "scale": 1.0,
                "scale_source": "native", "camera_sample_data_token": raw["camera_sample_data_token"],
                "provenance": raw.get("provenance"), "objects": objects}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, required=True)
    parser.add_argument("--clips", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True, help="The val output set, not lifted/")
    args = parser.parse_args()
    counts = {"converted": 0, "existing": 0, "missing": 0}
    for clip in json.loads(args.clips.read_text()):
        token = clip["sample_data_tokens"][clip["ref_index"]]
        source = args.raw / f"{token}.json"
        if not source.exists():
            counts["missing"] += 1
            continue
        raw = json.loads(source.read_text())
        assert raw["camera_sample_data_token"] == token
        target = args.output / "lifted" / "det3d" / raw["model"] / "native" / f"{clip['clip_id']}.json"
        if target.exists():
            counts["existing"] += 1
            continue
        atomic_json(target, convert(raw, clip["clip_id"]))
        counts["converted"] += 1
    print(json.dumps(counts), flush=True)


if __name__ == "__main__":
    main()
