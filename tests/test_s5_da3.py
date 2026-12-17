"""Synthetic DA3 normalization, pixel mapping and native-unit controls; no GPU/weights.
Usage: FF3D_ROOT=/path/with/repos python tests/test_s5_da3.py
"""
import os
import sys
from pathlib import Path

import numpy as np
import torch

root = Path(os.environ["FF3D_ROOT"])
sys.path.insert(0, str(root / "repos/s5_da3/src"))
from depth_anything_3.utils.alignment import apply_metric_scaling
from depth_anything_3.utils.io.input_processor import InputProcessor


def test_canonical_depth_converts_with_calibrated_focal_in_processed_pixels():
    depth = torch.full((2, 1, 2, 3), 10.)
    k = torch.eye(3).repeat(2, 1, 1, 1)
    k[0, 0, 0, 0], k[0, 0, 1, 1] = 200., 400.
    k[1, 0, 0, 0], k[1, 0, 1, 1] = 500., 700.
    metric = apply_metric_scaling(depth, k)
    assert torch.equal(metric[0], torch.full_like(metric[0], 10.))
    assert torch.equal(metric[1], torch.full_like(metric[1], 20.))


def test_official_preprocessing_keeps_rgb_order_and_scales_k_to_actual_shape():
    image = np.zeros((900, 1600, 3), np.uint8)
    image[..., 0] = 255
    k = np.array([[1200., 0, 800.], [0, 1200., 450.], [0, 0, 1.]])
    x, _, processed_k = InputProcessor()([image], intrinsics=k[None], process_res=504,
                                         process_res_method="upper_bound_resize", num_workers=1, sequential=True)
    assert tuple(x.shape) == (1, 3, 280, 504)
    assert x[0, 0].min() > 2 and x[0, 1:].max() < -1
    expected = np.diag([504 / 1600, 280 / 900, 1]) @ k
    assert np.allclose(processed_k[0].numpy(), expected)


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
