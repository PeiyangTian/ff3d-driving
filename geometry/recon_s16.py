"""Frozen single-reference metric depth adapters, RGB + calibrated K, native metres.

Usage: python geometry/recon_s16.py MODEL --clips clips.json --out OUTPUT_ROOT
       python geometry/recon_s16.py MODEL --items image_K_manifest.json --out OUTPUT_ROOT
No LiDAR, annotations, other frames, dataset ego poses or fitted scale enter inference.
Model code/weights/dependency overlays are pinned by setup/s16_models.json.
"""
import argparse
import dataclasses
import json
import os
import random
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import torch
from PIL import Image

P = Path(os.environ.get("S16_PROJECT", "/mnt/workspace/users/tianjun/research/cs543"))
W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / "datasets"), str(W / "analysis")]


def configure_paths(name):
    source = P / "runs/s16/sources"
    package = {"metric3d_v2": "metric3d", "moge2": "moge2", "unik3d": "unik3d", "depthpro": "depthpro"}.get(name)
    if package:
        sys.path.insert(0, str(source / package))
    if name == "depthpro":
        sys.path.insert(0, str(source / "depthpro/src"))
    sys.path.insert(0, str(source / "utils3d"))
    overlay = P / f"runs/s16/overlays/{name}"
    if overlay.exists():
        sys.path.insert(0, str(overlay))
    # Read-only fallback; do not import its torch/numpy ahead of the frozen shared packages.
    for site in (P / "wt/s10/.venv-unidepth/lib").glob("python*/site-packages"):
        sys.path.append(str(site))


class Adapter:
    def __init__(self, name):
        configure_paths(name)
        self.name = name
        config = json.loads((W / "setup/s16_models.json").read_text())
        self.config = config.get(name, {})
        selected = P / f"runs/s16/weights/{name}/selected.json"
        if selected.exists():
            self.config.update(json.loads(selected.read_text()))
        self.weights = P / f"runs/s16/weights/{name}" / self.config.get("filename", "unused")
        random.seed(543)
        np.random.seed(543)
        torch.manual_seed(543)
        torch.set_num_threads(4)
        assert torch.cuda.is_available() and torch.version.cuda.startswith("12.")
        torch.cuda.set_per_process_memory_fraction(26e9 / torch.cuda.get_device_properties(0).total_memory)
        if name == "metric3d_v2":
            import hubconf
            self.model = getattr(hubconf, "metric3d_"+self.config.get("backbone", "vit_giant2"))(pretrain=False)
            state = torch.load(self.weights, map_location="cpu", weights_only=False)["model_state_dict"]
            info = self.model.load_state_dict(state, strict=False)
            from s16_math import metric3d_checkpoint_keys
            metric3d_checkpoint_keys(info.missing_keys, info.unexpected_keys, self.model.depth_model.encoder.multi_output)
            self.checkpoint_defaults = info.missing_keys
        elif name == "moge2":
            from moge.model.v2 import MoGeModel
            self.model = MoGeModel.from_pretrained(self.weights)
            assert self.model.scale_head is not None, "metric checkpoint required"
        elif name == "unik3d":
            from unik3d.models import UniK3D
            cfg = json.loads((P / "runs/s16/sources/unik3d/configs/eval/vitl.json").read_text())
            self.model = UniK3D(cfg)
            self.model.load_state_dict(torch.load(self.weights, map_location="cpu", weights_only=True), strict=True)
            self.model.resolution_level = 9
        elif name == "depthpro":
            from depth_pro.depth_pro import DEFAULT_MONODEPTH_CONFIG_DICT, create_model_and_transforms
            cfg = dataclasses.replace(DEFAULT_MONODEPTH_CONFIG_DICT, checkpoint_uri=str(self.weights))
            self.model, self.transform = create_model_and_transforms(cfg, device=torch.device("cuda"))
        elif name == "unidepth_v2":
            self.weights = P / "root/weights/s5_unidepth_v2"
            self.config.update(revision="52b349b514bd8b47642f67ac78cb7b5dc5c51dd9",
                sha256="ba73d3de735302ccc64a50f1e557122050c4b1893e6060b28dba05d6af3e67c6")
            sys.path.insert(0, str(P / "root/repos/s5_unidepth"))
            from unidepth.models import UniDepthV2
            self.model = UniDepthV2.from_pretrained(str(P / "root/weights/s5_unidepth_v2"), strict=True)
            self.model.resolution_level = 9
        elif name == "dav2_metric":
            self.config["revision"] = "4eab4cf1983c2801c515804005214de56a4b67cc"
            from transformers import pipeline
            self.pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf",
                                 device="cuda")
            self.model = self.pipe.model
            from huggingface_hub import try_to_load_from_cache
            cached = try_to_load_from_cache("depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf", "model.safetensors",
                                           revision="4eab4cf1983c2801c515804005214de56a4b67cc")
            self.weights = cached if isinstance(cached, str) else "depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf (frozen S1 cache)"
        elif name == "da3_metric":
            sys.path.insert(0, str(P / "root/repos/s5_da3/src"))
            from depth_anything_3.cfg import create_object
            from depth_anything_3.utils.io.input_processor import InputProcessor
            from omegaconf import OmegaConf
            from safetensors.torch import load_file
            self.weights = P / "root/weights/s5_da3_metric"
            cfg = json.loads((self.weights / "config.json").read_text())
            assert cfg["model_name"] == "da3metric-large"
            self.model = create_object(OmegaConf.create(cfg["config"]))
            state = load_file(str(self.weights / "model.safetensors"))
            self.model.load_state_dict({k.removeprefix("model."): v for k, v in state.items()}, strict=True)
            self.processor = InputProcessor()
        else:
            raise ValueError(name)
        self.model = self.model.eval().cuda()

    @torch.inference_mode()
    def infer(self, rgb, K):
        h, w = rgb.shape[:2]
        if self.name == "metric3d_v2":
            scale = min(616 / h, 1064 / w)
            resized_wh = (int(w * scale), int(h * scale))
            im = cv2.resize(rgb, resized_wh, interpolation=cv2.INTER_LINEAR)
            top, left = (616 - im.shape[0]) // 2, (1064 - im.shape[1]) // 2
            im = cv2.copyMakeBorder(im, top, 616-im.shape[0]-top, left, 1064-im.shape[1]-left,
                                    cv2.BORDER_CONSTANT, value=[123.675, 116.28, 103.53])
            tensor = torch.as_tensor(im, device="cuda").permute(2, 0, 1).float()
            tensor = (tensor - tensor.new_tensor([123.675, 116.28, 103.53])[:, None, None]) / tensor.new_tensor(
                [58.395, 57.12, 57.375])[:, None, None]
            depth = self.model.inference({"input": tensor[None]})[0].squeeze()
            depth = depth[top:top+resized_wh[1], left:left+resized_wh[0]]
            depth = torch.nn.functional.interpolate(depth[None, None], (h, w), mode="bilinear",
                                                    align_corners=False).squeeze()
            # Official CSTM label inverse: focal at resized image / canonical focal 1000.
            depth = (depth * (float(K[0, 0]) * scale / 1000)).clamp(0, 300)
            metadata = dict(resized_wh=resized_wh, scale=scale, paddings_lt=[left, top],
                            canonical_focal=1000, checkpoint_unused_defaults=self.checkpoint_defaults,
                            preprocessing="official 616x1064 aspect resize/pad, ImageNet RGB")
        elif self.name == "moge2":
            tensor = torch.as_tensor(rgb.copy(), device="cuda").permute(2, 0, 1).float() / 255
            fov = np.degrees(2 * np.arctan(w / (2 * K[0, 0])))
            pred = self.model.infer(tensor, fov_x=float(fov), resolution_level=9, apply_mask=True)
            depth = pred["depth"]
            metadata = dict(fov_x_deg=float(fov), resolution_level=9,
                            preprocessing="official v2 infer, RGB [0,1], calibrated horizontal FoV; native metric head")
        elif self.name == "unik3d":
            from unik3d.utils.camera import Pinhole
            pred = self.model.infer(torch.as_tensor(rgb.copy(), device="cuda").permute(2, 0, 1),
                                    Pinhole(K=torch.as_tensor(K, device="cuda", dtype=torch.float32)[None]))
            depth = pred["points"][:, 2:3].squeeze()
            metadata = dict(resolution_level=9, preprocessing="official infer uint8 RGB + calibrated Pinhole, restored original HW",
                            depth_conversion="camera point-map z, never radial distance")
        elif self.name == "depthpro":
            pred = self.model.infer(self.transform(Image.fromarray(rgb)),
                                    f_px=torch.tensor(float(K[0, 0]), device="cuda"))
            depth = pred["depth"]
            metadata = dict(preprocessing="official transforms and infer; original-width calibrated fx; fp32")
        elif self.name == "unidepth_v2":
            pred = self.model.infer(torch.as_tensor(rgb.copy(), device="cuda").permute(2, 0, 1),
                                    torch.as_tensor(K, device="cuda", dtype=torch.float32))
            depth = pred["depth"].squeeze()
            metadata = dict(resolution_level=9, preprocessing="same official calibrated infer as S5")
        elif self.name == "da3_metric":
            from depth_anything_3.utils.alignment import apply_metric_scaling
            images, _, intrinsics = self.processor([rgb], intrinsics=np.asarray(K, np.float32)[None],
                process_res=504, process_res_method="upper_bound_resize", num_workers=1, sequential=True)
            images, intrinsics = images.cuda(), intrinsics.cuda().float()
            with torch.autocast("cuda", dtype=torch.bfloat16):
                pred = self.model(images[None], intrinsics=intrinsics[None], infer_gs=False)
            depth = apply_metric_scaling(pred["depth"].float(), intrinsics[None])[0, 0].squeeze()
            depth = torch.as_tensor(cv2.resize(depth.float().cpu().numpy(), (w, h), interpolation=cv2.INTER_NEAREST))
            metadata = dict(preprocessing="S5 official upper_bound_resize 504; native mean(fx,fy)/300; nearest restore",
                            precision="bf16 backbone, fp32 DPT", model_revision="4010e39f3634a45bc60553321fb49fb760bd594e")
        else:
            depth = self.pipe(Image.fromarray(rgb))["predicted_depth"].squeeze()
            metadata = dict(preprocessing="official transformers metric outdoor pipeline, no focal adjustment")
        depth = depth.detach().float().cpu().numpy().squeeze()
        if depth.shape != (h, w):
            depth = cv2.resize(depth, (w, h), interpolation=cv2.INTER_LINEAR)
        # Official validity masks can contain inf (sky); the shared cache represents invalid pixels by zero.
        depth = np.where(np.isfinite(depth) & (depth > 0), depth, 0).astype(np.float32)
        assert depth.shape == (h, w) and (depth > 0).any()
        return depth, metadata


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("model")
    ap.add_argument("--clips", type=Path)
    ap.add_argument("--items", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    if args.items:
        items = json.loads(args.items.read_text())
    else:
        from nuscenes_io import frame
        items = []
        for clip in json.loads(args.clips.read_text()):
            ref = clip["ref_index"]
            f = frame(clip["sample_data_tokens"][ref])
            items.append(dict(id=clip["clip_id"], path=f["path"], K=f["K"].tolist(), ref=ref))
    items = items[:args.limit] if args.limit else items
    adapter = Adapter(args.model)
    out = args.out / "recon" / args.model
    out.mkdir(parents=True, exist_ok=True)
    total_seconds = 0.
    for item in items:
        path = out / f"{item['id']}.npz"
        if path.exists():
            continue
        rgb = np.array(Image.open(item["path"]).convert("RGB"))
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.synchronize()
        start = time.monotonic()
        depth, meta = adapter.infer(rgb, np.asarray(item["K"], float))
        torch.cuda.synchronize()
        seconds = time.monotonic() - start
        total_seconds += seconds
        meta.update(model=args.model, seed=543, units="metres, native metric scale", depth_type="z",
                    input_order=[item.get("ref", 0)], original_wh=list(rgb.shape[1::-1]),
                    saved_wh=list(rgb.shape[1::-1]), calibrated_K=item["K"], precision="fp32 except upstream internal autocast",
                    weights=str(adapter.weights), model_revision=adapter.config.get("revision", meta.get("model_revision")))
        temp = path.with_suffix(".tmp.npz")
        np.savez_compressed(temp, depth=depth, seconds=seconds, vram_mb=torch.cuda.max_memory_allocated()/2**20,
                            metadata_json=json.dumps(meta))
        temp.replace(path)
    print(json.dumps(dict(model=args.model, input_images=len(items), new_forward_seconds=total_seconds)))


if __name__ == "__main__":
    main()
