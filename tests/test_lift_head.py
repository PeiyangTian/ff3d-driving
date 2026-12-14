"""Checks of the learned lifting head (geometry/lift_head.py) on synthetic input: the target encoding, the features
of a flat object with background bleeding into its edge, the ground-contact cue, dense against sparse depth, and
that both regressors learn a per-class correction while a shuffled target teaches them nothing.
No dataset or GPU needed. Usage: python tests/test_lift_head.py   (or pytest tests/test_lift_head.py)"""
import os
import sys

import numpy as np

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", d) for d in ("geometry", "training")]
from lift_head import (
    FEATURES,
    GBTHead,
    MLPHead,
    bev_target,
    columns,
    decode,
    encode,
    object_features,
    scale_features,
    tier_of,
)
from lift_head_apply import predict
from lift_head_features import dense_sampler, sparse_sampler

K = np.array([[1266.4, 0, 816.3], [0, 1266.4, 491.5], [0, 0, 1]])  # nuScenes CAM_FRONT
H, W, CAM_HEIGHT = 900, 1600, 1.51


def test_encode_decode_roundtrip():
    rng = np.random.default_rng(0)
    anchor = rng.uniform([-20, 3], [20, 50], size=(100, 2))
    true = anchor * rng.uniform(0.8, 1.3, size=(100, 1)) + rng.normal(0, 0.3, size=(100, 2))
    t = encode(anchor, true)
    assert np.allclose(decode(anchor, t), true)
    assert np.allclose(encode(anchor, anchor), 0)
    # pushing 2 m along the ray at 20 m straight ahead is log(22 / 20) and no bearing change
    assert np.allclose(encode([[0, 20.0]], [[0, 22.0]]), [[np.log(1.1), 0]])


def test_pitched_camera_target_preserves_exact_ego_bev():
    a = 0.15
    pitch = np.array([[np.cos(a), 0., np.sin(a)], [0., 1., 0.], [-np.sin(a), 0., np.cos(a)]])
    T = np.eye(4)
    T[:3, :3] = pitch @ np.array([[0., 0., 1.], [-1., 0., 0.], [0., -1., 0.]])
    T[:3, 3] = [1.2, -0.1, 1.5]
    anchor = np.array([2., -3., 18.])
    truth_cam = np.array([3., 1.5, 20.])
    truth_xy = (T[:3, :3] @ truth_cam + T[:3, 3])[:2]
    target, basis, offset = bev_target(anchor, T, truth_xy)
    restored = decode(anchor[[0, 2]], encode(anchor[[0, 2]], target))
    assert np.allclose(basis @ restored + offset, truth_xy, atol=1e-12)
    assert np.linalg.norm(basis @ truth_cam[[0, 2]] + offset - truth_xy) > 0.5


def flat_object(z=20.0, half_width=1.0, bottom_on_ground=True):
    """Depth map and mask of a fronto-parallel plate at depth z straight ahead whose lower edge stands on a flat road
    1.51 m below the camera; background at 60 m. The plate's outermost columns carry background depth (bleeding)."""
    u0, u1 = int(K[0, 2] - K[0, 0] * half_width / z), int(K[0, 2] + K[0, 0] * half_width / z)
    v_ground = K[1, 2] + K[1, 1] * CAM_HEIGHT / z    # image row of the road at depth z
    v1 = int(np.floor(v_ground - 0.5)) if bottom_on_ground else int(v_ground - 20)
    v0 = v1 - 60
    depth = np.full((H, W), 60.0)
    depth[v0:v1 + 1, u0:u1 + 1] = z
    mask = np.zeros((H, W), bool)
    mask[v0:v1 + 1, u0:u1 + 1] = True
    depth[v0:v1 + 1, u0:u0 + 8] = 60.0               # background seen through the left edge (6% of the columns)
    return depth, mask, (u0, u1, v0, v1), v_ground


def test_object_features_of_a_plate():
    depth, mask, (u0, u1, _, _), _ = flat_object()
    anchor = np.array([((u0 + u1) / 2 - K[0, 2]) / K[0, 0] * 20, 0.0, 20.0])
    f = object_features(mask, mask, np.zeros_like(mask), dense_sampler(depth), anchor, K, CAM_HEIGHT, "car")
    assert set(f) == set(FEATURES)
    assert f["is_car"] == 1 and abs(np.exp(f["log_depth_median"]) - 20) < 1e-9
    assert f["q05"] == 0 and f["q95"] > np.log(2.9)       # the bled-in columns are the top quantiles only
    assert f["core_q90"] == 0                               # the core does not reach the edge
    assert f["ring_far_share"] == 1 and f["ring_near_share"] == 0
    assert abs(f["lateral_m"] - 2.0) < 0.1 and abs(f["height_m"] - 61 * 20 / K[1, 1]) < 1e-9
    assert f["border_left"] == f["border_bottom"] == 0
    # the ground-contact cue recovers the depth within the half-pixel rounding of the bottom row
    assert f["ground_valid"] == 1 and abs(np.exp(f["ground_log_depth"]) - 20) < 0.25
    assert abs(f["ground_log_ratio"]) < 0.015
    # a plate floating above the road: the cue says it is farther than its depth
    depth, mask, _, _ = flat_object(bottom_on_ground=False)
    f = object_features(mask, mask, np.zeros_like(mask), dense_sampler(depth), anchor, K, CAM_HEIGHT, "car")
    assert f["ground_log_ratio"] > 0.1


def test_tiers_and_ego_speed_columns():
    assert tier_of("lidar_oracle/native") == tier_of("vggt/lidar_rc") == "lidar"
    assert tier_of("vggt/fused_weighted") == tier_of("cut3r/ego_or_ground") == "odometry_upper_bound"
    for run in ("unidepth_v2/native", "pi3/mono_depth.unidepth_v2", "vggt/fused_weighted_can", "vggt/ground_plane_rc"):
        assert tier_of(run) == "lidar_free", run
    assert "ego_speed_can" in columns("all", "lidar_free") and "ego_speed" not in columns("all", "lidar_free")
    assert "ego_speed" in columns("all", "lidar") and "ego_speed_can" not in columns("all", "lidar")
    assert not {"q05", "ring_q50"} & set(columns("no_depth_shape")) and "log_scale" in columns("no_depth_shape")
    assert "log_scale" not in columns("no_scale")
    assert "s2_center_q_r" not in columns("median_only")
    assert "s2_center_lshape_r" not in columns("no_depth_shape")
    assert "s2_center_bbox_ray_r" in columns("median_only")


def test_scale_features():
    f = scale_features({"scale": 10.0, "scale_source": "ego_motion", "ego_frames_used": 6,
                            "fusion_inputs": {"ego": 10.0, "mono": 12.0, "ground": None}})
    assert abs(f["log_scale"] - np.log(10)) < 1e-12 and f["scale_src_ego_motion"] == 1 and f["scale_src_lidar"] == 0
    assert f["ego_frames_used"] == 6 and f["fusion_n"] == 2 and abs(f["fusion_log_spread"] - np.log(1.2)) < 1e-12
    assert np.isnan(f["log_ratio_iqr"])


def test_cross_head_uses_can_on_lidar_free_inputs():
    class SpeedHead:
        cols = ("ego_speed",)

        def predict(self, X):
            return np.column_stack([X[:, 0], np.zeros(len(X))])

    d = {"names": np.array(["ego_speed", "ego_speed_can"]), "X": np.array([[0.7, 0.2]]),
             "anchor": np.array([[0., 0., 10.]])}
    assert np.allclose(predict(SpeedHead(), d, "lidar_free"), [[0., 10 * np.exp(0.2)]])
    assert tier_of("vggt/fused_weighted.unidepth_v2") == "odometry_upper_bound"


def test_dense_and_sparse_samplers_agree():
    depth, mask, _, _ = flat_object()
    v, u = np.nonzero(np.ones((H, W), bool))
    keep = (u % 7 == 0) & (v % 5 == 0)                     # a sparse subset of the pixels, like LiDAR returns
    region = mask[300:700, 700:900]
    dense = dense_sampler(np.where((np.arange(W)[None] % 7 == 0) & (np.arange(H)[:, None] % 5 == 0), depth, 0))
    sparse = sparse_sampler(u[keep], v[keep], depth[v[keep], u[keep]])
    assert np.array_equal(np.sort(dense(region, (300, 700))), np.sort(sparse(region, (300, 700))))


def synthetic(n=2000, seed=0):
    """Features with a per-class radial correction (cars +0.08, pedestrians -0.03 in log range) and noise."""
    rng = np.random.default_rng(seed)
    X = np.full((n, len(FEATURES)), np.nan)
    car = rng.random(n) < 0.6
    X[:, FEATURES.index("is_car")] = car
    X[:, FEATURES.index("log_range")] = np.log(rng.uniform(5, 50, n))
    y = np.stack([np.where(car, 0.08, -0.03) + rng.normal(0, 0.02, n), rng.normal(0, 0.005, n)], 1)
    return X, y, car


def test_regressors_learn_a_class_correction_and_not_a_shuffled_one():
    X, y, _ = synthetic()
    cols = columns("class_only") + ["log_range"]
    Xc = X[:, [FEATURES.index(c) for c in cols]]
    Xt, _, cart = synthetic(seed=1)
    Xt = Xt[:, [FEATURES.index(c) for c in cols]]
    for Head, kw in ((GBTHead, {"max_iter": 50}), (MLPHead, {"epochs": 30})):
        p = Head(cols, **kw).fit(Xc, y).predict(Xt)
        assert abs(np.median(p[cart, 0]) - 0.08) < 0.01 and abs(np.median(p[~cart, 0]) + 0.03) < 0.01, Head
        shuffled = Head(cols, **kw).fit(Xc, y[np.random.default_rng(2).permutation(len(y))]).predict(Xt)
        # no class information survives the permutation: both classes get about the pooled median
        assert abs(np.median(shuffled[cart, 0]) - np.median(shuffled[~cart, 0])) < 0.03, Head


def test_paired_errors_do_not_improve_by_dropping_a_difficult_object():
    import lift_head_report as report
    previous = report.SCENE_ORDER
    report.SCENE_ORDER = ["one", "two", "empty"]
    try:
        common = {"clip": "c1", "ann_token": "a", "scene": "one", "hit@1": 0., "hit@2": 1.}
        missing = {"clip": "c2", "ann_token": "b", "scene": "two", "hit@1": 0., "hit@2": 0.}
        a = [dict(common, err=1.), dict(missing, err=np.nan)]
        b = [dict(common, err=2.), dict(missing, err=100.)]
        assert report.paired(a, b, 1000)[2] == "-1.00 [-1.00, -1.00] (n=1)"
    finally:
        report.SCENE_ORDER = previous


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
