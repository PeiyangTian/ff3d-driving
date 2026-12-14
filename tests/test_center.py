"""Checks of the box-centre estimators in geometry/center.py on synthetic input: a box at a known pose is ray
cast into a nuScenes front camera, and each estimator must find its centre from the depth inside the mask.
No dataset or GPU needed.
Usage: python tests/test_center.py   (or pytest tests/test_center.py)"""
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geometry"))
from center import (core_mask, depth_quantile, estimate, extent_push, headings_for_extent,  # noqa: E402
                    lateral_extent, lshape_center, surface_offset, touches_border)
from lift import robust_center, unproject  # noqa: E402

K = np.array([[1266.4, 0, 816.3], [0, 1266.4, 491.5], [0, 0, 1]])  # nuScenes CAM_FRONT
H, W = 900, 1600
L_CAR, W_CAR, H_CAR = 4.6, 1.95, 1.7
PARAMS = dict(dims={"car": [L_CAR, W_CAR, H_CAR]},
              offsets={"car": {"center_prior_fit": 1.5, "center_bbox_ray": 1.5}})


def render_box(centre, yaw_deg, dims=(L_CAR, W_CAR, H_CAR)):
    """Depth map (0 where the box is not hit) of a box seen by the camera at the origin. `centre` is in the camera
    frame; yaw is the angle between the box's long axis and the camera's x axis in the x-z plane (0: side-on
    for a box straight ahead, 90: end-on)."""
    c, s = np.cos(np.radians(yaw_deg)), np.sin(np.radians(yaw_deg))
    R = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])  # columns: box long axis, vertical, short axis
    v, u = np.mgrid[0:H, 0:W]
    d = np.stack([(u - K[0, 2]) / K[0, 0], (v - K[1, 2]) / K[1, 1], np.ones((H, W))], -1) @ R  # rays in box frame
    o = -np.asarray(centre, float) @ R
    half = np.array(dims)[[0, 2, 1]] / 2
    with np.errstate(divide="ignore", invalid="ignore"):
        t1, t2 = (-half - o) / d, (half - o) / d
    tmin, tmax = np.nanmax(np.minimum(t1, t2), -1), np.nanmin(np.maximum(t1, t2), -1)
    return np.where((tmax >= tmin) & (tmin > 0), tmin, 0.0)  # ray z is 1, so the ray parameter is the z-depth


def bev_error(p, centre):
    return float(np.hypot(p[0] - centre[0], p[2] - centre[2]))


def test_closed_form_pieces():
    assert abs(surface_offset(L_CAR, W_CAR, 0.0) - L_CAR / 2) < 1e-6            # end-on: rear face
    assert abs(surface_offset(L_CAR, W_CAR, np.pi / 2) - W_CAR / 2) < 1e-6      # side-on: side face
    for t_deg in (0, 10, 30, 50, 60, 75, 90):
        t = np.radians(t_deg)
        E = L_CAR * np.sin(t) + W_CAR * np.cos(t)
        assert min(abs(x - t) for x in headings_for_extent(E, L_CAR, W_CAR)) < 1e-6
    assert len(headings_for_extent(3.0, L_CAR, W_CAR)) == 1 and len(headings_for_extent(4.9, L_CAR, W_CAR)) == 2
    # a 2 m wide object at 20 m straight ahead covers 2 / 20 * fx columns
    n = 2 / 20 * K[0, 0]
    assert abs(lateral_extent(K[0, 2] - n / 2 + 0.5, K[0, 2] + n / 2 - 0.5, 20.0, K) - 2.0) < 1e-3


def test_border():
    mask = np.zeros((H, W), bool)
    mask[400:500, 0:100] = True
    assert touches_border(mask)
    mask[:] = False
    mask[400:500, 700:900] = True
    assert not touches_border(mask)


def run_estimators(centre, yaw, pts_noise=0.0):
    depth = render_box(centre, yaw)
    mask = depth > 0
    if pts_noise:
        depth = depth * (1 + pts_noise * np.random.default_rng(0).normal(size=depth.shape))
    pts = unproject(mask, depth, K)
    c, _, _ = robust_center(pts)
    return estimate(c, pts, mask, K, "car", PARAMS)[0], c


def test_estimators_recover_the_centre():
    # The closed form assumes an orthographic view; off-axis oblique boxes cost it up to about half a metre. The
    # L-shape fit loses the far end of a long oblique side to the depth-outlier filter (yaw 70: up to 1.8 m).
    errs = {"center_extent": [], "center_lshape": []}
    for centre in ([0.0, 0.8, 15.0], [-4.0, 0.8, 20.0], [5.0, 0.8, 12.0], [0.0, 0.8, 35.0]):
        for yaw in (0, 20, 45, 70, 90):
            est, c = run_estimators(centre, yaw)
            surface = bev_error(c, centre)
            assert surface > 0.9  # the surface median itself is far from the centre
            for key, tol in (("center_extent", 0.6), ("center_lshape", 2.0)):
                errs[key].append(bev_error(est[key], centre))
                assert errs[key][-1] < tol, (key, centre, yaw, errs[key][-1], surface)
    assert np.median(errs["center_extent"]) < 0.2 and np.median(errs["center_lshape"]) < 0.05
    assert np.mean(np.array(errs["center_lshape"]) < 0.3) >= 0.85


def test_lshape_degrades_gracefully_with_depth_noise():
    errs = [bev_error(run_estimators([2.0, 0.8, 15.0], yaw, pts_noise=0.01)[0]["center_lshape"], [2.0, 0.8, 15.0])
            for yaw in (0, 30, 60, 90)]
    assert np.median(errs) < 0.6, errs


def test_extent_ambiguity_resolved_by_spread():
    t_true = np.radians(80)  # beyond the widest view (67 deg for a car): two headings give the same width
    E = L_CAR * np.sin(t_true) + W_CAR * np.cos(t_true)
    r = np.radians
    from center import surface_spread
    push, t, n = extent_push(E, L_CAR, W_CAR, surface_spread(L_CAR, W_CAR, t_true))
    assert n == 2 and abs(t - t_true) < r(0.5) and abs(push - surface_offset(L_CAR, W_CAR, t_true)) < 1e-6


def test_lshape_needs_points():
    assert lshape_center(np.zeros((3, 3)), L_CAR, W_CAR) == (None, None)


def test_fixed_pushes_follow_their_rays():
    est, c = run_estimators([3.0, 0.8, 18.0], 30)
    assert np.allclose(np.cross(est["center_prior_fit"], c), 0, atol=1e-9)      # along the surface median's ray
    assert abs(np.linalg.norm(est["center_prior_fit"]) - np.linalg.norm(c) - 1.5) < 1e-9
    s = est["surface_bbox"]
    assert np.allclose(np.cross(est["center_bbox_ray"], s), 0, atol=1e-9) and abs(s[2] - c[2]) < 1e-9


def test_no_params_gives_only_the_bbox_ray_point():
    depth = render_box([0.0, 0.8, 15.0], 30)
    mask = depth > 0
    pts = unproject(mask, depth, K)
    est, diag = estimate(robust_center(pts)[0], pts, mask, K, "car", None)
    assert set(est) == {"surface_bbox"} and diag == {}


def test_occluded_falls_back_to_the_constant():
    depth = render_box([0.0, 0.8, 15.0], 30)
    mask = depth > 0
    pts = unproject(mask, depth, K)
    est, diag = estimate(robust_center(pts)[0], pts, mask, K, "car", PARAMS, occluded=True)
    assert diag["extent_status"] == "occluded" and np.allclose(est["center_extent"], est["center_bbox_ray"])


def test_core_mask_scales_with_the_mask():
    for half in (5, 40):
        mask = np.zeros((200, 200), bool)
        mask[100 - half:100 + half, 100 - half:100 + half] = True
        core = core_mask(mask)
        rows = np.flatnonzero(core.any(1))
        assert core.any() and core[100, 100] and (rows[-1] - rows[0] + 1) <= half + 2, (half, rows)


def test_depth_alternatives_reuse_the_extent_push():
    depth = render_box([1.0, 0.8, 15.0], 30)
    mask = depth > 0
    pts = unproject(mask, depth, K)
    c = robust_center(pts)[0]
    est, _ = estimate(c, pts, mask, K, "car", PARAMS, depths={"q": float(c[2]), "core": float(c[2]) + 1.0})
    assert np.allclose(est["center_q"], est["center_extent"]) and np.allclose(est["surface_q"], est["surface_bbox"])
    assert abs(est["surface_core"][2] - c[2] - 1.0) < 1e-9 and est["center_core"][2] > est["center_extent"][2] + 0.5
    assert depth_quantile(None, "vggt", "car") == {"q": None, "core": 0.5}
    assert depth_quantile({"depth_quantile": {"vggt": {"car": {"q": 0.3}}}}, "vggt", "car")["q"] == 0.3


def test_core_avoids_background_bleeding():
    # a pedestrian-sized box whose depth map is coarse: a 3 px band inside its silhouette sees the background
    depth = render_box([0.0, 0.8, 20.0], 0, dims=(0.75, 0.7, 1.75))
    mask = depth > 0
    true_z = np.median(depth[mask])
    ring = mask & ~cv2.erode(mask.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
    bled = np.where(ring, 35.0, depth)
    assert np.quantile(bled[mask], 0.9) > 30  # a tenth of the mask or more sees the background
    core = core_mask(mask)
    assert abs(np.median(bled[core]) - true_z) < 0.1


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
