"""Cache original Pi3 local z-depth and camera-to-world poses (not Pi3X).

Usage: python geometry/recon_pi3.py clips.json --weights /path/model.safetensors [--frames n]
--frames n keeps only the n frames ending at the reference frame (output folder pi3_n<n>; poses of the
unused frames are NaN), as N_FRAMES does for VGGT.
RGB [0,1], official 255000-pixel plain LANCZOS resize to multiples of 14;
ImageNet normalization is internal to Pi3. Time order; no fixed reference view.
Inference uses bf16 autocast with the official fp32 geometry heads.
"""
import math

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


def input_size(width, height, pixel_limit=255000):
    scale = math.sqrt(pixel_limit / (width * height))
    w, h = width * scale, height * scale
    k, m = round(w / 14), round(h / 14)
    while k * m * 14**2 > pixel_limit:
        if k / m > w / h:
            k -= 1
        else:
            m -= 1
    return max(1, k) * 14, max(1, m) * 14


def main():
    ap = parser("pi3", "pi3")
    ap.add_argument("--frames", type=int, default=0, help="use only the n frames ending at the reference; 0 = all")
    args = ap.parse_args()
    if args.frames and args.name == "pi3":
        args.name = f"pi3_n{args.frames}"
    clips, out = initialize(args)
    from pi3.models.pi3 import Pi3
    from safetensors.torch import load_file

    model = Pi3().eval()
    model.load_state_dict(load_file(args.weights), strict=True)
    model = model.cuda()
    for clip in clips:
        path = out / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        all_frames = clip_frames(clip)
        ref = clip["ref_index"]
        used = list(range(ref - args.frames + 1, ref + 1)) if args.frames else list(range(len(all_frames)))
        assert used[0] >= 0, f"{clip['clip_id']}: fewer than {args.frames} frames up to the reference"
        frames = [all_frames[i] for i in used]
        size = input_size(*frames[0]["size"])
        images = []
        for f in frames:
            with Image.open(f["path"]) as image:
                images.append(np.array(image.convert("RGB").resize(size, Image.Resampling.LANCZOS)))
        images = torch.from_numpy(np.stack(images)).permute(0, 3, 1, 2).cuda().float() / 255
        t0 = start_timer()
        with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
            pred = model(images[None])
        seconds = elapsed(t0)
        r = used.index(ref)
        c2w = np.full((len(all_frames), 4, 4), np.nan)
        c2w[used] = pred["camera_poses"][0].float().cpu().numpy()
        save_cache(path, depth=pred["local_points"][0, r, ..., 2],
                   conf=pred["conf"][0, r, ..., 0].sigmoid(),
                   cam_to_world=c2w, seconds=seconds,
                   metadata={"seed": args.seed, "model": "original Pi3", "units": "arbitrary", "depth_type": "z",
                                 "input_order": used, "input_wh": size, "original_wh": frames[0]["size"],
                                 "original_to_input": np.diag([size[0] / frames[0]["size"][0],
                                                            size[1] / frames[0]["size"][1], 1]).tolist(),
                                 "original_to_input_pixel_centres": resize_crop_affine(frames[0]["size"], size, (0, 0)).tolist(),
                                 "preprocessing": "RGB/255; plain LANCZOS resize; internal ImageNet normalization",
                                 "precision": "bf16 autocast, fp32 geometry heads", "pose_direction": "camera_to_world"})
        del pred, images


if __name__ == "__main__":
    main()
