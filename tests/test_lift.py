"""Checks of the scale and lifting functions in geometry/lift.py on synthetic input. No dataset or GPU needed.
Usage: python tests/test_lift.py   (or pytest tests/test_lift.py)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geometry"))
from lift import ego_motion_scale, ground_plane_height, robust_center, unproject  # noqa: E402

K = np.array([[1266.4, 0, 816.3], [0, 1266.4, 491.5], [0, 0, 1]])  # nuScenes CAM_FRONT


def poses(centres, yaw_deg=0.0):
    c, s = np.cos(np.radians(yaw_deg)), np.sin(np.radians(yaw_deg))
    R = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    out = np.tile(np.eye(4), (len(centres), 1, 1))
    out[:, :3, :3] = R
    out[:, :3, 3] = np.asarray(centres, float) @ R.T
    return out


def test_ego_motion_scale_recovers_the_factor():
    true = poses([[0, 0, z] for z in np.arange(8.0)])                   # 1 m per frame, reference frame last
    pred = poses([[0, 0, z / 4] for z in np.arange(8.0)], yaw_deg=30)   # 4x too small, in another world frame
    scale, used = ego_motion_scale(pred, true, ref=7)
    assert abs(scale - 4) < 1e-9 and used == 7


def test_ego_motion_scale_needs_motion():
    still = poses([[0, 0, 0.01 * i] for i in range(8)])
    assert ego_motion_scale(still, still, ref=7) == (None, 0)
    # 0.2 m per frame: only the frames at least 0.5 m from the reference camera count
    slow = poses([[0, 0, 0.2 * i] for i in range(8)])
    assert ego_motion_scale(slow, slow, ref=7)[1] == 5


def test_ego_motion_scale_skips_missing_poses_and_outliers():
    true = poses([[0, 0, z] for z in np.arange(8.0)])
    pred = poses([[0, 0, z / 2] for z in np.arange(8.0)])
    pred[0] = np.nan                    # a frame the model did not use
    pred[1, :3, 3] = [0, 0, -50.0]      # one wild pose must not move the median
    scale, used = ego_motion_scale(pred, true, ref=7)
    assert abs(scale - 2) < 1e-9 and used == 6


def test_ground_plane_height_with_a_pitched_camera():
    H, W, height, pitch = 900, 1600, 1.5, np.radians(2.0)
    v, u = np.mgrid[0:H, 0:W]
    rays = np.stack([(u - K[0, 2]) / K[0, 0], (v - K[1, 2]) / K[1, 1], np.ones((H, W))], -1)
    normal = np.array([0, np.cos(pitch), -np.sin(pitch)])  # road normal in the camera frame, y is down
    along = rays @ normal
    depth = np.where(along > 1e-3, height / np.maximum(along, 1e-3), 0.0)  # 0 above the horizon
    depth *= 1 + 0.01 * np.random.default_rng(0).normal(size=depth.shape)  # 1% depth noise
    estimate, share = ground_plane_height(depth / 7.0, K, np.zeros((H, W), bool))  # depth in arbitrary units
    assert abs(estimate * 7.0 - height) < 0.02 and share > 0.9


def test_ground_plane_height_fails_without_ground():
    assert ground_plane_height(np.zeros((900, 1600)), K, np.zeros((900, 1600), bool)) == (None, 0.0)


def test_unproject_and_robust_center():
    depth = np.full((900, 1600), 20.0)
    mask = np.zeros((900, 1600), bool)
    mask[480:503, 805:828] = True                       # a patch around the principal point
    pts = unproject(mask, depth, K)
    assert len(pts) == mask.sum() and np.allclose(pts[:, 2], 20)
    assert np.allclose(np.median(pts[:, :2], 0), 0, atol=0.02)
    pts[:40, 2] = 60.0                                  # background seen through the mask edge
    centre, kept, _ = robust_center(pts)
    assert abs(centre[2] - 20) < 1e-9 and kept == len(pts) - 40


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
