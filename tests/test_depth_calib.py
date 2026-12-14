"""Checks of the range correction (geometry/depth_calib.py) on synthetic depth. No dataset or GPU needed.
Usage: python tests/test_depth_calib.py   (or pytest tests/test_depth_calib.py)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geometry"))
from depth_calib import correct, cross_validate, fit_isotonic, fit_power, pav  # noqa: E402


def compressed(n=40000, gamma=0.9, d0=12.0, noise=0.05, seed=0):
    """True depths 2-70 m and predictions that compress far range: pred = d0 (true / d0)^gamma, with noise."""
    rng = np.random.default_rng(seed)
    true = np.exp(rng.uniform(np.log(2), np.log(70), n))
    pred = d0 * (true / d0) ** gamma * np.exp(noise * rng.normal(size=n))
    return pred, true


def test_power_law_inverts_a_power_compression():
    pred, true = compressed()
    curve = fit_power(pred, true)
    # pred = d0 (t / d0)^0.9 inverts to t = d0 (pred / d0)^(1 / 0.9); the fitted anchor is the median of pred
    assert abs(curve["gamma"] - 1 / 0.9) < 0.01
    fixed = correct(pred, curve)
    before, after = np.median(np.abs(pred / true - 1)), np.median(np.abs(fixed / true - 1))
    assert after < 0.6 * before
    far = true > 40
    assert abs(np.median(fixed[far] / true[far]) - 1) < 0.03 < abs(np.median(pred[far] / true[far]) - 1)


def test_isotonic_curve_is_monotone_and_helps():
    pred, true = compressed(gamma=0.85)
    curve = fit_isotonic(pred, true)
    d = np.linspace(0.5, 120, 2000)
    assert np.all(np.diff(correct(d, curve)) > 0)  # depth order is kept, also beyond the end knots
    far = true > 40
    assert abs(np.median(correct(pred, curve)[far] / true[far]) - 1) < 0.03


def test_pav():
    assert np.allclose(pav([1, 3, 2, 4], [1, 1, 1, 1]), [1, 2.5, 2.5, 4])
    assert np.allclose(pav([3, 1], [1, 3]), [1.5, 1.5])


def test_correct_keeps_zeros_and_dtype():
    depth = np.array([[0, 10, 20]], np.float32)
    out = correct(depth, dict(kind="power", gamma=1.1, d0=10.0))
    assert out.dtype == np.float32 and out[0, 0] == 0 and abs(out[0, 1] - 10) < 1e-5 and out[0, 2] > 20
    assert np.array_equal(correct(depth, None), depth)


def test_small_or_reversed_samples_stay_monotone():
    d = np.linspace(1.0, 50.0, 200)
    curve = fit_power(d, 51 - d)
    assert curve["gamma"] > 0 and np.all(np.diff(correct(d, curve)) > 0)
    assert fit_power(np.ones(10), np.ones(10))["gamma"] == 1.0
    assert fit_isotonic(d[:5], d[:5])["kind"] == "none"


def test_cross_validation_prefers_a_correction_when_there_is_compression():
    pred, true = compressed(n=20000)
    scene = np.array([f"s{i % 20}" for i in range(len(pred))])
    cv = cross_validate(pred, true, scene)
    assert cv["power"] < cv["none"] and cv["isotonic"] < cv["none"]
    pred, true = compressed(n=20000, gamma=1.0)  # no compression: a correction must not do much harm
    cv = cross_validate(pred, true, scene)
    assert cv["power"] < cv["none"] * 1.01


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
