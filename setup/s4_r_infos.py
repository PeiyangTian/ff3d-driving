"""Build camera-only val metadata with the upstream nuScenes calibration converter.

Usage: .venv/bin/python setup/s4_r_infos.py
No images, points, train annotations or model predictions are read. The standard
MMDet3D test loader does not require GT instances. Legacy infos also serve the
released Sparse4D dataset. All transforms are checked against upstream code.
"""
import pickle
import sys

import numpy as np
from nuscenes.nuscenes import NuScenes
from nuscenes.utils.splits import create_splits_scenes
from pyquaternion import Quaternion
from s4_r_common import CAMERAS, DATA, REPO, R, atomic_json, sha256, status


def matrix(rotation, translation):
    result = np.eye(4)
    result[:3, :3] = Quaternion(rotation).rotation_matrix
    result[:3, 3] = translation
    return result


def main():
    R.mkdir(parents=True, exist_ok=True)
    if (R / "infos.ready").exists():
        return
    sys.path.insert(0, str(REPO))
    from tools.dataset_converters.nuscenes_converter import obtain_sensor2top

    nusc = NuScenes("v1.0-trainval", dataroot=str(DATA), verbose=False)
    val = set(create_splits_scenes()["val"])
    scene_tokens = {s["token"] for s in nusc.scene if s["name"] in val}
    samples = sorted((s for s in nusc.sample if s["scene_token"] in scene_tokens), key=lambda s: s["timestamp"])
    assert len(samples) == 6019 and len(scene_tokens) == 150
    legacy, modern, errors = [], [], []
    for i, sample in enumerate(samples):
        sd = nusc.get("sample_data", sample["data"]["LIDAR_TOP"])
        cs = nusc.get("calibrated_sensor", sd["calibrated_sensor_token"])
        ego = nusc.get("ego_pose", sd["ego_pose_token"])
        lidar2ego = matrix(cs["rotation"], cs["translation"])
        ego2global = matrix(ego["rotation"], ego["translation"])
        item = {"token": sample["token"], "timestamp": sample["timestamp"], "cams": {}, "sweeps": [],
                "lidar_path": str(DATA / sd["filename"]), "lidar2ego_rotation": cs["rotation"],
                "lidar2ego_translation": cs["translation"], "ego2global_rotation": ego["rotation"],
                "ego2global_translation": ego["translation"], "prev": sample["prev"], "next": sample["next"],
                "scene_token": sample["scene_token"], "frame_idx": 0, "gt_boxes": np.empty((0, 7)),
                "gt_names": np.array([], dtype=str), "gt_velocity": np.empty((0, 2)), "num_lidar_pts": np.array([]),
                "num_radar_pts": np.array([]), "valid_flag": np.array([], dtype=bool)}
        info = {"sample_idx": i, "token": sample["token"], "timestamp": sample["timestamp"] / 1e6,
                "ego2global": ego2global.tolist(), "images": {}, "instances": [],
                "lidar_points": {"lidar_path": str(DATA / sd["filename"]), "num_pts_feats": 5,
                                 "lidar2ego": lidar2ego.tolist()}}
        for camera in CAMERAS:
            token = sample["data"][camera]
            cam_sd = nusc.get("sample_data", token)
            cam_cs = nusc.get("calibrated_sensor", cam_sd["calibrated_sensor_token"])
            cam_ego = nusc.get("ego_pose", cam_sd["ego_pose_token"])
            c = obtain_sensor2top(nusc, token, cs["translation"], Quaternion(cs["rotation"]).rotation_matrix,
                                 ego["translation"], Quaternion(ego["rotation"]).rotation_matrix, camera)
            c["cam_intrinsic"] = np.array(cam_cs["camera_intrinsic"])
            c["data_path"] = str(DATA / cam_sd["filename"])
            item["cams"][camera] = c
            lidar2cam = np.eye(4)
            rot, trans = c["sensor2lidar_rotation"], c["sensor2lidar_translation"]
            lidar2cam[:3, :3] = rot.T
            lidar2cam[:3, 3] = -rot.T @ trans
            direct = np.linalg.inv(matrix(cam_ego["rotation"], cam_ego["translation"]) @
                                   matrix(cam_cs["rotation"], cam_cs["translation"])) @ ego2global @ lidar2ego
            errors.append(float(np.max(np.abs(lidar2cam - direct))))
            info["images"][camera] = {"img_path": c["data_path"], "cam2img": c["cam_intrinsic"].tolist(),
                                      "cam2ego": matrix(cam_cs["rotation"], cam_cs["translation"]).tolist(),
                                      "lidar2cam": lidar2cam.astype(np.float32).tolist(),
                                      "sample_data_token": token, "timestamp": cam_sd["timestamp"] / 1e6}
        legacy.append(item)
        modern.append(info)
    assert max(errors) < 1e-8, max(errors)
    for name, content in (("val_legacy.pkl", {"infos": legacy, "metadata": {"version": "v1.0-trainval"}}),
                          ("val_modern.pkl", {"metainfo": {"version": "v1.0-trainval"}, "data_list": modern})):
        with (R / (name + ".tmp")).open("wb") as f:
            pickle.dump(content, f)
        (R / (name + ".tmp")).replace(R / name)
    atomic_json(R / "val_tokens.json", [s["token"] for s in samples])
    atomic_json(R / "infos_audit.json", {"samples": len(samples), "scenes": 150, "cameras": list(CAMERAS),
                "max_calibration_difference": max(errors), "standard_converter": str(REPO),
                "files": {n: sha256(R / n) for n in ("val_modern.pkl", "val_legacy.pkl")},
                "note": "No GT supplied to test pipelines. Pose/time/unit conversions follow upstream converter."})
    (R / "infos.ready").write_text("6019 val samples, six cameras\n")
    status("R val metadata ready; six-camera calibration agrees with upstream obtain_sensor2top.")


if __name__ == "__main__":
    main()
