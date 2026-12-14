"""Synthetic check of the published formatter's metadata adapter; no dataset/GPU.
Usage: python tests/test_det3d_official.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
from det3d_official import CAMERAS, camera_info


def test_official_infos_use_lidar_pose_and_wxyz_camera_calibration():
    root_half = np.sqrt(0.5)
    tables = {
        "sample_data": {"lidar": {"ego_pose_token": "lidar-pose"}},
        "ego_pose": {"lidar-pose": {"translation": [100, 200, 0], "rotation": [root_half, 0, 0, root_half]},
                     "camera-pose": {"translation": [101, 200, 0], "rotation": [root_half, 0, 0, root_half]}},
        "calibrated_sensor": {"calibration": {"translation": [1.5, 0, 1.7],
                                              "rotation": [0.5, -0.5, 0.5, -0.5],
                                              "camera_intrinsic": np.eye(3).tolist()}},
    }
    for camera in CAMERAS:
        tables["sample_data"][camera] = {"ego_pose_token": "camera-pose", "calibrated_sensor_token": "calibration",
                                          "filename": camera + ".jpg"}

    class Dataset:
        def get(self, table, token):
            return tables[table][token]

    sample = {"token": "sample", "data": {"LIDAR_TOP": "lidar", **{c: c for c in CAMERAS}}}
    info = camera_info(Dataset(), sample)
    cam_point = np.array([2, 1, 10, 1])
    global_point = info["ego2global"] @ info["images"]["CAM_FRONT"]["cam2ego"] @ cam_point
    assert np.allclose(global_point, [102, 211.5, 0.7, 1])
    assert info["ego2global"][0, 3] == 100


if __name__ == "__main__":
    test_official_infos_use_lidar_pose_and_wxyz_camera_calibration()
    print("ok test_official_infos_use_lidar_pose_and_wxyz_camera_calibration")
