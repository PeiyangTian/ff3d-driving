"""Exact scene bootstrap without materialising repeated objects (S8, CPU only).

Scene multiplicities use the same draws as metrics.cluster_bootstrap. Weighted order statistics reproduce
np.median, including the mean of the middle two values. Work in small chunks to bound memory on full val.
"""
import numpy as np


def scene_draws(n_scenes, n_boot=1000, seed=0):
    draws = np.random.default_rng(seed).integers(0, n_scenes, size=(n_boot, n_scenes))
    return np.stack([np.bincount(row, minlength=n_scenes) for row in draws])


def bootstrap_values(values, scene_index, multiplicities, median=False, chunk=32):
    values, scene_index = np.asarray(values, float), np.asarray(scene_index, int)
    n_scenes = multiplicities.shape[1]
    if median:
        keep = np.isfinite(values)
        order = np.argsort(values[keep], kind="stable")
        x, sc = values[keep][order], scene_index[keep][order]
        out = np.full(len(multiplicities), np.nan)
        if not len(x):
            return out
        for start in range(0, len(out), chunk):
            counts = np.cumsum(multiplicities[start:start + chunk, sc], axis=1)
            n = counts[:, -1]
            a, b = (n - 1) // 2, n // 2
            ia = (counts > a[:, None]).argmax(axis=1)
            ib = (counts > b[:, None]).argmax(axis=1)
            out[start:start + chunk] = np.where(n > 0, (x[ia] + x[ib]) / 2, np.nan)
        return out
    sums = np.bincount(scene_index, weights=values, minlength=n_scenes)
    sizes = np.bincount(scene_index, minlength=n_scenes)
    numer, denom = multiplicities @ sums, multiplicities @ sizes
    return np.divide(numer, denom, out=np.full(len(denom), np.nan), where=denom > 0)


def interval(values):
    finite = np.asarray(values)[np.isfinite(values)]
    return tuple(np.percentile(finite, [2.5, 97.5])) if len(finite) else (np.nan, np.nan)
