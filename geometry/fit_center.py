"""Fit the class constants of the box-centre estimators (geometry/center.py) on train scenes only.
  dims     mean length, width and height per class over every annotation of the scenes in `--split`
           (no sensor data needed)
  offsets  per class, the push along the viewing ray that puts the surface point on the box centre in BEV,
           median over the scored objects of `--run` on the clips of `--clips` that belong to `--split`:
           `center_prior_fit` pushes `center`, `center_bbox_ray` pushes `surface_bbox`. Needs a lift.py run
           (any params file, or none: `center` and `surface_bbox` do not depend on it)
  extent_fallback  per class, the mask states (`border`: cut off by the image edge, `occluded`: touches a
           nearer mask) for which `center_extent` uses the `center_bbox_ray` constant instead of its own push:
           those where the constant has the lower median BEV error on the same objects (needs a lift.py run with
           dims, which writes `extent_push_m`)
  depth_quantile  (--quantiles MODEL ...; added to an existing file, everything else kept) per model and class,
           the quantile of the mask's depths (`q`) and of the mask core's depths (`core`) whose z-depth is
           closest (median absolute difference) to the LiDAR surface median of the same object, from the runs
           <model>/lidar (model depth at the LiDAR-fitted scale) and lidar_oracle/native. A quantile well below
           0.5 means background depth bleeds into the mask
Writes a JSON that lift.py reads through FF3D_CENTER_PARAMS (no default: without it no constants are loaded).
Usage: python geometry/fit_center.py <out.json> --split train|mini_train [--clips clips.json]
           [--run lidar_oracle/native] [--mask-source oracle_gt] [--dims-only] [--quantiles MODEL ...]"""
import argparse
import json
import os
import subprocess
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval", f"{CODE}/geometry"]
from center import DEPTH_QUANTILES  # noqa: E402
from gt_filter import scored  # noqa: E402
from nuscenes_io import OUT, frame, ground_truth, load_clips, nusc  # noqa: E402

CLASSES = ("car", "pedestrian")


def split_scenes(split):
    from nuscenes.utils.splits import create_splits_scenes
    available = {s["name"] for s in nusc().scene}
    return sorted(set(create_splits_scenes()[split]) & available)


def class_dims(scenes):
    """{class: [length, width, height] means, number of annotations}. nuScenes stores wlh."""
    from nuscenes.eval.detection.utils import category_to_detection_name
    n = nusc()
    tokens = {s["token"] for s in n.scene if s["name"] in scenes}
    samples = {s["token"] for s in n.sample if s["scene_token"] in tokens}
    wlh = {c: [] for c in CLASSES}
    for a in n.sample_annotation:
        label = category_to_detection_name(a["category_name"])
        if a["sample_token"] in samples and label in wlh:
            wlh[label].append(a["size"])
    return {c: dict(lwh=np.mean(np.array(v), 0)[[1, 0, 2]].tolist(), n=len(v)) for c, v in wlh.items()}


def scored_objects(run, mask_source, clips):
    """(lifted object, its ground truth, camera position in the ego frame) for every scored object of the run."""
    out = []
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        gt = {g["ann_token"]: g for g in scored(ground_truth(f["token"]))}
        with open(f"{OUT}/lifted/{mask_source}/{run}/{clip['clip_id']}.json") as fh:
            objects = json.load(fh)["objects"]
        out += [(o, gt[o["gt_ann_token"]], f["T_ego_sensor"][:3, 3]) for o in objects
                if o.get("gt_ann_token") in gt and o["label"] in CLASSES]
    return out


def unit_ray(p, origin):
    r = np.asarray(p, float) - origin
    return r / np.linalg.norm(r)


def ray_offset(p, g, origin):
    """The push along the 3D viewing ray through p that brings p closest to the box centre g in BEV."""
    ray = unit_ray(p, origin)
    return float((np.asarray(g[:2]) - p[:2]) @ ray[:2] / (ray[:2] @ ray[:2]))


def extent_fallback(objects, d_bbox):
    """Per class, the mask states where the fitted constant along the box-centre ray beats the extent push."""
    out = {}
    for label in CLASSES:
        out[label] = []
        for status in ("border", "occluded"):
            sel = [(o, g, org) for o, g, org in objects if o["label"] == label and o.get("extent_status") == status]
            if not sel or label not in d_bbox:
                continue
            err_push, err_const = [], []
            for o, g, org in sel:
                s = np.asarray(o["surface_bbox"])
                horizontal = np.r_[s[:2] - org[:2], 0.0]
                err_push.append(np.hypot(*(s + o["extent_push_m"] * horizontal / np.linalg.norm(horizontal) - g["center"])[:2]))
                err_const.append(np.hypot(*(s + d_bbox[label] * unit_ray(s, org) - g["center"])[:2]))
            if np.median(err_const) < np.median(err_push):
                out[label].append(status)
    return out


MIN_QUANTILE_OBJECTS = 20  # fewer matched objects of a class: keep the median


def surface_z(clips, run, mask_source):
    """{(clip, gt_ann_token): lifted object} of a run."""
    out = {}
    for clip in clips:
        with open(f"{OUT}/lifted/{mask_source}/{run}/{clip['clip_id']}.json") as fh:
            for o in json.load(fh)["objects"]:
                if "gt_ann_token" in o and o["label"] in CLASSES:
                    out[clip["clip_id"], o["gt_ann_token"]] = o
    return out


def fit_quantiles(model, clips, mask_source):
    """Per class, the quantile of the model's mask depths (and of the core's) that matches the LiDAR surface."""
    lidar = surface_z(clips, "lidar_oracle/native", mask_source)
    pred = surface_z(clips, f"{model}/lidar", mask_source)
    grid = np.array(DEPTH_QUANTILES)
    fitted, report = {}, {}
    for label in CLASSES:
        for name, key in (("q", "depth_q"), ("core", "core_depth_q")):
            pairs = [(np.array(o[key]), lidar[k]["surface_z"]) for k, o in pred.items()
                     if k in lidar and o["label"] == label and o.get(key) is not None and "surface_z" in lidar[k]]
            if not pairs:
                continue
            err = np.array([zq - zl for zq, zl in pairs])  # (objects, quantiles), m
            mae = np.median(np.abs(err), 0)
            i = int(np.argmin(mae)) if len(pairs) >= MIN_QUANTILE_OBJECTS else int(np.argmin(np.abs(grid - 0.5)))
            mid = int(np.argmin(np.abs(grid - 0.5)))
            fitted.setdefault(label, {})[name] = float(grid[i])
            report.setdefault(label, {})[name] = dict(
                n=len(pairs), q=float(grid[i]), median_abs_err=float(mae[i]), median_err=float(np.median(err[:, i])),
                median_abs_err_at_median=float(mae[mid]), median_err_at_median=float(np.median(err[:, mid])))
    return fitted, report


def git_commit():
    try:
        # safe.directory: a checkout owned by another user (a Windows drive under WSL) otherwise refuses to answer
        git = ["git", "-c", f"safe.directory={CODE}", "-C", CODE]
        commit = subprocess.run(git + ["rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                                check=True).stdout.strip()
        dirty = subprocess.run(git + ["status", "--porcelain", "--untracked-files=no"], capture_output=True,
                               text=True, check=True).stdout.strip()
        return commit + ("+dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return None


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out")
    ap.add_argument("--split", required=True, help="nuScenes split whose scenes may be used: train or mini_train")
    ap.add_argument("--clips")
    ap.add_argument("--run", default="lidar_oracle/native")
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--dims-only", action="store_true")
    ap.add_argument("--quantiles", nargs="+", metavar="MODEL")
    args = ap.parse_args()
    assert "val" not in args.split, "constants are fitted on train scenes only"
    scenes = split_scenes(args.split)
    if args.quantiles:
        with open(args.out) as fh:
            params = json.load(fh)
        clips = [c for c in load_clips(args.clips) if c["scene"] in set(scenes)]
        params.setdefault("depth_quantile", {})
        params.setdefault("depth_quantile_fit", {})
        for model in args.quantiles:
            params["depth_quantile"][model], params["depth_quantile_fit"][model] = fit_quantiles(
                model, clips, args.mask_source)
        params["depth_quantile_split"], params["depth_quantile_n_clips"] = args.split, len(clips)
        params["depth_quantile_commit"] = git_commit()
        with open(args.out, "w") as fh:
            json.dump(params, fh, indent=1)
        print(json.dumps(params["depth_quantile_fit"], indent=1))
        sys.exit(0)
    params = dict(name=os.path.splitext(os.path.basename(args.out))[0], split=args.split, n_scenes_dims=len(scenes),
                  commit=git_commit(), dims={}, dims_n={}, offsets={})
    for c, d in class_dims(scenes).items():
        params["dims"][c], params["dims_n"][c] = d["lwh"], d["n"]
    if not args.dims_only:
        clips = [c for c in load_clips(args.clips) if c["scene"] in set(scenes)]
        params.update(run=args.run, mask_source=args.mask_source, clips=args.clips or f"{OUT}/clips.json",
                      n_clips=len(clips), n_scenes_offsets=len({c["scene"] for c in clips}), offsets_n={})
        objects = scored_objects(args.run, args.mask_source, clips)
        for key, name in (("center", "center_prior_fit"), ("surface_bbox", "center_bbox_ray")):
            for c in CLASSES:
                v = [ray_offset(o[key], g["center"], org) for o, g, org in objects if o["label"] == c and key in o]
                if v:
                    params["offsets"].setdefault(c, {})[name] = float(np.median(v))
                    params["offsets_n"].setdefault(c, {})[name] = len(v)
        if any("extent_push_m" in o for o, _, _ in objects):
            params["extent_fallback"] = extent_fallback(
                objects, {c: v["center_bbox_ray"] for c, v in params["offsets"].items() if "center_bbox_ray" in v})
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as fh:
        json.dump(params, fh, indent=1)
    print(json.dumps(params, indent=1))
