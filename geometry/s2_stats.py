"""Exact scene-cluster percentile bootstrap for S2 tables; synthetic tests need no dataset.

Integer scene multiplicities reproduce concatenating resampled scenes, including the two middle
observations of an even-sized median. One draw matrix is reused for paired differences and all metrics.
"""
import numpy as np


class SceneBootstrap:
    def __init__(self, scene_order, boot=1000, seed=0):
        self.scenes = list(dict.fromkeys(scene_order))
        self.lookup = {s: i for i, s in enumerate(self.scenes)}
        assert self.scenes, "the declared cohort has no scenes"
        draws = np.random.default_rng(seed).integers(0, len(self.scenes), (boot, len(self.scenes)))
        self.weights = np.array([np.bincount(d, minlength=len(self.scenes)) for d in draws])

    def samples(self, values, scenes, kind="median"):
        values = np.asarray(values, float)
        codes = np.array([self.lookup[s] for s in scenes], int)
        good = np.isfinite(values)
        v, codes = values[good], codes[good]
        if not len(v):
            return np.nan, np.full(len(self.weights), np.nan)
        if kind == "mean":
            n = np.bincount(codes, minlength=len(self.scenes))
            sums = np.bincount(codes, weights=v, minlength=len(self.scenes))
            den = self.weights @ n
            with np.errstate(divide="ignore", invalid="ignore"):
                return float(v.mean()), (self.weights @ sums) / den
        assert kind == "median", kind
        order = np.argsort(v)
        v, codes = v[order], codes[order]
        result = []
        for weights in np.array_split(self.weights, max(1, (len(self.weights) + 31) // 32)):
            counts = np.cumsum(weights[:, codes], axis=1)
            total = counts[:, -1]
            left, right = (total - 1) // 2, total // 2
            a = np.argmax(counts > left[:, None], axis=1)
            b = np.argmax(counts > right[:, None], axis=1)
            result.extend(np.where(total > 0, (v[a] + v[b]) / 2, np.nan))
        return float(np.median(v)), np.array(result)


def interval(point, samples):
    samples = np.asarray(samples, float)
    good = samples[np.isfinite(samples)]
    low, high = np.percentile(good, [2.5, 97.5]) if len(good) else (np.nan, np.nan)
    return dict(value=float(point), low=float(low), high=float(high), finite_boot=int(len(good)))


def cell(stat, percent=False, signed=False):
    if not np.isfinite(stat["value"]):
        return "NA"
    factor, digits = (100, 1) if percent else (1, 3)
    spec = f"{'+' if signed else ''}.{digits}f"
    values = [format(factor * stat[k], spec) for k in ("value", "low", "high")]
    return f"{values[0]} [{values[1]}, {values[2]}]" + ("%" if percent else "")


def object_samples(rows, bootstrap):
    scenes = [r["scene"] for r in rows]
    err = np.array([r["err"] for r in rows], float)
    radial = np.array([r["radial"] for r in rows], float)
    tangent = np.array([r["lateral"] for r in rows], float)
    columns = {"lifted": (np.isfinite(err).astype(float), "mean"), "median_error": (err, "median"),
               "radial_bias": (radial, "median"), "abs_radial": (np.abs(radial), "median"),
               "abs_tangential": (np.abs(tangent), "median")}
    columns.update({f"R@{t}": (np.array([r[f"hit@{t}"] for r in rows], float), "mean")
                    for t in ("0.5", "1", "2", "4")})
    out = {name: bootstrap.samples(v, scenes, kind) for name, (v, kind) in columns.items()}
    numerator, nb = bootstrap.samples(radial ** 2, scenes, "mean")
    denominator, db = bootstrap.samples(radial ** 2 + tangent ** 2, scenes, "mean")
    with np.errstate(divide="ignore", invalid="ignore"):
        out["radial_squared_share"] = (numerator / denominator if denominator > 0 else np.nan, nb / db)
    return out


def object_summary(rows, bootstrap):
    return {k: interval(*v) for k, v in object_samples(rows, bootstrap).items()}


def object_difference(a, b, bootstrap):
    assert [(r["clip"], r["ann_token"]) for r in a] == [(r["clip"], r["ann_token"]) for r in b]
    sa, sb = object_samples(a, bootstrap), object_samples(b, bootstrap)
    # A method losing a difficult object must not improve its paired error by dropping that object.
    both = [np.isfinite(x["err"]) and np.isfinite(y["err"]) for x, y in zip(a, b)]
    if any(np.isfinite(x["err"]) != np.isfinite(y["err"]) for x, y in zip(a, b)):
        ca = object_samples([r for r, keep in zip(a, both) if keep], bootstrap)
        cb = object_samples([r for r, keep in zip(b, both) if keep], bootstrap)
        for key in ("median_error", "radial_bias", "abs_radial", "abs_tangential", "radial_squared_share"):
            sa[key], sb[key] = ca[key], cb[key]
    return {k: interval(sa[k][0] - sb[k][0], sa[k][1] - sb[k][1]) for k in sa}
