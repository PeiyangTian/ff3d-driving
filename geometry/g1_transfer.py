"""G1 portable features and rectified KITTI object geometry; no dataset access."""
import numpy as np

from lift_head import object_features

FEATURES = [
    "is_car", "log_range", "bearing", "log_depth_median", "ang_left", "ang_right",
    "ang_width", "bearing_offset_bbox", "elev_top", "elev_bottom", "elev_height",
    "lateral_m", "height_m", "q05", "q10", "q25", "q75", "q90", "q95",
    "core_q10", "core_q50", "core_q90",
]
THRESHOLDS = (0.5, 1., 2., 4.)


def camera2_shift(P):
    """X_cam2 = X_rect0 + inv(K2) p4; includes all three P2 offsets."""
    P = np.asarray(P, float).reshape(3, 4)
    return np.linalg.solve(P[:, :3], P[:, 3])


def kitti_center(location, h, P):
    c = np.asarray(location, float).copy()
    c[1] -= h / 2
    return c + camera2_shift(P)


def kitti_corners(location, hwl, yaw):
    """Corners in rectified camera 0; KITTI h,w,l and y-axis rotation."""
    h, w, length = hwl
    corners = np.array([[a * length / 2, b * h, c * w / 2]
                        for a, b, c in ((1, 0, 1), (1, 0, -1), (-1, 0, -1), (-1, 0, 1),
                                        (1, -1, 1), (1, -1, -1), (-1, -1, -1), (-1, -1, 1))])
    c, s = np.cos(yaw), np.sin(yaw)
    rotation = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return corners @ rotation.T + np.asarray(location)


def project(points, P):
    homogeneous = np.c_[points, np.ones(len(points))] @ np.asarray(P).T
    return homogeneous[:, :2] / homogeneous[:, 2:], homogeneous[:, 2]


def projected_box(location, hwl, yaw, P, wh):
    """Clip edges at a positive near plane before forming the SAM box prompt."""
    corners = kitti_corners(location, hwl, yaw)
    z = corners[:, 2] + camera2_shift(P)[2]
    points = list(corners[z >= .1])
    edges = ((0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4),
             (0, 4), (1, 5), (2, 6), (3, 7))
    for a, b in edges:
        if (z[a] < .1) != (z[b] < .1):
            points.append(corners[a] + (.1 - z[a]) / (z[b] - z[a]) * (corners[b] - corners[a]))
    if not points:
        return None
    uv, _ = project(np.array(points), P)
    return np.clip([*uv.min(0), *uv.max(0)], [0, 0, 0, 0], [wh[0]-1, wh[1]-1]*2)


def portable_features(mask, eroded, others, depth, anchor, K, label):
    def sample(region, offset):
        y, x = offset
        d = depth[y:y+region.shape[0], x:x+region.shape[1]]
        return d[region & np.isfinite(d) & (d > 0)]
    values = object_features(mask, eroded, others, sample, anchor, K, 1., label)
    return np.array([values[k] for k in FEATURES], np.float32) if values else None


def errors(pred, truth):
    error = np.linalg.norm(np.asarray(pred) - truth, axis=-1)
    return np.where(np.isfinite(error), error, np.inf)


def truth_controls(pred, truth):
    pred, truth = np.asarray(pred), np.asarray(truth)
    rp = np.linalg.norm(pred, axis=-1, keepdims=True)
    rt = np.linalg.norm(truth, axis=-1, keepdims=True)
    return errors(pred / rp * rt, truth), errors(truth / rt * rp, truth)
