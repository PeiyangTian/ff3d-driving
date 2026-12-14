"""Checks of the LiDAR-free scale code: fusion (geometry/scale_fusion.py), wheel odometry
(geometry/can_odometry.py) and the distance form of the ego-motion scale (geometry/lift.py). Synthetic input.
Usage: python tests/test_scale_fusion.py   (or pytest tests/test_scale_fusion.py)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geometry"))
from can_odometry import speed_from_rpm, travelled  # noqa: E402
from lift import class_size_scale, ego_motion_scale, ego_motion_scale_from_distances, parse_scale_method  # noqa: E402
from scale_fusion import fit, fuse_median, fuse_weighted, selection_score, sources_of, tier  # noqa: E402
from test_center import K, render_box  # noqa: E402
from test_lift import poses  # noqa: E402


def test_fuse_median():
    assert fuse_median({"ego": None, "mono": None, "ground": None}) is None
    assert abs(fuse_median({"ego": 2.0, "mono": 8.0, "ground": None}) - 4.0) < 1e-9  # geometric mean of two
    assert abs(fuse_median({"ego": 2.0, "mono": 3.0, "ground": 100.0}) - 3.0) < 1e-9


def test_selection_penalizes_missing_outputs():
    lidar = [2.0] * 10
    complete = selection_score(lidar, [2.0] * 8 + [3.0] * 2)
    incomplete = selection_score(lidar, [2.0] + [None] * 9)
    assert complete[0] == 0.8 and incomplete[0] == 0.1
    assert complete[2] == incomplete[2] == 10 and complete > incomplete


def synthetic_records(n=300, seed=0):
    """Ego motion: unbiased, 3% noise, missing when still. Metric depth: 5% high, 8% noise. Ground plane: 10% low,
    5% noise when the inlier share is high, 40% noise when it is low."""
    rng = np.random.default_rng(seed)
    recs = []
    for i in range(n):
        lidar = float(np.exp(rng.normal(1, 0.5)))
        speed = float(rng.choice([0.0, 3.0, 8.0]))
        share = float(rng.uniform(0, 1))
        recs.append(dict(scene=f"s{i // 10}", lidar=lidar, ego_speed=speed, ground_inlier_share=share, scales=dict(
            ego=lidar * np.exp(0.03 * rng.normal()) if speed > 0 else None,
            mono=lidar * 1.05 * np.exp(0.08 * rng.normal()),
            ground=lidar * 0.9 * np.exp((0.05 if share > 0.5 else 0.4) * rng.normal()))))
    return recs


def test_fit_learns_biases_weights_and_gates():
    p = fit(synthetic_records())
    assert abs(p["bias"]["mono"] - np.log(1.05)) < 0.02 and abs(p["bias"]["ground"] - np.log(0.9)) < 0.05
    assert p["weight"]["ego"] > p["weight"]["mono"]
    assert p["t_ground"] >= 0.3  # the noisy low-inlier ground planes are gated out
    test = synthetic_records(seed=1)
    err_w = [abs(np.log(fuse_weighted(r["scales"], r, p) / r["lidar"])) for r in test]
    err_m = [abs(np.log(fuse_median(r["scales"]) / r["lidar"])) for r in test]
    err_mono = [abs(np.log(r["scales"]["mono"] / r["lidar"])) for r in test]
    assert np.median(err_w) < np.median(err_m) and np.median(err_w) < np.median(err_mono)


def test_weighted_falls_back_to_the_median_when_every_gate_closes():
    p = dict(bias={"ego": 0.0, "mono": 0.0, "ground": 0.0}, weight={"ego": 1.0, "mono": 1.0, "ground": 1.0},
             t_ground=0.9, v_ego=5.0)
    p["bias"].pop("mono")  # mono not fitted: never used by the weighted rule
    scales = {"ego": 2.0, "mono": 8.0, "ground": 2.0}
    assert abs(fuse_weighted(scales, dict(ground_inlier_share=0.1, ego_speed=1.0), p) - 2.0) < 1e-9


def test_travelled_integrates_speed():
    t = np.arange(0, 2_000_000, 10_000)          # 100 Hz for 2 s
    v = np.full(len(t), 10.0)                   # 10 m/s
    assert abs(travelled(t, v, 500_000, 1_000_000) - 5.0) < 1e-9
    assert abs(travelled(t, v, 1_000_000, 500_000) - 5.0) < 1e-9   # either order
    assert travelled(t, v, -10, 500_000) is None                    # before the first sample
    gap = np.r_[t[:50], t[120:]]
    assert travelled(gap, np.full(len(gap), 10.0), 300_000, 1_500_000) is None
    ramp = t / 1e6                              # v = time in s: distance from 0 to 1 s is 0.5 m
    assert abs(travelled(t, ramp, 0, 1_000_000) - 0.5) < 1e-6
    assert abs(speed_from_rpm(60) - 2 * np.pi * 0.305) < 1e-12


def test_ego_motion_scale_from_distances_matches_the_pose_version():
    true = poses([[0, 0, z] for z in np.arange(8.0)])
    pred = poses([[0, 0, z / 3] for z in np.arange(8.0)], yaw_deg=10)
    moved = np.linalg.norm(true[:, :3, 3] - true[7, :3, 3], axis=1)
    assert ego_motion_scale(pred, true, 7) == ego_motion_scale_from_distances(pred, moved, 7)
    moved[:3] = np.nan                          # unknown wheel distance for three frames
    scale, used = ego_motion_scale_from_distances(pred, moved, 7)
    assert abs(scale - 3) < 1e-9 and used == 4


def test_class_size_scale():
    ped = render_box([1.0, 0.6, 15.0], 30, dims=(0.75, 0.7, 1.76))     # standing on a road 1.5 m below the camera
    car = render_box([-3.0, 0.65, 20.0], 60, dims=(4.6, 1.95, 1.7))
    masks = np.stack([ped > 0, car > 0])
    depth = (np.where(ped > 0, ped, 0) + np.where(car > 0, car, 0)) / 7.0  # model units: 7 times too small
    scale, used = class_size_scale(masks, np.array(["pedestrian", "car"]), depth, K, {"pedestrian": 1.76, "car": 1.7})
    assert abs(scale / 7 - 1) < 0.05 and used == {"pedestrian": 1, "car": 1}, (scale, used)
    cut = masks.copy()
    cut[1, :, :200] = False
    cut[1, 400:500, 0:200] = True                                       # the car now touches the image border
    assert class_size_scale(cut, np.array(["pedestrian", "car"]), depth, K, {"pedestrian": 1.76, "car": 1.7})[1] == {"pedestrian": 1}
    assert class_size_scale(masks[:0], np.array([]), depth, K, {"pedestrian": 1.76}) == (None, {})


def test_parse_scale_method():
    assert parse_scale_method("lidar_rc") == ("lidar", True)
    assert parse_scale_method("fused_weighted_can") == ("fused_weighted_can", False)
    assert parse_scale_method("mono_depth.unidepth_rc") == ("mono_depth.unidepth", True)
    assert parse_scale_method("fused_weighted_can.unidepth") == ("fused_weighted_can.unidepth", False)
    assert sources_of("fused_median_can.unidepth") == {"ego": "ego_motion_can", "mono": "mono_depth.unidepth",
                                                       "ground": "ground_plane", "size": "class_size"}
    assert sources_of("fused_weighted")["mono"] == "mono_depth_focal"
    assert [tier(m) for m in ("lidar_rc", "ego_or_ground", "fused_weighted", "fused_weighted_can.unidepth_rc",
                              "class_size", "mono_depth.unidepth")] == [
        "LiDAR", "odometry upper bound (dataset poses)", "odometry upper bound (dataset poses)", "LiDAR-free",
        "LiDAR-free", "LiDAR-free"]
    for bad in ("lidar_x", "mono_depth.", "_rc", "fused_x.unidepth", "lidar.unidepth", "fused_median."):
        try:
            parse_scale_method(bad)
        except AssertionError:
            continue
        raise AssertionError(bad)


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
