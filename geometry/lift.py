"""Recover scale and lift masks to 3D centres in the reference ego frame.
Writes outputs/lifted/<mask_source>/<model>/<scale_method>/<clip_id>.json (format in docs/interfaces.md).
Scoring is in eval/: localization.py for the centres, depth.py for the scaled depth against LiDAR.
  model         a folder in outputs/recon/, or lidar_oracle: the LiDAR returns inside each mask go through
                the same lifting, which gives the ceiling of "median of the points in the mask"
  scale_method  lidar: one scalar per clip, median of LiDAR depth / predicted depth outside the object masks
                ground_plane: no LiDAR; calibrated camera height / camera height above the predicted road plane
                ego_motion: no LiDAR; distance the camera really moved (odometry; here the dataset's ego
                  poses) / distance it moved in the predicted poses. No scale when the car stands still
                ego_or_ground: ego_motion, and ground_plane for the clips where the car stands still
                mono_depth: no LiDAR; median ratio to a metric monocular depth map of the reference frame
                  (outputs/recon/dav2_metric; run recon_monodepth.py first)
                mono_depth_focal: mono_depth, corrected for the focal length the depth model was trained with
                mono_depth.<name>: mono_depth with outputs/recon/<name>, a metric depth model that takes the
                  intrinsics (so no focal correction)
                ego_motion_can: ego_motion with wheel odometry from the CAN bus expansion instead of the dataset's
                  ego poses (geometry/can_odometry.py); no scale for scenes without CAN data
                class_size: no LiDAR, no odometry, no ground; class-mean height (train annotations, from the
                  centre constants of geometry/fit_center.py) / the object's height in model units (mask height in
                  pixels x median depth in the mask / fy), median over the masks that touch neither the image
                  border nor a nearer mask. Uses the masks of the scored objects, but no ground truth
                fused_median, fused_weighted, and the same with _can: one scale from ego motion, focal-corrected
                  metric depth, the ground plane and the class size (geometry/scale_fusion.py); those runs of the
                  same model must exist first; fused_<rule>.<name>: with mono_depth.<name> as the metric depth
                constant: the same scale for every clip, the median LiDAR scale of the model's train clips
                  (geometry/scale_fusion.py fit): what is left without any per-clip scale information
                native: no scaling (metric models, lidar_oracle)
                <any of the above>_rc: then the model's range correction (geometry/depth_calib.py, fitted on
                  train scenes) on the metric depth
  mask_source   oracle_gt | gdino_sam2
Usage: python geometry/lift.py <model> <scale_method> <mask_source> [clips.json]"""
import json
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, cam_to_ego, frame, lidar_in_camera, load_clips  # noqa: E402
from center import (CORE_MIN_POINTS, DEPTH_QUANTILES, core_mask, depth_quantile,  # noqa: E402
                    estimate as estimate_centres, load_params as load_center_params, occluded_by_neighbour)

ERODE_PX = 5     # shrink masks (about 1.6 px at model resolution) so depth edges do not leak in
MIN_PIXELS = 30  # below this the eroded mask is too small and the full mask is used
# `center` is the median of the visible surface, not the box centre. `center_prior` pushes it along the
# viewing ray by half the mean nuScenes box width of the class: a fixed prior, not fitted to anything.
PRIOR_OFFSET = {"car": 0.98, "pedestrian": 0.34}
MIN_BASELINE = 0.5  # m: a frame nearer than this to the reference camera says nothing reliable about scale
SCALE_METHODS = ("lidar", "ground_plane", "ego_motion", "ego_or_ground", "mono_depth", "mono_depth_focal", "native",
                 "ego_motion_can", "class_size", "fused_median", "fused_weighted", "fused_median_can",
                 "fused_weighted_can", "constant")
MONO_DEPTH_MODEL = "dav2_metric"
MONO_DEPTH_MAX = 50.0  # m: metric depth beyond the scored range is left out of the fit
# Depth Anything V2 Metric (outdoor) takes no intrinsics and was fine-tuned on Virtual KITTI 2 only, with
# the short image side resized to 518 px. Its depth is therefore right for that camera: fx = 725.0087 px at
# 1242x375, which is 1001.5 px at the training size. A camera with another focal length at the model's
# input size gets depths off by the ratio of the two. At test time the model also sees 518 px of height.
MONO_DEPTH_INPUT_HEIGHT = 518
MONO_DEPTH_TRAIN_FOCAL = 725.0087 * 518 / 375


def robust_center(pts):
    """Per-axis median of camera-frame points (N, 3) after dropping depth outliers beyond 3 MAD."""
    z = pts[:, 2]
    med = np.median(z)
    mad = max(1.4826 * np.median(np.abs(z - med)), 0.01 * med)
    keep = np.abs(z - med) <= 3 * mad
    q25, q75 = np.percentile(z[keep], [25, 75])
    return np.median(pts[keep], 0), int(keep.sum()), float(q75 - q25)


def unproject(mask, depth, K):
    """Camera-frame points for the mask pixels with a valid depth, using the calibrated intrinsics."""
    v, u = np.nonzero(mask & (depth > 0))
    z = depth[v, u]
    return np.stack([(u - K[0, 2]) / K[0, 0] * z, (v - K[1, 2]) / K[1, 1] * z, z], 1)


def ground_plane_height(depth, K, exclude, iters=400, seed=0):
    """Height of the camera above the road, in the units of `depth`, from a RANSAC plane through the lower
    part of the image (road within roughly 5-20 m). Returns (height, inlier share), or (None, 0) on failure."""
    H, W = depth.shape
    v, u = (a.ravel() for a in np.mgrid[int(0.65 * H):H:4, int(0.15 * W):int(0.85 * W):4])
    ok = (depth[v, u] > 0) & ~exclude[v, u]
    v, u = v[ok], u[ok]
    if len(u) < 200:
        return None, 0.0
    z = depth[v, u]
    P = np.stack([(u - K[0, 2]) / K[0, 0] * z, (v - K[1, 2]) / K[1, 1] * z, z], 1)
    rng, best = np.random.default_rng(seed), None
    for _ in range(iters):
        a, b, c = P[rng.choice(len(P), 3, replace=False)]
        n = np.cross(b - a, c - a)
        if np.linalg.norm(n) < 1e-12:
            continue
        n = n / np.linalg.norm(n)
        if abs(n[1]) < 0.94:  # the road normal must be within 20 degrees of the camera's vertical (y) axis
            continue
        inliers = np.abs((P - a) @ n) < 0.05 * abs(n @ a)  # within 5% of the camera height
        if best is None or inliers.sum() > best.sum():
            best = inliers
    if best is None or best.sum() < 100:
        return None, 0.0
    Q = P[best]
    normal = np.linalg.svd(Q - Q.mean(0), full_matrices=False)[2][-1]  # least-squares refit on the inliers
    return float(abs(normal @ Q.mean(0))), float(best.mean())


def ego_motion_scale(pred, true, ref, min_baseline=MIN_BASELINE):
    """Metres per model unit from how far the camera moved. `pred` and `true` are camera-to-world poses
    (T, 4, 4) in any world frame; `true` comes from odometry. For every frame at least `min_baseline` metres
    from the reference camera: true distance / predicted distance. Returns (median ratio, frames used), or
    (None, 0) when the camera did not move that far."""
    return ego_motion_scale_from_distances(pred, np.linalg.norm(true[:, :3, 3] - true[ref, :3, 3], axis=1), ref,
                                           min_baseline)


def ego_motion_scale_from_distances(pred, moved, ref, min_baseline=MIN_BASELINE):
    """ego_motion_scale with the true distance of each frame from the reference camera given directly (wheel
    odometry gives a distance, not a pose); NaN marks an unknown distance."""
    ratios = []
    for i in range(len(pred)):
        if i == ref or not np.isfinite(pred[i]).all() or not np.isfinite(moved[i]):
            continue
        predicted = np.linalg.norm(pred[i, :3, 3] - pred[ref, :3, 3])
        if moved[i] >= min_baseline and predicted > 1e-9:
            ratios.append(moved[i] / predicted)
    return (float(np.median(ratios)), len(ratios)) if ratios else (None, 0)


def class_size_scale(masks, labels, depth, K, heights, margin_px=2, min_pixels=MIN_PIXELS):
    """Metres per model unit from the mean height of each object's class. An object whose mask touches the image
    border or a nearer object's mask is skipped: its visible height is only a lower bound. Returns (median of
    class height / height in model units, {class: objects used}), or (None, {}) without a usable object."""
    H, W = depth.shape
    z_of, boxes = {}, {}
    for k, mk in enumerate(masks):
        rows, cols = np.flatnonzero(mk.any(1)), np.flatnonzero(mk.any(0))
        z = depth[mk & (depth > 0)]
        if str(labels[k]) in heights and len(z) >= min_pixels:
            z_of[k], boxes[k] = float(np.median(z)), (rows[0], rows[-1], cols[0], cols[-1])
    ratios, used = [], {}
    for k, (r0, r1, c0, c1) in boxes.items():
        if min(r0, c0) < margin_px or r1 > H - 1 - margin_px or c1 > W - 1 - margin_px:
            continue
        if occluded_by_neighbour(masks, k, z_of):
            continue
        label = str(labels[k])
        ratios.append(heights[label] / ((r1 - r0 + 1) * z_of[k] / K[1, 1]))
        used[label] = used.get(label, 0) + 1
    return (float(np.median(ratios)), used) if ratios else (None, {})


def parse_scale_method(name):
    """(base method, whether the range correction follows). `mono_depth.<name>` names a metric depth source, and
    `fused_<rule>.<name>` a fusion whose mono member is `mono_depth.<name>`."""
    corrected = name.endswith("_rc")
    base = name[:-3] if corrected else name
    rule, _, source = base.partition(".")
    assert (base in SCALE_METHODS or (rule == "mono_depth" and source)
            or (rule.startswith("fused_") and rule in SCALE_METHODS and source)), __doc__
    return base, corrected


if __name__ == "__main__":
    model, scale_method, mask_source = sys.argv[1:4]
    base_method, range_corrected = parse_scale_method(scale_method)
    if range_corrected:
        from depth_calib import correct as correct_depth, load_curve
        curve = load_curve(model)
        assert model != "lidar_oracle" and curve is not None, f"no fitted range correction for {model}"
    if base_method.startswith("fused_") or base_method == "constant":
        from scale_fusion import fused_scale, load_params as load_fusion_params
        fusion_params = load_fusion_params()
    if base_method == "constant":  # one scale for all clips: the median LiDAR scale of the train clips
        constant = (fusion_params.get(model, {}).get("constant") or {}).get("scale")
        assert constant, f"no constant scale fitted for {model}: run scale_fusion.py fit"
    if base_method == "ego_motion_can":
        from can_odometry import distances_to_reference
        from nuscenes_io import nusc
    clips = load_clips(sys.argv[4] if len(sys.argv) > 4 else None)
    tag = f"{mask_source}/{model}/{scale_method}"
    os.makedirs(f"{OUT}/lifted/{tag}", exist_ok=True)
    kernel = np.ones((2 * ERODE_PX + 1,) * 2, np.uint8)
    center_params = load_center_params()

    for clip in clips:
        if os.path.exists(f"{OUT}/lifted/{tag}/{clip['clip_id']}.json"):
            continue
        ref = clip["ref_index"]
        f = frame(clip["sample_data_tokens"][ref])
        W, H = f["size"]
        m = np.load(f"{OUT}/masks/{mask_source}/{clip['clip_id']}.npz")
        masks = m["masks"][ref]
        # Other scale methods never consume these points; they must also run without test LiDAR files.
        if model == "lidar_oracle" or base_method == "lidar":
            uv, xyz = lidar_in_camera(f["token"])
            lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
        # the scored objects must not help set their own scale: a margin around them stays out of every fit
        near_object = cv2.dilate(masks.any(0).astype(np.uint8), kernel).astype(bool)
        result = dict(clip_id=clip["clip_id"], model=model, scale_method=scale_method, scale=1.0,
                      center_params=center_params and center_params.get("name"))

        if model != "lidar_oracle":
            r = np.load(f"{OUT}/recon/{model}/{clip['clip_id']}.npz")
            depth = cv2.resize(r["depth"], (W, H), interpolation=cv2.INTER_NEAREST)
            if "K_pred" in r:
                result["focal_pred_over_true"] = float(r["K_pred"][0, 0] * W / r["depth"].shape[1] / f["K"][0, 0])
            scale, source = (1.0, "native") if base_method == "native" else (None, base_method)
            if base_method == "lidar":
                d = depth[lv, lu]
                fit = (d > 0) & ~near_object[lv, lu]
                ratio = xyz[fit, 2] / d[fit]
                scale = float(np.median(ratio))
                q25, q75 = np.percentile(np.log(ratio), [25, 75])
                result["log_ratio_iqr"] = float(q75 - q25)
            if base_method in ("mono_depth", "mono_depth_focal") or base_method.startswith("mono_depth."):
                mono_model = base_method.split(".", 1)[1] if "." in base_method else MONO_DEPTH_MODEL
                metric = cv2.resize(np.load(f"{OUT}/recon/{mono_model}/{clip['clip_id']}.npz")["depth"], (W, H),
                                    interpolation=cv2.INTER_NEAREST)
                fit = (depth > 0) & (metric > 0) & (metric < MONO_DEPTH_MAX) & ~near_object
                fit &= np.indices(fit.shape).sum(0) % 4 == 0  # a quarter of the pixels is plenty
                scale = float(np.median(metric[fit] / depth[fit])) if fit.sum() >= 1000 else None
                if scale is not None and base_method == "mono_depth_focal":
                    result["focal_correction"] = float(f["K"][1, 1] * MONO_DEPTH_INPUT_HEIGHT / H / MONO_DEPTH_TRAIN_FOCAL)
                    scale *= result["focal_correction"]
            if base_method in ("ego_motion", "ego_or_ground"):
                assert "cam_to_world" in r, f"{model} has no predicted poses in its cache"
                frames = [frame(t) for t in clip["sample_data_tokens"]]
                odometry = np.stack([q["T_global_ego"] @ q["T_ego_sensor"] for q in frames])
                scale, result["ego_frames_used"] = ego_motion_scale(r["cam_to_world"], odometry, ref)
                source = "ego_motion"
            if base_method == "ego_motion_can":
                assert "cam_to_world" in r, f"{model} has no predicted poses in its cache"
                times = [frame(t)["timestamp"] for t in clip["sample_data_tokens"]]
                moved = distances_to_reference(clip["scene"], times, ref, nusc().dataroot)
                result["can_available"] = moved is not None
                if moved is not None:
                    scale, result["ego_frames_used"] = ego_motion_scale_from_distances(r["cam_to_world"], moved, ref)
            if base_method == "class_size":
                assert center_params is not None, "class_size needs the class dimensions of geometry/fit_center.py"
                scale, result["class_size_objects"] = class_size_scale(
                    masks, m["labels"], depth, f["K"], {c: d[2] for c, d in center_params["dims"].items()})
            if base_method == "constant":
                scale = constant
            if base_method.startswith("fused_"):
                scale, diagnostics = fused_scale(base_method, model, mask_source, clip, fusion_params)
                result.update(diagnostics)
            if base_method == "ground_plane" or (base_method == "ego_or_ground" and scale is None):
                height, result["ground_inlier_share"] = ground_plane_height(depth, f["K"], near_object)
                scale = None if height is None else float(f["T_ego_sensor"][2, 3] / height)
                source = "ground_plane"
            result.update(scale=scale, scale_source=source)
            if scale is None:  # the method does not apply to this clip; its objects count as not lifted
                result["objects"] = []
                with open(f"{OUT}/lifted/{tag}/{clip['clip_id']}.json", "w") as fh:
                    json.dump(result, fh)
                print(clip["clip_id"], "no scale", flush=True)
                continue
            depth = depth * scale
            if range_corrected:
                depth = correct_depth(depth, curve)
                result["depth_correction"] = {k: v for k, v in curve.items() if k in ("kind", "gamma", "d0", "knots", "log_ratio")}

        surfaces = {}
        for k in range(len(masks)):
            mk = cv2.erode(masks[k].astype(np.uint8), kernel).astype(bool)
            if mk.sum() < MIN_PIXELS:
                mk = masks[k]
            pts = xyz[mk[lv, lu]] if model == "lidar_oracle" else unproject(mk, depth, f["K"])
            if not len(pts):
                continue  # nothing to lift: no LiDAR return in the mask, or an empty mask
            core = core_mask(masks[k])
            core_z = (xyz[core[lv, lu], 2] if model == "lidar_oracle" else depth[core & (depth > 0)])
            surfaces[k] = (pts, *robust_center(pts), core_z if len(core_z) >= CORE_MIN_POINTS else None)
        objects = []
        for k, (pts, c, n, iqr, core_z) in surfaces.items():
            label = str(m["labels"][k])
            obj = dict(track_id=int(m["track_ids"][k]), label=label, center=cam_to_ego(f, c).tolist(), n_points=n,
                       center_prior=cam_to_ego(f, c + PRIOR_OFFSET.get(label, 0.0) * c / np.linalg.norm(c)).tolist(),
                       depth_iqr=iqr, score=float(m["scores"][ref, k]), surface_z=float(c[2]),
                       depth_q=np.quantile(pts[:, 2], DEPTH_QUANTILES).tolist(),
                       core_depth_q=None if core_z is None else np.quantile(core_z, DEPTH_QUANTILES).tolist())
            # box-centre estimators (geometry/center.py): the full mask and its own bounding box, never `boxes`
            occluded = occluded_by_neighbour(masks, k, {j: s[1][2] for j, s in surfaces.items()})
            q = depth_quantile(center_params, model, label)
            z_q = float(c[2] if q["q"] is None else np.quantile(pts[:, 2], q["q"]))
            # a core too small to measure (LiDAR: often no return in it) falls back to the whole mask
            depths = {"q": z_q, "core": z_q if core_z is None else float(np.quantile(core_z, q["core"]))}
            obj["core_status"] = "few_points" if core_z is None else "ok"
            estimates, diagnostics = estimate_centres(c, pts, masks[k], f["K"], label, center_params, occluded,
                                                      depths)
            obj.update({key: cam_to_ego(f, p).tolist() for key, p in estimates.items()}, **diagnostics)
            if "gt_ann_tokens" in m:
                obj["gt_ann_token"] = str(m["gt_ann_tokens"][k])
            objects.append(obj)
        result["objects"] = objects
        with open(f"{OUT}/lifted/{tag}/{clip['clip_id']}.json", "w") as fh:
            json.dump(result, fh)
        print(clip["clip_id"], f"scale={result['scale']:.3f}", f"{len(objects)}/{len(masks)} lifted",
              flush=True)
