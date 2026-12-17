"""Per-object features and targets for the learned lifting head (geometry/lift_head.py), one file per run and shard.
Reads the lifted runs of another output set (--src, for example s2_traincal: geometry/lift.py with the centre
constants of geometry/fit_center.py, so that the training-free estimates are in the objects), the masks of the
reference frame and the reconstruction cache of this set, and for `lidar_oracle` only the projected LiDAR. Ground
truth gives only the targets (the scored objects of eval/gt_filter.py) and breakdown fields, never a feature.
Writes $OUT/features/<mask_source>/<model>__<scale_method>/shard<i>of<N>.npz with
  X (n, F) float32 and names (F,)           features (geometry/lift_head.FEATURES), NaN where undefined
  clip, scene, label, ann_token (n,) str    ann_token is '' without a scored ground-truth box
  track_id (n,) int, anchor (n, 3)          anchor `surface_bbox` in the camera frame
  target (n, 2), true_xz (n, 2)             encoded target and camera x-z projected to the anchor-height plane
  true_xy, bev_basis, bev_offset, camera_xy  exact ego-BEV supervision/projection (schema 2); never features
  range, visibility (n,)                    ground-truth BEV range (ego frame) and visibility bin, for breakdowns
  s2_xz, s2_xy (n, len(S2_KEYS), 2)          camera x-z and ego x-y training-free estimates, NaN where absent
Sharded like the stage workers (FF3D_SHARDS, FF3D_SHARD); an existing shard file with the current feature list
is skipped.
Usage: python training/lift_head_features.py <model>/<scale_method> [...] --src <output set> [--mask-source oracle_gt]"""
import argparse
import glob
import hashlib
import json
import os
import sys
import time
import uuid

import cv2
import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval", f"{CODE}/geometry"]
from can_odometry import distances_to_reference
from gt_filter import scored
from lift import ERODE_PX, MIN_PIXELS
from lift_head import (
    FEATURES,
    S2_KEYS,
    bev_target,
    encode,
    object_features,
    s2_features,
    scale_features,
    tier_of,
)
from nuscenes_io import (
    OUT,
    ROOT,
    clip_info,
    frame,
    ground_truth,
    lidar_in_camera,
    load_clips,
    nusc,
)

TOUCH_PX = 3  # another mask within this many pixels touches the object
FEATURE_SCHEMA = 2


def run_dir(run):
    return run.replace("/", "__")


def can_speed(clip):
    """Mean speed (m/s) from the first clip frame to the reference frame by wheel odometry, NaN without CAN data."""
    times = [frame(t)["timestamp"] for t in clip["sample_data_tokens"]]
    ref = clip["ref_index"]
    moved = distances_to_reference(clip["scene"], times, ref, nusc().dataroot)
    seconds = (times[ref] - times[0]) / 1e6
    if moved is None or not np.isfinite(moved[0]) or seconds <= 0:
        return np.nan
    return float(moved[0] / seconds)


def dense_sampler(depth):
    def sample(region, off):
        d = depth[off[0]:off[0] + region.shape[0], off[1]:off[1] + region.shape[1]]
        return d[region & (d > 0)]
    return sample


def sparse_sampler(lu, lv, z):
    def sample(region, off):
        sel = (lv >= off[0]) & (lv < off[0] + region.shape[0]) & (lu >= off[1]) & (lu < off[1] + region.shape[1])
        return z[sel][region[lv[sel] - off[0], lu[sel] - off[1]]]
    return sample


def clip_rows(clip, runs, src, mask_source, match_detector=False, inference_only=False):
    """Feature rows of every lifted object of one clip, per run."""
    f = frame(clip["sample_data_tokens"][clip["ref_index"]])
    W, H = f["size"]
    K, T = f["K"], f["T_ego_sensor"]
    m = np.load(f"{OUT}/masks/{mask_source}/{clip['clip_id']}.npz")
    masks = m["masks"][clip["ref_index"]]
    index = {int(t): k for k, t in enumerate(m["track_ids"])}
    assert not (match_detector and inference_only)
    gts = {} if inference_only else {g["ann_token"]: g for g in scored(ground_truth(f["token"]))}
    matched = {}
    if match_detector:
        from nuscenes.utils.splits import train
        from track_maps import evaluation_map
        assert clip["scene"] in train, "detector-target assignment is training-only"
        boxes = []
        for mk in masks:
            yy, xx = np.nonzero(mk)
            boxes.append([xx.min(), yy.min(), xx.max() + 1, yy.max() + 1] if len(xx) else [0, 0, 0, 0])
        association = evaluation_map(boxes, m["labels"], m["scores"][clip["ref_index"]], m["track_ids"], list(gts.values()))
        matched = {tid: gts[token] for token, tid in association.items()}
    pose_speed = clip_info(clip)["ego_speed"] if any(tier_of(r) != "lidar_free" for r in runs) else np.nan
    speed_can = can_speed(clip)
    kernel = np.ones((2 * ERODE_PX + 1,) * 2, np.uint8)
    union = masks.any(0)

    def to_camera(p):
        return (np.asarray(p, float) - T[:3, 3]) @ T[:3, :3]

    out, depth_cache = {}, {}
    for run in runs:
        model, scale_method = run.split("/")
        with open(f"{ROOT}/outputs/{src}/lifted/{mask_source}/{run}/{clip['clip_id']}.json") as fh:
            lifted = json.load(fh)
        rows = []
        out[run] = rows
        if lifted["scale"] is None:
            continue
        if model == "lidar_oracle":
            if "lidar" not in depth_cache:
                uv, xyz = lidar_in_camera(f["token"])
                depth_cache["lidar"] = sparse_sampler(np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int), xyz[:, 2])
            sample = depth_cache["lidar"]
        else:
            if model not in depth_cache:
                r = np.load(f"{OUT}/recon/{model}/{clip['clip_id']}.npz")
                depth_cache[model] = cv2.resize(r["depth"], (W, H), interpolation=cv2.INTER_NEAREST)
            depth = depth_cache[model] * lifted["scale"]
            if scale_method.endswith("_rc"):
                from depth_calib import correct
                depth = correct(depth, lifted["depth_correction"])
            sample = dense_sampler(depth)
        clip_fields = dict(scale_features(lifted), ego_speed=pose_speed if tier_of(run) != "lidar_free" else np.nan,
                           ego_speed_can=speed_can)
        objs = [o for o in lifted["objects"] if int(o["track_id"]) in index]
        surface_z = {index[int(o["track_id"])]: to_camera(o["center"])[2] for o in objs}
        for o in objs:
            k = index[int(o["track_id"])]
            mask = masks[k]
            eroded = cv2.erode(mask.astype(np.uint8), kernel).astype(bool)
            if eroded.sum() < MIN_PIXELS:
                eroded = mask
            c = to_camera(o["center"])
            cols = np.flatnonzero(mask.any(0))
            u_mid = (cols[0] + cols[-1]) / 2
            anchor = np.array([(u_mid - K[0, 2]) / K[0, 0] * c[2], c[1], c[2]])
            near = cv2.dilate(mask.astype(np.uint8), np.ones((2 * TOUCH_PX + 1,) * 2, np.uint8)).astype(bool) & ~mask
            touching = [j for j in surface_z if j != k and (near & masks[j]).any()]
            occluded = any(surface_z[j] < surface_z[k] - 0.5 for j in touching)  # as center.occluded_by_neighbour
            feats = object_features(mask, eroded, union & ~mask, sample, anchor, K, float(T[2, 3]), o["label"],
                                    touching=len(touching), occluded=occluded)
            if feats is None:
                continue
            feats.update(clip_fields)
            feats.update(s2_features(o, anchor[[0, 2]], to_camera))
            g = matched.get(int(o["track_id"])) if match_detector else gts.get(o.get("gt_ann_token"))
            true_xy = np.asarray(g["center"][:2]) if g else np.full(2, np.nan)
            true_xz, basis, offset = bev_target(anchor, T, true_xy)
            s2_xz = np.full((len(S2_KEYS), 2), np.nan)
            s2_xy = np.full((len(S2_KEYS), 2), np.nan)
            for i, key in enumerate(S2_KEYS):
                if key in o:
                    s2_xz[i] = to_camera(o[key])[[0, 2]]
                    s2_xy[i] = o[key][:2]
            rows.append({"X": [feats[n] for n in FEATURES], "clip": clip["clip_id"], "scene": clip["scene"],
                             "label": o["label"], "ann_token": g["ann_token"] if g else "", "track_id": int(o["track_id"]),
                             "anchor": anchor, "target": encode(anchor[[0, 2]], true_xz) if g else np.full(2, np.nan),
                             "true_xz": true_xz, "range": g["range"] if g else np.nan,
                             "visibility": g["visibility"] if g else -1, "s2_xz": s2_xz, "s2_xy": s2_xy,
                             "true_xy": true_xy, "bev_basis": basis, "bev_offset": offset, "camera_xy": T[:2, 3]})
    return out


def save(rows, path):
    arrays = {"names": np.array(FEATURES), "s2_keys": np.array(S2_KEYS),
                  "X": np.array([r["X"] for r in rows], np.float32).reshape(-1, len(FEATURES))}
    for k in ("clip", "scene", "label", "ann_token"):
        arrays[k] = np.array([r[k] for r in rows], str)
    for k, shape in (("track_id", ()), ("anchor", (3,)), ("target", (2,)), ("true_xz", (2,)), ("range", ()),
                     ("visibility", ()), ("s2_xz", (len(S2_KEYS), 2)), ("s2_xy", (len(S2_KEYS), 2)),
                     ("true_xy", (2,)), ("bev_basis", (2, 2)), ("bev_offset", (2,)), ("camera_xy", (2,))):
        arrays[k] = np.array([r[k] for r in rows], float).reshape(-1, *shape)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temp = f"{path}.{uuid.uuid4().hex}.tmp.npz"
    np.savez_compressed(temp, **arrays)
    os.replace(temp, path)


def load(run, mask_source="oracle_gt", out=OUT):
    """All shards of one run, concatenated (the shard files of one sharding only)."""
    paths = sorted(glob.glob(f"{out}/features/{mask_source}/{run_dir(run)}/shard*.npz"))
    assert paths, f"no features for {run} under {out}"
    counts = {os.path.basename(p).split("of")[1] for p in paths}
    assert len(counts) == 1 and len(paths) == int(counts.pop().split(".")[0]), f"incomplete shards for {run}: {paths}"
    parts = [dict(np.load(p)) for p in paths]
    data = {k: np.concatenate([p[k] for p in parts]) for k in parts[0] if k not in ("names", "s2_keys")}
    data["names"], data["s2_keys"] = parts[0]["names"], parts[0]["s2_keys"]
    return data


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--src", required=True, help="output set whose lifted runs are read")
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--match-detector", action="store_true", help="train only: score-ordered same-class 2D IoU >=0.3 targets")
    ap.add_argument("--inference-only", action="store_true", help="do not query object GT or create targets (detector val)")
    args = ap.parse_args()
    assert not (args.match_detector and args.inference_only)
    shards, shard = int(os.environ.get("FF3D_SHARDS", "1")), int(os.environ.get("FF3D_SHARD", "0"))
    paths = {run: f"{OUT}/features/{args.mask_source}/{run_dir(run)}/shard{shard:03d}of{shards:03d}.npz" for run in args.runs}
    def current(path):  # an existing shard counts only if it has today's feature list
        record = path + ".json"
        return (os.path.exists(path) and os.path.exists(record)
                and json.load(open(record)).get("clips_sha256") == clips_sha256
                and json.load(open(record)).get("schema") == FEATURE_SCHEMA
                and json.load(open(record)).get("match_detector", False) == args.match_detector
                and json.load(open(record)).get("inference_only", False) == args.inference_only
                and list(np.load(path)["names"]) == FEATURES)
    clips = load_clips()
    clips_sha256 = hashlib.sha256(json.dumps(clips, sort_keys=True).encode()).hexdigest()
    runs = [run for run in args.runs if not current(paths[run])]
    rows, t0 = {run: [] for run in runs}, time.time()
    for i, clip in enumerate(clips if runs else []):
        for run, r in clip_rows(clip, runs, args.src, args.mask_source, args.match_detector, args.inference_only).items():
            rows[run] += r
        if i % 20 == 0:
            print(f"{i + 1}/{len(clips)} clips, {time.time() - t0:.0f} s", flush=True)
    for run in runs:
        save(rows[run], paths[run])
        with open(paths[run] + ".json", "w") as fh:
            json.dump({"schema": FEATURE_SCHEMA, "match_detector": args.match_detector,
                           "inference_only": args.inference_only,
                           "clips_sha256": clips_sha256, "clips": [c["clip_id"] for c in clips],
                           "source": args.src, "run": run, "n_objects": len(rows[run])}, fh, indent=1)
        print(run, len(rows[run]), "objects,", sum(r["ann_token"] != "" for r in rows[run]), "with a target", flush=True)
