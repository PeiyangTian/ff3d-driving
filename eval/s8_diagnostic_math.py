"""E5 diagnostic arithmetic; no dataset access, fitting or filter tuning on val."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from track_fusion import kalman_steps, per_source, polar_cov, rts  # noqa: E402
from track_stats import bootstrap_values, interval  # noqa: E402


def replay(t, z, camera, p, sources, smooth=True):
    """Observe pre-gate innovations from the original generator; do not modify its update."""
    z, camera = np.asarray(z, float), np.asarray(camera, float)
    radial = per_source(p["radial"], sources)
    steps = kalman_steps(t, camera, radial, p["lateral"], p["q"], p["gate"], p["v0"])
    pending = next(steps)
    nis, signed, high, reset = (np.full(len(z), np.nan) for _ in range(4))
    misses = 0
    result = None
    for k, measured in enumerate(z):
        if pending is not None:
            x, covariance = pending
            noise = polar_cov(measured, camera[k], np.linalg.norm(x[:2] - camera[k]), radial[k], p["lateral"])
            innovation = measured - x[:2]
            total = covariance[:2, :2] + noise
            nis[k] = innovation @ np.linalg.solve(total, innovation)
            u = measured - camera[k]
            u = u / np.linalg.norm(u)
            signed[k] = innovation @ u / np.sqrt(u @ total @ u)
            high[k] = float(nis[k] > p["gate"])
            misses = misses + 1 if high[k] else 0
            reset[k] = float(misses >= 2)
            if reset[k]:
                misses = 0
        try:
            pending = steps.send(measured)
        except StopIteration as stop:
            result = stop.value
    assert result is not None
    xf, pf, xp, pp, transitions, gated, cut = result
    xs = rts(xf, pf, xp, pp, transitions, cut)[:, :2] if smooth else None
    return dict(kf=xf[:, :2], kfs=xs, nis=nis, innovation_radial=signed, above_gate=high,
                restart=reset, inflated=gated)


def static_information(z, camera, p, sources):
    """Known-stationary position, independent Gaussian measurements; causal and all-view WLS."""
    radial = per_source(p["radial"], sources)
    information, rhs = np.zeros((2, 2)), np.zeros(2)
    estimates = []
    for k, measured in enumerate(z):
        noise = polar_cov(measured, camera[k], np.linalg.norm(measured - camera[k]), radial[k], p["lateral"])
        precision = np.linalg.inv(noise)
        information += precision
        rhs += precision @ measured
        estimates.append(np.linalg.solve(information, rhs))
    return np.asarray(estimates), np.repeat(estimates[-1][None], len(estimates), axis=0)


def ci_values(values):
    """One point estimate followed by bootstrap replicates."""
    return dict(value=float(values[0]), ci=list(interval(values[1:])))


def metric(values, scenes, draws, median=False):
    values, scenes = np.asarray(values, float), np.asarray(scenes, int)
    finite = np.isfinite(values)
    # Error medians exclude missing measurements; recall vectors already contain their misses.
    value = np.median(values[finite]) if median and finite.any() else (
        np.mean(values) if len(values) and not median else np.nan)
    samples = bootstrap_values(values, scenes, draws, median=median)
    return dict(value=float(value), ci=list(interval(samples)))


def paired(x, y, scenes, draws, median=False):
    x, y, scenes = np.asarray(x, float), np.asarray(y, float), np.asarray(scenes, int)
    keep = np.isfinite(x) & np.isfinite(y)
    x, y, scenes = x[keep], y[keep], scenes[keep]
    stat = np.median if median else np.mean
    point = stat(x) - stat(y) if len(x) else np.nan
    samples = bootstrap_values(x, scenes, draws, median=median) - bootstrap_values(y, scenes, draws, median=median)
    return dict(value=float(point), ci=list(interval(samples)))


def moment_bootstrap(matrix, draws, function):
    weights = np.vstack([np.ones(matrix.shape[0]), draws])
    values = function(weights @ matrix)
    return {name: ci_values(array) for name, array in values.items()}


def variance_split(values, tracks, scenes, draws, minimum=3):
    values, tracks, scenes = np.asarray(values, float), np.asarray(tracks), np.asarray(scenes, int)
    keep = np.isfinite(values)
    values, tracks, scenes = values[keep], tracks[keep], scenes[keep]
    _, ids, counts = np.unique(tracks, return_inverse=True, return_counts=True)
    keep = counts[ids] >= minimum
    values, tracks, scenes = values[keep], tracks[keep], scenes[keep]
    _, ids, counts = np.unique(tracks, return_inverse=True, return_counts=True)
    sums = np.bincount(ids, weights=values)
    means = sums / counts if len(counts) else np.array([])
    track_scene = np.array([scenes[np.flatnonzero(ids == k)[0]] for k in range(len(counts))], int)
    matrix = np.zeros((draws.shape[1], 6))
    for j, weights in ((0, np.ones(len(values))), (2, values), (3, values ** 2)):
        matrix[:, j] = np.bincount(scenes, weights=weights, minlength=len(matrix))
    for j, weights in ((1, np.ones(len(counts))), (4, counts * means ** 2), (5, counts ** 2)):
        matrix[:, j] = np.bincount(track_scene, weights=weights, minlength=len(matrix))

    def calculate(a):
        n, k, total, squares, track_squares, n2 = a.T
        with np.errstate(divide="ignore", invalid="ignore"):
            mean = total / n
            between = np.maximum(track_squares / n - mean ** 2, 0)
            within = np.maximum((squares - track_squares) / n, 0)
            ms_within = (squares - track_squares) / (n - k)
            ms_between = (track_squares - total ** 2 / n) / (k - 1)
            n0 = (n - n2 / n) / (k - 1)
            tau = np.maximum((ms_between - ms_within) / n0, 0)
            return dict(mean_bias=mean, total_variance=between + within, between_variance=between,
                        within_variance=within, between_fraction=between / (between + within),
                        persistent_mse_fraction=(mean ** 2 + between) / (squares / n),
                        random_intercept_variance=tau, frame_variance=ms_within,
                        random_intercept_fraction=tau / (tau + ms_within))
    return dict(n=int(len(values)), tracks=int(len(counts)), scenes=int(len(np.unique(scenes))),
                **moment_bootstrap(matrix, draws, calculate))


def correlation(x, y, scenes, draws):
    x, y, scenes = np.asarray(x, float), np.asarray(y, float), np.asarray(scenes, int)
    keep = np.isfinite(x) & np.isfinite(y)
    x, y, scenes = x[keep], y[keep], scenes[keep]
    matrix = np.stack([np.bincount(scenes, weights=v, minlength=draws.shape[1])
                       for v in (np.ones(len(x)), x, y, x ** 2, y ** 2, x * y)], axis=1)

    def calculate(a):
        n, sx, sy, xx, yy, xy = a.T
        with np.errstate(divide="ignore", invalid="ignore"):
            rho = (n * xy - sx * sy) / np.sqrt(np.maximum((n * xx - sx ** 2) * (n * yy - sy ** 2), 0))
        return dict(rho=rho)
    return dict(n_pairs=int(len(x)), **moment_bootstrap(matrix, draws, calculate))


def compression(range_m, residual, scenes, draws):
    """OLS diagnostic fit, to be called on traincal only by the experiment driver."""
    x, y, scenes = np.asarray(range_m, float), np.asarray(residual, float), np.asarray(scenes, int)
    keep = np.isfinite(x) & np.isfinite(y)
    x, y, scenes = x[keep], y[keep], scenes[keep]
    matrix = np.stack([np.bincount(scenes, weights=v, minlength=draws.shape[1])
                       for v in (np.ones(len(x)), x, x ** 2, y, x * y)], axis=1)

    def calculate(a):
        n, sx, xx, sy, xy = a.T
        with np.errstate(divide="ignore", invalid="ignore"):
            slope = (n * xy - sx * sy) / (n * xx - sx ** 2)
            intercept = (sy - slope * sx) / n
        return dict(intercept_m=intercept, slope=slope)
    return dict(n=int(len(x)), **moment_bootstrap(matrix, draws, calculate))
