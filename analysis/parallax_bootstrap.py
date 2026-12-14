"""Exact scene bootstrap statistics from cluster multiplicities, without repeated concatenation.

The RNG draws, pooled means, finite medians and percentile endpoints match eval.metrics.cluster_bootstrap.
Integer multiplicities preserve the paired resample, including scenes with zero observations.
"""
import numpy as np


def draw_weights(n_scenes, n_boot=1000, seed=0):
    draws = np.random.default_rng(seed).integers(0, n_scenes, size=(n_boot, n_scenes))
    return np.array([np.bincount(d, minlength=n_scenes) for d in draws])


def mean_samples(values, scenes, weights):
    values, scenes = np.asarray(values, float), np.asarray(scenes, int)
    count = np.bincount(scenes, minlength=weights.shape[1])
    total = np.bincount(scenes, weights=values, minlength=weights.shape[1])
    with np.errstate(invalid="ignore", divide="ignore"):
        return (weights @ total) / (weights @ count)


def median_samples(values, scenes, weights, block=128):
    values, scenes = np.asarray(values, float), np.asarray(scenes, int)
    finite = np.isfinite(values)
    values, scenes = values[finite], scenes[finite]
    out = np.full(len(weights), np.nan)
    if not len(values):
        return out
    order = np.argsort(values, kind="stable")
    values, scenes = values[order], scenes[order]
    for start in range(0, len(weights), block):
        cumulative = np.cumsum(weights[start:start + block, scenes], axis=1)
        n = cumulative[:, -1]
        lower = np.argmax(cumulative > ((n - 1) // 2)[:, None], axis=1)
        upper = np.argmax(cumulative > (n // 2)[:, None], axis=1)
        result = (values[lower] + values[upper]) / 2
        result[n == 0] = np.nan
        out[start:start + block] = result
    return out


def auc_samples(values, scenes, weights, threshold):
    # Keep NaNs in the denominator, as metrics.auc does: their threshold comparisons are false.
    parts = [mean_samples(np.asarray(values) < t, scenes, weights) for t in range(1, threshold + 1)]
    return np.stack(parts, axis=1).mean(axis=1)


def interval(samples, level=0.95):
    samples = np.asarray(samples, float)
    samples = samples[np.isfinite(samples)]
    if not len(samples):
        return float("nan"), float("nan")
    lo, hi = np.percentile(samples, [50 * (1 - level), 50 * (1 + level)])
    return float(lo), float(hi)
