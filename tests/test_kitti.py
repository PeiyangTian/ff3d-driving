"""Checks of datasets/kitti_io.py on a synthetic sequence written to a temporary folder. No dataset needed.
Usage: python tests/test_kitti.py   (or pytest tests/test_kitti.py)"""
import os
import sys
import tempfile

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "eval"))
import kitti_io  # noqa: E402
from kitti_metrics import PointStats, instance_summary, multiplicities, range_matched_gap, weighted_median  # noqa: E402

K = np.array([[707.0912, 0, 601.8873], [0, 707.0912, 183.1104], [0, 0, 1]])  # KITTI 2011_09_30 camera 2
W, H = 1226, 370
B2 = np.array([0.06, -0.001, 0.003])  # camera 2 relative to camera 0, in camera-0 axes
# Velodyne -> camera 0: KITTI axes (x forward, y left, z up -> x right, y down, z forward); the Velodyne sits
# 0.27 m behind and 0.08 m above the cameras
R_VC = np.array([[0, -1, 0], [0, 0, -1], [1, 0, 0]], float)
T_VC = np.array([0.0, -0.08, -0.27])


def write_sequence(root, cam_points, labels):
    """One frame whose scan holds `cam_points` (given in camera-2 coordinates)."""
    d = f"{root}/dataset/sequences/99"
    for sub in ("velodyne", "labels", "image_2"):
        os.makedirs(f"{d}/{sub}", exist_ok=True)
    P2 = np.hstack([K, (K @ B2)[:, None]])
    Tr = np.hstack([R_VC, T_VC[:, None]])
    with open(f"{d}/calib.txt", "w") as f:
        f.write("P0: " + " ".join(map(str, np.hstack([K, np.zeros((3, 1))]).ravel())) + "\n")
        f.write("P2: " + " ".join(map(str, P2.ravel())) + "\n")
        f.write("Tr: " + " ".join(map(str, Tr.ravel())) + "\n")
    with open(f"{d}/times.txt", "w") as f:
        f.write("0.0\n")
    os.makedirs(f"{root}/dataset/poses", exist_ok=True)
    np.savetxt(f"{root}/dataset/poses/99.txt", np.eye(4)[:3].reshape(1, 12))
    cam0 = cam_points - B2  # camera 2 -> camera 0
    velo = (cam0 - T_VC) @ R_VC  # inverse of x_cam0 = R_VC x_velo + T_VC
    np.hstack([velo, np.ones((len(velo), 1))]).astype(np.float32).tofile(f"{d}/velodyne/000000.bin")
    labels.astype(np.uint32).tofile(f"{d}/labels/000000.label")
    Image.new("RGB", (W, H)).save(f"{d}/image_2/000000.png")


def fresh(root):
    kitti_io.KITTI_ROOT = root
    for fn in (kitti_io.calib, kitti_io.poses, kitti_io.times, kitti_io.image_size):
        fn.cache_clear()


def test_projection_and_calibration():
    with tempfile.TemporaryDirectory() as root:
        pts = np.array([[0.0, 0.0, 10.0], [2.0, 1.0, 20.0], [0.0, 0.0, -5.0], [100.0, 0.0, 10.0]])
        write_sequence(root, pts, np.array([50, 252 | (7 << 16), 50, 50]))
        fresh(root)
        f = kitti_io.frame("99/000000")
        assert f["size"] == (W, H) and np.allclose(f["K"], K)
        # camera-2 pose: camera 0 of frame 0 is the world and X_cam2 = X_cam0 + B2, so camera 2 sits at -B2
        assert np.allclose(f["T_world_cam"][:3, 3], -B2)
        uv, xyz, sem, inst = kitti_io.lidar_in_camera("99/000000", occlusion_filter=False)
        # behind the camera and outside the image are dropped; the rest come back unchanged
        assert len(xyz) == 2 and np.allclose(xyz, pts[:2], atol=1e-5)
        assert np.allclose(uv[0], K[:2, 2], atol=1e-3)
        assert np.allclose(uv[1], [K[0, 0] * 0.1 + K[0, 2], K[1, 1] * 0.05 + K[1, 2]], atol=1e-3)
        assert list(sem) == [50, 252] and list(inst) == [0, 7]
        assert list(kitti_io.category(sem)) == ["background", "moving"]
        assert list(kitti_io.base_class(sem)) == [50, 10]


def test_occlusion_filter_removes_background_behind_an_object():
    # a wall at 20 m and, in front of part of it, a car at 8 m; the scan samples both on the Velodyne's
    # angular grid. Seen from the Velodyne (higher, further back) the wall shows below and around the car
    # where camera 2 sees the car; those wall returns must go.
    az = np.radians(np.arange(-30, 30, 0.17))
    el = np.radians(np.arange(-12, 2, 0.4))
    a, e = (x.ravel() for x in np.meshgrid(az, el))
    rays = np.stack([np.sin(a) * np.cos(e), -np.sin(e), np.cos(a) * np.cos(e)], 1)  # camera-like axes
    origin = T_VC + B2  # the Velodyne centre in camera-2 coordinates
    wall_t = (20.0 - origin[2]) / rays[:, 2]
    wall = origin + wall_t[:, None] * rays
    car_t = (8.0 - origin[2]) / rays[:, 2]
    car = origin + car_t[:, None] * rays
    on_car = (np.abs(car[:, 0]) < 1.0) & (car[:, 1] > -0.4) & (car[:, 1] < 1.0)
    hit = np.where(on_car[:, None], car, wall)
    labels = np.where(on_car, 10 | (3 << 16), 50)
    with tempfile.TemporaryDirectory() as root:
        write_sequence(root, hit, labels)
        fresh(root)
        uv, xyz, sem, _ = kitti_io.lidar_in_camera("99/000000", occlusion_filter=False)
        # wall returns whose pixel lies inside the car's image region: the camera cannot see them
        u0, u1 = K[0, 0] * -1.0 / 8 + K[0, 2], K[0, 0] * 1.0 / 8 + K[0, 2]
        v0, v1 = K[1, 1] * -0.4 / 8 + K[1, 2], K[1, 1] * 1.0 / 8 + K[1, 2]
        inside = (uv[:, 0] > u0 + 3) & (uv[:, 0] < u1 - 3) & (uv[:, 1] > v0 + 5) & (uv[:, 1] < v1 - 5)
        hidden = inside & (sem == 50)
        assert hidden.sum() > 0, "the synthetic set-up should produce hidden wall returns"
        uv_f, xyz_f, sem_f, _ = kitti_io.lidar_in_camera("99/000000")
        kept = {tuple(np.round(p, 4)) for p in xyz_f}
        assert not any(tuple(np.round(p, 4)) in kept for p in xyz[hidden])
        assert (sem_f == 10).sum() == (sem == 10).sum()  # every car return survives
        far_from_car = ~inside & (np.abs(uv[:, 0] - K[0, 2]) > 150)
        assert np.mean([tuple(np.round(p, 4)) in kept for p in xyz[far_from_car]]) > 0.99


def test_point_stats_pool_blocks():
    st = PointStats()
    gt = np.full(100, 10.0)
    st.add("a", gt * 1.1, gt)  # ratio 1.1 everywhere
    st.add("b", gt * np.r_[np.full(50, 0.5), np.full(50, 1.0)], gt)
    M = multiplicities(2, n_boot=200)
    s = st.summary(["a", "b"], M)
    assert s["n"] == 200 and abs(s["abs_rel"] - (100 * 0.1 + 50 * 0.5) / 200) < 1e-12
    assert abs(s["delta1"] - 150 / 200) < 1e-12
    assert abs(s["median_ratio"] - 1.0) < 0.003  # the histogram median is the 100th smallest ratio, 1.0
    lo, hi = s["abs_rel_ci"]
    assert lo <= s["abs_rel"] <= hi and lo >= 0.1 - 1e-9 and hi <= 0.25 + 1e-9


def test_weighted_median():
    x = np.array([3.0, 1.0, 2.0, 10.0])
    W = np.array([[1, 1, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]], float)
    out = weighted_median(x, W)
    assert out[0] == 2.0 and out[1] == 10.0 and np.isnan(out[2])


def test_range_matched_gap_removes_the_range_mix():
    # moving objects are mostly near, static ones mostly far; error grows with range for both, and moving
    # objects are worse by exactly 0.1 at every range. A naive difference of means would be negative.
    near_m, far_m, near_s, far_s = 90, 10, 10, 90
    values = np.r_[np.full(near_m, 0.15), np.full(far_m, 0.45), np.full(near_s, 0.05), np.full(far_s, 0.35)]
    moving = np.r_[np.ones(near_m + far_m, bool), np.zeros(near_s + far_s, bool)]
    bins = np.r_[np.full(near_m, "0-10"), np.full(far_m, "30-50"), np.full(near_s, "0-10"), np.full(far_s, "30-50")]
    blocks = [f"b{i % 7}" for i in range(len(values))]
    keys = [f"b{i}" for i in range(7)]
    M = multiplicities(len(keys), n_boot=300)
    naive = values[moving].mean() - values[~moving].mean()
    g = range_matched_gap(values, moving, bins, blocks, keys, M)
    assert naive < 0 and abs(g["value"] - 0.1) < 1e-12 and g["bins"] == ["0-10", "30-50"]
    assert g["ci"][0] <= 0.1 + 1e-9 <= g["ci"][1] + 2e-9
    s = instance_summary(values, blocks, keys, M)
    assert abs(s["value"] - values.mean()) < 1e-12 and s["ci"][0] <= s["value"] <= s["ci"][1]


def test_moving_coverage_is_a_visible_return_proxy():
    from depth_kitti import moving_cover, share_bin
    uv = np.array([[50, 50], [50, 50], [70, 70], [20, 20]])
    area, points = moving_cover(uv, np.array([10, 10, 80, 20]), np.array([252, 252, 254, 50]), (100, 100))
    assert area == 45 / 10000  # overlapping returns count once; 80 m is excluded
    assert points == 2 / 3
    assert moving_cover(uv[:1], np.array([10]), np.array([50]), (100, 100)) == (0, 0)
    assert [share_bin(s) for s in (0, 0.01, 0.05, 0.051)] == ["0", "0-1%", "1-5%", "5-100%"]


def test_paired_point_difference_keeps_block_pairing():
    before, after = PointStats(), PointStats()
    for block, b, a in (("a", 1.1, 1.2), ("b", 0.8, 0.7)):
        before.add(block, np.full(10, b), np.ones(10))
        after.add(block, np.full(10, a), np.ones(10))
    d = after.abs_rel_difference(before, ["a", "b"], multiplicities(2, 200))
    assert d["n"] == 20 and abs(d["value"] - 0.1) < 1e-12
    assert np.allclose(d["ci"], [0.1, 0.1])


def test_dataset_dispatch_preserves_default_nuscenes_frames():
    from unittest.mock import patch
    import nuscenes_io
    clip = {"sample_data_tokens": ["a", "b"]}
    expected = [{"token": "a"}, {"token": "b"}]
    with patch.object(nuscenes_io, "frame", side_effect=expected) as fetch:
        assert nuscenes_io.clip_frames(clip) == expected
        assert [c.args[0] for c in fetch.call_args_list] == ["a", "b"]
    with patch.object(kitti_io, "frame", side_effect=expected) as fetch:
        assert nuscenes_io.clip_frames(dict(clip, dataset="kitti")) == expected
        assert [c.args[0] for c in fetch.call_args_list] == ["a", "b"]


def test_kitti_camera_relative_poses():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geometry"))
    from recon_s5_utils import relative_camera_poses
    a, b = np.eye(4), np.eye(4)
    a[:3, 3] = [1, 2, 3]
    b[:3, :3] = R_VC
    b[:3, 3] = [5, 6, 7]
    got = relative_camera_poses([dict(T_world_cam=a), dict(T_world_cam=b)], 1)
    assert np.allclose(got[0], np.linalg.inv(b) @ a)
    assert np.allclose(got[1], np.eye(4))


if __name__ == "__main__":
    test_projection_and_calibration()
    test_occlusion_filter_removes_background_behind_an_object()
    test_point_stats_pool_blocks()
    test_weighted_median()
    test_range_matched_gap_removes_the_range_mix()
    test_moving_coverage_is_a_visible_return_proxy()
    test_paired_point_difference_keeps_block_pairing()
    test_dataset_dispatch_preserves_default_nuscenes_frames()
    test_kitti_camera_relative_poses()
    print("ok")
