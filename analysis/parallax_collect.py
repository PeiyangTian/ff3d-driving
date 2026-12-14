"""Collect the per-point and per-object quantities of experiment E8 (stream S12) once, for any set of cached runs.

For every clip of outputs/<set>/s12/clips_common.json (analysis/parallax_clips.py) and every LiDAR point of the
reference keyframe that lands in the reference image (the occlusion-filtered projection of nuscenes_io.py):
  z                 LiDAR z-depth in the reference camera
  background        more than 5 px from every mask (eval/depth.py's definition, the pixels the scale is fitted on)
  on_object         inside a mask
  static_bg         background and outside every annotated 3D box (any category, box enlarged by 20%)
  par1, par2, par4  largest parallax (px) to the context cameras of the 12 Hz, 6 Hz and 3 Hz clips (n8, s2, s4)
  foe               angle (deg) between the point and the camera's direction of travel over the 12 Hz clip; NaN
                    when the camera moved less than 0.2 m
  e:<run>           log(scaled predicted depth / LiDAR) for every run, after that run's per-clip LiDAR scale: the
                    median of LiDAR / predicted depth over the background points (geometry/lift.py's `lidar`
                    rule, recomputed here); NaN where the prediction is not positive
Per clip: scene, ego speed, camera travel of the 12 Hz / 6 Hz / 3 Hz clips, and per run the scale and the spread
of the fit (`log_ratio_iqr`, as lift.py).
Per object with an oracle mask (Part C): its LiDAR points (inside its 3D box and its mask), the box speed, the
direction of its motion in the camera frame, the depth ratio a static-scene triangulation would give it with the
context cameras of each stride (analysis/parallax.py; box poses interpolated to the image timestamps), and the
measured median log ratio per run.
Writes outputs/<set>/s12/collect/<tag>/shard<i>of<N>.npz (points) and .json (clips and objects); an existing
shard is skipped.
Usage: python analysis/parallax_collect.py <tag> <run> [<run> ...] [--mask-source oracle_gt] [--shards N --shard i]
  run   a folder of outputs/<set>/recon/, e.g. vggt_n1 vggt cut3r_n1 dav2_metric"""
import argparse
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "datasets")]
from nuscenes_io import OUT, clip_info, frame, lidar_in_camera, load_clips, nusc
from parallax import (
    angle_to_direction,
    camera_centres,
    combined_log_ratio,
    interpolate_pose,
    max_parallax_px,
    quat_to_matrix,
    rigid_displacement,
    static_scene_depth_ratio,
)

MARGIN_PX = 5           # as eval/depth.py and geometry/lift.py
BOX_MARGIN = 1.2        # annotated boxes are enlarged by this factor before their points leave the background
OBJECT_BOX_FACTOR = 1.1  # an object's own points: inside its box enlarged by this factor and inside its mask
MIN_OBJECT_POINTS = 3
STRIDES = (1, 2, 4)
STRIDE_LIST = {1: "n8", 2: "s2", 4: "s4"}
STILL = 0.2             # m: below this the direction of travel is not defined
MOVING = 0.5            # m/s, the threshold of eval/localization.py


def poses(tokens):
    return np.stack([frame(t)["T_global_ego"] @ frame(t)["T_ego_sensor"] for t in tokens])


def scale_fit(depth, lv, lu, z, background):
    """lift.py's LiDAR scale: median LiDAR / predicted depth over background points; and the IQR of the log ratio."""
    d = depth[lv, lu]
    fit = (d > 0) & background
    if not fit.any():
        return None, None
    ratio = z[fit] / d[fit]
    q25, q75 = np.percentile(np.log(ratio), [25, 75])
    return float(np.median(ratio)), float(q75 - q25)


def annotation_track(n, ann_token, steps_back=3):
    """(timestamp, global centre, quaternion) of an instance's annotations from a few keyframes back to one ahead."""
    ann = n.get("sample_annotation", ann_token)
    chain = [ann]
    while len(chain) <= steps_back and chain[0]["prev"]:
        chain.insert(0, n.get("sample_annotation", chain[0]["prev"]))
    if ann["next"]:
        chain.append(n.get("sample_annotation", ann["next"]))
    return [(n.get("sample", a["sample_token"])["timestamp"], np.array(a["translation"]), np.array(a["rotation"]))
            for a in chain]


def box_pose(track, t, velocity):
    """Global centre and rotation matrix at time t (us): interpolation between the bracketing annotations,
    extrapolation of the nearest pair outside them, the annotated velocity if the instance has one annotation."""
    if len(track) == 1:
        t0, c0, q0 = track[0]
        v = np.nan_to_num(velocity)
        return c0 + np.array([v[0], v[1], 0.0]) * (t - t0) / 1e6, quat_to_matrix(q0)
    times = np.array([a[0] for a in track])
    k = int(np.clip(np.searchsorted(times, t) - 1, 0, len(track) - 2))
    (t0, c0, q0), (t1, c1, q1) = track[k], track[k + 1]
    c, q = interpolate_pose(t, t0, c0, q0, t1, c1, q1)
    return c, quat_to_matrix(q)


def collect_clip(clip, lists, runs, mask_source, kernel):
    from nuscenes.utils.geometry_utils import BoxVisibility, points_in_box
    n = nusc()
    cid = clip["clip_id"]
    ref_token = clip["sample_data_tokens"][clip["ref_index"]]
    f = frame(ref_token)
    W, H = f["size"]
    uv, xyz = lidar_in_camera(ref_token)
    lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
    z = xyz[:, 2]
    with np.load(f"{OUT}/masks/{mask_source}/{cid}.npz") as m:
        masks = m["masks"][clip["ref_index"]]
        mask_tokens = [str(t) for t in m["gt_ann_tokens"]] if "gt_ann_tokens" in m else [None] * len(masks)
        labels = [str(x) for x in m["labels"]]
    covered = masks.any(0)
    near = cv2.dilate(covered.astype(np.uint8), kernel).astype(bool)
    background, on_object = ~near[lv, lu], covered[lv, lu]
    _, boxes, _ = n.get_sample_data(ref_token, box_vis_level=BoxVisibility.ANY)  # camera frame, as ground_truth()
    in_any_box = np.zeros(len(z), bool)
    for b in boxes:
        in_any_box |= points_in_box(b, xyz.T, wlh_factor=BOX_MARGIN)

    ref_pose = poses([ref_token])[0]
    centres, travel = {}, {}
    for s in STRIDES:
        rec = lists[STRIDE_LIST[s]][cid]
        ctx = [rec["sample_data_tokens"][i] for i in rec["frames_used"] if i != rec["ref_index"]]
        centres[s] = camera_centres(ref_pose, poses(ctx))
        travel[s] = float(np.linalg.norm(centres[s][0]))  # the first frame is the farthest back
    fx = f["K"][0, 0]
    cols = dict(z=z, background=background, on_object=on_object, static_bg=background & ~in_any_box,
                **{f"par{s}": max_parallax_px(xyz, centres[s], fx) for s in STRIDES})
    cols["foe"] = (angle_to_direction(xyz, -centres[1][0]) if travel[1] >= STILL else np.full(len(z), np.nan))
    info = dict(clip_id=cid, scene=clip["scene"], n_points=len(z), **{f"travel{s}": travel[s] for s in STRIDES},
                **{k: v for k, v in clip_info(clip).items() if k in ("ego_speed", "night", "rain", "condition")},
                scale={}, log_ratio_iqr={})
    for run in runs:
        path = f"{OUT}/recon/{run}/{cid}.npz"
        e = np.full(len(z), np.nan)
        if os.path.exists(path):
            depth = cv2.resize(np.load(path)["depth"], (W, H), interpolation=cv2.INTER_NEAREST)
            scale, iqr = scale_fit(depth, lv, lu, z, background)
            if scale is not None:
                d = depth[lv, lu] * scale
                ok = d > 0
                e[ok] = np.log(d[ok] / z[ok])
            info["scale"][run], info["log_ratio_iqr"][run] = scale, iqr
        cols[f"e:{run}"] = e

    # Part C: objects with an oracle mask
    objects = []
    by_token = {b.token: b for b in boxes}
    T_cam_global = np.linalg.inv(ref_pose)
    t_ref = f["timestamp"]
    for k, token in enumerate(mask_tokens):
        if token is None or token not in by_token:
            continue
        box = by_token[token]
        idx = np.flatnonzero(points_in_box(box, xyz.T, wlh_factor=OBJECT_BOX_FACTOR) & masks[k][lv, lu])
        velocity = n.box_velocity(token)
        speed = None if np.isnan(velocity).any() else float(np.hypot(*velocity[:2]))
        obj = {"clip_id": cid, "scene": clip["scene"], "ann_token": token, "label": labels[k], "n_points": len(idx),
                   "speed": speed, "range": float(np.hypot(*(f["T_ego_sensor"][:3, :3] @ box.center + f["T_ego_sensor"][:3, 3])[:2])),
                   "depth": float(box.center[2]), "ego_speed": info["ego_speed"]}
        if speed is not None:  # heading of the motion in the camera's x-z plane: 0 = away from the camera
            v_cam = T_cam_global[:3, :3] @ np.array([velocity[0], velocity[1], 0.0])
            obj["motion_heading_deg"] = float(np.degrees(np.arctan2(v_cam[0], v_cam[2])))
        if len(idx) < MIN_OBJECT_POINTS:
            objects.append(obj)
            continue
        pts = xyz[idx]
        pts_global = pts @ ref_pose[:3, :3].T + ref_pose[:3, 3]
        track = annotation_track(n, token)
        c_ref, R_ref = box_pose(track, t_ref, velocity)
        obj["track_len"] = len(track)
        for s in STRIDES:
            rec = lists[STRIDE_LIST[s]][cid]
            ctx = [rec["sample_data_tokens"][i] for i in rec["frames_used"] if i != rec["ref_index"]]
            displacement = np.stack([rigid_displacement(pts_global, *box_pose(track, frame(t)["timestamp"], velocity), c_ref, R_ref)
                                     for t in ctx], 1)                                      # (N, M, 3) global
            displacement = displacement @ T_cam_global[:3, :3].T                          # rotate into the camera
            ratio = static_scene_depth_ratio(pts, centres[s], displacement)              # (N, M), NaN: no baseline
            logs = combined_log_ratio(ratio)
            # None: no context frame 0.5 m or more from the reference camera, nothing to triangulate with
            obj[f"pred{s}"] = float(np.median(logs)) if np.isfinite(logs).all() else None
            obj[f"pred{s}_infinite_share"] = float(np.mean(np.isinf(ratio[np.isfinite(ratio) | np.isinf(ratio)])))                if (~np.isnan(ratio)).any() else None
            obj[f"moved{s}"] = float(np.linalg.norm(displacement[:, 0].mean(0)))           # over the whole clip
            obj[f"static_par{s}"] = float(np.median(cols[f"par{s}"][idx]))                 # px a static point would show
        obj["measured"] = {run: (float(np.nanmedian(cols[f"e:{run}"][idx])) if np.isfinite(cols[f"e:{run}"][idx]).any()
                                 else None) for run in runs}
        objects.append(obj)
    return cols, info, objects


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tag")
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--shard", type=int, default=0)
    args = ap.parse_args()
    out_dir = f"{OUT}/s12/collect/{args.tag}"
    stem = f"{out_dir}/shard{args.shard}of{args.shards}"
    if os.path.exists(f"{stem}.json"):
        with open(f"{stem}.json") as fh:
            meta = json.load(fh)
        # a finished shard is reused only for the same runs and masks; anything else needs a new tag
        assert meta["runs"] == args.runs and meta["mask_source"] == args.mask_source, f"{stem} has other runs"
        print("exists", stem)
        return
    os.makedirs(out_dir, exist_ok=True)
    for name in ("FF3D_SHARDS", "FF3D_SHARD"):
        os.environ.pop(name, None)
    clips = load_clips(f"{OUT}/s12/clips_common.json")[args.shard::args.shards]
    lists = {v: {c["clip_id"]: c for c in load_clips(f"{OUT}/s12/clips_{v}.json")} for v in STRIDE_LIST.values()}
    kernel = np.ones((2 * MARGIN_PX + 1,) * 2, np.uint8)
    columns, infos, objects = {}, [], []
    for i, clip in enumerate(clips):
        cols, info, objs = collect_clip(clip, lists, args.runs, args.mask_source, kernel)
        cols["clip"] = np.full(len(cols["z"]), i)
        for k, v in cols.items():
            columns.setdefault(k, []).append(v)
        infos.append(info)
        objects.extend(objs)
        print(clip["clip_id"], info["n_points"], "points", len(objs), "objects", flush=True)
    arrays = {k: np.concatenate(v).astype(np.float32 if np.asarray(v[0]).dtype.kind == "f" else np.asarray(v[0]).dtype)
              for k, v in columns.items()}
    np.savez_compressed(f"{stem}.tmp.npz", **arrays)
    os.replace(f"{stem}.tmp.npz", f"{stem}.npz")
    with open(f"{stem}.tmp.json", "w") as fh:
        json.dump({"runs": args.runs, "mask_source": args.mask_source, "clips": infos, "objects": objects}, fh)
    os.replace(f"{stem}.tmp.json", f"{stem}.json")
    print("saved", stem)


if __name__ == "__main__":
    main()
