"""Synthetic E4 geometry, paired statistics and scorer controls. No scientific results.
Usage: python tests/test_mask_dynamic.py
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "geometry"), str(CODE / "perception"), str(CODE / "eval")]
import localization
import s9_utils as helpers
from oracle_moving import projected_rectangle
from s9_reporting import signed_extremes


def test_projection_and_near_clip():
    K = np.array([[100, 0, 100], [0, 100, 100], [0, 0, 1.]])
    corners = np.array([[1, 1, 1, 1, -1, -1, -1, -1],
                        [1, -1, -1, 1, 1, -1, -1, 1],
                        [11, 11, 9, 9, 11, 11, 9, 9.]])
    assert np.array_equal(projected_rectangle(corners, K, (200, 200)), [88, 88, 112, 112])
    corners[2] -= 20
    assert projected_rectangle(corners, K, (200, 200)) is None
    corners[2] += 10
    rectangle = projected_rectangle(corners, K, (200, 200))
    assert np.array_equal(rectangle, [0, 0, 199, 199])


def test_zero_and_reference_pixels_unchanged():
    rgb = np.arange(120, dtype=np.uint8).reshape(5, 8, 3)
    mask = np.zeros((5, 8), bool)
    assert np.array_equal(helpers.paint(rgb, mask, "mean", [20, 30, 40]), rgb)
    mask[1:3, 2:4] = True
    painted = helpers.paint(rgb, mask, "mean", [20, 30, 40])
    assert np.array_equal(painted[~mask], rgb[~mask])
    assert np.all(painted[mask] == [20, 30, 40])
    with tempfile.TemporaryDirectory() as folder:
        original = str(Path(folder) / "in.png")
        Image.fromarray(rgb).save(original)
        with helpers.painted_paths([original]*2, np.stack([mask, mask]), 1, "ctx", "mean", [20, 30, 40], folder) as paths:
            assert paths[1] == original
            assert np.array_equal(np.asarray(Image.open(paths[0])), painted)
        with helpers.painted_open([original], np.zeros((1, 5, 8), bool), 0, "all", "mean", [20, 30, 40]) as paths:
            assert np.array_equal(np.asarray(Image.open(paths[0])), rgb)


def test_scene_paired_and_bins():
    result = helpers.scene_paired([[1, 3], [4, 6], [7, 9]], ["a", "a", "b"], boot=50)
    assert result["n"] == 3 and result["scenes"] == 2
    assert result["delta"] == 2 and result["ci"] == [2, 2]
    result = helpers.scene_paired([[np.nan, 3], [4, 6]], ["a", "b"], boot=50)
    assert result["n"] == 1 and result["delta"] == 2
    assert [helpers.dynamic_bin(x) for x in [0, .02, .021, .1, .101]] == ["none", "0-2%", "2-10%", "2-10%", ">10%"]


def test_extreme_galleries_never_invent_a_change_direction():
    rows = [{"clip": str(i), "error_0": 10., "error_1": value} for i, value in enumerate((8., 9., 10., 11., np.nan))]
    selected, counts = signed_extremes(rows, "error")
    assert [r["clip"] for r in selected["decreased"]] == ["0", "1"]
    assert [r["clip"] for r in selected["increased"]] == ["3"]
    assert counts["unchanged"] == 1 and counts["excluded"] == 1
    selected, counts = signed_extremes(rows[2:4], "error")
    assert selected["decreased"] == [] and counts["shown_increased"] == 1


def test_ground_truth_through_standard_scorer():
    clips = [{"clip_id": "synthetic", "scene": "scene"}]
    gt = {"ann_token": "a", "label": "car", "center": [10, 2, 0], "range": 10.2, "visibility": 4, "speed": 0.}
    ctx = {"synthetic": {"camera_xy": [0, 0], "scored": [gt], "ignore": [], "ego_speed": 1., "dynamic_share": 0.,
                              "night": False, "rain": False, "condition": "day_clear", "location": "synthetic"}}
    with tempfile.TemporaryDirectory() as folder:
        original = localization.OUT
        localization.OUT = folder
        try:
            path = Path(folder) / "lifted/oracle_gt/control/lidar/synthetic.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({"objects": [{"center_prior": gt["center"], "label": "car", "gt_ann_token": "a"}]}))
            rows, _ = localization.evaluate("control/lidar", "center_prior", "oracle_gt", clips, ctx)
            assert len(rows) == 1 and rows[0]["err"] == 0 and rows[0]["hit@0.5"]
        finally:
            localization.OUT = original


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok", name)
    print(f"{len(tests)} tests passed (synthetic)")
