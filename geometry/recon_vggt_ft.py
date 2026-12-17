"""geometry/recon_vggt.py for a fine-tuned VGGT checkpoint (training/train.py). Same cache format as recon/vggt/:
writes outputs/recon/<name>/<clip_id>.npz with depth, conf, K_pred, cam_to_world, seconds, vram_mb.
`depth` is the depth head output times the checkpoint's depth_scale: metres for ft_metric (so the `native` scale
applies), VGGT units for ft_shape. The camera head is the zero-shot one, but it reads the adapted aggregator
tokens, so poses can change too (eval/pose.py measures it).
Without CKPT the zero-shot model runs through this script: a control that must reproduce recon/vggt/.
Usage: [CKPT=<ckpt.pt>] [VGGT_WEIGHTS=<dir>] python geometry/recon_vggt_ft.py <name> [clips.json]
       e.g. CKPT=$FF3D_ROOT/weights/ft/ft_metric/best.pt python geometry/recon_vggt_ft.py vggt_ft_metric"""
import os
import sys
import time

import numpy as np
import torch
from vggt.utils.load_fn import load_and_preprocess_images
from vggt.utils.pose_enc import pose_encoding_to_extri_intri

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "datasets"))
sys.path.insert(0, os.path.join(HERE, "..", "training"))
from common import load_vggt  # noqa: E402
from nuscenes_io import OUT, clip_image_paths, load_clips  # noqa: E402

name = sys.argv[1]
clips = load_clips(sys.argv[2] if len(sys.argv) > 2 else None)
out_dir = f"{OUT}/recon/{name}"
os.makedirs(out_dir, exist_ok=True)
dev = "cuda"
torch.cuda.set_per_process_memory_fraction(float(os.environ.get("VRAM_FRACTION", "0.26")))

# default: the same hub id as recon_vggt.py (resolved through HF_HOME); training used a byte-identical local copy
weights = os.environ.get("VGGT_WEIGHTS", "facebook/VGGT-1B")
model, depth_scale, state = load_vggt(weights, os.environ.get("CKPT"), dev)
print(f"weights {weights}, checkpoint {os.environ.get('CKPT')}, depth_scale {depth_scale}", flush=True)

for clip in clips:
    path = f"{out_dir}/{clip['clip_id']}.npz"
    if os.path.exists(path):
        continue
    tokens, ref = clip["sample_data_tokens"], clip["ref_index"]
    assert ref == len(tokens) - 1, "the reference frame is the last one"
    order = [ref] if os.environ.get("FF3D_REFERENCE_ONLY") == "1" else [ref] + list(range(ref))
    image_paths = clip_image_paths(clip)
    images = load_and_preprocess_images([image_paths[i] for i in order]).to(dev)
    torch.cuda.reset_peak_memory_stats()
    torch.cuda.synchronize()
    t0 = time.time()
    with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
        pred = model(images)
    torch.cuda.synchronize()
    seconds = time.time() - t0
    extrinsics, intrinsics = pose_encoding_to_extri_intri(pred["pose_enc"].float(), images.shape[-2:])
    world_to_cam = np.tile(np.eye(4), (len(order), 1, 1))
    world_to_cam[:, :3] = extrinsics[0].cpu().numpy()
    cam_to_world = np.full((len(tokens), 4, 4), np.nan)
    cam_to_world[order] = np.linalg.inv(world_to_cam)
    depth = pred["depth"][0, 0, :, :, 0].float().cpu().numpy() * depth_scale
    assert depth.ndim == 2 and np.isfinite(depth).all() and (depth > 0).all(), f"{clip['clip_id']}: invalid z-depth"
    assert np.isfinite(cam_to_world[order]).all(), f"{clip['clip_id']}: invalid observed camera poses"
    np.savez_compressed(
        path + ".tmp.npz", depth=depth,
        conf=pred["depth_conf"][0, 0].float().cpu().numpy(),
        K_pred=intrinsics[0, 0].cpu().numpy(), cam_to_world=cam_to_world,
        seconds=seconds, vram_mb=torch.cuda.max_memory_allocated() / 2**20,
        n_input_frames=len(order))
    os.replace(path + ".tmp.npz", path)
    print(f"{clip['clip_id']}  {images.shape[-2]}x{images.shape[-1]}  {seconds:.2f}s", flush=True)
print("saved to", out_dir)
