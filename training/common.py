"""Pieces shared by the fine-tuning scripts (S7, experiment E7): LoRA adapters, VGGT loading with a fine-tuned
checkpoint, the depth losses, and the mapping from LiDAR pixels to the model's depth map.

A fine-tuned checkpoint (`*.pt`, written by training/train.py) holds only what training changed:
  trainable     {parameter name: tensor} for the LoRA factors and/or the depth head (or the whole aggregator)
  lora          {"rank": r, "alpha": a, "targets": [...]} or None
  depth_scale   float; the depth head output is multiplied by it. ft_metric: metres per VGGT unit fitted on
                train images before training, so the output is in metres. ft_shape: 1 (VGGT units).
  variant, step, args, base_weights
"""
import math
import os
import sys

import numpy as np
import torch
import torch.nn as nn

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "datasets"))
sys.path.insert(0, os.path.join(HERE, "..", "eval"))

LORA_TARGETS = ("qkv", "proj")  # the two linear layers of every attention module in the aggregator
RANGE_BINS = ((0, 10), (10, 20), (20, 30), (30, 50), (50, 80))
CLASSES = {1: "car", 2: "pedestrian"}  # cls codes written by training/make_targets.py; 3 = other annotated object


class LoRALinear(nn.Module):
    """y = W x + b + (alpha / r) B A x with A (r, in), B (out, r). B starts at zero, so the wrapped layer
    computes exactly what the base layer did until training moves it."""

    def __init__(self, base: nn.Linear, rank: int, alpha: float):
        super().__init__()
        self.base = base
        self.rank, self.scaling = rank, alpha / rank
        self.lora_A = nn.Parameter(torch.empty(rank, base.in_features))
        self.lora_B = nn.Parameter(torch.zeros(base.out_features, rank))
        nn.init.kaiming_uniform_(self.lora_A, a=math.sqrt(5))

    def forward(self, x):
        return self.base(x) + nn.functional.linear(nn.functional.linear(x, self.lora_A), self.lora_B) * self.scaling

    def merged(self) -> nn.Linear:
        """A plain nn.Linear with the adapter folded into the weight (same output up to rounding)."""
        out = nn.Linear(self.base.in_features, self.base.out_features, bias=self.base.bias is not None)
        out = out.to(self.base.weight.device, self.base.weight.dtype)
        with torch.no_grad():
            out.weight.copy_(self.base.weight + (self.lora_B @ self.lora_A) * self.scaling)
            if self.base.bias is not None:
                out.bias.copy_(self.base.bias)
        return out


def attention_modules(model):
    """(name, module) for the attention of every frame and global block of the aggregator (24 + 24)."""
    for kind in ("frame_blocks", "global_blocks"):
        for i, block in enumerate(getattr(model.aggregator, kind)):
            yield f"aggregator.{kind}.{i}.attn", block.attn


def add_lora(model, rank=16, alpha=None, targets=LORA_TARGETS):
    """Wrap the target linears of every aggregator attention in LoRALinear. Returns the new parameters."""
    alpha = alpha or rank
    params = []
    for _, attn in attention_modules(model):
        for t in targets:
            wrapped = LoRALinear(getattr(attn, t), rank, alpha).to(getattr(attn, t).weight.device)
            setattr(attn, t, wrapped)
            params += [wrapped.lora_A, wrapped.lora_B]
    return params


def merge_lora(model):
    """Fold every adapter into its base layer (inference only: faster, and the model is a plain VGGT again)."""
    for _, attn in attention_modules(model):
        for t in LORA_TARGETS:
            if isinstance(getattr(attn, t), LoRALinear):
                setattr(attn, t, getattr(attn, t).merged())


def load_vggt(weights, ckpt=None, device="cuda", heads=("camera", "depth")):
    """VGGT-1B from a local folder (config.json + model.safetensors), optionally with a fine-tuned checkpoint
    applied and its adapters merged. Returns (model in eval mode, depth_scale, checkpoint dict or None)."""
    from vggt.models.vggt import VGGT
    model = VGGT.from_pretrained(weights)
    for h in ("camera", "point", "depth", "track"):
        if h not in heads:
            setattr(model, f"{h}_head", None)
    scale, state = 1.0, None
    if ckpt:
        state = torch.load(ckpt, map_location="cpu", weights_only=False)
        if state.get("lora"):
            add_lora(model, state["lora"]["rank"], state["lora"]["alpha"], tuple(state["lora"]["targets"]))
        missing = set(state["trainable"]) - set(dict(model.named_parameters()))
        assert not missing, f"checkpoint names not in the model: {sorted(missing)[:5]}"
        model.load_state_dict(state["trainable"], strict=False)
        merge_lora(model)
        scale = float(state["depth_scale"])
    return model.to(device).eval(), scale, state


def reference_depth(model, images, with_pose=False):
    """Depth of the first frame of each clip only. images (B, S, 3, h, w) in [0, 1]. The aggregator sees all S
    frames; the DPT head works per frame, so running it on frame 0 alone gives the same map for less memory.
    The heads run outside autocast, as in VGGT.forward. Returns (B, h, w) in VGGT units, and with with_pose also
    the camera-to-world poses (B, S, 4, 4) of the camera head (model units, world = frame 0)."""
    from vggt.utils.pose_enc import pose_encoding_to_extri_intri
    tokens, start = model.aggregator(images)
    with torch.autocast("cuda", enabled=False):
        if with_pose:
            extr = pose_encoding_to_extri_intri(model.camera_head(tokens)[-1].float(), images.shape[-2:])[0]
            w2c = torch.eye(4, device=extr.device, dtype=torch.float64).repeat(*extr.shape[:2], 1, 1)
            w2c[..., :3, :] = extr.double()
        tokens = [t[:, :1] if t is not None else None for t in tokens]
        depth, _ = model.depth_head(tokens, images=images[:, :1], patch_start_idx=start)
    depth = depth[:, 0, :, :, 0]
    return (depth, torch.linalg.inv(w2c)) if with_pose else depth


def model_pixel_index(uv, size, model_hw):
    """Flat index into the (h, w) model depth map for LiDAR pixels uv (N, 2) of an image of size (W, H).
    Rounds to the nearest original pixel and then takes the model pixel that cv2.resize(INTER_NEAREST) maps
    there (floor(x * w / W)), so training sees exactly the depth value that lift.py and eval/depth.py read."""
    (W, H), (h, w) = size, model_hw
    lu, lv = np.round(uv[:, 0]).astype(np.int64), np.round(uv[:, 1]).astype(np.int64)
    col = np.minimum(np.floor(lu * (w / W)).astype(np.int64), w - 1)
    row = np.minimum(np.floor(lv * (h / H)).astype(np.int64), h - 1)
    return row * w + col


def log_depth_loss(pred, gt, scale_invariant, scale_weight=0.0):
    """L1 on log depth over the LiDAR pixels of one image. pred, gt (N,) positive tensors.
    scale_invariant: remove the median log-ratio first, so a global rescale of `pred` changes neither the
    loss nor its gradient. The median stays in the gradient graph: detaching it gives a spurious scale
    gradient for even point counts and tied residuals because abs() chooses zero gradient at the median.
    scale_weight > 0 (with scale_invariant): add scale_weight * |mean log-ratio|, a metric loss split into a
    shape term and a scale term. Plain L1 gives every pixel the same gradient sign while the image's scale is
    off, so it says nothing about shape until the scale is right; the split keeps the shape signal throughout."""
    r = torch.log(pred) - torch.log(gt)
    if not scale_invariant:
        return r.abs().mean()
    loss = (r - r.median()).abs().mean()
    return loss + scale_weight * r.mean().abs() if scale_weight else loss


def depth_summary(pred, gt, cls, align):
    """Monitor metrics pooled over a set of images. pred, gt, cls: lists of per-image arrays (LiDAR pixels).
    align: multiply each image's prediction by median(gt / pred) first. Uses eval/metrics.depth_errors."""
    from metrics import depth_errors
    if align:
        pred = [p * np.median(g / p) for p, g in zip(pred, gt)]
    p, g, c = np.concatenate(pred), np.concatenate(gt), np.concatenate(cls)
    out = {}
    for where, m in (("all", np.ones_like(g, bool)), ("car", c == 1), ("pedestrian", c == 2)):
        e = depth_errors(p[m], g[m])
        out[f"{where}/abs_rel"], out[f"{where}/delta1"], out[f"{where}/n"] = e["abs_rel"], e["delta1"], e["n"]
        for lo, hi in RANGE_BINS:
            mm = m & (g >= lo) & (g < hi)
            out[f"{where}/ratio_{lo}-{hi}"] = float(np.median(p[mm] / g[mm])) if mm.any() else float("nan")
            out[f"{where}/n_{lo}-{hi}"] = int(mm.sum())
    return out
