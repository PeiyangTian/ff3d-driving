"""Reference-only DA3 Metric Large with calibrated focal length in native metric conversion.

Usage: python geometry/recon_da3_metric.py clips.json --weights /local/hub/directory
Use the official core network, InputProcessor and apply_metric_scaling; the API's
export/3DGS stack is not needed for depth. Canonical depth is converted to metres
by the official mean(fx,fy)/300 rule at processed resolution, with no fitted scale.
This is analytic calibration input, distinct from UniDepth's camera-conditioned network.
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch
from recon_s5_utils import (
    as_numpy,
    elapsed,
    frame,
    initialize,
    parser,
    resize_crop_affine,
    save_cache,
    start_timer,
)


def main():
    args = parser("da3_metric", "da3").parse_args()
    clips, out = initialize(args)
    sys.path.insert(0, str(Path(args.repo) / "src"))
    from depth_anything_3.cfg import create_object
    from depth_anything_3.utils.alignment import apply_metric_scaling
    from depth_anything_3.utils.io.input_processor import InputProcessor
    from omegaconf import OmegaConf
    from safetensors.torch import load_file

    weights = Path(args.weights)
    config = json.loads((weights / "config.json").read_text())
    assert config["model_name"] == "da3metric-large", "only the monocular metric checkpoint is supported"
    model = create_object(OmegaConf.create(config["config"])).eval()
    state = load_file(str(weights / "model.safetensors"))
    assert all(k.startswith("model.") for k in state), "unexpected API checkpoint prefix"
    model.load_state_dict({k.removeprefix("model."): v for k, v in state.items()}, strict=True)
    del state
    model = model.cuda()
    processor = InputProcessor()
    for clip in clips:
        path = out / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        ref = clip["ref_index"]
        f = frame(clip["sample_data_tokens"][ref])
        images, _, k = processor([f["path"]], intrinsics=f["K"][None].astype(np.float32),
                                 process_res=504, process_res_method="upper_bound_resize",
                                 num_workers=1, sequential=True)
        images, k = images.cuda(), k.cuda().float()
        t0 = start_timer()
        with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
            pred = model(images[None], intrinsics=k[None], infer_gs=False)
        depth = apply_metric_scaling(pred["depth"].float(), k[None])[0, 0].squeeze()
        seconds = elapsed(t0)
        assert tuple(depth.shape) == tuple(images.shape[-2:])
        h, w = depth.shape
        extra = {"conf": pred["depth_conf"][0, 0]} if "depth_conf" in pred else {}
        save_cache(path, depth=depth, seconds=seconds, **extra,
                   metadata={"seed": args.seed, "units": "metres after official calibrated canonical conversion",
                             "depth_type": "z", "input_order": [ref], "input_wh": [w, h],
                             "original_wh": f["size"], "input_intrinsics": f["K"].tolist(),
                             "processed_intrinsics": as_numpy(k[0]).tolist(),
                             "canonical_to_metres": float((k[0, 0, 0] + k[0, 1, 1]) / 600),
                             "original_to_input": np.diag([w / f["size"][0], h / f["size"][1], 1]).tolist(),
                             "original_to_input_pixel_centres": resize_crop_affine(f["size"], (w, h), (0, 0)).tolist(),
                             "preprocessing": "official RGB ImageNet normalization, upper_bound_resize 504, round to patch 14; no crop/pad",
                             "precision": "official bf16 backbone autocast and fp32 DPT head",
                             "intrinsics_regime": "analytic canonical focal conversion; not neural K conditioning",
                             "checkpoint_prefix_removed": "model.", "weights": args.weights})
        del pred, images


if __name__ == "__main__":
    main()
