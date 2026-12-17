"""Box-centre estimators for one lifted mask. The surface median (`center` in geometry/lift.py) lies on the
visible surface, about 1.6 m short of the box centre for cars even with LiDAR depth. Each estimator here uses
only what a deployed system has: the mask, its own bounding box, the depth (model or LiDAR) inside it, the
calibrated intrinsics, the class label, and a few class constants fitted on train scenes (geometry/fit_center.py).

With `oracle_gt` masks the stored prompt boxes (`boxes` in the mask file) are projections of the ground-truth
3D box, amodal and tight: using them would leak the answer. Nothing here reads them; the bounding box is always
taken from the mask pixels.

All functions work in the camera frame (OpenCV: x right, y down, z forward) and treat x-z as the ground plane:
the nuScenes front camera is pitched by about a degree, which moves a point at 20 m by under 0.01 m in BEV.
  center_prior_fit  surface median pushed along its own viewing ray by a per-class distance fitted on train scenes
  center_bbox_ray   the point at the surface depth on the ray through the centre column of the mask's bounding
                    box, pushed by a fitted per-class distance. The silhouette of a box is symmetric about its
                    centre, so this ray passes near the centre even when the visible surface does not
  center_extent     the same ray, pushed by the radial offset between the visible surface and the centre of a
                    class-mean box whose heading explains the mask's width (closed form, see extent_push)
  center_lshape     a BEV rectangle fit to the points (L-shape fitting as in LiDAR tracking), with a class-mean
                    box placed against the visible faces
  center_q, center_core  `center_extent` with the surface depth taken as a quantile (fitted per class and model
                    on train scenes against the LiDAR surface) of the mask's depths, or of its core only. Model
                    depth maps are coarse and upsampled with nearest neighbour, so background depth bleeds into thin
                    objects and pulls the median back; `surface_q` and `surface_core` are the same points unpushed
"""
import json
import os

import cv2
import numpy as np

# Class constants fitted on train scenes by geometry/fit_center.py, read only from the file FF3D_CENTER_PARAMS
# names: without it nothing is loaded and only the parameter-free keys are written
PARAMS_PATH = os.environ.get("FF3D_CENTER_PARAMS")
BORDER_PX = 2       # a mask this close to the left or right image edge is cut off: its width is a lower bound
LSHAPE_MIN_POINTS = 10
LSHAPE_MAX_POINTS = 3000
LSHAPE_STEP_DEG = 1.0
CORE_FRAC = 0.5     # core of a mask: pixels at least this share of its largest inner distance from the boundary
CORE_MIN_POINTS = 5
# quantiles of the mask's depths stored per object, from which fit_center.py picks one per class and model
DEPTH_QUANTILES = tuple(round(q, 2) for q in np.arange(0.05, 0.951, 0.05))


def depth_quantile(params, model, label):
    """The fitted quantiles {"q": ..., "core": ...} of a class for a model; None where none was fitted (then
    `surface_q` is the surface median itself, and `surface_core` the median of the core)."""
    fitted = ((params or {}).get("depth_quantile") or {}).get(model, {}).get(label, {})
    return {"q": fitted.get("q"), "core": fitted.get("core", 0.5)}


def load_params(path=PARAMS_PATH):
    """Class constants, or None if they have not been fitted yet (then only `surface_bbox` is estimated)."""
    if not path or not os.path.exists(path):
        return None
    with open(path) as fh:
        return json.load(fh)


# ---- image-side measurements -------------------------------------------------------------------------------

def bbox_columns(mask):
    """First and last image column of a mask (inclusive), or None for an empty mask."""
    cols = np.flatnonzero(mask.any(0))
    return (int(cols[0]), int(cols[-1])) if len(cols) else None


def touches_border(mask, margin=BORDER_PX):
    cols = bbox_columns(mask)
    return cols is not None and (cols[0] < margin or cols[1] > mask.shape[1] - 1 - margin)


def occluded_by_neighbour(masks, k, depth_of, gap_px=3, margin_m=0.5):
    """True when another mask touches mask k and its surface is nearer, so that k's width is only a lower bound.
    depth_of: {mask index: surface z-depth} for the masks that could be lifted. Occluders without a mask (a
    truck with `oracle_gt` masks, which cover cars and pedestrians only; a pole) go unnoticed."""
    ring = cv2.dilate(masks[k].astype(np.uint8), np.ones((2 * gap_px + 1,) * 2, np.uint8)).astype(bool) & ~masks[k]
    return any(j != k and d < depth_of[k] - margin_m and (ring & masks[j]).any() for j, d in depth_of.items())


def column_angle(u, K):
    """Horizontal angle (rad) of the ray through image column u, positive to the right."""
    return np.arctan((u - K[0, 2]) / K[0, 0])


def lateral_extent(u0, u1, rho, K):
    """Width (m) across the viewing ray that columns u0..u1 (pixel edges included) span at horizontal range rho."""
    a0, a1 = column_angle(u0 - 0.5, K), column_angle(u1 + 0.5, K)
    return float(2 * rho * np.tan((a1 - a0) / 2))


def point_on_column_ray(u, depth, y, K):
    """Camera-frame point at z-depth `depth` on the ray through column u (height y is passed through)."""
    return np.array([(u - K[0, 2]) / K[0, 0] * depth, y, depth])


def horizontal_push(p, d):
    """Move p by d metres away from the camera in the ground plane (camera x-z)."""
    r = np.array([p[0], 0.0, p[2]])
    return p + d * r / np.linalg.norm(r)


def ray_push(p, d):
    """Move p by d metres along its own 3D viewing ray (the convention of `center_prior`)."""
    return p + d * p / np.linalg.norm(p)


# ---- box geometry, orthographic BEV ------------------------------------------------------------------------
# Frame: radial axis r along the viewing ray (away from the camera), lateral axis s across it, box centre at 0.
# The box's long axis makes angle t with the ray: t = 0 seen end-on, t = pi/2 seen side-on.

def box_corners(L, W, t):
    """(4, 2) corners (r, s) in order around the box."""
    a, b = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)])
    return np.array([sa * L / 2 * a + sb * W / 2 * b for sa, sb in ((1, 1), (1, -1), (-1, -1), (-1, 1))])


def near_surface(L, W, t, n=256):
    """Radial position of the visible (camera-side) surface at n lateral positions spread evenly over the
    silhouette. Evenly in s is evenly in image columns up to perspective, so the median of these values
    stands for the median of the mask's points along the ray."""
    c = box_corners(L, W, t)
    s = np.linspace(c[:, 1].min(), c[:, 1].max(), n + 2)[1:-1]
    r = np.full(n, np.inf)
    for p, q in zip(c, np.roll(c, -1, 0)):
        if abs(q[1] - p[1]) < 1e-12:
            continue
        lam = (s - p[1]) / (q[1] - p[1])
        inside = (lam >= 0) & (lam <= 1)
        r[inside] = np.minimum(r[inside], p[0] + lam[inside] * (q[0] - p[0]))
    return r


def surface_offset(L, W, t):
    """How far the centre lies behind the median of the visible surface, along the ray (m)."""
    return float(-np.median(near_surface(L, W, t)))


def surface_spread(L, W, t):
    """10-90 percentile spread of the visible surface along the ray (m)."""
    r = near_surface(L, W, t)
    return float(np.percentile(r, 90) - np.percentile(r, 10))


def headings_for_extent(E, L, W, tol=0.1):
    """Headings t in [0, pi/2] with lateral extent L sin t + W cos t = E, E clipped to [W, sqrt(L^2 + W^2)].
    One exact solution below the widest view and one above it when E > L. A side view (E = L) measured a little
    short would lose the second one, so it is kept, clipped to pi/2, while its extent is within `tol` of E."""
    R, phi = np.hypot(L, W), np.arctan2(L, W)
    delta = np.arccos(np.clip(E, W, R) / R)
    out = [max(phi - delta, 0.0)]
    t2 = min(phi + delta, np.pi / 2)
    if t2 - out[0] > 1e-6 and abs(L * np.sin(t2) + W * np.cos(t2) - E) <= tol * E:
        out.append(t2)
    return [float(t) for t in out]


def extent_push(E, L, W, spread=None):
    """Closed-form centre offset behind the surface median from the observed lateral extent E. When two headings
    fit E, the one whose visible-surface spread along the ray is closer to the measured `spread` wins; without
    a measurement the two offsets are averaged. Returns (offset, heading, number of candidate headings)."""
    ts = headings_for_extent(E, L, W)
    if len(ts) == 1:
        return surface_offset(L, W, ts[0]), ts[0], 1
    if spread is None:
        return float(np.mean([surface_offset(L, W, t) for t in ts])), float(np.mean(ts)), 2
    t = min(ts, key=lambda t: abs(surface_spread(L, W, t) - spread))
    return surface_offset(L, W, t), t, 2


# ---- L-shape fit -------------------------------------------------------------------------------------------

def lshape_heading(xz, step_deg=LSHAPE_STEP_DEG, d0=0.05):
    """Heading (rad, in [0, pi/2)) of the rectangle that best explains BEV points as one or two faces: the
    closeness criterion of Zhang et al. 2017, with 2-98 percentile edges so that a few stray points do not set
    the edges. d0 caps the reward of a point right on an edge."""
    th = np.radians(np.arange(0, 90, step_deg))
    dists = []
    for e in (np.stack([np.cos(th), np.sin(th)]), np.stack([-np.sin(th), np.cos(th)])):  # all headings at once
        c = xz @ e
        lo, hi = np.percentile(c, [2, 98], axis=0)
        dists.append(np.minimum(np.abs(hi - c), np.abs(c - lo)))
    score = np.sum(1 / np.maximum(np.minimum(*dists), d0), 0)
    return float(th[np.argmax(score)])


def lshape_center(pts, L, W, seed=0):
    """Box centre (camera frame) from a rectangle fit to the points in the ground plane. The camera is at the
    origin. Along each rectangle axis the face nearer the camera is trusted; the box reaches the class-mean
    dimension (or the observed extent, if longer) away from it. If the camera lies between the two edges along
    an axis, that axis is fully seen and the centre is the middle. The long side goes to the axis whose
    observed extent exceeds (L + W) / 2, otherwise to the other one: one visible face of about W is the rear.
    Returns (centre, heading) or (None, None) with too few points."""
    if len(pts) < LSHAPE_MIN_POINTS:
        return None, None
    if len(pts) > LSHAPE_MAX_POINTS:
        pts = pts[np.random.default_rng(seed).choice(len(pts), LSHAPE_MAX_POINTS, replace=False)]
    xz = pts[:, [0, 2]]
    th = lshape_heading(xz)
    axes = (np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)]))
    edges = [np.percentile(xz @ e, [2, 98]) for e in axes]
    ext = [hi - lo for lo, hi in edges]
    major = int(np.argmax(ext))
    dims = [0.0, 0.0]
    dims[major], dims[1 - major] = (L, W) if ext[major] >= (L + W) / 2 else (W, L)
    coords = []
    for (lo, hi), e, dim in zip(edges, ext, dims):
        size = max(dim, e)
        coords.append(lo + size / 2 if lo > 0 else hi - size / 2 if hi < 0 else (lo + hi) / 2)
    c = coords[0] * axes[0] + coords[1] * axes[1]
    return np.array([c[0], np.median(pts[:, 1]), c[1]]), th


# ---- all estimators for one object -------------------------------------------------------------------------

def depth_inliers(pts):
    """The points robust_center in geometry/lift.py keeps: z within 3 MAD of the median. Background seen through
    the mask edge or a car window would otherwise stretch the extents along the ray. On a clean, oblique car side
    this also trims the far end (tests/test_center.py); a looser band (the class-mean diagonal, or at least the
    class width) did worse with LiDAR points on the mini train scenes."""
    z = pts[:, 2]
    med = np.median(z)
    mad = max(1.4826 * np.median(np.abs(z - med)), 0.01 * med)
    return pts[np.abs(z - med) <= 3 * mad]


def core_mask(mask, frac=CORE_FRAC):
    """The pixels of a mask at least k px from its boundary, k = frac x the largest such distance in the mask
    (half the radius of the largest inscribed circle by default), so the margin scales with the mask's size."""
    dist = cv2.distanceTransform(np.pad(mask.astype(np.uint8), 1), cv2.DIST_L2, 5)[1:-1, 1:-1]
    return dist >= max(frac * dist.max(), 1.0)


def extent_center(s, pts, cols, K, L, W, status, fallback, offsets):
    """`center_extent` from the surface point s on the box-centre ray. Returns (centre, diagnostics)."""
    rho = float(np.hypot(s[0], s[2]))
    ray = np.array([s[0], s[2]]) / rho
    r = pts[:, [0, 2]] @ ray
    spread = float(np.percentile(r, 90) - np.percentile(r, 10)) if len(pts) >= 5 else None
    # The two columns that bound the silhouette see a pair of opposite box corners, whose mean range is the
    # centre's, not the visible surface's: measure the width at the centre range, found by a few fixed-point steps.
    push = 0.0
    for _ in range(4):
        E = lateral_extent(cols[0], cols[1], rho + push, K)
        push, t, n_cand = extent_push(E, L, W, spread)
    diag = dict(extent_m=E, extent_push_m=push, extent_heading_deg=float(np.degrees(t)), extent_candidates=n_cand,
                extent_status=status)
    # A cut-off or occluded mask gives only a lower bound on the width. Whether the fitted constant does better
    # there is decided per class on train scenes (fit_center.py); without that choice both fall back.
    if status in fallback and "center_bbox_ray" in offsets:
        return ray_push(s, offsets["center_bbox_ray"]), diag
    return horizontal_push(s, push), diag


def estimate(c, pts, mask, K, label, params, occluded=False, depths=None):
    """Centre estimates (camera frame) for one object. c: surface median, pts: the points it came from (N, 3),
    mask: the full (not eroded) mask, params: class constants from geometry/fit_center.py, or None.
    depths: other estimates of the surface z-depth, {"q": a fitted quantile of the mask's depths, "core": the
    same in the mask's core}; each gives `surface_<name>` (on the box-centre ray, no push) and `center_<name>`
    (`center_extent` from that depth). Returns (estimates {key: point}, diagnostics {name: value}). Keys whose
    constants are missing are left out."""
    est, diag = {}, {}
    cols = bbox_columns(mask)
    u_mid = (cols[0] + cols[1]) / 2
    s = point_on_column_ray(u_mid, c[2], c[1], K)  # the surface depth on the ray through the box centre column
    est["surface_bbox"] = s
    alt = {name: point_on_column_ray(u_mid, z, c[1] * z / c[2], K) for name, z in (depths or {}).items()
           if z is not None and z > 0}
    est.update({f"surface_{name}": p for name, p in alt.items()})
    if params is None or label not in params.get("dims", {}):
        return est, diag
    L, W = params["dims"][label][:2]
    pts = depth_inliers(pts)
    offsets = params.get("offsets", {}).get(label, {})
    if "center_prior_fit" in offsets:
        est["center_prior_fit"] = ray_push(c, offsets["center_prior_fit"])
    if "center_bbox_ray" in offsets:
        est["center_bbox_ray"] = ray_push(s, offsets["center_bbox_ray"])

    status = "border" if touches_border(mask) else "occluded" if occluded else "ok"
    fallback = params.get("extent_fallback", {}).get(label, ["border", "occluded"])
    est["center_extent"], d = extent_center(s, pts, cols, K, L, W, status, fallback, offsets)
    diag.update(d)
    for name, p in alt.items():
        # the points are moved with the surface so that their spread along the ray stays the measured one
        est[f"center_{name}"], _ = extent_center(p, pts * (p[2] / c[2]), cols, K, L, W, status, fallback, offsets)

    lc, th = lshape_center(pts, L, W)
    diag["lshape_status"] = "ok" if lc is not None else "few_points"
    if lc is not None:
        est["center_lshape"] = lc
        diag["lshape_heading_deg"] = float(np.degrees(th))
    elif "center_extent" in est:
        est["center_lshape"] = est["center_extent"]
    return est, diag
