"""Differentiable official UniDepth V2 inference and encoder-attention LoRA (S14)."""
import inspect
import types

import torch
from common import LoRALinear
from torch.utils.checkpoint import checkpoint


def add_encoder_lora(model, rank=16):
    params, names = [], []
    for name, module in list(model.pixel_encoder.named_modules()):
        if not (hasattr(module, "qkv") and hasattr(module, "proj")):
            continue
        for target in ("qkv", "proj"):
            base = getattr(module, target)
            assert isinstance(base, torch.nn.Linear), (name, target)
            layer = LoRALinear(base, rank, rank).to(base.weight.device)
            setattr(module, target, layer)
            params.extend((layer.lora_A, layer.lora_B))
            names.append(f"pixel_encoder.{name}.{target}")
    assert names, "No encoder attention linears found"
    return params, names


def checkpoint_encoder(model):
    # Keep parameter names unchanged so inference can load/merge these adapters.
    for block in model.pixel_encoder.blocks:
        original = block.forward

        def forward(self, x, _original=original):
            return checkpoint(_original, x, use_reentrant=False) if torch.is_grad_enabled() else _original(x)

        block.forward = types.MethodType(forward, block)


def differentiable_depth(model, rgb, camera):
    # Remove only official no_grad/autocast decorators; preserve every camera,
    # pad/resize, normalization and radius-to-z operation in S5's inference path.
    return inspect.unwrap(type(model).infer)(model, rgb, camera)["depth"]


def apply_checkpoint(model, path, merge=True):
    state = torch.load(path, map_location="cpu", weights_only=False)
    assert state["model"] == "unidepth_v2_ft"
    if state["rank"]:
        _, names = add_encoder_lora(model, state["rank"])
        assert names == state["lora_targets"]
    unexpected = model.load_state_dict(state["trainable"], strict=False).unexpected_keys
    assert not unexpected, unexpected
    if merge:
        for module in list(model.pixel_encoder.modules()):
            for target in ("qkv", "proj"):
                layer = getattr(module, target, None)
                if isinstance(layer, LoRALinear):
                    setattr(module, target, layer.merged())
    return state
