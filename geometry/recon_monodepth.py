"""Metric monocular depth for the reference frame of every clip (Depth Anything V2 Metric, outdoor, large).
One image in, depth in metres out: no other frames and no intrinsics. Used in two ways: as the baseline
"per-frame lifting with a metric depth model" (lift with scale `native`), and as a LiDAR-free scale source
for the reconstruction models (`mono_depth` in lift.py).
Writes outputs/recon/dav2_metric/<clip_id>.npz: depth (h, w), seconds, vram_mb.
Usage: python geometry/recon_monodepth.py [clips.json]"""
import os
import sys
import time

import numpy as np
import torch
from PIL import Image
from transformers import pipeline

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, frame, load_clips  # noqa: E402

clips = load_clips(sys.argv[1] if len(sys.argv) > 1 else None)
out_dir = f"{OUT}/recon/dav2_metric"
os.makedirs(out_dir, exist_ok=True)
torch.cuda.set_per_process_memory_fraction(float(os.environ.get("VRAM_FRACTION", 0.6)))
pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf", device="cuda")

for clip in clips:
    path = f"{out_dir}/{clip['clip_id']}.npz"
    if os.path.exists(path):
        continue
    image = Image.open(frame(clip["sample_data_tokens"][clip["ref_index"]])["path"]).convert("RGB")
    torch.cuda.reset_peak_memory_stats()
    torch.cuda.synchronize()
    t0 = time.time()
    depth = pipe(image)["predicted_depth"]
    torch.cuda.synchronize()
    seconds = time.time() - t0
    depth = depth.squeeze().float().cpu().numpy()
    np.savez_compressed(path, depth=depth, seconds=seconds, vram_mb=torch.cuda.max_memory_allocated() / 2**20)
    print(f"{clip['clip_id']}  {depth.shape[0]}x{depth.shape[1]}  {depth.min():.1f}-{depth.max():.1f} m  {seconds:.2f}s  "
          f"{torch.cuda.max_memory_allocated() / 2**30:.2f} GB", flush=True)
print("saved to", out_dir)
