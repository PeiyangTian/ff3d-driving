"""Checks of eval/metrics.py and eval/gt_filter.py on synthetic input. No dataset or GPU needed.
Usage: python tests/test_eval.py   (or pytest tests/test_eval.py)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "eval"))
from gt_filter import ignorable, scored  # noqa: E402
from metrics import (ate_rmse, auc, average_precision, cluster_bootstrap, depth_errors, match,  # noqa: E402
                     radial_lateral, relative_pose_errors, umeyama)


def P(x, y, label="car", score=1.0):
    return dict(xy=[x, y], label=label, score=score)


def rot_z(deg):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def pose(R=np.eye(3), t=(0, 0, 0)):
    T = np.eye(4)
    T[:3, :3], T[:3, 3] = R, t
    return T


def test_match_takes_nearest_ground_truth_of_same_class():
    clip = dict(preds=[P(10, 0)], gts=[P(13, 0), P(10.4, 0), P(10.1, 0, "pedestrian")], ignore=[])
    assert match([clip], 2.0)[0]["gt_to_pred"] == {1: 0}


def test_match_is_strict_at_the_threshold():
    clip = dict(preds=[P(10, 0)], gts=[P(12, 0)], ignore=[])
    assert match([clip], 2.0)[0]["status"] == ["fp"]
    assert match([clip], 2.01)[0]["status"] == ["tp"]


def test_match_higher_score_chooses_first():
    # both predictions are nearest to ground truth 0; the confident one gets it, the other one takes 1
    clip = dict(preds=[P(10.3, 0, score=0.4), P(10.6, 0, score=0.9)], gts=[P(10, 0), P(11.5, 0)], ignore=[])
    assert match([clip], 2.0)[0]["gt_to_pred"] == {0: 1, 1: 0}


def test_match_one_ground_truth_one_prediction():
    clip = dict(preds=[P(10, 0, score=0.9), P(10.1, 0, score=0.8)], gts=[P(10, 0)], ignore=[])
    assert match([clip], 1.0)[0]["status"] == ["tp", "fp"]


def test_match_ignores_detections_on_unscored_objects():
    clip = dict(preds=[P(60, 0, score=0.9), P(60.2, 0, score=0.8), P(30, 5, score=0.7)], gts=[P(10, 0)],
                ignore=[P(60, 0), P(30, 5, "pedestrian")])
    # the far car excuses one detection; its duplicate and the detection on a pedestrian are false positives
    assert match([clip], 1.0)[0]["status"] == ["ignored", "fp", "fp"]


def test_match_does_not_cross_clips():
    clips = [dict(preds=[P(10, 0)], gts=[], ignore=[]), dict(preds=[], gts=[P(10, 0)], ignore=[])]
    out = match(clips, 4.0)
    assert out[0]["status"] == ["fp"] and out[1]["gt_to_pred"] == {}


def test_average_precision():
    assert abs(average_precision([0.9, 0.8, 0.7], [1, 1, 1], 3) - 1) < 1e-9
    assert average_precision([0.9, 0.8], [0, 0], 3) == 0.0
    assert average_precision([], [], 3) == 0.0
    # five true positives for ten objects: precision 1 up to recall 0.5 and 0 beyond. nuScenes averages
    # (precision - 0.1) / 0.9 over recall 0.11 ... 1.00, of which 40 of 90 points are non-zero.
    assert abs(average_precision([0.9, 0.8, 0.7, 0.6, 0.5], [1] * 5, 10) - 40 / 90) < 1e-9
    # a false positive ranked first costs precision at every recall
    assert average_precision([0.9, 0.8, 0.7], [0, 1, 1], 2) < average_precision([0.9, 0.8, 0.7], [1, 1, 0], 2)


def test_radial_lateral_signs():
    # ground truth 20 m straight ahead of a camera at the origin (ego frame: x forward, y left)
    assert np.allclose(radial_lateral([18, 0], [20, 0], [0, 0]), (-2, 0))   # too near
    assert np.allclose(radial_lateral([20, -1], [20, 0], [0, 0]), (0, 1))   # to the right
    radial, lateral = radial_lateral([3, 4.5], [3, 4], [1, 0])
    assert abs(np.hypot(radial, lateral) - 0.5) < 1e-12                      # the two parts make up the error


def test_cluster_bootstrap():
    groups = [np.array([1.0, 1.0]), np.array([0.0]), np.array([1.0, 0.0, 1.0])]
    lo, hi = cluster_bootstrap(groups, np.mean, n_boot=500, seed=1)
    assert (lo, hi) == cluster_bootstrap(groups, np.mean, n_boot=500, seed=1)
    assert 0 <= lo <= np.mean(np.concatenate(groups)) <= hi <= 1
    assert cluster_bootstrap([np.ones(3), np.ones(2)], np.mean, n_boot=50) == (1.0, 1.0)
    # paired form: a model compared with itself has a zero difference in every resample
    pairs = [(g, g) for g in groups]
    assert cluster_bootstrap(pairs, lambda a, b: a.mean() - b.mean(), n_boot=50) == (0.0, 0.0)


def test_scene_clusters_include_zero_object_scenes():
    from localization import clusters
    rows = [dict(scene="scene-a", hit=1.0), dict(scene="scene-a", hit=0.0), dict(scene="scene-c", hit=1.0)]
    groups = clusters(rows, "scene", "hit", unit_order=["scene-a", "scene-b", "scene-c"])
    assert [g.tolist() for g in groups] == [[1.0, 0.0], [], [1.0]]


def test_depth_errors():
    z = np.array([5.0, 10.0, 40.0])
    e = depth_errors(z, z)
    assert e["abs_rel"] == 0 and e["delta1"] == 1 and e["median_ratio"] == 1
    e = depth_errors(2 * z, z)
    assert e["abs_rel"] == 1 and e["delta1"] == 0 and e["median_ratio"] == 2
    assert depth_errors([], [])["n"] == 0


def test_umeyama_recovers_a_similarity():
    rng = np.random.default_rng(0)
    src = rng.normal(size=(30, 3))
    R, t, s = rot_z(40) @ np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.0]]), np.array([1.0, -2.0, 3.0]), 2.5
    s2, R2, t2 = umeyama(src, s * src @ R.T + t)
    assert abs(s2 - s) < 1e-9 and np.allclose(R2, R) and np.allclose(t2, t)


def trajectory():
    return np.stack([pose(rot_z(3 * i), (0.1 * i, 0, 1.0 * i)) for i in range(5)])


def test_relative_pose_errors_ignore_scale_and_world_frame():
    gt = trajectory()
    assert np.allclose(relative_pose_errors(gt, gt)[0], 0, atol=1e-5)
    # the same trajectory in another world frame and at another scale, as an up-to-scale model would give it
    s, W = 0.07, pose(rot_z(70), np.array([5, -3, 2]) * 0.07)
    pred = np.stack([W @ pose(T[:3, :3], T[:3, 3] * s) for T in gt])
    rot, direction, base = relative_pose_errors(pred, gt)
    assert np.allclose(rot, 0, atol=1e-5) and np.allclose(direction, 0, atol=1e-4)
    assert abs(base[0] - np.hypot(0.1, 1.0)) < 1e-9


def test_relative_pose_errors_measure_a_known_rotation():
    gt = trajectory()
    pred = gt.copy()
    pred[4, :3, :3] = gt[4, :3, :3] @ rot_z(10)   # the last camera is turned by 10 degrees
    rot, _, _ = relative_pose_errors(pred, gt)
    assert np.allclose(sorted(rot)[-4:], 10, atol=1e-5) and np.allclose(sorted(rot)[:6], 0, atol=1e-5)


def test_direction_undefined_for_a_still_camera():
    gt = np.stack([pose(), pose(t=(0, 0, 0.1)), pose(t=(0, 0, 2.0))])
    _, direction, _ = relative_pose_errors(gt, gt, min_baseline=0.5)
    assert np.isnan(direction[0]) and np.allclose(direction[1:], 0, atol=1e-4)


def test_auc_and_ate():
    assert auc(np.zeros(10), 30) == 1.0 and auc(np.full(10, 30.0), 30) == 0.0
    assert abs(auc(np.full(10, 15.0), 30) - 0.5) < 1e-9
    gt = trajectory()
    pred = gt.copy()
    pred[:, :3, 3] *= 0.25
    err, scale = ate_rmse(pred, gt)
    assert err < 1e-9 and abs(scale - 4) < 1e-9


def test_scored_and_ignorable():
    base = dict(range=20.0, num_pts=5, center_in_image=True)
    gt = [dict(base, ann_token="a", label="car", category="vehicle.car"),
          dict(base, ann_token="b", label="car", category="vehicle.car", range=60.0),          # beyond 50 m
          dict(base, ann_token="c", label="pedestrian", category="human.pedestrian.adult", num_pts=0),
          dict(base, ann_token="d", label="truck", category="vehicle.truck"),
          dict(base, ann_token="e", label="pedestrian", category="human.pedestrian.adult", range=45.0),
          dict(base, ann_token="f", label="barrier", category="movable_object.barrier"),
          dict(base, ann_token="g", label=None, category="human.pedestrian.stroller"),
          dict(base, ann_token="h", label="bicycle", category="vehicle.bicycle")]
    assert [g["ann_token"] for g in scored(gt)] == ["a"]
    assert [(g["ann_token"], g["label"]) for g in ignorable(gt)] == \
        [("b", "car"), ("c", "pedestrian"), ("d", "car"), ("e", "pedestrian"), ("g", "pedestrian")]


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
