"""Synthetic smoke: adapter intervals preserve stock draws, empty scenes and fallback statistics."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'analysis'))
from parallax_s2_eval import ORIGINAL, fast_bootstrap


def finite_median(a):
    a = a[np.isfinite(a)]
    return np.median(a) if len(a) else np.nan


def main():
    cases = 0
    rng = np.random.default_rng(543)
    for seed in [0, 17]:
        for level in [.9, .95]:
            for stat, groups in [
                (np.mean, [np.array([0., 1., 1.]), np.array([]), np.array([1., 0.])]),
                (finite_median, [np.array([1., np.inf]), np.array([]), np.array([4., 2., 3.])]),
                (np.mean, [rng.normal(size=5), np.array([]), rng.normal(size=7)]),
                (np.mean, [np.array([np.nan, 1.]), np.array([2.])]),
            ]:
                expected = ORIGINAL(groups, stat, 137, level, seed)
                actual = fast_bootstrap(groups, stat, 137, level, seed)
                np.testing.assert_allclose(actual, expected, atol=1e-15, rtol=1e-15, equal_nan=True)
                cases += 1
    groups = [(np.array([1., 3.]), np.array([0., 2.])), (np.array([4.]), np.array([3.]))]
    def stat(a, b):
        return np.median(a) - np.median(b)
    assert fast_bootstrap(groups, stat, 137) == ORIGINAL(groups, stat, 137)
    cases += 1
    print(f'S2 stock-bootstrap adapter: {cases} synthetic cases passed')


if __name__ == '__main__':
    main()
