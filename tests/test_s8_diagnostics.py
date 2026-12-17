"""Synthetic validation of E5 diagnostic decomposition, consistency and replay. Not scientific results."""
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "eval")]
from s8_diagnostic_math import compression, correlation, replay, static_information, variance_split  # noqa: E402
from track_stats import scene_draws  # noqa: E402
from track_fusion import kalman  # noqa: E402


def test_exact_variance_partition_and_persistent_bias():
    offsets = np.array([-2., 0., 2.])
    noise = np.array([-1., 1., -1., 1.])
    x = (offsets[:, None] + noise).ravel()
    d = variance_split(x, np.repeat(np.arange(3), 4), np.repeat(np.arange(3), 4), scene_draws(3, 100))
    assert np.isclose(d["between_variance"]["value"], 8 / 3)
    assert np.isclose(d["within_variance"]["value"], 1)
    assert np.isclose(d["total_variance"]["value"], 11 / 3)
    assert d["n"] == 12 and d["tracks"] == 3


def test_random_intercept_recovers_known_components():
    rng = np.random.default_rng(543)
    x = (rng.normal(0, 2, (1000, 1)) + rng.normal(0, 1, (1000, 10))).ravel()
    d = variance_split(x, np.repeat(np.arange(1000), 10), np.repeat(np.arange(20), 500), scene_draws(20, 100))
    assert abs(d["random_intercept_variance"]["value"] - 4) < .5
    assert abs(d["frame_variance"]["value"] - 1) < .1


def test_compression_and_correlation_known_values():
    x = np.arange(1., 31.)
    scenes = np.repeat(np.arange(3), 10)
    draws = scene_draws(3, 100)
    d = compression(x, -1 - .2 * x, scenes, draws)
    assert np.isclose(d["intercept_m"]["value"], -1)
    assert np.isclose(d["slope"]["value"], -.2)
    assert np.isclose(correlation(x, x * 3, scenes, draws)["rho"]["value"], 1)


def test_generator_replay_matches_existing_filter_and_keeps_pre_gate_nis():
    t = np.arange(12.)
    c = np.column_stack([t * 2, np.zeros(len(t))])
    z = np.array([40., 4.]) + np.random.default_rng(543).normal(size=(len(t), 2))
    z[7] += 50
    p = dict(radial={"*": [.4, .03]}, lateral=[.1, .01], q=.1, gate=9., v0=5.)
    d = replay(t, z, c, p, [None] * len(t))
    xf, xs, _, _ = kalman(t, z, c, [.4, .03], [.1, .01], .1, 9., 5.)
    assert np.allclose(xf, d["kf"]) and np.allclose(xs, d["kfs"])
    assert d["nis"][7] > 9 and np.isnan(d["nis"][0])


def test_nis_reference_with_correct_unbiased_static_gaussian_noise():
    t = np.arange(2000.)
    c = np.tile([-20., 0.], (len(t), 1))
    z = [20., 4.] + np.random.default_rng(543).normal(size=(len(t), 2))
    p = dict(radial={"*": [1., 0.]}, lateral=[1., 0.], q=0., gate=np.inf, v0=0.)
    d = replay(t, z, c, p, [None] * len(t), smooth=False)
    assert abs(np.nanmean(d["nis"]) - 2) < .15
    assert abs(np.mean(d["nis"][1:] > 5.991464547107979) - .05) < .02


def test_static_information_matches_equal_weight_mean():
    z = np.array([[10., 1.], [12., 3.], [8., 2.]])
    c = np.zeros_like(z)
    p = dict(radial={"*": [1., 0.]}, lateral=[1., 0.])
    causal, offline = static_information(z, c, p, [None] * len(z))
    assert np.allclose(causal, np.cumsum(z, axis=0) / np.arange(1, 4)[:, None])
    assert np.allclose(offline, z.mean(0))


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
