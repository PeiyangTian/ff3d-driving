"""Stock localization entry with the core E8's exact scene-multiplicity bootstrap.

All evaluation, matching, CSVs and tables remain eval/localization.py's. Only
univariate recall means and finite-error medians use parallax_bootstrap.py;
other statistics retain the original bootstrap. Arguments are the stock CLI's.
"""
import runpy
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'eval'), str(ROOT / 'datasets')]
import metrics
from parallax_bootstrap import draw_weights, interval, mean_samples, median_samples

ORIGINAL = metrics.cluster_bootstrap


def fast_bootstrap(groups, stat, n_boot=1000, level=0.95, seed=0):
    if not groups or isinstance(groups[0], tuple):
        return ORIGINAL(groups, stat, n_boot, level, seed)
    arrays = [np.asarray(g) for g in groups]
    if any(a.ndim != 1 for a in arrays):
        return ORIGINAL(groups, stat, n_boot, level, seed)
    values = np.concatenate(arrays)
    mean = stat is np.mean and np.isfinite(values).all()
    median = getattr(stat, '__name__', '') == 'finite_median'
    if not (mean or median):
        return ORIGINAL(groups, stat, n_boot, level, seed)
    scenes = np.repeat(np.arange(len(groups)), [len(a) for a in arrays])
    weights = draw_weights(len(groups), n_boot, seed)
    samples = mean_samples(values, scenes, weights) if mean else median_samples(values, scenes, weights)
    return interval(samples, level)


if __name__ == '__main__':
    metrics.cluster_bootstrap = fast_bootstrap
    path = ROOT / 'eval/localization.py'
    sys.argv[0] = str(path)
    runpy.run_path(str(path), run_name='__main__')
