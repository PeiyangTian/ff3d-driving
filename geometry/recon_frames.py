"""Run VGGT, CUT3R or Pi3 on the frame variants of experiment E8 (analysis/parallax_clips.py) and cache the
reference frame, in the cache format of docs/interfaces.md section 4.

Reads outputs/<set>/s12/clips_<variant>.json. Writes outputs/<set>/recon/<model>_<variant>/<clip_id>.npz:
  depth, conf      (h, w) reference-frame z-depth and confidence at model resolution, model units
  cam_to_world     (8, 4, 4) predicted poses for the frames of the variant's clip record (OpenCV axes, model
                   units), NaN rows for frames the model did not see. For s2 / s4 the rows belong to the strided
                   tokens, so pose and ego-motion evaluation must use clips_<variant>.json
  K_pred           VGGT only: predicted intrinsics of the reference frame at model resolution
  sample_data_tokens, input_order, seconds, vram_mb
Each model sees exactly what its standard wrapper feeds it, only with other frames:
  vggt   recon_vggt.py: the reference image first (it defines the world frame), depth head, bf16 autocast
  cut3r  recon_cut3r.py: frames in time order with the reference last (its state has seen the whole clip)
  pi3    stream S5's recon_pi3.py (branch s/s5): plain LANCZOS resize to 255,000 pixels in multiples of 14,
         reference last; Pi3 has no reference view
Shuffled variants permute only the context frames; the reference stays where the model expects it.
Images of all requested variants of a clip are decoded once. Every output that exists is skipped.
Usage: python geometry/recon_frames.py <vggt|cut3r|pi3> <variant> [<variant> ...] [--limit N]
  env VRAM_GB (default 14) caps torch allocations; FF3D_SHARDS / FF3D_SHARD split the clips."""
import argparse
import collections
import json
import math
import os
import sys
import time
import typing

import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, ROOT, frame, load_clips

PI3_WEIGHTS = os.environ.get("PI3_WEIGHTS", "/mnt/workspace/shared/pretrained_models/Pi3/model.safetensors")
PI3_REPO = os.environ.get("PI3_REPO", f"{ROOT}/repos/s5_pi3")


class VGGTRunner:
    ref_first = True

    def __init__(self, dev):
        from vggt.models.vggt import VGGT
        self.model = VGGT.from_pretrained("facebook/VGGT-1B").to(dev).eval()
        self.model.point_head = self.model.track_head = None  # as recon_vggt.py: lift from the depth head
        self.dev = dev

    def load(self, paths):
        from vggt.utils.load_fn import load_and_preprocess_images
        return load_and_preprocess_images(paths)  # each image is resized on its own, so a subset is unchanged

    def run(self, images, sel):
        from vggt.utils.pose_enc import pose_encoding_to_extri_intri
        x = images[sel].to(self.dev)
        with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
            pred = self.model(x)
        extrinsics, intrinsics = pose_encoding_to_extri_intri(pred["pose_enc"].float(), x.shape[-2:])
        world_to_cam = np.tile(np.eye(4), (len(sel), 1, 1))
        world_to_cam[:, :3] = extrinsics[0].cpu().numpy()
        return {"depth": pred["depth"][0, 0, :, :, 0].float().cpu().numpy(),
                    "conf": pred["depth_conf"][0, 0].float().cpu().numpy(),
                    "K_pred": intrinsics[0, 0].cpu().numpy()}, np.linalg.inv(world_to_cam)


class CUT3RRunner:
    ref_first = False

    def __init__(self, dev):
        sys.path[:0] = [f"{ROOT}/repos/CUT3R/src", f"{ROOT}/repos/CUT3R"]
        from dust3r.model import ARCroco3DStereo
        from omegaconf import DictConfig, base, nodes
        torch.serialization.add_safe_globals([typing.Any, collections.defaultdict, dict, DictConfig,
                                              base.Metadata, base.ContainerMetadata, nodes.AnyNode])
        self.model = ARCroco3DStereo.from_pretrained(f"{ROOT}/weights/cut3r_512_dpt_4_64.pth").to(dev).eval()
        self.dev = dev

    def load(self, paths):
        from demo import prepare_input
        return prepare_input(paths, [True] * len(paths), size=512)

    def run(self, views, sel):
        import dust3r.inference as cut_inference
        from dust3r.utils.camera import pose_encoding_to_camera
        # the same view dicts prepare_input would build for this subset; inference moves tensors in the copies
        subset = [dict(views[j], idx=i, instance=str(i)) for i, j in enumerate(sel)]
        if os.environ.get("FF3D_CUT3R_COMPACT_CPU", "0") == "1":
            def needed_cpu(res):
                # Same official forward; avoid synchronizing/copying unused image and point-map tensors.
                pred = res["pred"][-1]
                pair = torch.stack([pred["pts3d_in_self_view"][0, :, :, 2].float(),
                                    pred["conf_self"][0].float()]).cpu()
                codes = torch.cat([p["camera_pose"] for p in res["pred"]]).cpu()
                poses = torch.cat([pose_encoding_to_camera(codes[i:i + 1].clone()) for i in range(len(sel))])
                return {"depth": pair[0].numpy(), "conf": pair[1].numpy()}, poses.float().numpy()
            original = cut_inference.to_cpu
            try:
                # Process-local callback only; inference's input preparation and model call stay official.
                cut_inference.to_cpu = needed_cpu
                result, _ = cut_inference.inference(subset, self.model, self.dev, verbose=False)
                return result
            finally:
                cut_inference.to_cpu = original
        out, _ = cut_inference.inference(subset, self.model, self.dev, verbose=False)
        pred = out["pred"][len(sel) - 1]
        cam_to_world = torch.cat([pose_encoding_to_camera(p["camera_pose"].clone()) for p in out["pred"]])
        return {"depth": pred["pts3d_in_self_view"][0, :, :, 2].float().cpu().numpy(),
                    "conf": pred["conf_self"][0].float().cpu().numpy()}, cam_to_world.float().cpu().numpy()


class Pi3Runner:
    ref_first = False

    def __init__(self, dev):
        sys.path.insert(0, PI3_REPO)
        from pi3.models.pi3 import Pi3
        from safetensors.torch import load_file
        self.model = Pi3().eval()
        self.model.load_state_dict(load_file(PI3_WEIGHTS), strict=True)
        self.model = self.model.to(dev)
        self.dev = dev

    @staticmethod
    def input_size(width, height, pixel_limit=255000):
        """S5's recon_pi3.py (the official Pi3 resize rule)."""
        scale = math.sqrt(pixel_limit / (width * height))
        w, h = width * scale, height * scale
        k, m = round(w / 14), round(h / 14)
        while k * m * 14 ** 2 > pixel_limit:
            if k / m > w / h:
                k -= 1
            else:
                m -= 1
        return max(1, k) * 14, max(1, m) * 14

    def load(self, paths):
        from PIL import Image
        images = []
        for p in paths:
            with Image.open(p) as image:
                image = image.convert("RGB")
                images.append(np.array(image.resize(self.input_size(*image.size), Image.Resampling.LANCZOS)))
        return torch.from_numpy(np.stack(images)).permute(0, 3, 1, 2).float() / 255

    def run(self, images, sel):
        x = images[sel].to(self.dev)
        with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
            pred = self.model(x[None])
        ref = len(sel) - 1
        return {"depth": pred["local_points"][0, ref, ..., 2].float().cpu().numpy(),
                    "conf": pred["conf"][0, ref, ..., 0].sigmoid().float().cpu().numpy()}, \
            pred["camera_poses"][0].float().cpu().numpy()


RUNNERS = {"vggt": VGGTRunner, "cut3r": CUT3RRunner, "pi3": Pi3Runner}


def input_order(record, ref_first):
    """Indices into the record's tokens in the order the model sees them."""
    ref = record["ref_index"]
    assert ref in record["frames_used"] and sorted(record["context_order"] + [ref]) == record["frames_used"]
    return [ref] + record["context_order"] if ref_first else record["context_order"] + [ref]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", choices=sorted(RUNNERS))
    ap.add_argument("variants", nargs="+")
    ap.add_argument("--limit", type=int, default=0, help="first N clips only (smoke)")
    args = ap.parse_args()
    torch.manual_seed(543)
    dev = "cuda"
    total = torch.cuda.get_device_properties(0).total_memory
    torch.cuda.set_per_process_memory_fraction(float(os.environ.get("VRAM_GB", "14")) * 1e9 / total)
    lists = {v: {c["clip_id"]: c for c in load_clips(f"{OUT}/s12/clips_{v}.json")} for v in args.variants}
    clip_ids = list(lists[args.variants[0]])
    assert all(list(lists[v]) == clip_ids for v in args.variants), "variant lists must hold the same clips"
    clip_ids = clip_ids[:args.limit] if args.limit else clip_ids
    out_dirs = {v: f"{OUT}/recon/{args.model}_{v}" for v in args.variants}
    for d in out_dirs.values():
        os.makedirs(d, exist_ok=True)
    runner = RUNNERS[args.model](dev)

    for clip_id in clip_ids:
        todo = [v for v in args.variants if not os.path.exists(f"{out_dirs[v]}/{clip_id}.npz")]
        if not todo:
            continue
        # decode every image the remaining variants need once, in a fixed order
        tokens = list(dict.fromkeys(lists[v][clip_id]["sample_data_tokens"][i] for v in todo
                                    for i in lists[v][clip_id]["frames_used"]))
        images = runner.load([frame(t)["path"] for t in tokens])
        for v in todo:
            record = lists[v][clip_id]
            order = input_order(record, runner.ref_first)
            sel = [tokens.index(record["sample_data_tokens"][i]) for i in order]
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
            t0 = time.time()
            arrays, poses = runner.run(images, sel)
            torch.cuda.synchronize()
            seconds = time.time() - t0
            cam_to_world = np.full((len(record["sample_data_tokens"]), 4, 4), np.nan)
            cam_to_world[order] = poses
            path = f"{out_dirs[v]}/{clip_id}.npz"
            tmp = f"{path}.tmp.npz"  # a partial write must never look like a finished cache
            np.savez_compressed(tmp, **arrays, cam_to_world=cam_to_world, seconds=seconds,
                                vram_mb=torch.cuda.max_memory_allocated() / 2 ** 20,
                                sample_data_tokens=np.array(record["sample_data_tokens"]), input_order=np.array(order),
                                metadata_json=json.dumps({"model": args.model, "variant": v, "stride": record["stride"],
                                    "compact_cpu_transfer": args.model == "cut3r" and
                                        os.environ.get("FF3D_CUT3R_COMPACT_CPU", "0") == "1"}))
            os.replace(tmp, path)
            print(f"{args.model}_{v} {clip_id} {len(order)} frames {arrays['depth'].shape} {seconds:.2f}s "
                  f"{torch.cuda.max_memory_allocated() / 2 ** 30:.2f} GB", flush=True)
    print("done", args.model, " ".join(args.variants))


if __name__ == "__main__":
    main()
