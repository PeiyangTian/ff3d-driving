"""Synthetic-only S14 LoRA, split and paired-depth controls; no pytest needed."""
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / d) for d in ("training", "eval", "datasets")]
from s14_model import add_encoder_lora, apply_checkpoint, differentiable_depth
from s14_report import paired_depth
from s14_train import sample_depth, split_record


class Toy(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.pixel_encoder = torch.nn.Module()
        self.pixel_encoder.attn = torch.nn.Module()
        self.pixel_encoder.attn.qkv = torch.nn.Linear(4, 12)
        self.pixel_encoder.attn.proj = torch.nn.Linear(12, 4)

    @torch.no_grad()
    def infer(self, rgb, camera):
        a = self.pixel_encoder.attn
        return {"depth": a.proj(a.qkv(rgb)) * camera}


def test_lora_and_differentiable_official_path():
    torch.manual_seed(543)
    model = Toy().requires_grad_(False)
    x = torch.ones(2, 4)
    expected = model.infer(x, 1)["depth"]
    params, names = add_encoder_lora(model)
    assert len(names) == 2
    out = differentiable_depth(model, x, 1)
    assert torch.equal(out, expected) and out.requires_grad
    out.sum().backward()
    assert any(p.grad is not None and p.grad.abs().sum() > 0 for p in params)
    with torch.no_grad():
        for p in params:
            p.add_(0.01)
    before = model.infer(x, 1)["depth"]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "last.pt"
        torch.save({"model": "unidepth_v2_ft", "rank": 16, "lora_targets": names,
                        "trainable": model.state_dict()}, path)
        clone = Toy()
        apply_checkpoint(clone, path)
        assert torch.allclose(before, clone.infer(x, 1)["depth"], atol=1e-6)


def test_split_uses_recorded_lists_and_excludes_traincal():
    held = [f"h{i}" for i in range(30)]
    traincal = [{"scene": f"t{i}"} for i in range(150)]
    manifest = {"train": {"scenes": ["keep", "t0"]}, "heldout": {"scenes": held}}
    record = split_record(manifest, SimpleNamespace(read_text=lambda: "\n".join(held)), traincal)
    assert record["train"] == ["keep"] and record["heldout"] == held
    d = torch.arange(12).reshape(1, 1, 3, 4)
    assert sample_depth(d, np.array([[1.1, 2.0], [0, 0]])).tolist() == [9, 0]


def test_paired_depth_known_improvement_and_empty_scene():
    a = np.array([1.5, 1.5])
    b = np.ones(2)
    stat = paired_depth([(a, b), (np.empty(0), np.empty(0))], n_boot=100)
    assert stat["n"] == 2 and stat["n_scene_clusters"] == 2
    assert stat["values"] == [0.5, 0, -0.5, 1.5, 1, -0.5]
    assert stat["ci"][2] == [-0.5, -0.5]
    same = paired_depth([(b, b)], n_boot=20)
    assert same["values"][2] == same["values"][5] == 0
    assert same["ci"][2] == [0, 0]


if __name__ == "__main__":
    test_lora_and_differentiable_official_path()
    test_split_uses_recorded_lists_and_excludes_traincal()
    test_paired_depth_known_improvement_and_empty_scene()
    print("3 synthetic S14 unit controls passed")
