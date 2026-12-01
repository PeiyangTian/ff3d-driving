"""Run CUT3R on every clip (frames in time order, reference frame last) and cache the reference frame's depth.
CUT3R predicts a point map in each frame's own camera frame, in metres; we keep its z.
Needs setup/patches/cut3r_rope_negative_positions.patch whenever the curope CUDA extension is not compiled,
which includes CUDA machines without nvcc.
Writes outputs/recon/cut3r/<clip_id>.npz: depth, conf (h, w), cam_to_world (T, 4, 4; the world is the first
frame), seconds, vram_mb.
Usage: python geometry/recon_cut3r.py [clips.json]"""
import collections
import os
import sys
import time
import typing

import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, ROOT, frame, load_clips  # noqa: E402

sys.path[:0] = [f"{ROOT}/repos/CUT3R/src", f"{ROOT}/repos/CUT3R"]
from demo import prepare_input  # noqa: E402
from dust3r.inference import inference  # noqa: E402
from dust3r.model import ARCroco3DStereo  # noqa: E402
from dust3r.utils.camera import pose_encoding_to_camera  # noqa: E402
from omegaconf import DictConfig, base, nodes  # noqa: E402

clips = load_clips(sys.argv[1] if len(sys.argv) > 1 else None)
out_dir = f"{OUT}/recon/cut3r"
os.makedirs(out_dir, exist_ok=True)
dev = "cuda"
torch.cuda.set_per_process_memory_fraction(float(os.environ.get("VRAM_FRACTION", 0.6)))
# the checkpoint stores omegaconf objects; allow just those instead of loading with weights_only=False
torch.serialization.add_safe_globals([typing.Any, collections.defaultdict, dict, DictConfig,
                                      base.Metadata, base.ContainerMetadata, nodes.AnyNode])
model = ARCroco3DStereo.from_pretrained(f"{ROOT}/weights/cut3r_512_dpt_4_64.pth").to(dev).eval()

for clip in clips:
    path = f"{out_dir}/{clip['clip_id']}.npz"
    if os.path.exists(path):
        continue
    tokens, ref = clip["sample_data_tokens"], clip["ref_index"]
    views = prepare_input([frame(t)["path"] for t in tokens], [True] * len(tokens), size=512)
    torch.cuda.reset_peak_memory_stats()
    torch.cuda.synchronize()
    t0 = time.time()
    out, _ = inference(views, model, dev, verbose=False)
    torch.cuda.synchronize()
    seconds = time.time() - t0
    pred = out["pred"][ref]
    depth = pred["pts3d_in_self_view"][0, :, :, 2].float().cpu().numpy()
    cam_to_world = torch.cat([pose_encoding_to_camera(p["camera_pose"].clone()) for p in out["pred"]])
    np.savez_compressed(path, depth=depth, conf=pred["conf_self"][0].float().cpu().numpy(),
                        cam_to_world=cam_to_world.float().cpu().numpy(),
                        seconds=seconds, vram_mb=torch.cuda.max_memory_allocated() / 2**20)
    print(f"{clip['clip_id']}  {depth.shape[0]}x{depth.shape[1]}  {seconds:.2f}s  "
          f"{torch.cuda.max_memory_allocated() / 2**30:.2f} GB", flush=True)
print("saved to", out_dir)
