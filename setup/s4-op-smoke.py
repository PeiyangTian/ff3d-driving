"""Check the two required prebuilt CUDA ops while model source downloads.

Usage: CUDA_VISIBLE_DEVICES=1 .venv/bin/python setup/s4-op-smoke.py
Synthetic environment check only; no scientific result or dataset access.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

os.environ["CUDA_DEVICE_ORDER"] = "PCI_BUS_ID"
os.environ["CUDA_VISIBLE_DEVICES"] = "1"

import mmcv
import torch
from mmcv.ops import get_compiling_cuda_version, modulated_deform_conv2d, nms_rotated

started = time.time()
code = Path(__file__).resolve().parents[1]
metadata = {"revision": subprocess.check_output(["git", "-C", str(code), "rev-parse", "HEAD"], text=True).strip(),
            "dirty": subprocess.check_output(["git", "-C", str(code), "status", "--porcelain"], text=True).strip(),
            "command": sys.argv, "torch": torch.__version__, "torch_cuda": torch.version.cuda,
            "mmcv": mmcv.__version__, "mmcv_compiling_cuda": get_compiling_cuda_version(),
            "gpu": torch.cuda.get_device_name(0), "compute_capability": torch.cuda.get_device_capability(0),
            "torch_arch_list": torch.cuda.get_arch_list(), "visible_devices": os.environ["CUDA_VISIBLE_DEVICES"]}
print(json.dumps(metadata, indent=2), flush=True)
torch.manual_seed(0)
torch.set_num_threads(2)
torch.cuda.set_per_process_memory_fraction(18e9 / torch.cuda.get_device_properties(0).total_memory)
with torch.inference_mode():
    value = torch.ones((1, 3, 16, 16), device="cuda")
    offset = torch.zeros((1, 18, 16, 16), device="cuda")
    mask = torch.ones((1, 9, 16, 16), device="cuda")
    weight = torch.ones((3, 3, 3, 3), device="cuda")
    output = modulated_deform_conv2d(value, offset, mask, weight, None, 1, 1, 1, 1, 1)
    assert torch.allclose(output[0, :, 5, 5], torch.full((3,), 27.0, device="cuda"))
    boxes = torch.tensor([[0, 0, 2, 2, 0], [0, 0, 2, 2, 0]], dtype=torch.float32, device="cuda")
    _, keep = nms_rotated(boxes, torch.tensor([0.9, 0.8], device="cuda"), 0.5)
    assert keep.tolist() == [0]
torch.cuda.synchronize()
result = {"type": "synthetic_cuda_op_smoke", **metadata,
          "deform_conv_forward": "passed", "nms_rotated": "passed", "seconds": time.time() - started,
          "peak_allocated_bytes": torch.cuda.max_memory_allocated(), "seed": 0}
path = Path("/mnt/workspace/users/tianjun/research/cs543/runs/s4/op-smoke.json")
path.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
