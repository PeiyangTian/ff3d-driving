"""Run a pair model (MASt3R or MonST3R) without its global alignment on every clip and cache the reference
frame's depth and poses.
The reference frame is view 1 of every pair (reference, other), so each pair predicts its point map in the
reference camera's own frame. The cached depth is the per-pixel median over the pairs: all frames of the
clip are used, and the model stays purely feed-forward.

Poses: each pair also predicts the other image's points in the reference frame. PnP on those points and
their pixels gives the other camera's pose. PnP uses the intrinsics the point map itself implies (focal
estimated from the reference view's point map, principal point at the image centre, as DUSt3R does):
with the calibrated intrinsics the translation absorbs the mismatch and the baseline comes out wrong.
Every pair has its own scale, so each translation is multiplied by median(fused depth / that pair's
depth), which puts all poses in the units of the cached depth.

Writes outputs/recon/<model>/<clip_id>.npz: depth, conf (h, w), cam_to_world (T, 4, 4; the world is the
reference camera; NaN where PnP failed), focal_implied (per pair, model pixels), seconds, vram_mb. Depth is
in the model's own units. MASt3R claims these are metres; MonST3R does not. MonST3R's full pipeline (a
window of pairs plus an optimisation with optical flow) is a different, much heavier thing and is not run here.
Usage: python geometry/recon_pairs.py <mast3r|monst3r> [clips.json]"""
import hashlib
import os
import sys
import time

import cv2
import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, ROOT, clip_image_paths, load_clips  # noqa: E402

MODEL = sys.argv[1] if len(sys.argv) > 1 else ""
assert MODEL in ("mast3r", "monst3r"), __doc__
# both repos ship their own `dust3r` package, so only one of them can be on the path
sys.path[:0] = [f"{ROOT}/repos/mast3r", f"{ROOT}/repos/mast3r/dust3r"] if MODEL == "mast3r" else [f"{ROOT}/repos/monst3r"]
from dust3r.inference import inference  # noqa: E402
from dust3r.post_process import estimate_focal_knowing_depth  # noqa: E402
from dust3r.utils.image import load_images  # noqa: E402


def pnp_pose(points, conf, K, step=4):
    """Camera-to-reference pose of a view from its pixels and their predicted 3D points in the reference frame
    (H, W, 3). Uses the more confident half of a subsampled grid. Returns a 4x4 matrix, or NaNs on failure."""
    H, W = conf.shape
    v, u = (a.ravel() for a in np.mgrid[0:H:step, 0:W:step])
    keep = conf[v, u] >= np.median(conf[v, u])
    ok, rvec, tvec, _ = cv2.solvePnPRansac(points[v, u][keep].astype(np.float64),
                                           np.stack([u, v], 1)[keep].astype(np.float64), K, None,
                                           iterationsCount=100, reprojectionError=5, flags=cv2.SOLVEPNP_SQPNP)
    T = np.full((4, 4), np.nan)
    if ok:
        R = cv2.Rodrigues(rvec)[0]  # reference frame -> this camera
        T = np.eye(4)
        T[:3, :3], T[:3, 3] = R.T, -R.T @ tvec[:, 0]
    return T


if __name__ == "__main__":
    clips = load_clips(sys.argv[2] if len(sys.argv) > 2 else None)
    out_dir = f"{OUT}/recon/{MODEL}"
    os.makedirs(out_dir, exist_ok=True)
    dev = "cuda"
    torch.cuda.set_per_process_memory_fraction(float(os.environ.get("VRAM_FRACTION", 0.6)))
    if MODEL == "mast3r":
        from mast3r.model import AsymmetricMASt3R as Model
        weights = "naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric"
    else:
        from dust3r.model import AsymmetricCroCo3DStereo as Model
        weights = "Junyi42/MonST3R_PO-TA-S-W_ViTLarge_BaseDecoder_512_dpt"
    model = Model.from_pretrained(weights).to(dev).eval()

    for clip in clips:
        path = f"{out_dir}/{clip['clip_id']}.npz"
        if os.path.exists(path):
            continue
        # Incremental archive batches must not change PnP sampling for a clip.
        seed_text = f"{os.environ.get('FF3D_SEED', '543')}:{clip['clip_id']}"
        pnp_seed = int.from_bytes(hashlib.sha256(seed_text.encode()).digest()[:4], "big") & 0x7fffffff
        tokens, ref = clip["sample_data_tokens"], clip["ref_index"]
        views = load_images(clip_image_paths(clip), size=512, verbose=False)
        others = [i for i in range(len(tokens)) if i != ref]
        pairs = [(views[ref], views[i]) for i in others]
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.synchronize()
        t0 = time.time()
        out = inference(pairs, model, dev, batch_size=len(pairs), verbose=False)
        torch.cuda.synchronize()
        seconds = time.time() - t0

        z = out["pred1"]["pts3d"][..., 2].float()  # (pairs, h, w): the reference frame's depth, once per pair
        depth = z.median(0).values
        h, w = depth.shape
        cam_to_world = np.full((len(tokens), 4, 4), np.nan)
        cam_to_world[ref] = np.eye(4)
        centre = torch.tensor([w / 2, h / 2])
        focals = estimate_focal_knowing_depth(out["pred1"]["pts3d"].float(), centre, focal_mode="weiszfeld")
        for k, i in enumerate(others):
            cv2.setRNGSeed((pnp_seed + i) & 0x7fffffff)
            K = np.array([[float(focals[k]), 0, w / 2], [0, float(focals[k]), h / 2], [0, 0, 1]])
            T = pnp_pose(out["pred2"]["pts3d_in_other_view"][k].float().numpy(), out["pred2"]["conf"][k].float().numpy(), K)
            T[:3, 3] *= float((depth / z[k]).median())  # this pair's units -> units of the fused depth
            cam_to_world[i] = T
        np.savez_compressed(path, depth=depth.numpy(), conf=out["pred1"]["conf"].float().mean(0).numpy(),
                            cam_to_world=cam_to_world, focal_implied=focals.numpy(), seconds=seconds,
                            vram_mb=torch.cuda.max_memory_allocated() / 2**20, pnp_seed=pnp_seed)
        print(f"{clip['clip_id']}  {h}x{w}  {len(pairs)} pairs  {seconds:.2f}s  "
              f"{torch.cuda.max_memory_allocated() / 2**30:.2f} GB", flush=True)
    print("saved to", out_dir)
