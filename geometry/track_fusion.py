"""Fuse per-object 3D centres along tracks (experiment E5).

Every reference frame lifts each object once, in that frame's ego frame. The dataset's ego poses take each
reference ego frame to the global frame (an assumption: the same odometry the ego-motion scale already uses),
where the centres of one object over time form a track. The bearing to an object comes from the mask and the
calibrated camera and is accurate; its range comes from the reconstruction and is noisy, more so far away.
A constant-velocity Kalman filter per track with its measurement covariance built in the camera's polar
frame (radial and lateral standard deviations that grow with range) therefore approaches triangulation for
a static object seen from a moving car. A gate down-weights gross outliers.

On mini the range error of a model turned out to persist along a track (lag-one correlation about 0.7 for
VGGT), so averaging alone cannot remove it. The `kfb` variant adds that persistent part to the state: a
relative range bias per track with a prior from training residuals, which only a change of viewing direction
can separate from the position.

Methods, each written as a new lifted run <model>/<scale>+<method> holding the same objects as the input run:
  kf      causal: the filtered estimate uses this frame and earlier ones only (the fair online number)
  kfs     offline: Rauch-Tung-Striebel smoothing over the whole track
  debias  single frame, range divided by 1 + b0 (the median relative range error of the class and scale
          source on training scenes): a calibration without fusion, the reference for kfb
  kfb     causal, debiased centres and a persistent relative range bias in the state (extended Kalman filter)
  kfbs    offline: kfb smoothed
  clipscale  single frame after a causal range correction shared by the objects of the clip, estimated from
          the other objects' track predictions (earlier frames only), as the per-clip scale error is shared
  kfc     causal: Kalman filter on the clipscale centres;  kfcs  offline: kfc smoothed
  lastk   mean of the last k centres in the global frame (k per class)
  median  per-axis median of all centres so far for tracks whose measured speed (Theil-Sen over the centres
          so far, no ground truth) is below a threshold; the single-frame centre otherwise
The measurement is the centre key chosen with --keys (default center_prior; any object key that holds
[x, y, z], such as the centre estimators of stream S2); each key is fitted and fused on its own and keeps
its name, so single frame and fused are compared on the same key. Keys not fitted are copied unchanged and
are not listed in the file's `fusion.keys`. Global z stays that of the current measurement before the full
inverse ego pose is applied (ego z can change under pitch/roll; scoring uses ego x/y only). Objects carry
`track`, `n_obs` (observations so far, this one included) and `track_len`.

Tracks: a map {clip_id: {track_id: global track id}} in JSON. `--tracks oracle` derives it from the oracle
masks' ground-truth boxes (instance token), which isolates fusion from association errors. A tracker's map
in the same form plugs in with `--tracks <name>=<path>` and adds -<name> to the output run names. Objects
missing from the map form one-observation tracks.

Noise parameters are fitted per run, key and class on training scenes only (`fit` refuses val scenes):
radial / lateral standard deviation against range from single-frame residuals (robust spread about zero in
range bins, sigma^2 = a^2 + (b r)^2, per scale source when a clip-wise source such as ego_or_ground has
enough samples), then process noise and gate, k and the speed threshold by grid search on the error of the
causal estimate on the same training tracks (mean error capped at 4 m). For kfb: b0, the spread of per-track
median biases after debiasing (prior of the bias state), the within-track radial spread, then process noise,
bias random walk and gate by grid search. For kfc: the prior of the clip correction, one for all classes.
Usage:
  python geometry/track_fusion.py fit <mask_source> <model>/<scale> --split traincal|train|mini_train [--params P]
         [--keys center_prior ...]
  python geometry/track_fusion.py run <mask_source> <model>/<scale> [--params P] [--tracks oracle|name=path]
  (run fuses the keys the parameter file holds)
P defaults to outputs/track_params/<mask_source>/<model>/<scale>.json of the current output set. Outputs go to
the current output set; --source-root <folder of another output set> reads the input runs from there."""
import argparse
from collections import defaultdict
import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval"]

METHODS = ("kf", "kfs", "debias", "kfb", "kfbs", "clipscale", "kfc", "kfcs", "lastk", "median")
CLIP_METHODS = ("clipscale", "kfc", "kfcs")
V0 = {"car": 5.0, "pedestrian": 1.5}  # m/s: prior spread of the unknown initial velocity, not fitted
SIGMA_FLOOR = 0.05                    # m: keeps a perfect fit from producing a singular covariance
REINIT = 2                            # this many gated measurements in a row restart the track there
Q_GRID = (0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0)   # white-noise acceleration density (m^2 / s^3)
GATE_GRID = (4.0, 9.0, 16.0, 36.0, np.inf)        # squared Mahalanobis distance beyond which R is inflated
QB_GRID = (0.0, 0.001, 0.003, 0.01, 0.03)       # random-walk density of the relative range bias (1 / s)
SC_GRID = (0.02, 0.05, 0.1, 0.2, 0.4)            # prior standard deviation of a clip's log range correction
K_GRID = (1, 2, 3, 4, 6, 8)
V_GRID = (0.25, 0.5, 1.0, 2.0, 4.0)               # m/s
CAP = 4.0                                         # m: errors are capped in the fitting objective
MIN_SOURCE = 50                                   # residuals needed for a scale source of its own
MIN_TRACK = 3                                     # observations for a track's own median bias
TRAIN_SPLITS = ("train", "traincal", "mini_train")
SOURCE_ROOT = None  # output set folder holding the input lifted runs (--source-root); None: the current set


def source_root():
    from nuscenes_io import OUT
    return SOURCE_ROOT or OUT


# ---- filters (no dataset access; tests/test_track_fusion.py) -------------------------------------------

def sigma(r, coef):
    """Standard deviation sqrt(a^2 + (b r)^2) at range r."""
    return max(float(np.hypot(coef[0], coef[1] * r)), SIGMA_FLOOR)


def polar_cov(z, sensor, r, radial, lateral):
    """2x2 covariance of a centre z seen from `sensor`: `radial` along the ray, `lateral` across it, both
    evaluated at range r. The ray direction comes from the measurement itself, whose bearing is accurate."""
    d = np.asarray(z, float) - np.asarray(sensor, float)
    u = d / max(np.linalg.norm(d), 1e-6)
    v = np.array([-u[1], u[0]])
    return sigma(r, radial) ** 2 * np.outer(u, u) + sigma(r, lateral) ** 2 * np.outer(v, v)


def cv_model(dt, q, qb=None):
    """Transition and process noise of constant velocity (white acceleration of density q); with qb, a fifth
    state, the relative range bias, follows a random walk of density qb."""
    n = 4 if qb is None else 5
    F = np.eye(n)
    F[0, 2] = F[1, 3] = dt
    Q = np.zeros((n, n))
    Q[:4, :4] = q * np.array([[dt ** 3 / 3, 0, dt ** 2 / 2, 0], [0, dt ** 3 / 3, 0, dt ** 2 / 2],
                              [dt ** 2 / 2, 0, dt, 0], [0, dt ** 2 / 2, 0, dt]])
    if qb is not None:
        Q[4, 4] = qb * dt
    return F, Q


def kalman_steps(t, sensor, radial, lateral, q, gate=np.inf, v0=5.0, bias=None):
    """The filter of `kalman` one measurement at a time, so that several tracks can advance together: a
    generator that yields the prediction (x, P) for measurement k (None for the first) and receives z_k.
    Its return value holds what smoothing needs."""
    t, sensor = np.asarray(t, float), np.asarray(sensor, float)
    n, dim = len(t), 4 if bias is None else 5
    radial = [radial] * n if np.ndim(radial) == 1 else radial
    lateral = [lateral] * n if np.ndim(lateral) == 1 else lateral
    xs_f, Ps_f = np.zeros((n, dim)), np.zeros((n, dim, dim))
    xs_p, Ps_p, Fs = np.zeros((n, dim)), np.zeros((n, dim, dim)), [None] * n
    gated, cut = np.zeros(n, bool), np.zeros(n, bool)  # cut[k]: no smoothing link between k - 1 and k
    misses = 0

    def init(k, z):
        x, P = np.zeros(dim), np.zeros((dim, dim))
        R = polar_cov(z, sensor[k], np.linalg.norm(z - sensor[k]), radial[k], lateral[k])
        P[2, 2] = P[3, 3] = v0 ** 2
        if bias is None:
            x[:2], P[:2, :2] = z, R
            return x, P
        b0, sb0, _ = bias
        d = (z - sensor[k]) / (1 + b0)  # p - c undoing the expected bias
        x[:2], x[4] = sensor[k] + d, b0
        P[:2, :2] = R / (1 + b0) ** 2 + np.outer(d, d) * sb0 ** 2 / (1 + b0) ** 2
        P[:2, 4] = P[4, :2] = -d * sb0 ** 2 / (1 + b0)
        P[4, 4] = sb0 ** 2
        return x, P

    z = np.asarray((yield None), float)
    x, P = init(0, z)
    xs_f[0], Ps_f[0] = x, P
    for k in range(1, n):
        F, Q = cv_model(max(t[k] - t[k - 1], 0.0), q, None if bias is None else bias[2])
        x, P = F @ x, F @ P @ F.T + Q
        xs_p[k], Ps_p[k], Fs[k] = x, P, F
        z = np.asarray((yield x, P), float)
        H = np.zeros((2, dim))
        if bias is None:
            H[:, :2] = np.eye(2)
            h = x[:2]
        else:
            H[:, :2], H[:, 4] = (1 + x[4]) * np.eye(2), x[:2] - sensor[k]
            h = sensor[k] + (1 + x[4]) * (x[:2] - sensor[k])
        R = polar_cov(z, sensor[k], np.linalg.norm(x[:2] - sensor[k]), radial[k], lateral[k])
        y = z - h
        S = H @ P @ H.T + R
        d2 = float(y @ np.linalg.solve(S, y))
        if d2 > gate:
            misses += 1
            if misses >= REINIT:
                cut[k - REINIT + 1] = True
                misses = 0
                x, P = init(k, z)
                xs_f[k], Ps_f[k] = x, P
                continue
            gated[k] = True
            R = R * d2 / gate
            S = H @ P @ H.T + R
        else:
            misses = 0
        K = np.linalg.solve(S, H @ P).T  # P H^T S^-1 (P and S symmetric)
        x = x + K @ y
        IKH = np.eye(dim) - K @ H
        P = IKH @ P @ IKH.T + K @ R @ K.T  # Joseph form
        xs_f[k], Ps_f[k] = x, P
    return xs_f, Ps_f, xs_p, Ps_p, Fs, gated, cut


def finish(steps, z):
    """Send the last measurement to a kalman_steps generator and return its result."""
    try:
        steps.send(z)
    except StopIteration as stop:
        return stop.value
    raise RuntimeError("the track has more measurements than times")


def rts(xs_f, Ps_f, xs_p, Ps_p, Fs, cut):
    """Rauch-Tung-Striebel smoothing of stored filter output; no link across a restart."""
    xs_s, Ps_s = xs_f.copy(), Ps_f.copy()
    for k in range(len(xs_f) - 2, -1, -1):
        if cut[k + 1]:
            continue
        C = Ps_f[k] @ Fs[k + 1].T @ np.linalg.inv(Ps_p[k + 1])
        xs_s[k] = xs_f[k] + C @ (xs_s[k + 1] - xs_p[k + 1])
        Ps_s[k] = Ps_f[k] + C @ (Ps_s[k + 1] - Ps_p[k + 1]) @ C.T
    return xs_s


def kalman(t, z, sensor, radial, lateral, q, gate=np.inf, v0=5.0, smooth=True, bias=None):
    """Constant-velocity Kalman filter in the ground plane, and RTS smoothing.
    t (n,) seconds, z (n, 2) measured centres, sensor (n, 2) camera positions, all in one world frame.
    `radial` / `lateral` are (a, b) per measurement or one pair for all. A measurement whose squared
    Mahalanobis innovation d2 exceeds `gate` has its covariance inflated by d2 / gate, which caps its pull
    near the gate; REINIT such measurements in a row restart the track at the latest one (the earlier
    estimate was the outlier). Smoothing does not link the old segment with the measurements of the run
    that caused the restart, which belong to the new one.
    bias=(b0, sb0, qb) adds a persistent relative range error b to the state (an extended Kalman filter):
    z = c + (1 + b)(p - c) + noise, with c the camera, prior b ~ N(b0, sb0^2) and a random walk of density
    qb. Range errors that persist along a track then do not average out as if they were independent; the
    position along the ray is pinned down only as the viewing direction changes (triangulation).
    Returns filtered (n, 2), smoothed (n, 2) or None, gated (n,) bool, filtered speed (n,)."""
    z = np.asarray(z, float)
    steps = kalman_steps(t, sensor, radial, lateral, q, gate, v0, bias)
    next(steps)
    for k in range(len(z) - 1):
        steps.send(z[k])
    xs_f, Ps_f, xs_p, Ps_p, Fs, gated, cut = finish(steps, z[-1])
    speed = np.hypot(xs_f[:, 2], xs_f[:, 3])
    smoothed = rts(xs_f, Ps_f, xs_p, Ps_p, Fs, cut)[:, :2] if smooth else None
    return xs_f[:, :2], smoothed, gated, speed


def clip_scale_scene(tracks, sigma_c, min_prev=2, clip_log=0.4):
    """Causal per-clip range correction shared by the objects of a clip, then a Kalman filter per track.
    `tracks` maps a track id to (t, z, sensor, clip ids, filter keyword arguments) for one scene. Clips are
    visited in time order. For each object whose track has at least `min_prev` earlier measurements, the
    predicted range along its measured ray over the measured range gives a log ratio with a variance from the
    prediction and the measurement noise. The clip's correction is their weighted mean (each log ratio
    clipped to +-clip_log), shrunk toward 0 by a prior of standard deviation `sigma_c`, leaving the object
    itself out; its centre is moved along the ray by that factor before its own update.
    Returns {track id: (filtered (n, 2), smoothed (n, 2), corrected measurements (n, 2))}."""
    steps, pending, corrected, results = {}, {}, {}, {}
    events = sorted((t, cid, tid, k) for tid, (ts, _, _, cids, _) in tracks.items()
                    for k, (t, cid) in enumerate(zip(ts, cids)))
    by_clip = {}
    for t, cid, tid, k in events:
        by_clip.setdefault((t, cid), []).append((tid, k))
    for tid, (ts, z, sensor, _, kw) in tracks.items():
        steps[tid] = kalman_steps(ts, sensor, **kw)
        pending[tid] = next(steps[tid])
        corrected[tid] = np.array(z, float)
    for members in by_clip.values():
        terms = {}
        for tid, k in members:
            ts, z, sensor, _, kw = tracks[tid]
            if pending[tid] is None or k < min_prev:
                continue
            x, P = pending[tid]
            d = z[k] - sensor[k]
            rho = np.linalg.norm(d)
            u = d / max(rho, 1e-6)
            rho_hat = float((x[:2] - sensor[k]) @ u)
            if rho < 1.0 or rho_hat < 1.0:
                continue
            radial = kw["radial"][k] if np.ndim(kw["radial"]) == 2 else kw["radial"]
            var = float(u @ P[:2, :2] @ u) / rho_hat ** 2 + (sigma(rho, radial) / rho) ** 2
            terms[tid] = (float(np.clip(np.log(rho_hat / rho), -clip_log, clip_log)), 1.0 / var)
        sw = sum(w for _, w in terms.values())
        swl = sum(w * v for v, w in terms.values())
        for tid, k in members:
            v, w = terms.get(tid, (0.0, 0.0))
            log_s = (swl - w * v) / (sw - w + 1.0 / sigma_c ** 2)
            _, z, sensor, _, _ = tracks[tid]
            zc = sensor[k] + np.exp(log_s) * (z[k] - sensor[k])
            corrected[tid][k] = zc
            if k == len(z) - 1:
                xs_f, Ps_f, xs_p, Ps_p, Fs, _, cut = finish(steps[tid], zc)
                results[tid] = (xs_f[:, :2], rts(xs_f, Ps_f, xs_p, Ps_p, Fs, cut)[:, :2], corrected[tid])
            else:
                pending[tid] = steps[tid].send(zc)
    return results


def static_bound(z_true, sensors, radial, lateral):
    """Covariance of the best linear unbiased estimate of a static point from independent polar measurements
    (the information sum); its trace is the expected squared BEV error the filter approaches."""
    info = sum(np.linalg.inv(polar_cov(z_true, s, np.linalg.norm(np.asarray(z_true) - s), radial, lateral))
               for s in np.asarray(sensors, float))
    return np.linalg.inv(info)


def last_k(z, k):
    z = np.asarray(z, float)
    return np.stack([z[max(0, i - k + 1):i + 1].mean(0) for i in range(len(z))])


def theil_sen_speed(t, z):
    """Speed from the per-axis median of pairwise slopes; robust to a minority of outlying centres."""
    i, j = np.triu_indices(len(t), 1)
    dt = t[j] - t[i]
    keep = dt > 1e-3
    if not keep.any():
        return np.inf
    slopes = (z[j] - z[i])[keep] / dt[keep, None]
    return float(np.hypot(*np.median(slopes, 0)))


def static_median(t, z, v_static, min_obs=3):
    """Running per-axis median for tracks that look static so far; the current centre otherwise."""
    t, z = np.asarray(t, float), np.asarray(z, float)
    out = z.copy()
    for i in range(min_obs - 1, len(t)):
        if theil_sen_speed(t[:i + 1], z[:i + 1]) < v_static:
            out[i] = np.median(z[:i + 1], 0)
    return out


def per_source(table, sources):
    return [table.get(s, table["*"]) for s in sources]


def debias(z, sensor, b0):
    """Divide the range from the camera by 1 + b0 (b0: relative range bias per measurement)."""
    b0 = np.asarray(b0, float).reshape(-1, 1)
    return sensor + (z - sensor) / (1 + b0)


def fuse(method, t, z, sensor, p, sources):
    """One method on one track. `p` holds the class parameters (see fit); `sources` the per-measurement
    scale source, which picks its noise and bias when it has a fit of its own."""
    t, z, sensor = np.asarray(t, float), np.asarray(z, float), np.asarray(sensor, float)
    if method == "lastk":
        return last_k(z, p["k"])
    if method == "median":
        return static_median(t, z, p["v_static"])
    if method in ("kf", "kfs"):
        filtered, smoothed, _, _ = kalman(t, z, sensor, per_source(p["radial"], sources), p["lateral"], p["q"],
                                          p["gate"], p["v0"], smooth=method == "kfs")
        return smoothed if method == "kfs" else filtered
    b = p["bias"]
    z = debias(z, sensor, per_source(b["b0"], sources))
    if method == "debias":
        return z
    filtered, smoothed, _, _ = kalman(t, z, sensor, per_source(b["radial"], sources), p["lateral"], b["q"], b["gate"],
                                      p["v0"], smooth=method == "kfbs", bias=(0.0, b["sb0"], b["qb"]))
    return smoothed if method == "kfbs" else filtered


def fit_sigma(r, e, bins=5):
    """(a, b) of sigma(r) = sqrt(a^2 + (b r)^2) from residuals e at ranges r: robust spread about zero
    (1.4826 x median |e|, so a constant bias counts as error, which the filter cannot remove) in range
    quantile bins, then non-negative least squares on sigma^2."""
    from scipy.optimize import nnls
    r, e = np.asarray(r, float), np.asarray(e, float)
    edges = np.quantile(r, np.linspace(0, 1, bins + 1))
    idx = np.clip(np.searchsorted(edges, r, side="right") - 1, 0, bins - 1)
    rows, s2, w = [], [], []
    for b in range(bins):
        sel = idx == b
        if sel.sum() < 5:
            continue
        rows.append([1.0, np.median(r[sel]) ** 2])
        s2.append((1.4826 * np.median(np.abs(e[sel]))) ** 2)
        w.append(np.sqrt(sel.sum()))
    A, y, w = np.array(rows), np.array(s2), np.array(w)
    if not rows:
        return [max(float(1.4826 * np.median(np.abs(e))), SIGMA_FLOOR), 0.0]
    coef = nnls(A * w[:, None], y * w)[0]
    return [float(np.sqrt(coef[0])), float(np.sqrt(coef[1]))]


# ---- dataset side ------------------------------------------------------------------------------------------

def split_scenes(split):
    """Scene names of an official split, or of the traincal clip list in use (FF3D_CLIPS or the set's
    clips.json), which must hold official train scenes only."""
    from nuscenes.utils.splits import create_splits_scenes
    if split == "traincal":
        from nuscenes_io import load_clips
        scenes = {c["scene"] for c in load_clips()}
        assert scenes <= set(create_splits_scenes()["train"]), "traincal must hold official train scenes only"
        return scenes
    return set(create_splits_scenes()[split])


def oracle_track_map(mask_source, run, clips):
    """{clip_id: {track_id: instance token}} from the ground-truth box behind each oracle mask."""
    from nuscenes_io import nusc
    out = {}
    for clip in clips:
        with open(f"{source_root()}/lifted/{mask_source}/{run}/{clip['clip_id']}.json") as fh:
            objects = json.load(fh)["objects"]
        out[clip["clip_id"]] = {str(o["track_id"]): nusc().get("sample_annotation", o["gt_ann_token"])["instance_token"]
                                for o in objects if o.get("gt_ann_token")}
    return out


def center_keys(obj, extra=()):
    return [k for k, v in obj.items() if (k.startswith("center") or k in extra) and isinstance(v, list) and len(v) == 3
            and np.isfinite(v).all()]


def key_tracks(tracks, key):
    """A missing estimator is not a measurement; count history separately for each centre key."""
    return {tid: kept for tid, obs in tracks.items() if (kept := [o for o in obs if key in o["g"]])}


def load_tracks(mask_source, run, clips, track_map, extra_keys=()):
    """Observations grouped by track and sorted by time. Each holds the clip, object index, label, time (s),
    camera position and every centre key in the global frame, and the reference ego pose."""
    from nuscenes_io import frame
    tracks, files = defaultdict(list), {}
    for clip in clips:
        cid = clip["clip_id"]
        with open(f"{source_root()}/lifted/{mask_source}/{run}/{cid}.json") as fh:
            files[cid] = json.load(fh)
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        T = f["T_global_ego"]
        sensor = (T @ f["T_ego_sensor"])[:2, 3]
        ids = track_map.get(cid, {})
        for i, o in enumerate(files[cid]["objects"]):
            tid = ids.get(str(o["track_id"]), f"{cid}#{o['track_id']}")
            tracks[(clip["scene"], tid)].append(dict(
                clip=cid, index=i, label=o["label"], t=f["timestamp"] / 1e6, sensor=sensor, T=T,
                source=files[cid].get("scale_source"), gt=o.get("gt_ann_token"),
                g={k: T[:3, :3] @ np.asarray(o[k], float) + T[:3, 3] for k in center_keys(o, extra_keys)}))
    for obs in tracks.values():
        obs.sort(key=lambda o: o["t"])
    return dict(tracks), files


def to_ego(T, xy, z):
    """Global (x, y) with the current frame's global z back to that reference ego frame."""
    return np.linalg.solve(T, np.r_[xy, z, 1.0])[:3]


def label_of(obs):
    labels = [o["label"] for o in obs]
    return max(set(labels), key=labels.count)


def fused_track(method, obs, key, p):
    t = np.array([o["t"] for o in obs])
    z = np.array([o["g"][key][:2] for o in obs])
    sensor = np.array([o["sensor"] for o in obs])
    return fuse(method, t, z, sensor, p, [o["source"] for o in obs])


def clip_fusion(tracks, key, params_key, sigma_c):
    """clipscale (corrected centres), kfc (causal) and kfcs (offline) for every track whose class has
    parameters, scene by scene: {track: {method: (n, 2)}}."""
    scenes = defaultdict(dict)
    for (scene, tid), obs in tracks.items():
        p = params_key.get(label_of(obs))
        if not p:
            continue
        kw = dict(radial=per_source(p["radial"], [o["source"] for o in obs]), lateral=p["lateral"], q=p["q"],
                  gate=p["gate"], v0=p["v0"])
        scenes[scene][scene, tid] = (np.array([o["t"] for o in obs]), np.array([o["g"][key][:2] for o in obs]),
                                     np.array([o["sensor"] for o in obs]), [o["clip"] for o in obs], kw)
    out = {}
    for members in scenes.values():
        for tid, (f, s, c) in clip_scale_scene(members, sigma_c).items():
            out[tid] = dict(kfc=f, kfcs=s, clipscale=c)
    return out


def default_params_path(mask_source, run):
    from nuscenes_io import OUT
    return f"{OUT}/track_params/{mask_source}/{run}.json"


def fit(mask_source, run, split, path, wanted):
    from gt_filter import scored
    from metrics import radial_lateral
    from nuscenes_io import OUT, frame, ground_truth, load_clips
    assert split in TRAIN_SPLITS, "parameters are fitted on training scenes only"
    scenes = split_scenes(split)
    clips = [c for c in load_clips() if c["scene"] in scenes]
    assert clips, f"no clips of {split} in {OUT}/clips.json"
    tracks, _ = load_tracks(mask_source, run, clips, oracle_track_map(mask_source, run, clips), wanted)
    gt = {}
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        for g in scored(ground_truth(f["token"])):
            gt[g["ann_token"]] = (np.asarray(g["center"][:2]), f["T_ego_sensor"][:2, 3])
    present = {k for obs in tracks.values() for o in obs for k in o["g"]}
    missing = [k for k in wanted if k not in present]
    assert not missing, f"keys {missing} are not in {run}"
    keys = list(wanted)
    labels = sorted({label_of(obs) for obs in tracks.values()})
    commit = subprocess.run(["git", "-C", CODE, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    dirty = subprocess.check_output(["git", "-C", CODE, "status", "--porcelain"], text=True)
    clip_digest = hashlib.sha256(json.dumps(clips, sort_keys=True).encode()).hexdigest()
    params = dict(mask_source=mask_source, run=run, split=split, scenes=sorted(scenes), n_clips=len(clips),
                  commit=commit, dirty=dirty, clip_list_sha256=clip_digest, source_root=source_root(),
                  seed=543, deterministic_fit=True,
                  versions={n: importlib.metadata.version(n) for n in ("numpy", "scipy", "nuscenes-devkit")},
                  grids=dict(q=Q_GRID, gate=[str(g) for g in GATE_GRID], qb=QB_GRID, k=K_GRID, v_static=V_GRID),
                  v0=V0, cap=CAP, keys={})
    for key in keys:
        params["keys"][key] = {}
        for label in labels:
            sel = {tid: obs for tid, obs in key_tracks(tracks, key).items() if label_of(obs) == label}
            res = []  # (range, radial, lateral, source, track)
            for obs in sel.values():
                for o in obs:
                    if o["gt"] not in gt:
                        continue
                    g, cam = gt[o["gt"]]
                    pred = to_ego(o["T"], o["g"][key][:2], o["g"][key][2])[:2]
                    res.append((np.linalg.norm(g - cam), *radial_lateral(pred, g, cam), o["source"], id(obs)))
            if len(res) < 20:
                continue
            r, er, el = (np.array([x[k] for x in res], float) for k in range(3))
            sources = [x[3] for x in res]
            own = [s for s in sorted(set(sources) - {None}) if len(set(sources)) > 1 and sources.count(s) >= MIN_SOURCE]
            masks = {"*": np.ones(len(res), bool), **{s: np.array([x == s for x in sources]) for s in own}}
            p = dict(radial={s: fit_sigma(r[m], er[m]) for s, m in masks.items()}, lateral=fit_sigma(r, el),
                     v0=V0.get(label, 2.0), n_residuals=len(res), n_tracks=len(sel))
            # Persistent part of the range error: a relative bias b0 per source (median of radial error / range),
            # the spread sb0 of the per-track medians around it after debiasing, and the within-track spread.
            rel = er / r
            b0 = {s: float(np.median(rel[m])) for s, m in masks.items()}
            rel_d = (1 + rel) / (1 + np.array([b0.get(s, b0["*"]) for s in sources])) - 1  # after debiasing
            track_med, within = [], np.full(len(res), np.nan)
            groups = defaultdict(list)
            for i, x in enumerate(res):
                groups[x[4]].append(i)
            for idx in map(np.array, groups.values()):
                if len(idx) >= MIN_TRACK:
                    track_med.append(np.median(rel_d[idx]))
                    within[idx] = (rel_d[idx] - track_med[-1]) * r[idx]
            ok = np.isfinite(within)
            sb0 = float(1.4826 * np.median(np.abs(np.array(track_med) - np.median(track_med)))) if track_med else 0.2
            if ok.sum() >= 20:
                within_radial = {s: fit_sigma(r[m & ok], within[m & ok]) if (m & ok).sum() >= 20 else
                                 fit_sigma(r[ok], within[ok]) for s, m in masks.items()}
            else:
                within_radial = p["radial"]
            p["bias"] = dict(b0=b0, sb0=max(sb0, 0.01), n_tracks_for_sb0=len(track_med), radial=within_radial)

            def objective(method, q):
                err = []
                for obs in sel.values():
                    est = fused_track(method, obs, key, q)
                    for o, xy in zip(obs, est):
                        if o["gt"] in gt:
                            e = to_ego(o["T"], xy, o["g"][key][2])[:2] - gt[o["gt"]][0]
                            err.append(min(float(np.hypot(*e)), CAP))
                return float(np.mean(err))

            p["objective_single"] = objective("lastk", dict(p, k=1))
            scores = {(q, g): objective("kf", dict(p, q=q, gate=g)) for q in Q_GRID for g in GATE_GRID}
            (p["q"], p["gate"]), p["objective_kf"] = min(scores.items(), key=lambda kv: kv[1])
            p["grid_kf"] = {f"{q:g}/{g:g}": v for (q, g), v in scores.items()}
            p["objective_debias"] = objective("debias", p)
            b = p["bias"]
            scores = {(q, qb): objective("kfb", dict(p, bias=dict(b, q=q, qb=qb, gate=p["gate"])))
                      for q in Q_GRID for qb in QB_GRID}
            (b["q"], b["qb"]), _ = min(scores.items(), key=lambda kv: kv[1])
            gates = {g: objective("kfb", dict(p, bias=dict(b, gate=g))) for g in GATE_GRID}
            b["gate"], p["objective_kfb"] = min(gates.items(), key=lambda kv: kv[1])
            p["grid_kfb"] = {f"{q:g}/{qb:g}": v for (q, qb), v in scores.items()}
            ks = {k: objective("lastk", dict(p, k=k)) for k in K_GRID}
            p["k"], p["objective_lastk"] = min(ks.items(), key=lambda kv: kv[1])
            vs = {v: objective("median", dict(p, v_static=v)) for v in V_GRID}
            p["v_static"], p["objective_median"] = min(vs.items(), key=lambda kv: kv[1])
            params["keys"][key][label] = p
            print(run, key, label, f"n={len(res)} radial={p['radial']} lateral={p['lateral']} q={p['q']} "
                  f"gate={p['gate']} "
                  f"bias b0={b['b0']} sb0={b['sb0']:.3f} q={b['q']} qb={b['qb']} gate={b['gate']} k={p['k']} "
                  f"v_static={p['v_static']}; capped mean error on the training tracks: "
                  + " ".join(f"{m}={p['objective_' + m]:.3f}"
                             for m in ("single", "kf", "debias", "kfb", "lastk", "median")),
                  flush=True)
        if params["keys"][key]:  # the clip correction couples classes: one prior for all, fitted on all
            def clip_objective(sigma_c):
                err = []
                selected = key_tracks(tracks, key)
                for tid, est in clip_fusion(selected, key, params["keys"][key], sigma_c).items():
                    for o, xy in zip(selected[tid], est["kfc"]):
                        if o["gt"] in gt:
                            e = to_ego(o["T"], xy, o["g"][key][2])[:2] - gt[o["gt"]][0]
                            err.append(min(float(np.hypot(*e)), CAP))
                return float(np.mean(err))

            scores = {sc: clip_objective(sc) for sc in SC_GRID}
            best = min(scores, key=scores.get)
            for p in params["keys"][key].values():
                p.update(clip_sigma=best, objective_kfc_all_classes=scores[best],
                         grid_kfc_all_classes={f"{sc:g}": v for sc, v in scores.items()})
            print(run, key, f"clip_sigma={best}; capped mean error, all classes, kfc: {scores}", flush=True)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        json.dump(params, fh, indent=1)
    print("saved", path)


def load_params(path):
    with open(path) as fh:
        params = json.load(fh)
    for per_key in params["keys"].values():
        for p in per_key.values():
            p["gate"], p["bias"]["gate"] = float(p["gate"]), float(p["bias"]["gate"])
    return params


def run_methods(mask_source, run, path, tracks_arg, methods=METHODS):
    from nuscenes_io import OUT, load_clips
    clips = load_clips()
    params = load_params(path)
    if os.environ.get("FF3D_NUSC_VERSION") == "v1.0-trainval":
        from nuscenes.utils.splits import create_splits_scenes
        assert params["split"] in ("train", "traincal"), "full-set fusion requires official-train noise fitting"
        assert set(params["scenes"]) <= set(create_splits_scenes()["train"]), "noise-fit scene leakage"
    if tracks_arg == "oracle":
        tracker, track_map = "", oracle_track_map(mask_source, run, clips)
        os.makedirs(f"{OUT}/tracks/{mask_source}", exist_ok=True)
        with open(f"{OUT}/tracks/{mask_source}/oracle.json", "w") as fh:
            json.dump(track_map, fh)
    else:
        name, map_path = tracks_arg.split("=", 1)
        tracker = f"-{name}"
        with open(map_path) as fh:
            track_map = json.load(fh)
    outs = {m: f"{OUT}/lifted/{mask_source}/{run}+{m}{tracker}" for m in methods}
    with open(path, "rb") as fh:
        params_digest = hashlib.sha256(fh.read()).hexdigest()
    signature = dict(params_sha256=params_digest, source_root=source_root(),
                     clips_sha256=hashlib.sha256(json.dumps(clips, sort_keys=True).encode()).hexdigest(),
                     tracks_sha256=hashlib.sha256(json.dumps(track_map, sort_keys=True).encode()).hexdigest())
    for folder in outs.values():
        marker = f"{folder}/_s8_inputs.json"
        if os.path.exists(marker):
            with open(marker) as fh:
                assert json.load(fh) == signature, "changed fusion inputs: use a new S8 output set"
        elif os.path.isdir(folder) and any(n.endswith(".json") for n in os.listdir(folder)):
            raise RuntimeError(f"legacy outputs without a cohort signature: preserve {folder}; use a new output set")
        else:
            os.makedirs(folder, exist_ok=True)
            with open(marker, "w") as fh:
                json.dump(signature, fh)
    todo = [m for m in methods if not all(os.path.exists(f"{outs[m]}/{c['clip_id']}.json") for c in clips)]
    if not todo:
        print("all outputs exist", outs)
        return
    tracks, files = load_tracks(mask_source, run, clips, track_map, params["keys"])
    results = {m: {cid: json.loads(json.dumps(d)) for cid, d in files.items()} for m in todo}
    joint = {}
    if set(todo) & set(CLIP_METHODS):
        for key, params_key in params["keys"].items():
            if params_key:
                joint[key] = clip_fusion(key_tracks(tracks, key), key, params_key,
                                         next(iter(params_key.values()))["clip_sigma"])
    for track, obs in tracks.items():
        tid, label = track[1], label_of(obs)
        for key in {k for o in obs for k in o["g"]}:
            selected = [o for o in obs if key in o["g"]]
            p = params["keys"].get(key, {}).get(label)
            for m in todo:
                if not p:
                    est = np.array([o["g"][key][:2] for o in selected])
                elif m in CLIP_METHODS:
                    est = joint[key][track][m]
                else:
                    est = fused_track(m, selected, key, p)
                for i, (o, xy) in enumerate(zip(selected, est)):
                    obj = results[m][o["clip"]]["objects"][o["index"]]
                    obj[key] = to_ego(o["T"], xy, o["g"][key][2]).tolist()
                    meta = dict(n_obs=i + 1, track_len=len(selected), fused=bool(p))
                    obj.setdefault("fusion_by_key", {})[key] = meta
                    obj.update(track=tid)
                    if key == "center_prior" or "n_obs" not in obj:
                        obj.update(meta)
    for m in todo:
        os.makedirs(outs[m], exist_ok=True)
        for cid, d in results[m].items():
            d.update(scale_method=f"{d['scale_method']}+{m}{tracker}",
                     fusion=dict(method=m, source_run=run, source_root=source_root(), tracks=tracks_arg, params=path,
                        keys=sorted(params["keys"]),
                        params_sha256=params_digest, clips_sha256=signature["clips_sha256"]))
            target = f"{outs[m]}/{cid}.json"
            if os.path.exists(target):
                continue
            with open(target + ".tmp", "w") as fh:
                json.dump(d, fh)
            os.replace(target + ".tmp", target)
        print("saved", outs[m], len(results[m]), "clips", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("fit", "run"))
    ap.add_argument("mask_source")
    ap.add_argument("run", help="<model>/<scale_method>, a folder under lifted/<mask_source>/")
    ap.add_argument("--split", help="fit: training scenes (traincal, train, mini_train)")
    ap.add_argument("--params")
    ap.add_argument("--tracks", default="oracle")
    ap.add_argument("--keys", nargs="+", default=["center_prior"], help="fit: centre keys to fit and fuse")
    ap.add_argument("--methods", nargs="+", choices=METHODS, default=list(METHODS), help="run: methods to write")
    ap.add_argument("--source-root", help="output set folder with the input lifted runs (default: the current set)")
    args = ap.parse_args()
    SOURCE_ROOT = args.source_root
    params_path = args.params or default_params_path(args.mask_source, args.run)
    if args.command == "fit":
        fit(args.mask_source, args.run, args.split, params_path, args.keys)
    else:
        run_methods(args.mask_source, args.run, params_path, args.tracks, args.methods)
