"""Learned lifting head (stream S10, experiment E6): per-object features, the target encoding and the two small
regressors (gradient-boosted trees, an MLP). Extraction, training, application and reports are in
training/lift_head_*.py; this file has no dataset access so that tests/test_lift_head.py can check it.

Features use only what a deployed system has: the mask and its own bounding box, the scaled depth of the
reference frame (model depth, or the LiDAR returns inside the mask for `lidar_oracle`), the calibrated
intrinsics and camera height, the class, the clip's scale diagnostics, the ego speed from odometry, and the
training-free centre estimates of geometry/center.py. Never the `boxes` of `oracle_gt` masks: they are the
ground-truth box projected into the image.

Target. The anchor is the surface estimate `surface_bbox` of geometry/center.py: the surface median depth on the
ray through the centre column of the mask's bounding box. In camera BEV (x-z plane) polar coordinates, range
rho and bearing theta = atan2(x, z) (positive to the right), the target is
    (log(rho_true / rho_anchor), theta_true - theta_anchor)
so one model serves all ranges; the height of the anchor is kept (the evaluation is in BEV).
"""
import numpy as np

QUANTILES = (5, 10, 25, 75, 90, 95)  # depth quantiles inside the mask, as log ratios to the median
CORE_FRACTION = 0.5     # core: pixels at least this share of the mask's largest inner distance from its edge
RING_PX = (3, 15)       # ring: pixels between these distances outside the mask, other masks excluded
BORDER_PX = 2           # a mask this close to an image edge is cut off by it
FAR, NEAR = 1.15, 0.87  # ring depth this much beyond / before the inside median counts as background / occluder
MIN_GROUND_PX = 3       # the ground-contact cue needs the mask's bottom this many rows below the principal point
SCALE_SOURCES = ("lidar", "ego_motion", "ego_motion_can", "ground_plane", "mono_depth", "class_size", "fused", "native")
S2_KEYS = ("center_prior_fit", "center_bbox_ray", "center_extent", "center_lshape", "center_q", "center_core")

GROUPS = {
    "class": ["is_car"],
    "anchor": ["log_range", "bearing", "log_depth_median"],
    "geometry": ["ang_left", "ang_right", "ang_width", "bearing_offset_bbox", "elev_top", "elev_bottom",
                 "elev_height", "log_area", "fill", "log_aspect", "border_left", "border_right", "border_top",
                 "border_bottom", "occluded", "n_touching"],
    "extent": ["lateral_m", "height_m"],
    "quantiles": [f"q{q:02d}" for q in QUANTILES] + ["core_q10", "core_q50", "core_q90", "log_n_points",
                                                    "core_share"],
    "ring": ["ring_q10", "ring_q50", "ring_q90", "ring_far_share", "ring_near_share", "ring_log_n"],
    "ground": ["ground_log_depth", "ground_log_ratio", "ground_valid"],
    "scale": ["log_scale", "log_ratio_iqr", "ground_inlier_share", "ego_frames_used", "focal_pred_over_true",
              "fusion_n", "fusion_log_spread"] + [f"scale_src_{s}" for s in SCALE_SOURCES],
    "ego": ["ego_speed"],          # from the dataset's ego poses (LiDAR-map localisation)
    "ego_can": ["ego_speed_can"],  # from wheel odometry (CAN bus); NaN for scenes without CAN data
    "s2": [f"s2_{k}_{c}" for k in S2_KEYS for c in ("r", "b")] + ["extent_push_m", "extent_heading_deg",
                                                                 "extent_candidates", "lshape_heading_deg"],
}
FEATURES = [n for g in GROUPS.values() for n in g]
# Feature sets of the reported heads. `class_only` learns one correction per class, like a fitted constant push.
# `no_scale` and `no_depth_shape` (no quantiles, no ring) test which groups make a head specific to one depth source.
FEATURE_SETS = {
    "all": list(GROUPS),
    "no_scale": [g for g in GROUPS if g != "scale"],
    "no_depth_shape": [g for g in GROUPS if g not in ("quantiles", "ring")],
    "no_ground": [g for g in GROUPS if g != "ground"],
    "median_only": [g for g in GROUPS if g != "quantiles"],
    "no_ring": [g for g in GROUPS if g != "ring"],
    "no_s2": [g for g in GROUPS if g != "s2"],
    "class_only": ["class"],
}


TIERS = ("lidar", "odometry_upper_bound", "lidar_free")


def tier_of(run):
    """What a run needs at test time. `lidar`: LiDAR depth or the LiDAR scale. `odometry_upper_bound`: a scale from
    the dataset's ego poses, which come from LiDAR-map localisation (ego_motion, ego_or_ground, fused without _can).
    `lidar_free`: metric depth, a monocular metric scale, wheel odometry, the ground plane or class sizes."""
    model, scale = run.split("/")
    base = scale.removesuffix("_rc").split(".", 1)[0]
    if model == "lidar_oracle" or base == "lidar":
        return "lidar"
    if base in ("ego_motion", "ego_or_ground", "fused_median", "fused_weighted"):
        return "odometry_upper_bound"
    return "lidar_free"


def columns(feature_set, tier="lidar"):
    """Feature columns of a set. A LiDAR-free head takes ego speed from wheel odometry, the others from the ego poses."""
    drop = "ego" if tier == "lidar_free" else "ego_can"
    cols = [n for g in FEATURE_SETS[feature_set] if g != drop for n in GROUPS[g]]
    if feature_set in ("median_only", "no_depth_shape"):
        # Extent orientation uses depth quantiles, and q/core/L-shape keys encode depth shape indirectly.
        # Keep only the fitted constant-push S2 keys in the median-only ablations.
        cols = [n for n in cols if n not in GROUPS["s2"] or
                n.startswith(("s2_center_prior_fit_", "s2_center_bbox_ray_"))]
    return cols


# ---- target encoding ---------------------------------------------------------------------------------------

def polar(xz):
    """(range, bearing) of camera BEV points (..., 2) given as (x, z)."""
    xz = np.asarray(xz, float)
    return np.hypot(xz[..., 0], xz[..., 1]), np.arctan2(xz[..., 0], xz[..., 1])


def encode(anchor_xz, true_xz):
    """Target (log range ratio, bearing offset in rad) of the true centre relative to the anchor."""
    ra, ta = polar(anchor_xz)
    rt, tt = polar(true_xz)
    return np.stack([np.log(rt / ra), np.angle(np.exp(1j * (tt - ta)))], -1)


def decode(anchor_xz, t):
    """Camera BEV (x, z) of the centre from the anchor and a predicted target (inverse of encode)."""
    ra, ta = polar(anchor_xz)
    t = np.asarray(t, float)
    r, th = ra * np.exp(t[..., 0]), ta + t[..., 1]
    return np.stack([r * np.sin(th), r * np.cos(th)], -1)


def bev_target(anchor, sensor_to_ego, true_xy):
    """Camera x-z supervision that maps exactly to ego BEV while retaining the anchor's camera y.

    Camera pitch couples a height error into ego BEV; solve that projection in the target, never in features.
    """
    basis = sensor_to_ego[:2, [0, 2]]
    offset = sensor_to_ego[:2, 3] + sensor_to_ego[:2, 1] * anchor[1]
    return np.linalg.solve(basis, np.asarray(true_xy) - offset), basis, offset


# ---- features of one object --------------------------------------------------------------------------------

def angle(u, c, f):
    return float(np.arctan((u - c) / f))


def log_ratio(a, b):
    return float(np.log(a / b)) if a > 0 and b > 0 else np.nan


def regions(mask, others, eroded):
    """Core and ring of a mask, cropped to its bounding box plus the ring. Returns (crop offset (y0, x0),
    eroded, core, ring) as boolean arrays of the crop."""
    import cv2
    H, W = mask.shape
    rows, cols = np.flatnonzero(mask.any(1)), np.flatnonzero(mask.any(0))
    m = RING_PX[1] + 1
    y0, y1, x0, x1 = max(rows[0] - m, 0), min(rows[-1] + m + 1, H), max(cols[0] - m, 0), min(cols[-1] + m + 1, W)
    mk = mask[y0:y1, x0:x1].astype(np.uint8)
    # the distance to the edge counts the image border as an edge: padding with zeros makes it one
    dist = cv2.distanceTransform(np.pad(mk, 1), cv2.DIST_L2, 3)[1:-1, 1:-1]
    core = dist >= CORE_FRACTION * dist.max()
    outside = cv2.distanceTransform(1 - mk, cv2.DIST_L2, 3)
    ring = (outside > RING_PX[0]) & (outside <= RING_PX[1]) & ~others[y0:y1, x0:x1]
    return (y0, x0), eroded[y0:y1, x0:x1], core, ring


def object_features(mask, eroded, others, sample, anchor, K, cam_height, label, touching=0, occluded=False):
    """Features of one object (dict over FEATURES, NaN where undefined; scale, ego and s2 fields are added by the
    caller). mask: full mask (H, W); eroded: the mask lift.py took the points from; others: union of the other
    masks; sample(region, offset): metric z-depths inside a boolean region of the crop at offset (dense depth or
    LiDAR returns); anchor: `surface_bbox` in the camera frame. Returns None when the mask has no depth."""
    H, W = mask.shape
    fx, fy, cx, cy = K[0, 0], K[1, 1], K[0, 2], K[1, 2]
    rows, cols = np.flatnonzero(mask.any(1)), np.flatnonzero(mask.any(0))
    u0, u1, v0, v1 = cols[0], cols[-1], rows[0], rows[-1]
    offset, er, core, ring = regions(mask, others, eroded)
    z = sample(er, offset)
    if not len(z):
        return None
    med = float(np.median(z))
    out = dict.fromkeys(FEATURES, np.nan)
    rho, th = polar(np.array([anchor[0], anchor[2]]))
    area = int(mask.sum())
    out.update(
        is_car=float(label == "car"), log_range=float(np.log(rho)), bearing=float(th), log_depth_median=np.log(med),
        ang_left=angle(u0 - 0.5, cx, fx), ang_right=angle(u1 + 0.5, cx, fx), elev_top=angle(v0 - 0.5, cy, fy),
        elev_bottom=angle(v1 + 0.5, cy, fy), log_area=np.log(area), fill=area / ((u1 - u0 + 1) * (v1 - v0 + 1)),
        log_aspect=np.log((v1 - v0 + 1) / (u1 - u0 + 1)), border_left=float(u0 < BORDER_PX),
        border_right=float(u1 > W - 1 - BORDER_PX), border_top=float(v0 < BORDER_PX),
        border_bottom=float(v1 > H - 1 - BORDER_PX), occluded=float(occluded), n_touching=float(touching),
        lateral_m=2 * rho * np.tan((angle(u1 + 0.5, cx, fx) - angle(u0 - 0.5, cx, fx)) / 2),
        height_m=(v1 - v0 + 1) * med / fy, log_n_points=np.log(len(z)))
    out["ang_width"] = out["ang_right"] - out["ang_left"]
    out["elev_height"] = out["elev_bottom"] - out["elev_top"]
    # bearing of the surface median of all mask pixels relative to the box-centre column (asymmetric masks)
    uu = np.nonzero(mask[v0:v1 + 1, u0:u1 + 1])[1]
    out["bearing_offset_bbox"] = angle(np.median(uu) + u0, cx, fx) - th
    for q, v in zip(QUANTILES, np.percentile(z, QUANTILES)):
        out[f"q{q:02d}"] = log_ratio(v, med)
    zc = sample(core & er, offset)
    out["core_share"] = len(zc) / len(z)
    if len(zc):
        for q, v in zip((10, 50, 90), np.percentile(zc, (10, 50, 90))):
            out[f"core_q{q}"] = log_ratio(v, med)
    zr = sample(ring, offset)
    out["ring_log_n"] = float(np.log1p(len(zr)))
    if len(zr):
        for q, v in zip((10, 50, 90), np.percentile(zr, (10, 50, 90))):
            out[f"ring_q{q}"] = log_ratio(v, med)
        out["ring_far_share"] = float(np.mean(zr > FAR * med))
        out["ring_near_share"] = float(np.mean(zr < NEAR * med))
    # Ground contact: a flat road and a level camera put the bottom row of the mask at z = h fy / (v - cy). It does
    # not use the depth model; a mask cut by the bottom edge or ending above the horizon gives nothing.
    below = v1 + 0.5 - cy
    out["ground_valid"] = float(below >= MIN_GROUND_PX and not out["border_bottom"])
    if out["ground_valid"]:
        zg = cam_height * fy / below
        out["ground_log_depth"] = float(np.log(zg))
        out["ground_log_ratio"] = log_ratio(zg, med)
    return out


def scale_features(lifted):
    """Clip-level fields from a lifted JSON (docs/interfaces.md): the scale, its source and diagnostics."""
    out = {k: np.nan for k in GROUPS["scale"]}
    out["log_scale"] = float(np.log(lifted["scale"]))
    src = lifted.get("scale_source") or lifted.get("scale_method", "")
    src = "mono_depth" if src.startswith("mono_depth") else "fused" if src.startswith("fused") else src
    for s in SCALE_SOURCES:
        out[f"scale_src_{s}"] = float(src == s)
    for k in ("log_ratio_iqr", "ground_inlier_share", "ego_frames_used", "focal_pred_over_true"):
        if lifted.get(k) is not None:
            out[k] = float(lifted[k])
    scales = [v for v in (lifted.get("fusion_inputs") or {}).values() if v]
    if scales:
        out["fusion_n"] = float(len(scales))
        out["fusion_log_spread"] = float(np.ptp(np.log(scales)))
    return out


def s2_features(obj, anchor_xz, to_camera):
    """The training-free estimates of geometry/center.py relative to the anchor (target encoding), and their
    diagnostics. to_camera maps an ego-frame point to the camera frame."""
    out = {}
    for k in S2_KEYS:
        if k in obj:
            p = to_camera(obj[k])
            out[f"s2_{k}_r"], out[f"s2_{k}_b"] = encode(anchor_xz, [p[0], p[2]])
    for k in ("extent_push_m", "extent_heading_deg", "extent_candidates", "lshape_heading_deg"):
        if obj.get(k) is not None:
            out[k] = float(obj[k])
    return out


# ---- regressors --------------------------------------------------------------------------------------------
# Both predict the two target components; both are fitted with a robust loss. The MLP's weights are kept as
# numpy arrays so that applying a head needs no torch.

class GBTHead:
    """Two histogram gradient-boosted tree regressors (scikit-learn) with absolute-error loss. Missing values
    are handled by the trees. No early stopping: its random validation split would mix scenes."""

    def __init__(self, cols, max_iter=200, learning_rate=0.05, max_leaf_nodes=15, min_samples_leaf=40,
                 l2_regularization=1.0, seed=543):
        self.cols = list(cols)
        self.params = {"max_iter": max_iter, "learning_rate": learning_rate, "max_leaf_nodes": max_leaf_nodes,
                           "min_samples_leaf": min_samples_leaf, "l2_regularization": l2_regularization}
        self.seed = seed

    def fit(self, X, y):
        from sklearn.ensemble import HistGradientBoostingRegressor
        # a column with fewer than two distinct values carries nothing, and scikit-learn 1.9 fails binning it
        self.keep = np.array([len(np.unique(c[np.isfinite(c)])) > 1 for c in X.T], bool)
        if not self.keep.any():  # no usable feature (class_only on one class): the median correction
            self.constant = np.median(y, 0)
            return self
        self.constant = None
        self.models = [HistGradientBoostingRegressor(loss="absolute_error", early_stopping=False,
                                                     random_state=self.seed, **self.params).fit(X[:, self.keep], y[:, j])
                       for j in range(y.shape[1])]
        return self

    def predict(self, X):
        if self.constant is not None:
            return np.tile(self.constant, (len(X), 1))
        return np.stack([m.predict(X[:, self.keep]) for m in self.models], 1)


class MLPHead:
    """A two-layer MLP (SiLU) on robustly standardised features, NaN set to 0 with a missing indicator, targets
    divided by their robust spread, smooth-L1 loss, AdamW. Trained on the CPU with torch; inference in numpy."""

    def __init__(self, cols, hidden=64, epochs=100, weight_decay=1e-3, lr=2e-3, dropout=0.1, batch=256, seed=543):
        self.cols = list(cols)
        self.params = {"hidden": hidden, "epochs": epochs, "weight_decay": weight_decay, "lr": lr, "dropout": dropout,
                           "batch": batch}
        self.seed = seed

    def _inputs(self, X):
        Z = (X - self.center) / self.spread
        miss = np.isnan(Z[:, self.with_nan])
        return np.concatenate([np.clip(np.nan_to_num(Z, nan=0.0), -5, 5), miss], 1).astype(np.float32)

    def fit(self, X, y):
        import torch
        torch.manual_seed(self.seed)
        torch.set_num_threads(4)
        p = self.params
        self.center = np.nan_to_num(np.nanmedian(X, 0))
        q75, q25 = np.nanpercentile(X, [75, 25], 0)
        std = np.nanstd(X, 0)
        self.spread = np.where(np.nan_to_num(q75 - q25) > 1e-6, np.nan_to_num(q75 - q25), np.nan_to_num(std))
        self.spread[self.spread < 1e-6] = 1.0
        self.with_nan = np.isnan(X).any(0)
        self.y_center = np.median(y, 0)
        self.y_spread = np.maximum(1.4826 * np.median(np.abs(y - self.y_center), 0), 1e-3)
        Xt = torch.from_numpy(self._inputs(X))
        yt = torch.from_numpy(((y - self.y_center) / self.y_spread).astype(np.float32))
        net = torch.nn.Sequential(torch.nn.Linear(Xt.shape[1], p["hidden"]), torch.nn.SiLU(), torch.nn.Dropout(p["dropout"]),
                                  torch.nn.Linear(p["hidden"], p["hidden"]), torch.nn.SiLU(), torch.nn.Dropout(p["dropout"]),
                                  torch.nn.Linear(p["hidden"], y.shape[1]))
        opt = torch.optim.AdamW(net.parameters(), lr=p["lr"], weight_decay=p["weight_decay"])
        steps = p["epochs"] * int(np.ceil(len(Xt) / p["batch"]))
        sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=p["lr"], total_steps=max(steps, 1))
        gen = torch.Generator().manual_seed(self.seed)
        net.train()
        for _ in range(p["epochs"]):
            for idx in torch.randperm(len(Xt), generator=gen).split(p["batch"]):
                loss = torch.nn.functional.smooth_l1_loss(net(Xt[idx]), yt[idx], beta=1.0)
                opt.zero_grad()
                loss.backward()
                opt.step()
                sched.step()
        self.weights = [(m.weight.detach().numpy().T.copy(), m.bias.detach().numpy().copy())
                        for m in net if isinstance(m, torch.nn.Linear)]
        return self

    def predict(self, X):
        h = self._inputs(X)
        for i, (w, b) in enumerate(self.weights):
            h = h @ w + b
            if i < len(self.weights) - 1:
                h = h / (1 + np.exp(-h))  # SiLU
        return h * self.y_spread + self.y_center
