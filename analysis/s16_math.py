"""S16 ensemble and paired whole-scene statistics; independent of datasets/models."""
import warnings

import numpy as np

BINS = ((0, 10), (10, 20), (20, 30), (30, 40), (40, np.inf))


def metric3d_checkpoint_keys(missing, unexpected, multi_output):
    """Allow only the official checkpoint's unused mask token/final normalization."""
    allowed = {"depth_model.encoder.mask_token", "depth_model.encoder.norm.weight", "depth_model.encoder.norm.bias"}
    assert multi_output, "the allowed final norm omission requires the intermediate-feature path"
    assert not (set(missing)-allowed), f"missing learned Metric3D weights: {missing}"
    assert not unexpected, f"unexpected Metric3D weights: {unexpected}"


def log_median(depths):
    """Median log z, requiring a strict majority of finite positive members."""
    d = np.asarray(depths, np.float32)
    valid = np.isfinite(d) & (d > 0)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        out = np.exp(np.nanmedian(np.where(valid, np.log(np.maximum(d, 1e-30)), np.nan), axis=0))
    return np.where(valid.sum(0) > len(d) // 2, out, 0).astype(np.float32)


def range_median(predictions):
    """E2: median camera-ground-plane range, retaining first member's bearing."""
    p = np.asarray(predictions, float)
    valid = np.isfinite(p).all(-1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        radius = np.nanmedian(np.where(valid, np.linalg.norm(p, axis=-1), np.nan), axis=0)
    first_r = np.linalg.norm(p[0], axis=-1)
    result = p[0] * (radius / np.maximum(first_r, 1e-12))[..., None]
    result[(valid.sum(0) <= len(p) // 2) | ~valid[0] | (first_r <= 0)] = np.nan
    return result


def align_indices(base_clip, base_ann, other_clip, other_ann):
    keys = list(zip(other_clip, other_ann))
    assert len(set(keys)) == len(keys), "duplicate clip/annotation identities"
    lookup = {key: i for i, key in enumerate(keys)}
    return np.array([lookup.get(k, -1) for k in zip(base_clip, base_ann)], dtype=np.int64)


class Bootstrap:
    """Identical seed-0 multinomial cluster draws for levels and paired changes."""
    def __init__(self, scenes, units, draws=1000):
        lookup = {s: i for i, s in enumerate(units)}
        self.index = np.array([lookup[s] for s in scenes], int)
        self.weights = np.random.default_rng(0).multinomial(
            len(units), np.full(len(units), 1 / len(units)), size=draws)
        self.n_units = len(units)

    def mean(self, values, keep):
        values, keep = np.asarray(values, float), np.asarray(keep, bool)
        if not keep.any():
            return [np.nan] * 3
        n = np.bincount(self.index[keep], minlength=self.n_units)
        sums = np.bincount(self.index[keep], weights=values[keep], minlength=self.n_units)
        denominator = self.weights @ n
        samples = np.divide(self.weights @ sums, denominator,
                            out=np.full(len(self.weights), np.nan), where=denominator > 0)
        return [float(values[keep].mean()), *np.nanpercentile(samples, [2.5, 97.5]).tolist()]

    def median_draws(self, values, keep):
        values = np.asarray(values, float)
        valid = np.asarray(keep, bool) & np.isfinite(values)
        if not valid.any():
            return np.nan, np.full(len(self.weights), np.nan)
        ix = np.flatnonzero(valid)[np.argsort(values[valid])]
        samples = []
        for weight in self.weights:
            count = weight[self.index[ix]]
            n = count.sum()
            if n == 0:
                samples.append(np.nan)
                continue
            lo, hi = np.searchsorted(np.cumsum(count), [(n - 1) // 2 + 1, n // 2 + 1])
            samples.append((values[ix[lo]] + values[ix[hi]]) / 2)
        return float(np.median(values[valid])), np.asarray(samples)

    def median(self, values, keep):
        point, samples = self.median_draws(values, keep)
        if not np.isfinite(point):
            return [np.nan] * 3
        return [point, *np.nanpercentile(samples, [2.5, 97.5]).tolist()]

    def median_difference(self, first, second, keep):
        pa, a = self.median_draws(first, keep)
        pb, b = self.median_draws(second, keep)
        if not np.isfinite(pa+pb):
            return [np.nan] * 3
        return [pa-pb, *np.nanpercentile(a-b, [2.5, 97.5]).tolist()]


def cell(value, percent=False):
    if not np.isfinite(value[0]):
        return "NA"
    scale, digits = (100, 1) if percent else (1, 2)
    return (f"{value[0] * scale:.{digits}f} "
            f"[{value[1] * scale:.{digits}f}, {value[2] * scale:.{digits}f}]")
