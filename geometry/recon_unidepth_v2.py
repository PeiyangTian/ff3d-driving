"""UniDepth V2 ViT-L reference-frame metric z-depth with calibrated pinhole K.

Usage: python geometry/recon_unidepth_v2.py clips.json --weights /local/hub/directory
infer() accepts original uint8 RGB and K, performs normalization/resize/padding,
then restores depth to the original image size. No external scale or focal fix.
"""
import numpy as np
import torch
from PIL import Image
from recon_s5_utils import (
    clip_frames,
    elapsed,
    initialize,
    parser,
    resize_crop_affine,
    save_cache,
    start_timer,
)


def main():
    ap = parser("unidepth_v2", "unidepth")
    ap.add_argument("--resolution-level", type=int, default=9, choices=range(10))
    ap.add_argument("--checkpoint", help="S14 last-step in-domain checkpoint; use --name unidepth_v2_ft")
    ap.add_argument("--dependency-path", help="Read-only fallback for missing UniDepth Python dependencies")
    args = ap.parse_args()
    clips, out = initialize(args)
    if args.dependency_path:
        import sys
        sys.path.append(args.dependency_path)
    from unidepth.models import UniDepthV2
    from unidepth.models.unidepthv2.unidepthv2 import get_paddings, get_resize_factor

    model = UniDepthV2.from_pretrained(args.weights, strict=True).eval().cuda()
    if args.checkpoint:
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "training"))
        from s14_model import apply_checkpoint
        apply_checkpoint(model, args.checkpoint)
        model.eval()
    model.resolution_level = args.resolution_level
    for clip in clips:
        path = out / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        ref = clip["ref_index"]
        f = clip_frames(clip)[ref]
        with Image.open(f["path"]) as image:
            rgb = torch.from_numpy(np.array(image.convert("RGB"))).permute(2, 0, 1).cuda()
        k = torch.from_numpy(f["K"].astype(np.float32)).cuda()
        constraints = model.shape_constraints
        paddings, padded_hw = get_paddings(rgb.shape[-2:], constraints["ratio_bounds"])
        interval = (constraints["pixels_max"] - constraints["pixels_min"]) / 10
        low = constraints["pixels_min"] + args.resolution_level * interval
        resize_factor, model_hw = get_resize_factor(padded_hw, (low, low + interval))
        pad_transform = np.array([[1, 0, paddings[0]], [0, 1, paddings[2]], [0, 0, 1.]])
        pixel_transform = resize_crop_affine(padded_hw[::-1], model_hw[::-1], (0, 0)) @ pad_transform
        t0 = start_timer()
        with torch.inference_mode():
            pred = model.infer(rgb, k)
        seconds = elapsed(t0)
        depth = pred["depth"].squeeze()
        assert tuple(depth.shape) == f["size"][::-1], "infer must undo its padding/resize"
        extra = {"K_pred": pred["intrinsics"].squeeze()}
        if "confidence" in pred:
            extra["conf"] = pred["confidence"].squeeze()
        save_cache(path, depth=depth, seconds=seconds, **extra,
                   metadata={"seed": args.seed, "units": "claimed metres, no external scaling", "depth_type": "z",
                             "input_order": [ref], "original_wh": f["size"], "saved_wh": f["size"],
                             "original_to_input": np.eye(3).tolist(), "input_intrinsics": f["K"].tolist(),
                             "model_hw": list(model_hw), "paddings_lrtb": list(paddings),
                             "original_to_model_pixel_centres": pixel_transform.tolist(),
                             "official_camera_resize_factor": resize_factor,
                             "original_to_model": [[model_hw[1] / padded_hw[1], 0,
                                                    paddings[0] * model_hw[1] / padded_hw[1]],
                                                   [0, model_hw[0] / padded_hw[0],
                                                    paddings[2] * model_hw[0] / padded_hw[0]], [0, 0, 1]],
                             "preprocessing": "official infer: uint8 RGB; internal ImageNet normalization; bilinear resize/pad and calibrated K; restored output",
                             "precision": "official infer() fp16 autocast; cached depth fp32", "resolution_level": args.resolution_level,
                             "weights": args.weights, "checkpoint": args.checkpoint,
                             "training_tier": "nuScenes train LiDAR depth" if args.checkpoint else "zero-shot"})
        del pred, rgb


if __name__ == "__main__":
    main()
