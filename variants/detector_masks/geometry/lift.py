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
                native: no scaling (metric models, lidar_oracle)
  mask_source   oracle_gt | gdino_sam2
Usage: python geometry/lift.py <model> <scale_method> <mask_source> [clips.json]"""
import json
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, cam_to_ego, frame, lidar_in_camera, load_clips  # noqa: E402

ERODE_PX = 5     # shrink masks (about 1.6 px at model resolution) so depth edges do not leak in
MIN_PIXELS = 30  # below this the eroded mask is too small and the full mask is used
# `center` is the median of the visible surface, not the box centre. `center_prior` pushes it along the
# viewing ray by half the mean nuScenes box width of the class: a fixed prior, not fitted to anything.
PRIOR_OFFSET = {"car": 0.98, "pedestrian": 0.34}
MIN_BASELINE = 0.5  # m: a frame nearer than this to the reference camera says nothing reliable about scale
SCALE_METHODS = ("lidar", "ground_plane", "ego_motion", "ego_or_ground", "mono_depth", "mono_depth_focal", "native")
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
    ratios = []
    for i in range(len(pred)):
        if i == ref or not np.isfinite(pred[i]).all():
            continue
        moved = np.linalg.norm(true[i, :3, 3] - true[ref, :3, 3])
        predicted = np.linalg.norm(pred[i, :3, 3] - pred[ref, :3, 3])
        if moved >= min_baseline and predicted > 1e-9:
            ratios.append(moved / predicted)
    return (float(np.median(ratios)), len(ratios)) if ratios else (None, 0)


if __name__ == "__main__":
    model, scale_method, mask_source = sys.argv[1:4]
    assert scale_method in SCALE_METHODS, __doc__
    clips = load_clips(sys.argv[4] if len(sys.argv) > 4 else None)
    tag = f"{mask_source}/{model}/{scale_method}"
    os.makedirs(f"{OUT}/lifted/{tag}", exist_ok=True)
    kernel = np.ones((2 * ERODE_PX + 1,) * 2, np.uint8)

    for clip in clips:
        if os.path.exists(f"{OUT}/lifted/{tag}/{clip['clip_id']}.json"):
            continue
        ref = clip["ref_index"]
        f = frame(clip["sample_data_tokens"][ref])
        W, H = f["size"]
        m = np.load(f"{OUT}/masks/{mask_source}/{clip['clip_id']}.npz")
        masks = m["masks"][ref]
        uv, xyz = lidar_in_camera(f["token"])
        lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
        # the scored objects must not help set their own scale: a margin around them stays out of every fit
        near_object = cv2.dilate(masks.any(0).astype(np.uint8), kernel).astype(bool)
        result = dict(clip_id=clip["clip_id"], model=model, scale_method=scale_method, scale=1.0)

        if model != "lidar_oracle":
            r = np.load(f"{OUT}/recon/{model}/{clip['clip_id']}.npz")
            depth = cv2.resize(r["depth"], (W, H), interpolation=cv2.INTER_NEAREST)
            if "K_pred" in r:
                result["focal_pred_over_true"] = float(r["K_pred"][0, 0] * W / r["depth"].shape[1] / f["K"][0, 0])
            scale, source = (1.0, "native") if scale_method == "native" else (None, scale_method)
            if scale_method == "lidar":
                d = depth[lv, lu]
                fit = (d > 0) & ~near_object[lv, lu]
                ratio = xyz[fit, 2] / d[fit]
                scale = float(np.median(ratio))
                q25, q75 = np.percentile(np.log(ratio), [25, 75])
                result["log_ratio_iqr"] = float(q75 - q25)
            if scale_method in ("mono_depth", "mono_depth_focal"):
                metric = cv2.resize(np.load(f"{OUT}/recon/{MONO_DEPTH_MODEL}/{clip['clip_id']}.npz")["depth"], (W, H),
                                    interpolation=cv2.INTER_NEAREST)
                fit = (depth > 0) & (metric > 0) & (metric < MONO_DEPTH_MAX) & ~near_object
                fit &= np.indices(fit.shape).sum(0) % 4 == 0  # a quarter of the pixels is plenty
                scale = float(np.median(metric[fit] / depth[fit])) if fit.sum() >= 1000 else None
                if scale is not None and scale_method == "mono_depth_focal":
                    result["focal_correction"] = float(f["K"][1, 1] * MONO_DEPTH_INPUT_HEIGHT / H / MONO_DEPTH_TRAIN_FOCAL)
                    scale *= result["focal_correction"]
            if scale_method in ("ego_motion", "ego_or_ground"):
                assert "cam_to_world" in r, f"{model} has no predicted poses in its cache"
                frames = [frame(t) for t in clip["sample_data_tokens"]]
                odometry = np.stack([q["T_global_ego"] @ q["T_ego_sensor"] for q in frames])
                scale, result["ego_frames_used"] = ego_motion_scale(r["cam_to_world"], odometry, ref)
                source = "ego_motion"
            if scale_method == "ground_plane" or (scale_method == "ego_or_ground" and scale is None):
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

        objects = []
        for k in range(len(masks)):
            mk = cv2.erode(masks[k].astype(np.uint8), kernel).astype(bool)
            if mk.sum() < MIN_PIXELS:
                mk = masks[k]
            pts = xyz[mk[lv, lu]] if model == "lidar_oracle" else unproject(mk, depth, f["K"])
            if not len(pts):
                continue  # nothing to lift: no LiDAR return in the mask, or an empty mask
            c, n, iqr = robust_center(pts)
            label = str(m["labels"][k])
            obj = dict(track_id=int(m["track_ids"][k]), label=label, center=cam_to_ego(f, c).tolist(), n_points=n,
                center_prior=cam_to_ego(f, c + PRIOR_OFFSET.get(label, 0.0) * c / np.linalg.norm(c)).tolist(),
                       depth_iqr=iqr, score=float(m["scores"][ref, k]))
            if "gt_ann_tokens" in m:
                obj["gt_ann_token"] = str(m["gt_ann_tokens"][k])
            objects.append(obj)
        result["objects"] = objects
        with open(f"{OUT}/lifted/{tag}/{clip['clip_id']}.json", "w") as fh:
            json.dump(result, fh)
        print(clip["clip_id"], f"scale={result['scale']:.3f}", f"{len(objects)}/{len(masks)} lifted",
              flush=True)
