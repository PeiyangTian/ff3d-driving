"""Synthetic AP controls: duplicates, confidence ties, strict distance and perfect GT."""

import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from surround_eval import ap_rows, own_match
from nuscenes.eval.common.data_classes import EvalBoxes
from nuscenes.eval.common.utils import center_distance
from nuscenes.eval.detection.data_classes import DetectionBox
from nuscenes.eval.detection.algo import accumulate, calc_ap


def box(token, x, score):
    return DetectionBox(
        sample_token=token,
        translation=(float(x), 0.0, 0.0),
        size=(2.0, 4.0, 1.5),
        rotation=(1.0, 0.0, 0.0, 0.0),
        velocity=(0.0, 0.0),
        num_pts=1,
        detection_name="car",
        detection_score=float(score),
        attribute_name="vehicle.parked",
    )


def test_matching_and_ap_match_devkit():
    gt, pred = EvalBoxes(), EvalBoxes()
    gt.add_boxes("a", [box("a", 0, 1), box("a", 5, 1)])
    gt.add_boxes("b", [box("b", 0, 1)])
    pred.add_boxes(
        "a",
        [box("a", 0.5, 0.9), box("a", 0.1, 0.9), box("a", 5.2, 0.8), box("a", 20, 0.7)],
    )
    pred.add_boxes("b", [box("b", 0.5, 0.95)])
    for threshold in (0.5, 1.0, 2.0, 4.0):
        rows, counts = own_match(
            gt, pred, "car", threshold, {"a": "s1", "b": "s2"}, ["s1", "s2"]
        )
        official = calc_ap(
            accumulate(gt, pred, "car", center_distance, threshold), 0.1, 0.1
        )
        assert abs(ap_rows(rows, int(counts.sum())) - official) < 1e-12
        if threshold == 0.5:
            assert rows[0, 1] == 0


def test_gt_positive_control():
    gt = EvalBoxes()
    gt.add_boxes("a", [box("a", 0, 1), box("a", 5, 1)])
    rows, counts = own_match(gt, gt, "car", 0.5, {"a": "s1"}, ["s1"])
    assert np.isclose(ap_rows(rows, int(counts.sum())), 1.0)


if __name__ == "__main__":
    test_matching_and_ap_match_devkit()
    test_gt_positive_control()
    print("2 synthetic surround AP controls passed")
