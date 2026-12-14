"""Cache VGGT-Omega reference depth and OpenCV camera-to-world poses.

Usage: python geometry/recon_vggt_omega.py clips.json --weights /path/vggt_omega_1b_416_reproduce.pt
The default is the official 416 reproduction checkpoint, bf16, reference first.
Uniform nuScenes images need no crop/padding; reject unsupported image geometry.
"""
import numpy as np
import torch
from recon_s5_utils import (
    as_numpy,
    clip_frames,
    elapsed,
    initialize,
    parser,
    resize_crop_affine,
    save_cache,
    start_timer,
)


def main():
    ap = parser("vggt_omega", "vggt_omega")
    ap.add_argument("--resolution", type=int, default=416)
    args = ap.parse_args()
    clips, out = initialize(args)
    from vggt_omega.models import VGGTOmega
    from vggt_omega.utils.load_fn import load_and_preprocess_images
    from vggt_omega.utils.pose_enc import encoding_to_camera

    model = VGGTOmega().eval()
    model.load_state_dict(torch.load(args.weights, map_location="cpu", weights_only=True), strict=True)
    model = model.cuda()
    for clip in clips:
        path = out / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        ref = clip["ref_index"]
        order = [ref] + [i for i in range(len(clip["sample_data_tokens"])) if i != ref]
        frames = [clip_frames(clip)[i] for i in order]
        width, height = frames[0]["size"]
        assert all(f["size"] == (width, height) for f in frames), "would introduce padding"
        assert 0.5 <= height / width <= 2.0, "would introduce cropping"
        images = load_and_preprocess_images([f["path"] for f in frames],
                                            image_resolution=args.resolution).cuda()
        t0 = start_timer()
        with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
            pred = model(images)
        seconds = elapsed(t0)
        extrinsics, intrinsics = encoding_to_camera(pred["pose_enc"].float(), images.shape[-2:])
        w2c = np.tile(np.eye(4), (len(order), 1, 1))
        w2c[:, :3] = as_numpy(extrinsics[0])
        c2w = np.full_like(w2c, np.nan)
        c2w[order] = np.linalg.inv(w2c)
        h, w = images.shape[-2:]
        save_cache(path, depth=pred["depth"][0, 0, ..., 0], conf=pred["depth_conf"][0, 0],
                   K_pred=intrinsics[0, 0], cam_to_world=c2w, seconds=seconds,
                   metadata={"seed": args.seed, "units": "arbitrary", "depth_type": "z", "input_order": order,
                                 "input_wh": [w, h], "original_wh": [width, height],
                                 "original_to_input": np.diag([w / width, h / height, 1]).tolist(),
                                 "original_to_input_pixel_centres": resize_crop_affine((width, height), (w, h), (0, 0)).tolist(),
                                 "preprocessing": "official balanced BICUBIC resize; RGB/255; no crop or padding",
                                 "precision": "bf16 autocast", "pose_direction": "inverted world_to_camera",
                                 "checkpoint": args.weights, "resolution": args.resolution})
        del pred, images


if __name__ == "__main__":
    main()
