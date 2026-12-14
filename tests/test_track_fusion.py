"""Checks of the track fusion in geometry/track_fusion.py on synthetic tracks. No dataset or GPU needed.
A front camera on a car driving along x observes an object; range noise is much larger than bearing noise.
Usage: python tests/test_track_fusion.py   (or pytest tests/test_track_fusion.py)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geometry"))
from track_fusion import (clip_scale_scene, debias, fit_sigma, kalman, last_k, polar_cov, sigma,  # noqa: E402
                          static_bound, static_median, theil_sen_speed, to_ego)

RADIAL, LATERAL = (0.3, 0.08), (0.05, 0.005)  # 0.3 m + 8% of range along the ray, centimetres across it
T = np.arange(17) * 0.5                       # 8 s of keyframes at 2 Hz
EGO = np.stack([10.0 * T, np.zeros_like(T)], 1)


def observe(truth, rng):
    """Polar noise about the true position: along and across the ray from the camera."""
    d = truth - EGO
    r = np.linalg.norm(d, axis=1)
    u = d / r[:, None]
    v = np.stack([-u[:, 1], u[:, 0]], 1)
    nr = rng.normal(size=len(T)) * np.array([sigma(x, RADIAL) for x in r])
    nl = rng.normal(size=len(T)) * np.array([sigma(x, LATERAL) for x in r])
    return truth + nr[:, None] * u + nl[:, None] * v


def monte_carlo(truth, runs=400, **kw):
    rng = np.random.default_rng(0)
    single, filtered, smoothed = [], [], []
    for _ in range(runs):
        z = observe(truth, rng)
        f, s, _, _ = kalman(T, z, EGO, RADIAL, LATERAL, **kw)
        single.append(np.sum((z - truth) ** 2, 1))
        filtered.append(np.sum((f - truth) ** 2, 1))
        smoothed.append(np.sum((s - truth) ** 2, 1))
    return (np.sqrt(np.mean(x, 0)) for x in (single, filtered, smoothed))


def test_static_object_approaches_the_triangulation_bound():
    truth = np.tile([90.0, 12.0], (len(T), 1))  # 90 m ahead at first, 10 m when the car is 80 m on
    single, filtered, smoothed = monte_carlo(truth, q=1e-6, v0=0.01)
    bound = np.sqrt(np.trace(static_bound(truth[0], EGO, RADIAL, LATERAL)))
    assert filtered[-1] < 0.5 * single[-1]
    assert abs(filtered[-1] / bound - 1) < 0.25, (filtered[-1], bound)
    # smoothing gives early frames the later views: every frame approaches the bound of the whole track
    assert smoothed[0] < 0.2 * single[0] and abs(smoothed[0] / bound - 1) < 0.25
    # more views, less error: the causal error falls along the track
    assert filtered[4] < filtered[1] and filtered[-1] < filtered[4]


def test_constant_velocity_object_approaches_its_bound():
    truth = np.array([60.0, 6.0]) + np.outer(T, [7.0, 0.5])  # a car ahead, 3 m/s slower than the ego
    single, filtered, _ = monte_carlo(truth, q=1e-6, v0=1e3)
    # bound: weighted least squares for position and velocity at the last frame (z_k = p + v (t_k - t_n))
    info = np.zeros((4, 4))
    for k in range(len(T)):
        H = np.hstack([np.eye(2), (T[k] - T[-1]) * np.eye(2)])
        R = polar_cov(truth[k], EGO[k], np.linalg.norm(truth[k] - EGO[k]), RADIAL, LATERAL)
        info += H.T @ np.linalg.inv(R) @ H
    bound = np.sqrt(np.trace(np.linalg.inv(info)[:2, :2]))
    assert filtered[-1] < 0.6 * single[-1]
    assert abs(filtered[-1] / bound - 1) < 0.25, (filtered[-1], bound)


def test_bias_state_separates_a_persistent_range_error_by_triangulation():
    # every range of the track is 20% short plus white noise. Bearings alone already undo much of it (the
    # bearing changes from 7.6 to 50 degrees); the bias state, which expects the error to persist, does better
    truth = np.tile([90.0, 12.0], (len(T), 1))
    rng = np.random.default_rng(3)
    plain, with_bias, single = [], [], []
    for _ in range(200):
        z = EGO + 0.8 * (observe(truth, rng) - EGO)
        plain.append(np.linalg.norm(kalman(T, z, EGO, RADIAL, LATERAL, q=1e-6, v0=0.01)[0][-1] - truth[-1]))
        f = kalman(T, z, EGO, RADIAL, LATERAL, q=1e-6, v0=0.01, bias=(0.0, 0.3, 0.0))[0]
        with_bias.append(np.linalg.norm(f[-1] - truth[-1]))
        single.append(np.linalg.norm(z[-1] - truth[-1]))
    assert np.median(with_bias) < 0.5 * np.median(plain) and np.median(plain) < np.median(single)
    # a static object straight ahead: no bearing change, but the range shrinks, which separates a
    # multiplicative bias from the position
    ahead = np.tile([100.0, 0.0], (len(T), 1))
    z = EGO + 0.8 * (ahead - EGO)
    f = kalman(T, z, EGO, RADIAL, LATERAL, q=1e-6, v0=0.01, bias=(0.0, 0.3, 0.0))[0]
    assert np.linalg.norm(f[-1] - ahead[-1]) < 0.5 * np.linalg.norm(z[-1] - ahead[-1])
    # a lead car at a constant distance: nothing separates bias and position, so the estimate stays put
    lead = np.stack([EGO[:, 0] + 40.0, np.zeros(len(T))], 1)
    z = EGO + 0.8 * (lead - EGO)
    f = kalman(T, z, EGO, RADIAL, LATERAL, q=1.0, v0=20.0, bias=(0.0, 0.3, 0.0))[0]
    assert np.allclose(f[-1], z[-1], atol=0.5)


def test_clip_scale_shared_by_the_objects_of_a_clip():
    # six static objects tracked through 12 accurate clips; then one clip scales every range by 1.3. The
    # tracks' predictions agree on the factor, so the correction from the other objects undoes it.
    objects = np.array([[60, 8], [70, -6], [80, 15], [55, -12], [90, 3], [75, -20.0]])
    factors = np.ones(len(T))
    factors[12] = 1.3
    tracks = {}
    for i, truth in enumerate(objects):
        z = EGO + (truth - EGO) * factors[:, None]
        kw = dict(radial=(0.0, 0.16), lateral=LATERAL, q=1e-4, gate=np.inf, v0=0.5)
        tracks[i] = (T, z, EGO, [f"clip{k}" for k in range(len(T))], kw)
    out = clip_scale_scene(tracks, sigma_c=0.3)
    for i, truth in enumerate(objects):
        raw = np.linalg.norm(tracks[i][1][12] - truth)
        assert np.linalg.norm(out[i][2][12] - truth) < 0.1 * raw         # corrected centre of that clip
        assert np.linalg.norm(out[i][0][12] - truth) < 0.1 * raw         # and the causal estimate
        assert np.allclose(out[i][2][:12], tracks[i][1][:12], atol=1e-6)  # accurate clips stay as they were
    # one object alone: nothing else to estimate its clip's scale from, so the result is the plain filter
    f = clip_scale_scene({0: tracks[0]}, sigma_c=0.3)[0][0]
    assert np.allclose(f, kalman(T, tracks[0][1], EGO, smooth=False, **tracks[0][4])[0])


def test_debias_scales_the_range():
    assert np.allclose(debias(np.array([[12.0, 1.0]]), np.array([[2.0, 1.0]]), [0.25]), [[10.0, 1.0]])


def test_gate_keeps_an_outlier_from_dragging_the_track():
    truth = np.tile([90.0, 12.0], (len(T), 1))
    rng = np.random.default_rng(1)
    worse = []
    for _ in range(100):
        z = observe(truth, rng)
        z[10] = EGO[10] + 3 * (truth[10] - EGO[10])  # background depth: three times the true range
        errs = [np.linalg.norm(kalman(T, z, EGO, RADIAL, LATERAL, q=0.01, gate=g, v0=1.0)[0][10] - truth[10])
                for g in (9.0, np.inf)]
        worse.append(errs[1] - errs[0])
    assert np.mean(worse) > 1.0


def test_restart_after_consecutive_outliers():
    # the track jumps for good (an association error): the filter restarts there instead of averaging
    z = np.vstack([np.tile([40.0, 5.0], (8, 1)), np.tile([60.0, -5.0], (9, 1))])
    f, s, gated, _ = kalman(T, z, EGO, RADIAL, LATERAL, q=0.01, gate=9.0, v0=1.0)
    assert gated[8] and np.allclose(f[9], [60, -5]) and np.allclose(f[-1], [60, -5], atol=0.1)
    assert np.allclose(s[:8], [40, 5], atol=0.1)  # smoothing does not cross the restart
    assert np.linalg.norm(s[8] - [60, -5]) < np.linalg.norm(s[8] - [40, 5])  # the gated frame joins the new segment


def test_tiny_noise_reproduces_the_measurements():
    z = np.array([50.0, 3.0]) + np.outer(T, [5.0, -1.0])
    f, s, _, _ = kalman(T, z, EGO, (0, 0), (0, 0), q=1.0, v0=5.0)
    assert np.allclose(f, z, atol=0.06) and np.allclose(s, z, atol=0.06)


def test_baselines():
    z = np.array([[0, 0], [1, 1], [2, 2], [3, 3.0]])
    assert np.allclose(last_k(z, 1), z) and np.allclose(last_k(z, 2)[1:], z[1:] - 0.5)
    t = np.arange(6.0)
    still = np.array([[10, 0], [10.2, 0], [9.9, 0], [30, 0], [10.1, 0], [10, 0.1]])
    assert theil_sen_speed(t, still) < 0.2  # one outlier does not make it move
    moving = np.stack([10 + 2 * t, np.zeros(6)], 1)
    assert abs(theil_sen_speed(t, moving) - 2) < 1e-9
    out = static_median(t, still, v_static=0.5)
    assert np.allclose(out[:2], still[:2]) and np.allclose(out[5], [10.05, 0])  # the median of all six
    assert np.allclose(static_median(t, moving, v_static=0.5), moving)


def test_fit_sigma_recovers_the_noise_model():
    rng = np.random.default_rng(2)
    r = rng.uniform(5, 50, 20000)
    e = rng.normal(size=r.size) * np.hypot(0.5, 0.1 * r)
    a, b = fit_sigma(r, e)
    assert abs(a - 0.5) < 0.15 and abs(b - 0.1) < 0.01


def test_to_ego_inverts_the_pose():
    c, s = np.cos(0.7), np.sin(0.7)
    pose = np.array([[c, -s, 0, 400.0], [s, c, 0, 1200.0], [0, 0, 1, 0.5], [0, 0, 0, 1]])
    p = np.array([12.0, -3.0, 1.1])
    g = pose[:3, :3] @ p + pose[:3, 3]
    assert np.allclose(to_ego(pose, g[:2], g[2]), p)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
