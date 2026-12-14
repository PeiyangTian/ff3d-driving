"""Synthetic controls for S14 new losses, ray/box units, filtering and strips."""
import sys
from pathlib import Path

import numpy as np
import torch

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / x) for x in ("training", "geometry", "datasets", "eval")]
from s2_stats import SceneBootstrap
from s14_diagnosis import strip
from s14_object_terms import (
    gradient_amplitude,
    gradient_loss,
    metric_loss,
    render_boxes,
)
from s14_variants_report import local_stats


def test_structure_scale_invariance_and_gradient():
    teacher = torch.linspace(1, 20, 256).reshape(1, 1, 16, 16)
    assert gradient_amplitude(teacher) > 0
    assert gradient_loss(teacher, teacher) == 0
    assert gradient_loss(teacher * 5, teacher) < 1e-6
    student = (teacher + torch.eye(16)[None, None]).requires_grad_()
    loss = gradient_loss(student, teacher)
    loss.backward()
    assert loss > 0 and student.grad.abs().sum() > 0


def test_camera_z_surface_and_occlusion():
    K = np.array([[100, 0, 2], [0, 100, 2], [0, 0, 1.]])
    boxes = [(np.array([0, 0, 10]), np.eye(3), np.ones(3))]
    index, near, far = render_boxes(boxes, K, (5, 5))
    assert len(index) == 25 and np.allclose(near, 9) and np.allclose(far, 11)
    boxes += [(np.array([0, 0, 5]), np.eye(3), np.ones(3))]
    _, near, far = render_boxes(boxes, K, (5, 5))
    assert np.allclose(near, 4) and np.allclose(far, 6)


def test_filter_and_equal_per_pixel_weights():
    depth = torch.full((1, 1, 5, 5), 10.0, requires_grad=True)
    item = {"uv": np.array([[2, 2], [2, 2], [2, 2]]), "z": np.array([10., 20., 5.], dtype=np.float32)}
    loss, counts = metric_loss(depth, item, (np.array([12]), np.array([9.], np.float32), np.array([11.], np.float32)))
    assert counts == {"lidar_kept": 1, "lidar_removed": 2, "box_pixels": 1}
    assert np.isclose(loss.item(), np.log(10/9)/2)
    loss.backward()
    assert depth.grad[0, 0, 2, 2] > 0


def test_strip_and_paired_rows():
    mask = np.zeros((20, 20), bool)
    mask[3:8, 5:10] = True
    union = mask.copy()
    union[9, 6] = True
    below = strip(mask, union)
    assert below.sum() == 24 and not below[9, 6] and not (below & mask).any()
    rows = [{"clip": "one", "ann_token": "car", "label": "car", "scene": "s1", "err": 0.0,
             "hit@1": 1.0, "hit@2": 1.0}]
    stat, delta = local_stats(rows, rows, SceneBootstrap(["s1", "empty"], 20, seed=0))
    assert stat["hit@2"]["value"] == 1 and delta["err"]["value"] == 0


if __name__ == "__main__":
    test_structure_scale_invariance_and_gradient()
    test_camera_z_surface_and_occlusion()
    test_filter_and_equal_per_pixel_weights()
    test_strip_and_paired_rows()
    print("4 synthetic S14 variant controls passed")
