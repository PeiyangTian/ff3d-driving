"""MapAnything Apache in three input regimes, keeping its claimed metric units.

Usage: python geometry/recon_mapanything.py clips.json --regime images|k|kp --weights /local/hub/directory
Official preprocessing; its pixel transform uses the actual rounded image size.
The image-only regime removes K before inference. Crops are undone into original
pixels with zero depth outside the observed region; no crop is stretched to fit.
"""
import numpy as np
import torch
from PIL import Image
from recon_s5_utils import (
    as_numpy,
    clip_frames,
    elapsed,
    initialize,
    parser,
    relative_camera_poses,
    resize_crop_affine,
    restore_map,
    save_cache,
    start_timer,
)


def main():
    ap = parser("mapanything", "mapanything")
    ap.add_argument("--regime", choices=("images", "k", "kp"), default="images")
    args = ap.parse_args()
    expected = {"images": "mapanything", "k": "mapanything_k", "kp": "mapanything_kp"}[args.regime]
    if args.name == "mapanything":
        args.name = expected
    clips, out = initialize(args)
    from mapanything.models import MapAnything
    from mapanything.utils.cropping import (
        bbox_from_intrinsics_in_out,
        camera_matrix_of_crop,
    )
    from mapanything.utils.image import preprocess_inputs

    model = MapAnything.from_pretrained(args.weights, strict=True).eval().cuda()
    for clip in clips:
        path = out / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        ref = clip["ref_index"]
        frames = clip_frames(clip)
        order = [ref] + [i for i in range(len(frames)) if i != ref]
        poses = relative_camera_poses(frames, ref)
        inputs = []
        for i in order:
            with Image.open(frames[i]["path"]) as image:
                # Keep the exact same image crop across regimes. K is removed before image-only inference.
                k = frames[i]["K"].astype(np.float32)
                view = {"img": image.convert("RGB").copy(), "intrinsics": k}
            if args.regime == "kp":
                view.update(camera_poses=poses[i].astype(np.float32), is_metric_scale=torch.tensor([True]))
            inputs.append(view)
        views = preprocess_inputs(inputs)
        k_affine = as_numpy(views[0]["intrinsics"])[0] @ np.linalg.inv(inputs[0]["intrinsics"])
        original_wh = frames[ref]["size"]
        target_wh = np.array(views[0]["img"].shape[-2:][::-1])
        nominal_scale = max(target_wh / np.array(original_wh)) + 1e-8
        resized_wh = np.floor(np.array(original_wh) * nominal_scale).astype(int)
        k_resized = camera_matrix_of_crop(inputs[0]["intrinsics"], original_wh, resized_wh,
                                          scaling=nominal_scale)
        k_cropped = camera_matrix_of_crop(k_resized, resized_wh, target_wh)
        left, top, _, _ = bbox_from_intrinsics_in_out(k_resized, k_cropped, target_wh)
        affine = resize_crop_affine(original_wh, resized_wh, (left, top))
        if args.regime == "images":
            for view in views:
                del view["intrinsics"]
        t0 = start_timer()
        with torch.inference_mode():
            pred = model.infer(views, memory_efficient_inference=True, minibatch_size=1,
                               use_amp=True, amp_dtype="bf16", apply_mask=False, mask_edges=False,
                               apply_confidence_mask=False, use_multiview_confidence=False)
        seconds = elapsed(t0)
        c2w = np.full((len(frames), 4, 4), np.nan)
        c2w[order] = np.stack([as_numpy(p["camera_poses"])[0] for p in pred])
        depth = restore_map(pred[0]["depth_z"][0, ..., 0], affine, original_wh)
        conf = restore_map(pred[0]["conf"][0], affine, original_wh)
        k_saved = np.linalg.inv(affine) @ as_numpy(pred[0]["intrinsics"])[0]
        save_cache(path, depth=depth, conf=conf, K_pred=k_saved, cam_to_world=c2w, seconds=seconds,
                   metadata={"seed": args.seed, "units": "claimed metres, no external scaling", "depth_type": "z",
                                 "regime": args.regime, "input_order": order, "original_wh": original_wh,
                                 "original_to_model": affine.tolist(), "original_to_input": np.eye(3).tolist(),
                                 "upstream_intrinsics_transform": k_affine.tolist(), "resized_wh": resized_wh.tolist(),
                                 "crop_left_top": [int(left), int(top)], "pixel_mapping_version": 2,
                                 "model_hw": list(views[0]["img"].shape[-2:]), "saved_wh": original_wh,
                                 "preprocessing": "official RGB dinov2 normalization and crop/resize; inverse affine restored",
                                 "missing_border": "zero invalid depth", "masking": "disabled, dense raw output",
                                 "precision": "official bf16 AMP", "pose_direction": "camera_to_world",
                                 "weights": args.weights, "supplied_poses": "reference-camera-relative metric odometry" if args.regime == "kp" else None})
        del pred, views


if __name__ == "__main__":
    main()
