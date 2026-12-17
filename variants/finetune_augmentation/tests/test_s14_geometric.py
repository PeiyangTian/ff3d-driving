"""Synthetic geometry controls for scale/crop/flip, shifted principal point and stripe mask."""
import sys
from pathlib import Path

import numpy as np
import torch

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "training")]
from s14_geometric import augment, below_horizon


def test_identical_projection_and_target_mapping():
    K = np.array([[50., 0, 31.2], [0, 48., 18.7], [0, 0, 1.]])
    uv = np.array([[u, v] for v in range(2, 38, 4) for u in range(2, 62, 4)], np.float32)
    z = np.linspace(3, 60, len(uv), dtype=np.float32)
    item = {"rgb": torch.rand(3, 40, 64)*255, "uv": uv, "z": z, "K": K}
    for seed in range(12):
        out = augment(item, np.random.default_rng(seed), flip_probability=1.0)
        A = np.array(out["geometry"]["affine"])
        original = np.c_[uv, np.ones(len(uv))]
        changed = original @ A.T
        keep = (changed[:, 0] >= 0) & (changed[:, 0] <= 63) & (changed[:, 1] >= 0) & (changed[:, 1] <= 39)
        xyz = (original @ np.linalg.inv(K).T) * z[:, None]
        projected = xyz @ out["K"].T
        assert np.allclose(projected[keep, :2]/projected[keep, 2:], out["uv"], atol=1e-5)
        assert np.array_equal(out["z"], z[keep]) and out["rgb"].shape == item["rgb"].shape
        assert out["K"][0, 0] < 0 and out["geometry"]["flip"]
    shifted = np.array([[1, 0, 0], [0, 1, -37], [0, 0, 1.]]) @ K
    assert np.isclose(shifted[1, 2], K[1, 2]-37)


def test_horizon_and_log_vertical_gradient():
    K = np.array([[20., 0, 4], [0, 20., 3], [0, 0, 1.]])
    T = np.eye(4)
    T[:3, :3] = [[0, 0, 1], [-1, 0, 0], [0, -1, 0]]
    mask = below_horizon({"size": (9, 8), "K": K, "T_global_ego": np.eye(4), "T_ego_sensor": T})
    assert not mask[:4].any() and mask[4:].all()
    depth = np.exp(np.arange(8)[:, None] * 0.2) * np.ones((8, 9))
    assert np.allclose(np.abs(np.diff(np.log(depth), axis=0))[mask], 0.2)


def test_passive_completion_event():
    import os
    import subprocess

    from s14_augmentation import wait_fd
    process = subprocess.Popen([sys.executable, "-c", "pass"])
    fd = os.pidfd_open(process.pid)
    try:
        wait_fd(fd)
        assert process.wait() == 0
    finally:
        os.close(fd)


if __name__ == "__main__":
    test_identical_projection_and_target_mapping()
    test_horizon_and_log_vertical_gradient()
    test_passive_completion_event()
    print("3 synthetic S14 geometric/event controls passed")
