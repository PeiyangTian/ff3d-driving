"""S14 V4/V5 geometric augmentation: fixed 20000 steps, last checkpoint, separate smoke.

Usage: python training/s14_train.py --config runs/s14/config.json [--smoke]
Last checkpoint only is used for reporting. Monitor never selects a checkpoint.
"""
import argparse
import hashlib
import importlib.metadata
import json
import math
import os
import random
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "datasets")]
from data import colour_jitter
from nuscenes_io import frame
from s14_geometric import augment
from s14_model import add_encoder_lora, checkpoint_encoder, differentiable_depth
from s14_object_terms import (
    gradient_amplitude,
    gradient_loss,
    metric_loss,
    object_targets,
)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2) + "\n")
    os.replace(tmp, path)


def append(path, obj):
    with open(path, "a") as f:
        f.write(json.dumps(obj) + "\n")


def split_record(s7_manifest, heldout_file, traincal_clips):
    held = heldout_file.read_text().split()
    assert len(held) == len(set(held)) == 30
    assert set(held) == set(s7_manifest["heldout"]["scenes"])
    traincal = sorted({c["scene"] for c in traincal_clips})
    assert len(traincal) == 150
    train = sorted(set(s7_manifest["train"]["scenes"]) - set(traincal))
    assert not set(train) & (set(held) | set(traincal))
    return {"train": train, "heldout": held, "traincal": traincal,
                "s7_traincal_overlap": sorted(set(s7_manifest["train"]["scenes"]) & set(traincal)),
                "monitor_traincal_overlap": sorted(set(held) & set(traincal))}


class SingleImages(torch.utils.data.Dataset):
    def __init__(self, config, scenes, every=1, limit=None):
        self.rows = []
        self.dataroot = Path(config["dataroot"])
        for scene in scenes:
            path = Path(config["targets"]) / f"{scene}.npz"
            with np.load(path) as archive:
                d = {key: archive[key] for key in ("offsets", "clip_ids", "uv", "z", "ref_tokens", "paths")}
                for i in range(0, len(d["clip_ids"]), every):
                    lo, hi = d["offsets"][i:i + 2]
                    uv, z = d["uv"][lo:hi].copy(), d["z"][lo:hi].copy()
                    valid = np.isfinite(z) & (z > 0)
                    assert valid.any()
                    f = frame(str(d["ref_tokens"][i]))
                    self.rows.append({"path": str(d["paths"][i][-1]), "scene": scene,
                                          "clip": str(d["clip_ids"][i]), "ref_token": str(d["ref_tokens"][i]),
                                          "uv": uv[valid], "z": z[valid], "K": f["K"]})
                    if limit and len(self.rows) >= limit:
                        return

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, i):
        row = self.rows[i]
        with Image.open(self.dataroot / row["path"]) as im:
            rgb = torch.from_numpy(np.array(im.convert("RGB"))).permute(2, 0, 1)
        return dict(row, rgb=rgb)


def sample_depth(depth, uv):
    uv = torch.as_tensor(np.round(uv), device=depth.device, dtype=torch.long)
    return depth[0, 0, uv[:, 1], uv[:, 0]].float()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    c = json.loads(Path(args.config).read_text())
    sys.path.insert(0, c["repo"])
    sys.path.append(c["dependency_fallback"])
    from unidepth.models import UniDepthV2
    run = Path(c["run"]) / ("smoke" if args.smoke else "training")
    run.mkdir(parents=True, exist_ok=True)
    seed = c["seed"]
    torch.manual_seed(seed)
    random.seed(seed)
    np.random.seed(seed)
    torch.set_num_threads(4)
    torch.cuda.set_per_process_memory_fraction(c["memory_gb"] * 1e9 / torch.cuda.get_device_properties(0).total_memory)
    splits = json.loads((Path(c["run"]) / "splits.json").read_text())
    train = SingleImages(c, splits["train"], limit=2 if args.smoke else None)
    monitor = SingleImages(c, splits["heldout"], every=c["heldout_every"], limit=1 if args.smoke else None)
    model = UniDepthV2.from_pretrained(c["weights"], strict=True).eval().cuda()
    model.resolution_level = c["resolution_level"]
    model.requires_grad_(False)
    lora, targets = add_encoder_lora(model, c["rank"])
    decoder = list(model.pixel_decoder.parameters()) if c["variant"] != "v1" else []
    for p in lora + decoder:
        p.requires_grad_(True)
    checkpoint_encoder(model)
    named = [n for n, p in model.named_parameters() if p.requires_grad]
    opt = torch.optim.AdamW([{"params": decoder, "lr": c["lr_head"], "weight_decay": c["weight_decay"]},
                             {"params": lora, "lr": c["lr_lora"], "weight_decay": 0.0}])
    last = Path(c["checkpoint"]) if not args.smoke else run / "last.pt"
    last.parent.mkdir(parents=True, exist_ok=True)
    steps = 1 if args.smoke else c["steps"]
    batch = 1 if args.smoke else c["batch_images"]
    scaler = torch.amp.GradScaler("cuda")
    rng = np.random.default_rng(seed)
    start_step = 0
    if last.exists() and not args.smoke:
        state = torch.load(last, map_location="cpu", weights_only=False)
        model.load_state_dict(state["trainable"], strict=False)
        opt.load_state_dict(state["optimizer"])
        scaler.load_state_dict(state["scaler"])
        rng.bit_generator.state = state["rng"]
        torch.set_rng_state(state["torch_rng"])
        torch.cuda.set_rng_state(state["cuda_rng"])
        start_step = state["step"]
    manifest = {"config": c, "smoke_only": args.smoke, "seed": seed, "train_clips": len(train), "monitor_clips": len(monitor),
                    "train_scenes": splits["train"], "monitor_scenes": splits["heldout"],
                    "git": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
                    "dirty": subprocess.check_output(["git", "status", "--porcelain"], text=True),
                    "dependencies": {d.metadata["Name"]: d.version for d in importlib.metadata.distributions()},
                    "lora_targets": targets, "trainable_parameters": {"lora": sum(p.numel() for p in lora),
                                                              "decoder": sum(p.numel() for p in decoder)},
                    "weights_sha256": sha256(Path(c["weights"]) / "model.safetensors"),
                    "protocol": "RGB; given K; official infer preprocessing and restored z-depth; bf16 training; fp16 inference"}
    assert manifest["weights_sha256"] == "ba73d3de735302ccc64a50f1e557122050c4b1893e6060b28dba05d6af3e67c6"
    manifest["runtime_modules"] = {name: {"version": getattr(sys.modules[name], "__version__", None),
                                            "file": getattr(sys.modules[name], "__file__", None)}
                                   for name in ("torch", "torchvision", "timm", "einops", "huggingface_hub", "unidepth")
                                   if name in sys.modules}
    write(run / "manifest.json", manifest)
    write(run / "clip_ids.json", {"train": [row["clip"] for row in train.rows],
                                  "monitor": [row["clip"] for row in monitor.rows]})
    teacher, structure_scale = None, 0.0
    normalization = run / "normalization.json"
    if c.get("teacher"):
        teacher = UniDepthV2.from_pretrained(c["weights"], strict=True).eval().cuda().requires_grad_(False)
        teacher.resolution_level = c["resolution_level"]
        if normalization.exists() and not args.smoke:
            structure_scale = json.loads(normalization.read_text())["structure_multiplier"]
        else:
            initial_lidar, amplitude, residual = [], [], []
            with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
                for index in range(min(8, len(train))):
                    item = train[index]
                    item = augment(item, np.random.default_rng([seed, 400, index]))
                    rgb = item["rgb"].cuda()
                    camera = torch.tensor(item["K"], dtype=torch.float32, device="cuda")
                    t = differentiable_depth(teacher, rgb, camera)
                    s = differentiable_depth(model, rgb, camera)
                    initial_lidar.append(float(metric_loss(s, item)[0]))
                    amplitude.append(float(gradient_amplitude(t)))
                    residual.append(float(gradient_loss(s, t)))
            structure_scale = float(np.mean(initial_lidar) / max(np.mean(amplitude), 1e-8))
            write(normalization, {"step": 0, "images": min(8, len(train)),
                                  "lidar_raw": float(np.mean(initial_lidar)),
                                  "teacher_gradient_amplitude": float(np.mean(amplitude)),
                                  "matching_residual_raw": float(np.mean(residual)),
                                  "structure_multiplier": structure_scale, "relative_weight": 1.0,
                                  "rule": "Identical initial student/teacher has zero matching residual; normalize gradient units by teacher amplitude, multiplied by step-0 LiDAR magnitude. No nonzero step-0 matching loss is fabricated."})

    def set_mode(training):
        model.eval()
        # DINO's train(False) resets some requires_grad flags; reassert the
        # requested parameter set after every mode change.
        model.requires_grad_(False)
        for p in lora + decoder:
            p.requires_grad_(True)
        model.pixel_decoder.train(training and c["variant"] != "v1")

    @torch.no_grad()
    def evaluate(step):
        set_mode(False)
        ae, count, far = 0.0, 0, []
        for item in monitor:
            with torch.autocast("cuda", dtype=torch.bfloat16):
                d = differentiable_depth(model, item["rgb"].cuda(), torch.tensor(item["K"], dtype=torch.float32, device="cuda"))
            p = sample_depth(d, item["uv"]).cpu().numpy()
            z = item["z"]
            assert np.isfinite(p).all() and (p > 0).all()
            ae += float(np.abs(p / z - 1).sum())
            count += len(z)
            far.extend((p / z)[(z >= 30) & (z < 50)].tolist())
        append(run / "monitor.jsonl", {"step": step, "raw_abs_rel": ae / count, "ratio_30_50": float(np.median(far)),
                                           "lidar_points": count, "n_clips": len(monitor), "n_scenes": len(splits["heldout"]),
                                           "checkpoint_selection": False, "time": time.time()})

    if args.smoke:
        item = train[0]
        with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
            a = differentiable_depth(model, item["rgb"].cuda(), torch.tensor(item["K"], dtype=torch.float32, device="cuda"))
            b = model.infer(item["rgb"].cuda(), torch.tensor(item["K"], dtype=torch.float32, device="cuda"))["depth"]
        assert torch.equal(a, b), (a - b).abs().max().item()
        write(run / "official_parity.json", {"exact": True, "original_hw": list(a.shape[-2:])})
        del a, b
    if start_step == 0:
        evaluate(0)
    begun = time.monotonic()
    for step in range(start_step + 1, steps + 1):
        # Frozen encoder always deterministic; full decoder is in train mode.
        set_mode(True)
        factor = ((step / c["warmup"]) if step <= c["warmup"] else
                  0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * (step - c["warmup"]) / (c["steps"] - c["warmup"]))))
        for group, lr in zip(opt.param_groups, (c["lr_head"], c["lr_lora"])):
            group["lr"] = lr * factor
        opt.zero_grad(set_to_none=True)
        total_loss = 0.0
        for micro_index, i in enumerate(rng.integers(len(train), size=batch)):
            item = train[int(i)]
            item = augment(item, np.random.default_rng([seed, step, micro_index, int(i), 123]),
                           flip_probability=1.0 if args.smoke else 0.5)
            if micro_index == 0 and (step % 100 == 0 or args.smoke):
                append(run / "geometry.jsonl", dict(step=step, **item["geometry"]))
            rgb = colour_jitter(item["rgb"][None].float() / 255, rng)[0].cuda() * 255
            objects = object_targets(item, c) if c["variant"] == "v3" else None
            target_depth = None
            if teacher is not None:
                with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
                    target_depth = differentiable_depth(teacher, rgb, torch.tensor(item["K"], dtype=torch.float32, device="cuda"))
            with torch.autocast("cuda", dtype=torch.bfloat16):
                d = differentiable_depth(model, rgb, torch.tensor(item["K"], dtype=torch.float32, device="cuda"))
                p = sample_depth(d, item["uv"])
                assert torch.isfinite(p).all() and (p > 0).all(), "nonfinite/nonpositive prediction"
                loss, counts = metric_loss(d, item, objects)
                if target_depth is not None:
                    loss = loss + structure_scale * gradient_loss(d, target_depth)
            assert torch.isfinite(loss)
            scaler.scale(loss / batch).backward()
            total_loss += loss.item() / batch
            del d, p, loss, target_depth
            if c["variant"] == "v3" and (step % 100 == 0 or args.smoke):
                append(run / "object_counts.jsonl", dict(step=step, **counts))
        scaler.unscale_(opt)
        grads = [p.grad for p in lora if p.grad is not None]
        assert grads and any(g.abs().max() > 0 for g in grads), "LoRA has no gradient"
        grad_norm = torch.nn.utils.clip_grad_norm_(lora + decoder, 1.0, error_if_nonfinite=True)
        scaler.step(opt)
        scaler.update()
        if step % 100 == 0 or args.smoke:
            append(run / "train.jsonl", {"step": step, "loss": total_loss, "grad_norm": float(grad_norm),
                                            "elapsed_seconds": time.monotonic() - begun})
        if step % 1000 == 0 or step == steps:
            state = {"model": "unidepth_v2_ft", "step": step, "rank": c["rank"], "lora_targets": targets,
                         "trainable": {n: p.detach().cpu().clone() for n, p in model.named_parameters() if n in named},
                         "optimizer": opt.state_dict(), "scaler": scaler.state_dict(), "rng": rng.bit_generator.state,
                         "torch_rng": torch.get_rng_state(), "cuda_rng": torch.cuda.get_rng_state(), "config": c}
            torch.save(state, str(last) + ".tmp")
            os.replace(str(last) + ".tmp", last)
            del state
        if step in c["monitor_steps"] or args.smoke:
            evaluate(step)
    write(run / "complete.json", {"step": steps, "smoke_only": args.smoke, "seconds": time.monotonic() - begun,
                                      "checkpoint": str(last), "checkpoint_sha256": sha256(last)})
    print(f"S14 {'smoke' if args.smoke else 'training'} complete: {steps} steps", flush=True)


if __name__ == "__main__":
    main()
