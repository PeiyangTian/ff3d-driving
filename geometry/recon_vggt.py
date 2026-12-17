"""Run VGGT on every clip and cache what lifting needs from the reference frame.
Writes outputs/recon/vggt/<clip_id>.npz:
  depth, conf   (h, w) camera z-depth of the reference frame at model resolution, in the model's own units
  K_pred        (3, 3) predicted intrinsics of the reference frame at model resolution
  cam_to_world  (T, 4, 4) predicted camera poses per clip frame (OpenCV camera axes, model units; the
                world is the reference camera; NaN for frames that were not used)
  seconds, vram_mb
With N_FRAMES=n only the last n frames of each clip are used and the output folder is vggt_n<n>
(n = 1 is VGGT as a single-image depth model: no motion cues, and no moving objects to confuse it).
Usage: [N_FRAMES=n] python geometry/recon_vggt.py [clips.json]"""
import os
import sys
import time

import numpy as np
import torch
from vggt.models.vggt import VGGT
from vggt.utils.load_fn import load_and_preprocess_images
from vggt.utils.pose_enc import pose_encoding_to_extri_intri

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, clip_image_paths, load_clips  # noqa: E402

clips = load_clips(sys.argv[1] if len(sys.argv) > 1 else None)
n_frames = int(os.environ.get("N_FRAMES", 0))
out_dir = f"{OUT}/recon/vggt" + (f"_n{n_frames}" if n_frames else "")
os.makedirs(out_dir, exist_ok=True)
dev = "cuda"
# Hard cap so an oversized run fails with a normal OOM instead of spilling into shared memory (WSL2).
torch.cuda.set_per_process_memory_fraction(float(os.environ.get("VRAM_FRACTION", 0.6)))

model = VGGT.from_pretrained("facebook/VGGT-1B").to(dev).eval()
model.point_head = model.track_head = None  # we lift from the depth head, which the authors report is more accurate

for clip in clips:
    path = f"{out_dir}/{clip['clip_id']}.npz"
    if os.path.exists(path):
        continue
    tokens, ref = clip["sample_data_tokens"], clip["ref_index"]
    first = ref + 1 - n_frames if n_frames else 0
    assert first >= 0 and ref == len(tokens) - 1, "frame subsetting assumes the reference frame is the last one"
    order = [ref] + list(range(first, ref))  # VGGT's first image defines the reference frame
    paths = clip_image_paths(clip)
    images = load_and_preprocess_images([paths[i] for i in order]).to(dev)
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
    np.savez_compressed(
        path, depth=pred["depth"][0, 0, :, :, 0].float().cpu().numpy(),
        conf=pred["depth_conf"][0, 0].float().cpu().numpy(),
        K_pred=intrinsics[0, 0].cpu().numpy(), cam_to_world=cam_to_world,
        seconds=seconds, vram_mb=torch.cuda.max_memory_allocated() / 2**20)
    print(f"{clip['clip_id']}  {images.shape[-2]}x{images.shape[-1]}  {seconds:.2f}s  "
          f"{torch.cuda.max_memory_allocated() / 2**30:.2f} GB", flush=True)
print("saved to", out_dir)
