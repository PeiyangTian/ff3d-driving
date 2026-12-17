"""Synthetic conversion controls; no dataset or GPU. Usage: python tests/test_det3d.py."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from det3d import camera_boxes_to_objects


def test_camera_axes_bottom_and_size():
    transform = np.array([[0, 0, 1, 1.5], [-1, 0, 0, 0.2], [0, -1, 0, 1.7], [0, 0, 0, 1]])
    objects = camera_boxes_to_objects([[2, 3, 20, 4, 2, 1.8, -np.pi / 2]], [0], [0.2], transform)
    assert np.allclose(objects[0]["center"], [21.5, -1.8, -0.3])
    assert objects[0]["center"] == objects[0]["center_prior"]
    assert np.allclose(objects[0]["size"], [1.8, 4, 2])
    assert abs(objects[0]["yaw"]) < 1e-12
    assert objects[0]["score"] == 0.2


def test_tilted_camera_and_all_classes():
    angle = 0.13
    transform = np.array([[1, 0, 0, 3], [0, np.cos(angle), -np.sin(angle), 2],
                          [0, np.sin(angle), np.cos(angle), 1], [0, 0, 0, 1]])
    centres = np.random.default_rng(0).normal(size=(10, 3))
    boxes = np.column_stack((centres.copy(), np.tile([4, 2, 1.8, 0], (10, 1))))
    boxes[:, 1] += 1
    objects = camera_boxes_to_objects(boxes, np.arange(10), np.ones(10), transform)
    assert len({o["label"] for o in objects}) == 10
    assert np.allclose([o["center"] for o in objects], centres @ transform[:3, :3].T + transform[:3, 3])


def test_empty_and_bad_values():
    assert camera_boxes_to_objects([], [], [], np.eye(4)) == []
    try:
        camera_boxes_to_objects([[0, 0, 1, 1, 2, 1, np.nan]], [0], [1], np.eye(4))
    except ValueError:
        pass
    else:
        raise AssertionError("Nonfinite boxes must fail visibly")


if __name__ == "__main__":
    for name, fn in sorted(globals().copy().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
