"""Synthetic G1 geometry/feature checks. Run: python tests/test_g1_transfer.py."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from g1_transfer import (FEATURES, camera2_shift, errors, kitti_center, kitti_corners,
                         portable_features, project, projected_box, truth_controls)
from lift_head import decode, encode


def test_project_kitti_box():
    K = np.array([[700., 0, 600], [0, 710, 180], [0, 0, 1]])
    shift = np.array([.06, -.002, .003])
    P = np.c_[K, K @ shift]
    loc, hwl = [1., 1.6, 20.], [1.5, 1.8, 4.]
    pts = kitti_corners(loc, hwl, .37)
    uv, z = project(pts, P)
    shifted = pts + shift
    expected = shifted @ K.T
    np.testing.assert_allclose(uv, expected[:, :2] / expected[:, 2:])
    np.testing.assert_allclose(z, shifted[:, 2])
    np.testing.assert_allclose(camera2_shift(P), shift)
    np.testing.assert_allclose(kitti_center(loc, hwl[0], P), [1.06, .848, 20.003])
    box = projected_box(loc, hwl, .37, P, (1242, 375))
    np.testing.assert_allclose(box, [*uv.min(0), *uv.max(0)])
    assert not np.allclose(project(pts, np.c_[K, np.zeros(3)])[0], uv)


def test_true_centres_zero_error():
    truth = np.array([[-3., 10.], [0., 5.], [9., 40.]])
    anchor = truth * .8
    prediction = decode(anchor, encode(anchor, truth))
    np.testing.assert_allclose(errors(prediction, truth), 0, atol=1e-12)
    for e in truth_controls(prediction, truth):
        np.testing.assert_allclose(e, 0, atol=1e-12)
    assert np.isinf(errors(np.array([[np.nan, np.nan]]), truth[:1]))[0]


def test_no_pixel_feature_and_resize_invariance():
    import cv2
    mask = np.zeros((100, 200), bool)
    mask[40:70, 80:120] = True
    depth = np.full(mask.shape, 20., np.float32)
    K = np.array([[100., 0, 100], [0, 120, 50], [0, 0, 1]])
    anchor = np.array([-.1, 1., 20.])
    a = portable_features(mask, mask, np.zeros_like(mask), depth, anchor, K, "car")
    scaled = cv2.resize(mask.astype(np.uint8), (400, 200), interpolation=cv2.INTER_NEAREST).astype(bool)
    Ks = K.copy()
    Ks[:2] *= 2
    Ks[:2, 2] += .5
    b = portable_features(scaled, scaled, np.zeros_like(scaled),
                          np.full(scaled.shape, 20.), anchor, Ks, "car")
    np.testing.assert_allclose(a, b, atol=1e-7)
    assert not any(x in FEATURES for x in ("log_area", "log_n_points", "ego_speed_can"))


def test_cluster_bootstrap_matches_explicit_repeats():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
    from g1_generalization import Bootstrap
    data = {"cluster": np.array(["a", "a", "b"])}
    values = np.array([.5, 2., 5.])
    keep = np.ones(3, bool)
    boot = Bootstrap(data, ["a", "b", "empty"])
    means, medians = [], []
    for counts in boot.weights:
        repeated = np.repeat(values, counts[[0, 0, 1]])
        means.append(np.mean(repeated) if len(repeated) else np.nan)
        medians.append(np.median(repeated) if len(repeated) else np.nan)
    np.testing.assert_allclose(boot.mean(values, keep),
                               [np.mean(values), *np.nanpercentile(means, [2.5, 97.5])])
    np.testing.assert_allclose(boot.median(values, keep),
                               [np.median(values), *np.nanpercentile(medians, [2.5, 97.5])])


def test_kitti_loader_preserves_bottom_centre_and_p2_offset():
    import tempfile
    from PIL import Image
    from g1_generalization import RUN, kitti_items
    RUN.mkdir(parents=True, exist_ok=True)
    K = np.array([[700., 0, 600], [0, 710, 180], [0, 0, 1]])
    P2 = np.c_[K, K @ np.array([.06, -.002, .003])]
    with tempfile.TemporaryDirectory(dir=RUN, prefix="synthetic_unit_") as tmp:
        root = Path(tmp)
        for folder in ("image_2", "calib", "label_2"):
            (root / "training" / folder).mkdir(parents=True)
        Image.new("RGB", (1242, 375)).save(root / "training/image_2/000000.png")
        (root / "training/calib/000000.txt").write_text("P2: " + " ".join(map(str, P2.ravel())) + "\n")
        # The all-visibility mapping must retain a fully truncated, occlusion-3 label.
        (root / "training/label_2/000000.txt").write_text(
            "Car 1 3 0 500 100 700 250 1.5 1.8 4 1 1.6 20 0.37\n"
            "DontCare -1 -1 -10 0 0 1 1 -1 -1 -1 -1000 -1000 -1000 -10\n")
        item = next(kitti_items(root, ["000000"], {"000000": "drive_1"}))
        assert len(item["gts"]) == 1 and item["cluster"] == "drive_1"
        np.testing.assert_allclose(item["gts"][0]["truth"], [1.06, 20.003])
        truth = item["gts"][0]["truth"][None]
        np.testing.assert_allclose(errors(truth, truth), 0, atol=1e-12)


if __name__ == "__main__":
    test_project_kitti_box()
    test_true_centres_zero_error()
    test_no_pixel_feature_and_resize_invariance()
    test_cluster_bootstrap_matches_explicit_repeats()
    test_kitti_loader_preserves_bottom_centre_and_p2_offset()
    print("G1 synthetic unit tests passed (not scientific results)")
