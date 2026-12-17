"""Two-view geometry for experiment E8 (stream S12), with no dataset access so that tests/test_parallax.py can
check it on synthetic input.

All points and camera centres are in the camera frame of the reference image (OpenCV axes: x right, y down,
z forward); the reference camera sits at the origin.
  parallax_angle            angle at a point between the reference ray and the ray from a context camera
  static_scene_depth_ratio  depth a static-scene triangulation would give a point that moved, over its true depth
  interpolate_pose          box pose at any time from two annotated poses (linear centre, slerp rotation)
"""
import numpy as np

PARALLAX_BINS = (0, 0.5, 1, 2, 4, 8, 16, np.inf)   # pixels
DEPTH_BINS = (0, 10, 20, 40, np.inf)               # metres
TRANSLATION_BINS = (0, 0.2, 2, 5, np.inf)          # metres the camera moved over the clip
FOE_BINS = (0, 5, 10, 20, 90)                      # degrees between the point and the direction of travel
# Rules for Part C, fixed before any result was looked at: a predicted ratio is clipped to [1/4, 4]; rays that
# do not meet in front of the cameras (parallel or diverging) count as "infinitely far", i.e. 4; a context frame
# less than MIN_BASELINE from the reference camera gives no prediction; the frames are combined by the median.
# (Changed once on mini, before any val result: the first version intersected the skew 3D rays in least squares,
# which gave small positive depths to lead cars pulling away; see the docstring below.)
RATIO_CLIP = (0.25, 4.0)
MIN_BASELINE = 0.5  # m per context frame, the same threshold as geometry/lift.py uses for the ego-motion scale


def camera_centres(ref_cam_to_world, cam_to_world):
    """Centres (M, 3) of cameras with poses (M, 4, 4) in the camera frame of the reference camera (4, 4)."""
    return (np.linalg.inv(ref_cam_to_world) @ np.asarray(cam_to_world))[:, :3, 3]


def parallax_angle(points, centres):
    """Angle (radians, (N, M)) at each point (N, 3) between the ray from the reference camera (origin) and the
    ray from each context camera centre (M, 3). The image motion a static point shows between the two views
    is about this angle times the focal length."""
    a = np.asarray(points, float)[:, None, :]
    b = a - np.asarray(centres, float)[None]
    # atan2 of the cross and dot products stays accurate for the tiny angles near the focus of expansion
    return np.arctan2(np.linalg.norm(np.cross(a, b), axis=-1), (a * b).sum(-1))


def max_parallax_px(points, centres, focal):
    """Largest parallax over the context cameras, in pixels (angle x focal length); 0 without context."""
    if len(centres) == 0:
        return np.zeros(len(points))
    return parallax_angle(points, centres).max(1) * focal


def angle_to_direction(points, direction):
    """Angle (degrees) between each point's viewing ray and a direction, e.g. that of the camera's travel, whose
    image is the focus of expansion."""
    p = np.asarray(points, float)
    d = np.asarray(direction, float) / np.linalg.norm(direction)
    cos = p @ d / np.linalg.norm(p, axis=1)
    return np.degrees(np.arccos(np.clip(cos, -1, 1)))


def static_scene_depth_ratio(points, centres, displacements, min_baseline=MIN_BASELINE):
    """Depth that a two-view triangulation assuming a static scene gives each point, over its true depth, per
    context frame: (N, M).

    points         (N, 3): the point at the reference time
    centres        (M, 3): context camera centres
    displacements  (N, M, 3) or (M, 3): how far the point moved from each context time to the reference time
                   (zero for a static point), so context camera i saw it at points - displacements[:, i]
    A static-scene model can only use the image motion along the epipolar line, so the context ray (from c_i to
    the position camera i really saw) is projected into the epipolar plane spanned by the reference ray u and the
    baseline c_i, and intersected exactly with the reference ray s * u in that plane; the ratio is s / |p|. A
    static point gives exactly 1. A context ray parallel to the reference ray, or meeting it behind either camera
    (the point moved away faster than the camera approached it), gives +inf: "beyond infinity"; the caller clips
    (RATIO_CLIP). NaN where the frame's baseline is under `min_baseline` (nothing to triangulate with) or the
    point lies on the baseline (no epipolar plane). The 3D closest point of the two skew rays is not used: near
    the focus of expansion a small out-of-plane offset flips it between huge and small positive depths."""
    p = np.asarray(points, float)
    c = np.asarray(centres, float)
    d = np.broadcast_to(np.asarray(displacements, float), (len(p), len(c), 3))
    u = (p / np.linalg.norm(p, axis=1, keepdims=True))[:, None, :]          # (N, 1, 3)
    cu = (c[None] * u).sum(-1, keepdims=True)                                # (N, M, 1)
    perp = c[None] - cu * u                                                  # baseline across the reference ray
    perp_norm = np.linalg.norm(perp, axis=-1)
    with np.errstate(divide="ignore", invalid="ignore"):
        e2 = perp / perp_norm[..., None]
        w = p[:, None, :] - d - c[None]                                      # observed context ray direction
        wx, wy = (w * u).sum(-1), (w * e2).sum(-1)
        cx, cy = cu[..., 0], perp_norm                                       # c_i in the plane: (cx, cy)
        r = -cy / wy                                                         # where the context ray crosses u
        s = cx + r * wx
        ratio = s / np.linalg.norm(p, axis=1)[:, None]
    beyond = (wy == 0) | ~(r > 0) | ~(s > 0)
    ratio = np.where(beyond, np.inf, ratio)
    usable = (np.linalg.norm(c, axis=1)[None] >= min_baseline) & (perp_norm > 1e-9 * np.linalg.norm(c, axis=1)[None])
    return np.where(usable, ratio, np.nan)


def clipped_log_ratio(ratio):
    """log of a predicted depth ratio after the fixed clipping rule (inf -> upper limit; NaN stays NaN)."""
    r = np.asarray(ratio, float)
    return np.where(np.isnan(r), np.nan, np.log(np.clip(np.nan_to_num(r, nan=1.0, posinf=RATIO_CLIP[1]), *RATIO_CLIP)))


def combined_log_ratio(ratios):
    """Per point, the median over the usable context frames of the clipped log ratio; NaN without one."""
    logs = clipped_log_ratio(ratios)
    out = np.full(len(logs), np.nan)
    ok = np.isfinite(logs).any(1)
    out[ok] = np.nanmedian(logs[ok], 1)
    return out


def _slerp(q0, q1, w):
    """Quaternion (w, x, y, z) interpolation; w outside [0, 1] extrapolates along the same great circle."""
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    dot = q0 @ q1
    if dot < 0:
        q1, dot = -q1, -dot
    theta = np.arccos(np.clip(dot, -1, 1))
    if theta < 1e-8:
        q = q0 + w * (q1 - q0)
    else:
        q = (np.sin((1 - w) * theta) * q0 + np.sin(w * theta) * q1) / np.sin(theta)
    return q / np.linalg.norm(q)


def interpolate_pose(t, t0, centre0, quat0, t1, centre1, quat1):
    """Box centre and rotation quaternion at time t from poses at t0 and t1 (t0 != t1); outside [t0, t1] the same
    constant motion is extrapolated."""
    w = (t - t0) / (t1 - t0)
    centre = np.asarray(centre0, float) + w * (np.asarray(centre1, float) - np.asarray(centre0, float))
    return centre, _slerp(quat0, quat1, w)


def quat_to_matrix(q):
    w, x, y, z = np.asarray(q, float) / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def rigid_displacement(points, centre_then, rot_then, centre_ref, rot_ref):
    """For points (N, 3) on a rigid box at the reference time (any common frame): how far each moved from the
    earlier time to the reference time. The point sat at centre_then + R_then R_ref^T (p - centre_ref) then."""
    p = np.asarray(points, float)
    then = (p - centre_ref) @ (np.asarray(rot_then) @ np.asarray(rot_ref).T).T + centre_then
    return p - then


def bin_index(values, edges):
    """Index of the half-open bin [edges[k], edges[k+1]) for each value; -1 outside all bins or NaN."""
    v = np.asarray(values, float)
    k = np.searchsorted(np.asarray(edges, float), v, side="right") - 1
    return np.where(np.isfinite(v) & (k >= 0) & (k < len(edges) - 1), k, -1)


def bin_label(edges, k, unit=""):
    lo, hi = edges[k], edges[k + 1]
    return f"over {lo:g}{unit}" if not np.isfinite(hi) else f"{lo:g}–{hi:g}{unit}"
