"""Precompute the LiDAR depth targets for fine-tuning VGGT: one .npz per scene (the NAS is slow with many files).

Every keyframe of the scene with `--frames - 1` earlier CAM_FRONT frames is the reference frame of one clip
(the clip definition of datasets/make_clips.py with every keyframe a reference). The target is that keyframe's
LiDAR sweep in the reference image, from datasets/nuscenes_io.lidar_in_camera (same chain, same occlusion filter).
Each LiDAR point also gets a class code from the annotated 3D boxes it falls in (camera frame, image time):
0 none, 1 car, 2 pedestrian, 3 any other annotated object.

<out>/<scene>.npz keys (K clips, N points in all):
  clip_ids, ref_tokens (K,) str; paths (K, frames) str, image files relative to the dataroot, oldest first,
  the reference frame last; offsets (K + 1,) int64: points of clip i are [offsets[i], offsets[i + 1]);
  uv (N, 2) float32 original pixels; z (N,) float32 camera z-depth in metres; cls (N,) int8;
  cam_to_global (K, frames, 4, 4) camera-to-global pose of every frame at its own timestamp (odometry for the
  ego-motion scale check); size (2,) W, H; scene, description str.
A scene is written only when all its images and LiDAR files are on disk and fully extracted, so re-running as
archives land is safe.
Usage: python training/make_targets.py --version v1.0-trainval --dataroot <nuscenes> --split train --out <dir>
       [--workers 12] [--frames 8] [--scenes scene-0001 ...]"""
import argparse
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
import nuscenes_io  # noqa: E402

CAMERA = "CAM_FRONT"
CODES = {"car": 1, "pedestrian": 2}
SETTLED_SECONDS = 600
N = None  # the NuScenes object, loaded once in the parent and shared with the forked workers


def point_classes(ref_token, xyz):
    from nuscenes.eval.detection.utils import category_to_detection_name
    from nuscenes.utils.geometry_utils import BoxVisibility, points_in_box
    cls = np.zeros(len(xyz), np.int8)
    _, boxes, _ = N.get_sample_data(ref_token, box_vis_level=BoxVisibility.ANY)  # camera frame at image time
    # other objects first, so that a car or pedestrian box overlapping them keeps its own code
    for b in sorted(boxes, key=lambda b: category_to_detection_name(N.get("sample_annotation", b.token)["category_name"]) in CODES):
        code = CODES.get(category_to_detection_name(N.get("sample_annotation", b.token)["category_name"]), 3)
        cls[points_in_box(b, xyz.T)] = code
    return cls


def scene_targets(job):
    name, out, frames = job
    path = f"{out}/{name}.npz"
    if os.path.exists(path):
        return name, "exists", 0
    scene = next(s for s in N.scene if s["name"] == name)
    clips, tok, k = [], scene["first_sample_token"], 0
    while tok:
        sample = N.get("sample", tok)
        tokens = [sample["data"][CAMERA]]
        while len(tokens) < frames and N.get("sample_data", tokens[0])["prev"]:
            tokens.insert(0, N.get("sample_data", tokens[0])["prev"])
        if len(tokens) == frames:
            clips.append((k, tokens, N.get("sample_data", sample["data"]["LIDAR_TOP"])["filename"]))
        tok, k = sample["next"], k + 1
    # tar gives a file its archived mtime (2018) only once the file is complete, so a recent mtime means the
    # archive holding this scene is still being extracted
    settled = time.time() - SETTLED_SECONDS
    missing = sum(not os.path.exists(p) or os.path.getmtime(p) > settled
                  for _, tokens, lidar in clips
                  for p in [f"{N.dataroot}/{N.get('sample_data', t)['filename']}" for t in tokens] + [f"{N.dataroot}/{lidar}"])
    if missing:
        return name, f"incomplete ({missing} files missing or still being written)", 0
    rows = []
    for k, tokens, _ in clips:
        # the uncached projection: the per-keyframe cache of nuscenes_io would write ~28k small files into the
        # mini cache folder (its key comes from FF3D_* variables, not from the injected trainval metadata)
        uv, xyz = nuscenes_io._lidar_in_camera(tokens[-1])
        cam_to_global = np.stack([f["T_global_ego"] @ f["T_ego_sensor"] for f in map(nuscenes_io.frame, tokens)])
        rows.append((f"{name}_{CAMERA}_{k:03d}", tokens[-1], [N.get("sample_data", t)["filename"] for t in tokens],
                     uv, xyz[:, 2], point_classes(tokens[-1], xyz), cam_to_global))
    if not rows:
        return name, "no clips", 0
    W, H = nuscenes_io.frame(rows[0][1])["size"]
    np.savez(path + ".tmp.npz", clip_ids=np.array([r[0] for r in rows]), ref_tokens=np.array([r[1] for r in rows]),
             paths=np.array([r[2] for r in rows]), offsets=np.cumsum([0] + [len(r[4]) for r in rows]).astype(np.int64),
             uv=np.concatenate([r[3] for r in rows]).astype(np.float32),
             z=np.concatenate([r[4] for r in rows]).astype(np.float32),
             cls=np.concatenate([r[5] for r in rows]), cam_to_global=np.stack([r[6] for r in rows]),
             size=np.array([W, H]),
             scene=name, description=scene["description"])
    os.replace(path + ".tmp.npz", path)
    return name, "written", len(rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", default="v1.0-mini")
    ap.add_argument("--dataroot", required=True)
    ap.add_argument("--split", default="mini_train", help="an official split name from nuscenes.utils.splits")
    ap.add_argument("--scenes", nargs="*", help="restrict to these scenes (must belong to --split)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--frames", type=int, default=8)
    ap.add_argument("--workers", type=int, default=12)
    args = ap.parse_args()

    from nuscenes.nuscenes import NuScenes
    from nuscenes.utils.splits import create_splits_scenes
    t0 = time.time()
    N = NuScenes(args.version, dataroot=args.dataroot, verbose=False)
    nuscenes_io.nusc = lambda *a, **k: N  # nuscenes_io's frame() and lidar_in_camera() look this up at call time
    split = set(create_splits_scenes()[args.split])
    names = sorted(s["name"] for s in N.scene if s["name"] in split)
    if args.scenes:
        assert set(args.scenes) <= split, "every --scenes entry must be in --split"
        names = sorted(args.scenes)
    os.makedirs(args.out, exist_ok=True)
    print(f"{len(names)} scenes of {args.split}, metadata loaded in {time.time() - t0:.0f} s", flush=True)
    counts = {}
    with Pool(args.workers) as pool:
        for name, status, k in pool.imap_unordered(scene_targets, [(n, args.out, args.frames) for n in names]):
            counts[status.split(" ")[0]] = counts.get(status.split(" ")[0], 0) + 1
            if status != "exists":
                print(name, status, k, flush=True)
    print(counts, f"{time.time() - t0:.0f} s", flush=True)
