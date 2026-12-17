"""Synthetic S5 coordinate controls, independent of nuScenes data or model weights.
Usage: python tests/test_s5_geometry.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from recon_pi3 import input_size
from recon_s5_utils import relative_camera_poses, resize_crop_affine, restore_map


def test_odometry_is_relative_to_camera_at_reference_timestamp():
    # A nonidentity calibration exposes multiplication order and frame mistakes.
    c2e = np.array([[0, 0, 1, 1.5], [-1, 0, 0, 0.2], [0, -1, 0, 1.6], [0, 0, 0, 1.]])
    frames = []
    for x, angle in [(3., 0.1), (6., 0.2), (10., 0.4)]:
        c, s = np.cos(angle), np.sin(angle)
        e2g = np.array([[c, -s, 0, x], [s, c, 0, 2.], [0, 0, 1, 0], [0, 0, 0, 1.]])
        frames.append({"T_global_ego": e2g, "T_ego_sensor": c2e})
    poses = relative_camera_poses(frames, ref=2)
    assert np.allclose(poses[2], np.eye(4))
    point = np.array([0.2, 1.1, 15., 1.])
    reference_global = frames[2]["T_global_ego"] @ c2e
    for pose, f in zip(poses, frames):
        assert np.linalg.norm(reference_global @ pose @ point - f["T_global_ego"] @ c2e @ point) < 1e-12
    # The camera translation differs from the ego translation when the car rotates.
    assert not np.allclose(poses[0, :3, 3], (np.linalg.inv(frames[2]["T_global_ego"]) @
                                           frames[0]["T_global_ego"])[:3, 3])


def test_pi3_size_has_no_crop_and_obeys_official_pixel_budget():
    assert input_size(1600, 900) == (672, 378)
    for width, height in [(1600, 900), (900, 1600), (1024, 1024)]:
        w, h = input_size(width, height)
        assert w % 14 == h % 14 == 0
        assert w * h <= 255000
        assert abs(w / h / (width / height) - 1) < 0.04


def test_restore_crop_keeps_unobserved_border_invalid():
    # Original 12x8, crop x=2..9/y=1..6, then 2x downsample.
    affine = np.array([[0.5, 0, -1], [0, 0.5, -0.5], [0, 0, 1.]])
    depth = np.full((3, 4), 17., np.float32)
    original = restore_map(depth, affine, (12, 8))
    assert original.shape == (8, 12)
    assert original[3, 5] == 17
    assert original[0, 0] == original[7, 11] == 0
    # A ray at the calibrated principal point must retain its depth after mapping.
    k = np.array([[10., 0, 5.], [0, 10., 3.], [0, 0, 1.]])
    assert np.allclose(np.linalg.inv(affine) @ (affine @ k), k)


def test_actual_resize_mapping_does_not_use_the_nominal_intrinsics_scale():
    # MapAnything 1600x900 -> 522x294 -> crop left/right 2 to 518x294.
    # Its nominal K scale is 294/900, whereas the image width scale is 522/1600.
    a = resize_crop_affine((1600, 900), (522, 294), (2, 0))
    assert a[0, 0] == 522 / 1600 and a[1, 1] == 294 / 900
    assert a[0, 0] != a[1, 1]
    original_first_crop_pixel = (2.5 / (522 / 1600)) - 0.5
    assert abs((a @ [original_first_crop_pixel, 0, 1])[0]) < 1e-12
    assert np.allclose(a @ [799.5, 449.5, 1], [258.5, 146.5, 1])


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
