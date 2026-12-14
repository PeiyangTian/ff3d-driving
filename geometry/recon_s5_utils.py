"""Shared CLI, resource cap and cache validation for the S5 inference adapters."""
import argparse
import json
import os
import random
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
from nuscenes_io import OUT, ROOT, clip_frames, frame, load_clips  # noqa: F401


def parser(name, repo):
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="?")
    ap.add_argument("--repo", default=f"{ROOT}/repos/s5_{repo}")
    ap.add_argument("--weights", required=True)
    ap.add_argument("--name", default=name)
    ap.add_argument("--limit", type=int, default=0, help="smoke subset; 0 means all")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--memory-gb", type=float, default=27, help="decimal GB of torch allocations")
    return ap


def initialize(args):
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    assert torch.cuda.is_available(), "GPU inference is required"
    total = torch.cuda.get_device_properties(0).total_memory
    assert 0 < args.memory_gb <= 27, "leave room for CUDA context within the 30 GB share"
    torch.cuda.set_per_process_memory_fraction(args.memory_gb * 1e9 / total)
    torch.set_num_threads(4)
    sys.path.insert(0, args.repo)
    clips = load_clips(args.clips)
    if args.limit:
        clips = clips[:args.limit]
    out = Path(OUT) / "recon" / args.name
    out.mkdir(parents=True, exist_ok=True)
    return clips, out


def start_timer():
    torch.cuda.reset_peak_memory_stats()
    torch.cuda.synchronize()
    return time.perf_counter()


def elapsed(t0):
    torch.cuda.synchronize()
    return time.perf_counter() - t0


def as_numpy(value):
    return value.detach().float().cpu().numpy() if torch.is_tensor(value) else np.asarray(value)


def relative_camera_poses(frames, ref):
    """OpenCV camera-to-reference-camera poses, at each camera's own timestamp, in metres."""
    poses = np.stack([f["T_world_cam"] if "T_world_cam" in f else f["T_global_ego"] @ f["T_ego_sensor"]
                      for f in frames])
    return np.linalg.inv(poses[ref]) @ poses


def restore_map(value, original_to_model, original_wh):
    """Undo a model's crop/resize; pixels outside its field of view stay invalid (zero)."""
    return cv2.warpAffine(as_numpy(value), np.linalg.inv(original_to_model)[:2], tuple(original_wh),
                          flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def resize_crop_affine(original_wh, resized_wh, crop_left_top):
    """PIL/OpenCV pixel-centre transform using actual integer resize dimensions."""
    sx, sy = np.asarray(resized_wh, float) / np.asarray(original_wh)
    left, top = crop_left_top
    return np.array([[sx, 0, (sx - 1) / 2 - left], [0, sy, (sy - 1) / 2 - top], [0, 0, 1.]])


def save_cache(path, *, depth, seconds, metadata, **arrays):
    depth = as_numpy(depth)
    assert depth.ndim == 2 and np.isfinite(depth).all(), f"invalid depth: {depth.shape}"
    assert (depth > 0).any(), "no positive z-depth"
    arrays = {k: as_numpy(v) for k, v in arrays.items()}
    if "conf" in arrays:
        assert arrays["conf"].shape == depth.shape
    if "cam_to_world" in arrays:
        poses = arrays["cam_to_world"]
        assert poses.ndim == 3 and poses.shape[1:] == (4, 4)
        used = np.isfinite(poses).all((1, 2))
        assert np.allclose(poses[used, 3], [0, 0, 0, 1], atol=1e-4)
    vram_mb = torch.cuda.max_memory_allocated() / 2**20
    # A partial write must never look like a reusable completed cache.
    tmp = path.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, depth=depth, seconds=seconds, vram_mb=vram_mb,
                        metadata_json=json.dumps(metadata, sort_keys=True), **arrays)
    os.replace(tmp, path)
    print(f"{path.stem} {depth.shape} {seconds:.3f}s {vram_mb:.0f} MiB", flush=True)
