"""Synthetic statistical controls: exact resampled medians, empty scenes, paired cancellation."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "geometry"))
from s2_stats import SceneBootstrap, interval, object_difference  # noqa: E402


def test_exact_cluster_median():
    b = SceneBootstrap(["a", "b", "empty"], boot=80)
    v, scene = np.array([1, 2, 8, 9, 10.0]), np.array(["a", "a", "b", "b", "b"])
    point, samples = b.samples(v, scene)
    assert point == 8
    for w, actual in zip(b.weights, samples):
        expected = np.concatenate([np.tile(v[scene == s], n) for s, n in zip(b.scenes, w)])
        assert actual == np.median(expected) if len(expected) else np.isnan(actual)
    _, means = b.samples(v, scene, "mean")
    for w, actual in zip(b.weights, means):
        expected = np.concatenate([np.tile(v[scene == s], n) for s, n in zip(b.scenes, w)])
        assert np.isclose(actual, expected.mean()) if len(expected) else np.isnan(actual)


def test_identical_pair_cancels():
    rows = [dict(clip=str(i), ann_token=str(i), scene=s, err=float(i + 1), radial=-float(i + 1), lateral=0,
                 **{f"hit@{t}": float(i + 1) < float(t) for t in ("0.5", "1", "2", "4")})
            for i, s in enumerate(["a", "a", "b"])]
    result = object_difference(rows, rows, SceneBootstrap(["a", "b", "empty"], boot=100))
    for stat in result.values():
        assert stat["value"] == stat["low"] == stat["high"] == 0
    missing = interval(*SceneBootstrap(["a"]).samples([], []))
    assert np.isnan(missing["value"]) and missing["finite_boot"] == 0


def test_paired_errors_cannot_improve_by_losing_difficult_objects():
    def records(errors):
        return [dict(clip=str(i), ann_token=str(i), scene="a", err=e,
                     radial=e if np.isfinite(e) else np.nan, lateral=0 if np.isfinite(e) else np.nan,
                     **{f"hit@{t}": e < float(t) for t in ("0.5", "1", "2", "4")})
                for i, e in enumerate(errors)]
    before, after = records([1, 100, np.inf]), records([2, np.inf, 5])
    result = object_difference(after, before, SceneBootstrap(["a"], boot=50))
    assert result["median_error"]["value"] == result["median_error"]["low"] == result["median_error"]["high"] == 1
    assert result["radial_bias"]["value"] == 1
    assert result["R@2"]["value"] == -1 / 3
    assert result["R@4"]["value"] == 0


if __name__ == "__main__":
    test_exact_cluster_median()
    test_identical_pair_cancels()
    test_paired_errors_cannot_improve_by_losing_difficult_objects()
    print("3 statistical controls passed (synthetic)")
