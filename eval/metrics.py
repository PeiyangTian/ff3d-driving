"""Metric code with no dataset access, so that tests/test_eval.py can check it on synthetic input."""
import numpy as np

THRESHOLDS = (0.5, 1.0, 2.0, 4.0)  # BEV centre distance thresholds of the nuScenes detection benchmark (m)


# ---- localization ------------------------------------------------------------------------------------------

def match(clips, tau):
    """nuScenes matching. `clips` is a list of dicts with `preds`, `gts` and `ignore`, each a list of dicts
    holding `xy` and `label` (predictions also `score`). All predictions are visited by descending score. A
    prediction takes the nearest unmatched ground truth of its class in its own clip if that is within tau
    (true positive). Failing that, an unmatched `ignore` object of its class within tau makes it "ignored".
    Otherwise it is a false positive.
    Returns one dict per clip: `gt_to_pred` {gt index: prediction index} and `status` per prediction."""
    out = [dict(gt_to_pred={}, status=[None] * len(c["preds"]), ignore_used=set()) for c in clips]
    order = sorted(((p["score"], ci, pi) for ci, c in enumerate(clips) for pi, p in enumerate(c["preds"])),
                   key=lambda t: -t[0])

    def nearest(p, objects, taken):
        best, best_d = None, tau
        for i, o in enumerate(objects):
            if i in taken or o["label"] != p["label"]:
                continue
            d = float(np.hypot(p["xy"][0] - o["xy"][0], p["xy"][1] - o["xy"][1]))
            if d < best_d:
                best, best_d = i, d
        return best

    for _, ci, pi in order:
        c, o, p = clips[ci], out[ci], clips[ci]["preds"][pi]
        gi = nearest(p, c["gts"], o["gt_to_pred"])
        if gi is not None:
            o["gt_to_pred"][gi] = pi
            o["status"][pi] = "tp"
            continue
        ii = nearest(p, c.get("ignore", []), o["ignore_used"])
        if ii is not None:
            o["ignore_used"].add(ii)
            o["status"][pi] = "ignored"
        else:
            o["status"][pi] = "fp"
    return out


def average_precision(scores, is_tp, n_gt, min_recall=0.1, min_precision=0.1):
    """nuScenes AP: precision interpolated at 101 recall points; the area above `min_precision` for recall
    above `min_recall`, normalised to [0, 1]. Ignored predictions must be removed by the caller."""
    scores, is_tp = np.asarray(scores, float), np.asarray(is_tp, float)
    if n_gt == 0 or len(scores) == 0:
        return 0.0
    tp = is_tp[np.argsort(-scores, kind="stable")]
    ctp, cfp = np.cumsum(tp), np.cumsum(1 - tp)
    precision = np.interp(np.linspace(0, 1, 101), ctp / n_gt, ctp / (ctp + cfp), right=0)
    precision = np.clip(precision[round(100 * min_recall) + 1:] - min_precision, 0, None)
    return float(precision.mean() / (1 - min_precision))


def radial_lateral(pred_xy, gt_xy, origin_xy):
    """Split the BEV error along and across the viewing ray from `origin_xy` (the camera) to the ground truth.
    radial < 0: nearer to the camera than the ground truth. lateral > 0: to the right of the ray."""
    e = np.asarray(pred_xy, float) - np.asarray(gt_xy, float)
    ray = np.asarray(gt_xy, float) - np.asarray(origin_xy, float)
    ray = ray / np.linalg.norm(ray)
    return float(e @ ray), float(e[0] * ray[1] - e[1] * ray[0])


def cluster_bootstrap(groups, stat, n_boot=1000, level=0.95, seed=0):
    """Percentile interval for `stat` when whole clusters (clips or scenes) are resampled with replacement.
    `groups` holds one entry per cluster: an array, or a tuple of arrays for a statistic of several aligned
    samples (for example two models on the same objects). `stat` gets the concatenated resample."""
    tuples = isinstance(groups[0], tuple)
    rng = np.random.default_rng(seed)
    values = []
    for idx in rng.integers(0, len(groups), size=(n_boot, len(groups))):
        if tuples:
            values.append(stat(*(np.concatenate([groups[i][k] for i in idx]) for k in range(len(groups[0])))))
        else:
            values.append(stat(np.concatenate([groups[i] for i in idx])))
    values = np.asarray(values, float)
    values = values[np.isfinite(values)]
    if not len(values):
        return float("nan"), float("nan")
    lo, hi = np.percentile(values, [50 * (1 - level), 50 * (1 + level)])
    return float(lo), float(hi)


# ---- depth -------------------------------------------------------------------------------------------------

def depth_errors(pred, gt):
    """AbsRel, share with max(pred/gt, gt/pred) < 1.25, and the median of pred / gt."""
    pred, gt = np.asarray(pred, float), np.asarray(gt, float)
    if not len(gt):
        return dict(n=0, abs_rel=float("nan"), delta1=float("nan"), median_ratio=float("nan"))
    r = pred / gt
    return dict(n=int(len(gt)), abs_rel=float(np.mean(np.abs(r - 1))),
                delta1=float(np.mean(np.maximum(r, 1 / r) < 1.25)), median_ratio=float(np.median(r)))


# ---- pose --------------------------------------------------------------------------------------------------

def rotation_angle_deg(R):
    return float(np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))))


def relative_pose_errors(pred, gt, min_baseline=0.5):
    """For every frame pair of two camera-to-world trajectories (N, 4, 4): the rotation error of the relative
    pose (deg), the angle between predicted and true translation directions (deg), and the true baseline (m).
    The direction error is NaN where the true baseline is under `min_baseline`: the direction of a
    near-zero motion is not defined. Independent of the scale and world frame of `pred`."""
    rot, trans, base = [], [], []
    for i in range(len(pred)):
        for j in range(i + 1, len(pred)):
            P, G = np.linalg.inv(pred[i]) @ pred[j], np.linalg.inv(gt[i]) @ gt[j]
            rot.append(rotation_angle_deg(P[:3, :3].T @ G[:3, :3]))
            tp, tg = P[:3, 3], G[:3, 3]
            base.append(float(np.linalg.norm(tg)))
            if base[-1] >= min_baseline and np.linalg.norm(tp) > 1e-12:
                cos = tp @ tg / (np.linalg.norm(tp) * np.linalg.norm(tg))
                trans.append(float(np.degrees(np.arccos(np.clip(cos, -1, 1)))))
            else:
                trans.append(float("nan"))
    return np.array(rot), np.array(trans), np.array(base)


def auc(errors, max_threshold):
    """Area under the accuracy curve up to `max_threshold` degrees, in [0, 1] (1-degree steps)."""
    errors = np.asarray(errors, float)
    return float(np.mean([np.mean(errors < t) for t in range(1, max_threshold + 1)])) if len(errors) else float("nan")


def umeyama(src, dst, with_scale=True):
    """Least-squares similarity with dst ~ s * R @ src + t (Umeyama 1991). src, dst are (N, 3)."""
    src, dst = np.asarray(src, float), np.asarray(dst, float)
    mu_s, mu_d = src.mean(0), dst.mean(0)
    X, Y = src - mu_s, dst - mu_d
    U, D, Vt = np.linalg.svd(Y.T @ X / len(src))
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R = U @ S @ Vt
    s = float(np.trace(np.diag(D) @ S) / X.var(0).sum()) if with_scale else 1.0
    return s, R, mu_d - s * R @ mu_s


def ate_rmse(pred, gt):
    """Absolute trajectory error (m) of camera positions after a Sim(3) alignment, and the fitted scale."""
    p, g = pred[:, :3, 3], gt[:, :3, 3]
    s, R, t = umeyama(p, g)
    return float(np.sqrt(np.mean(np.sum((s * p @ R.T + t - g) ** 2, 1)))), s
