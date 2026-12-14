"""Checks of the fine-tuning helpers in training/common.py on synthetic input. No dataset, VGGT or GPU needed
(torch and opencv only).
Usage: python tests/test_training.py   (or pytest tests/test_training.py)"""
import os
import sys

import cv2
import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "training"))
from audit import dataset_record, exposure_record, scene_target_count  # noqa: E402
from common import LoRALinear, depth_summary, log_depth_loss, model_pixel_index  # noqa: E402
from data import colour_jitter, epoch_batches  # noqa: E402


def test_resumed_augmentation_is_independent_of_worker_rng():
    batches = epoch_batches(50, 2, 543, 32, 2, 8)
    image = torch.full((2, 3, 4, 4), 0.5)
    before = colour_jitter(image, np.random.default_rng(batches[3][0][2]))
    np.random.seed(812)
    resumed = epoch_batches(50, 2, 543, 32, 2, 8)[3:]
    after = colour_jitter(image, np.random.default_rng(resumed[0][0][2]))
    assert torch.equal(before, after)
    assert batches[3:] == resumed
    assert epoch_batches(50, 3, 543, 32, 2, 8) != batches


def test_image_accounting_deduplicates_overlapping_clips():
    from types import SimpleNamespace
    data = SimpleNamespace(paths=[["a", "b", "c"], ["b", "c", "d"]], scenes=["s", "s"],
                           clip_ids=["one", "two"], n_points=10)
    counts = dataset_record(data)
    assert counts["n_unique_images"] == 4 and counts["n_clip_frame_slots"] == 6
    seen = exposure_record(data, np.array([2, 2]), 3, 6)
    assert seen["n_observed_unique_images"] == 3
    assert seen["clip_presentations"] == 3 and seen["image_presentations"] == 6
    with_calibration = exposure_record(data, np.array([2, 2]), 3, 6, ["a", "b"])
    assert with_calibration["n_observed_unique_images_including_calibration"] == 4


def test_target_gate_ignores_atomic_temporary_and_other_split_files():
    from pathlib import Path
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as directory:
        for name in ("scene-0001.npz", "scene-0002.npz.tmp.npz", "scene-0003.npz"):
            (Path(directory) / name).write_bytes(b"synthetic gate fixture")
        assert scene_target_count(directory, ["scene-0001", "scene-0002"]) == 1
        (Path(directory) / "scene-0002.npz").write_bytes(b"synthetic gate fixture")
        assert scene_target_count(directory, ["scene-0001", "scene-0002"]) == 2


def test_model_pixel_index_reads_what_nearest_resize_reads():
    # eval/depth.py and geometry/lift.py resize the model's map to 1600x900 with INTER_NEAREST and read it at
    # the rounded LiDAR pixel; training must read the same value straight from the (294, 518) map
    rng = np.random.default_rng(0)
    small = rng.random((294, 518)).astype(np.float32)
    big = cv2.resize(small, (1600, 900), interpolation=cv2.INTER_NEAREST)
    uv = np.c_[rng.uniform(0, 1599, 5000), rng.uniform(0, 899, 5000)]
    uv[:4] = [[0, 0], [1599, 899], [1599.4, 0.2], [0.49, 898.6]]  # corners
    lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
    flat = model_pixel_index(uv, (1600, 900), (294, 518))
    assert np.array_equal(small.ravel()[flat], big[lv, lu])


def test_lora_starts_as_the_base_layer_and_merges():
    torch.manual_seed(0)
    base = torch.nn.Linear(32, 96)
    lora = LoRALinear(base, rank=4, alpha=4)
    x = torch.randn(5, 32)
    assert torch.allclose(lora(x), base(x))          # B = 0 at the start
    with torch.no_grad():
        lora.lora_B.normal_()
    assert not torch.allclose(lora(x), base(x))
    assert torch.allclose(lora.merged()(x), lora(x), atol=1e-5)
    assert lora.merged().weight.data_ptr() != base.weight.data_ptr()  # merging does not touch the base layer


def test_metric_loss_sees_scale_and_shape_loss_does_not():
    gt = torch.tensor([5.0, 10.0, 20.0, 40.0, 60.0])
    assert log_depth_loss(gt.clone(), gt, False) == 0
    assert abs(log_depth_loss(2 * gt, gt, False) - np.log(2)) < 1e-6
    assert log_depth_loss(2 * gt, gt, True) < 1e-6   # a global factor costs nothing in the scale-invariant loss
    bent = gt * torch.tensor([1.0, 1.0, 1.0, 0.8, 0.8])  # far range compressed
    assert log_depth_loss(3 * bent, gt, True) > 0.05


def test_split_metric_loss_sees_both_scale_and_shape():
    gt = torch.tensor([5.0, 10.0, 20.0, 40.0, 60.0])
    assert log_depth_loss(gt.clone(), gt, True, 1.0) < 1e-6
    assert abs(log_depth_loss(2 * gt, gt, True, 1.0) - np.log(2)) < 1e-5   # pure scale error: the scale term
    bent = gt * torch.tensor([1.0, 1.0, 1.0, 0.8, 0.8])
    assert log_depth_loss(bent, gt, True, 1.0) > log_depth_loss(bent, gt, True, 0.0) > 0.05


def test_shape_loss_gives_no_scale_gradient():
    gt = torch.tensor([5.0, 8.0, 13.0, 21.0, 34.0, 55.0, 3.0])
    log_s = torch.zeros((), requires_grad=True)
    pred = gt * torch.tensor([1.1, 0.9, 1.0, 1.2, 0.8, 1.05, 0.97]) * torch.exp(log_s)
    log_depth_loss(pred, gt, True).backward()
    assert abs(log_s.grad.item()) < 1e-6


def test_shape_loss_scale_gradient_vanishes_for_even_counts_and_ties():
    for ratios in ([1.1, 0.9, 1.2, 0.8], [1.0, 1.0, 1.0, 2.0]):
        gt = torch.tensor([5.0, 8.0, 13.0, 21.0])
        log_s = torch.zeros((), requires_grad=True)
        pred = gt * torch.tensor(ratios) * torch.exp(log_s)
        loss = log_depth_loss(pred, gt, True)
        r = torch.log(pred.detach()) - torch.log(gt)
        assert torch.equal(loss.detach(), (r - r.median()).abs().mean())
        loss.backward()
        assert abs(log_s.grad.item()) < 1e-6


def test_depth_summary_alignment_and_classes():
    gt = [np.array([5.0, 10.0, 20.0, 40.0]), np.array([8.0, 16.0])]
    pred = [g / 16 for g in gt]                      # VGGT-like units: 16x too small, perfect shape
    cls = [np.array([0, 1, 1, 2], np.int8), np.array([0, 0], np.int8)]
    raw, aligned = depth_summary(pred, gt, cls, False), depth_summary(pred, gt, cls, True)
    assert abs(raw["all/abs_rel"] - 15 / 16) < 1e-9 and raw["all/delta1"] == 0
    assert aligned["all/abs_rel"] < 1e-12 and aligned["all/delta1"] == 1
    assert raw["car/n"] == 2 and raw["pedestrian/n"] == 1 and abs(aligned["all/ratio_30-50"] - 1) < 1e-12
    assert np.isnan(aligned["pedestrian/ratio_0-10"])


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
