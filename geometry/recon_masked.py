"""E4 VGGT/CUT3R adapters: paint original RGB, then use the unmodified native image loader.

Usage: python geometry/recon_masked.py vggt|cut3r --mode all|ctx --fill mean|blur
       --mask-source movable_union_gdino_v1|s9_oracle_moving_v1|zero --mean-json /run/mean.json
       [--clips clips.json] [--output-name NAME] [--compare-baseline]
Names default to <model>_s9_<source>_<mode>_<fill>. Never writes a baseline cache.
The zero control runs inference independently and compares numerical arrays, excluding timing/memory.
"""
import argparse
import collections
import json
import os
import random
import sys
import time
import typing
from pathlib import Path

import numpy as np
import torch

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry")]
from nuscenes_io import OUT, ROOT, frame, load_clips
from s9_utils import metadata, painted_open, painted_paths, read_union, save_npz, sha256


def setup(model_name):
    if model_name == "vggt":
        from vggt.models.vggt import VGGT
        from vggt.utils.load_fn import load_and_preprocess_images
        from vggt.utils.pose_enc import pose_encoding_to_extri_intri
        model = VGGT.from_pretrained("facebook/VGGT-1B").to("cuda").eval()
        model.point_head = model.track_head = None

        def run(paths, ref):
            order = [ref] + list(range(ref))
            images = load_and_preprocess_images([paths[i] for i in order]).to("cuda")
            with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
                pred = model(images)
            ext, intr = pose_encoding_to_extri_intri(pred["pose_enc"].float(), images.shape[-2:])
            w2c = np.tile(np.eye(4), (len(paths), 1, 1))
            w2c[:, :3] = ext[0].cpu().numpy()
            c2w = np.full_like(w2c, np.nan)
            c2w[order] = np.linalg.inv(w2c)
            return {"depth": pred["depth"][0, 0, :, :, 0].float().cpu().numpy(),
                        "conf": pred["depth_conf"][0, 0].float().cpu().numpy(),
                        "K_pred": intr[0, 0].cpu().numpy(), "cam_to_world": c2w}
        return run
    sys.path[:0] = [f"{ROOT}/repos/CUT3R/src", f"{ROOT}/repos/CUT3R"]
    from demo import prepare_input
    from dust3r.inference import inference
    from dust3r.model import ARCroco3DStereo
    from dust3r.utils.camera import pose_encoding_to_camera
    from omegaconf import DictConfig, base, nodes
    torch.serialization.add_safe_globals([typing.Any, collections.defaultdict, dict, DictConfig,
                                         base.Metadata, base.ContainerMetadata, nodes.AnyNode])
    model = ARCroco3DStereo.from_pretrained(f"{ROOT}/weights/cut3r_512_dpt_4_64.pth").to("cuda").eval()

    def run(paths, ref):
        views = prepare_input(paths, [True]*len(paths), size=512)
        out, _ = inference(views, model, "cuda", verbose=False)
        pred = out["pred"][ref]
        poses = torch.cat([pose_encoding_to_camera(p["camera_pose"].clone()) for p in out["pred"]])
        return {"depth": pred["pts3d_in_self_view"][0, :, :, 2].float().cpu().numpy(),
                    "conf": pred["conf_self"][0].float().cpu().numpy(), "cam_to_world": poses.float().cpu().numpy()}
    return run


def compare(arrays, baseline):
    result = {}
    with np.load(baseline) as base:
        for key in ("depth", "conf", "K_pred", "cam_to_world"):
            if key not in arrays:
                continue
            a, b = arrays[key], base[key]
            result[key] = {"exact": bool(np.array_equal(a, b, equal_nan=True)),
                               "close": bool(np.allclose(a, b, rtol=1e-5, atol=1e-6, equal_nan=True)),
                               "max_abs": float(np.nanmax(np.abs(a-b)))}
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("model", choices=("vggt", "cut3r"))
    ap.add_argument("--mode", choices=("all", "ctx"), default="ctx")
    ap.add_argument("--fill", choices=("mean", "blur"), default="mean")
    ap.add_argument("--mask-source", default="movable_union_gdino_v1")
    ap.add_argument("--mean-json", required=True)
    ap.add_argument("--clips")
    ap.add_argument("--output-name")
    ap.add_argument("--compare-baseline", action="store_true")
    ap.add_argument("--input-transport", choices=("memory", "png"), default="memory")
    args = ap.parse_args()
    source = {"movable_union_gdino_v1": "det", "s9_oracle_moving_v1": "oracle", "zero": "zero"}[args.mask_source]
    name = args.output_name or f"{args.model}_s9_{source}_{args.mode}_{args.fill}"
    if not name.startswith(args.model + "_s9_"):
        ap.error("output-name must use this stream's model_s9_ namespace")
    mean_file = Path(args.mean_json)
    mean = json.loads(mean_file.read_text())["rgb_uint8"]
    config = dict(vars(args), output_name=name, mean_rgb=mean, mean_sha256=sha256(mean_file),
                  image_order="reference_first" if args.model == "vggt" else "chronological",
                  precision="bf16_autocast" if args.model == "vggt" else "fp32",
                  color="RGB", native_loader=True, blur_radius_original_px=25)
    project = Path(ROOT).parent
    manifest = project / "runs/s1/manifest.json"
    if manifest.exists():
        weights = json.loads(manifest.read_text())["weights"]
        config["weights"] = [w for w in weights if w["file"] in
                             (("model.safetensors",) if args.model == "vggt" else ("cut3r_512_dpt_4_64.pth",))
                             and (args.model != "vggt" or w["repo"] == "facebook/VGGT-1B")]
    meta = metadata(config)
    torch.cuda.set_per_process_memory_fraction(float(os.environ.get("VRAM_FRACTION", ".17")))
    seed = int(os.environ.get("FF3D_SEED", "543"))
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    runner = setup(args.model)
    temp_root = project / "runs/s9/tmp"
    temp_root.mkdir(parents=True, exist_ok=True)
    for clip in load_clips(args.clips):
        path = Path(OUT) / "recon" / name / (clip["clip_id"] + ".npz")
        if path.exists():
            continue
        tokens, ref = clip["sample_data_tokens"], clip["ref_index"]
        assert ref == len(tokens)-1, "native adapters expect last-frame reference"
        frames = [frame(t) for t in tokens]
        W, H = frames[0]["size"]
        shape = (len(tokens), H, W)
        mask_path = Path(OUT) / "masks" / args.mask_source / (clip["clip_id"] + ".npz")
        union = np.zeros(shape, bool) if source == "zero" else read_union(mask_path, shape)
        paths = [f["path"] for f in frames]
        transport = painted_open(paths, union, ref, args.mode, args.fill, mean) if args.input_transport == "memory" else \
            painted_paths(paths, union, ref, args.mode, args.fill, mean, temp_root)
        with transport as paths:
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
            tick = time.monotonic()
            arrays = runner(paths, ref)
            torch.cuda.synchronize()
            seconds = time.monotonic()-tick
        clip_meta = dict(meta, clip_id=clip["clip_id"], frame_tokens=tokens,
                         mask_sha256=None if source == "zero" else sha256(mask_path))
        control = compare(arrays, Path(OUT) / "recon" / args.model / path.name) if args.compare_baseline else {}
        if control and not all(r["close"] for r in control.values()):
            raise RuntimeError(f"Zero control differs from baseline: {clip['clip_id']} {control}")
        save_npz(path, **arrays, seconds=seconds, vram_mb=torch.cuda.max_memory_allocated()/2**20,
                 dynamic_share=union.mean((1, 2)), metadata=json.dumps(clip_meta), control=json.dumps(control))
        print(clip["clip_id"], name, f"{seconds:.3f}s", control, flush=True)


if __name__ == "__main__":
    main()
