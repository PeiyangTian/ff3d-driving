"""Synthetic equivalence checks against explicit scene resampling, including empty clusters and failed lifts."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "analysis"), str(ROOT / "eval")]
from metrics import auc, cluster_bootstrap
from parallax_bootstrap import (
    auc_samples,
    draw_weights,
    interval,
    mean_samples,
    median_samples,
)


def finite_median(x):
    x = x[np.isfinite(x)]
    return np.median(x) if len(x) else np.nan


def setup_case():
    scene = np.array([1, 1, 2, 3, 0, 2, 2, 2])
    values = np.array([1., 3., 100., -2., np.inf, np.nan, 8., 9.])
    return values, scene, draw_weights(5, 200, 7)


def test_means_include_empty_scenes():
    _, scenes, weights = setup_case()
    values = np.array([1., 0., 1., 1., 0., 1., 0., 1.])
    groups = [values[scenes == s] for s in range(5)]
    actual = interval(mean_samples(values, scenes, weights))
    expected = cluster_bootstrap(groups, np.mean, 200, seed=7)
    np.testing.assert_array_equal(actual, expected)


def test_medians_match_odd_even_and_missing_data_resamples():
    values, scenes, weights = setup_case()
    groups = [values[scenes == s] for s in range(5)]
    draws = np.random.default_rng(7).integers(0, 5, (200, 5))
    explicit = [finite_median(np.concatenate([groups[s] for s in draw])) for draw in draws]
    np.testing.assert_array_equal(median_samples(values, scenes, weights, block=3), explicit)
    np.testing.assert_array_equal(interval(explicit), cluster_bootstrap(groups, finite_median, 200, seed=7))


def test_paired_medians_keep_scene_dependence_with_different_failed_lifts():
    values, scenes, weights = setup_case()
    other = np.array([4., np.inf, 1., 9., 7., 15., np.inf, 11.])
    groups = [(values[scenes == s], other[scenes == s]) for s in range(5)]
    actual = interval(median_samples(values, scenes, weights) - median_samples(other, scenes, weights))
    expected = cluster_bootstrap(groups, lambda x, y: finite_median(x) - finite_median(y), 200, seed=7)
    np.testing.assert_array_equal(actual, expected)


def test_auc_matches_explicit_resampling():
    values, scenes, weights = setup_case()
    groups = [values[scenes == s] for s in range(5)]
    for threshold in [5, 30]:
        actual = interval(auc_samples(values, scenes, weights, threshold))
        expected = cluster_bootstrap(groups, lambda x, t=threshold: auc(x, t), 200, seed=7)
        np.testing.assert_array_equal(actual, expected)


if __name__ == "__main__":
    for name, fn in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
    print("4 tests passed")
