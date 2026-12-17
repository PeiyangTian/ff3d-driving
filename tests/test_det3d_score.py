"""Synthetic checks of detector scene resampling. No dataset/GPU access.
Usage: python tests/test_det3d_score.py
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
from det3d_score import (
    clean,
    detection_intervals,
    paired_summary,
    recall_averaged_ate,
    summarize,
)


def rows():
    return [dict(clip="a", scene="scene-a", ann_token="ann-a", err=0.1, radial=-0.1, lateral=0.0,
                 **{f"hit@{t:g}": True for t in (0.5, 1, 2, 4)}),
            dict(clip="b", scene="scene-b", ann_token="ann-b", err=2.5, radial=2.5, lateral=0.0,
                 **{f"hit@{t:g}": t > 2.5 for t in (0.5, 1, 2, 4)})]


def test_resample_keeps_a_scene_together_and_empty_scenes():
    table = summarize(rows(), ["scene-a", "scene-b", "scene-empty"],
                      np.array([[0, 0, 2], [1, 1, 2], [0, 1, 2]]))
    assert table["metrics"]["R@2"]["value"] == 0.5
    assert np.allclose(table["metrics"]["R@2"]["ci95"], [0.025, 0.975])
    assert table["matched_at4"] == 2
    json.dumps(clean(table), allow_nan=False)


def test_paired_identical_models_have_zero_interval():
    result = paired_summary(rows(), rows(), ["scene-a", "scene-b"], np.array([[0, 0], [1, 1], [0, 1]]))
    assert all(value["value"] == 0 and value["ci95"] == [0, 0] for value in result.values())


def test_detection_bootstrap_matches_a_known_precision_and_ap():
    with tempfile.TemporaryDirectory() as temporary:
        output = Path(temporary)
        target = output / "lifted/det3d/pgd/native/a.json"
        target.parent.mkdir(parents=True)
        target.write_text(json.dumps({"objects": [
            {"label": "car", "center": [10, 0, 0], "score": 0.9},
            {"label": "car", "center": [30, 0, 0], "score": 0.8},
            {"label": "pedestrian", "center": [12, 0, 0], "score": 0.7}]}))
        clips = [{"clip_id": "a", "scene": "scene-a"}]
        context = {"a": {"scored": [{"label": "car", "center": [10, 0, 0]},
                                     {"label": "pedestrian", "center": [12, 0, 0]}], "ignore": []}}
        result = detection_intervals("pgd/native", clips, context, output, ["scene-a"], np.array([[0], [0]]))
        metrics = result["car@2"]["metrics"]
        assert result["car@2"]["tp"] == 1 and result["car@2"]["n_predictions"] == 2
        assert metrics["precision"]["value"] == 0.5 and metrics["precision"]["ci95"] == [0.5, 0.5]
        assert metrics["recall"]["value"] == 1
        # nuScenes interpolation takes the last precision at recall 1: 89 full
        # grid cells plus (0.5-0.1)/0.9 for the final cell, divided by 90.
        assert abs(metrics["ap"]["value"] - 805 / 810) < 1e-12
        assert abs(result["mean_ap"]["car"]["value"] - 805 / 810) < 1e-12


def test_recall_averaged_ate_matches_the_official_devkit():
    from nuscenes.eval.common.data_classes import EvalBoxes
    from nuscenes.eval.common.utils import center_distance
    from nuscenes.eval.detection.algo import accumulate, calc_tp
    from nuscenes.eval.detection.data_classes import DetectionBox

    def box(x, sample, score):
        return DetectionBox(sample_token=sample, translation=(x, 0.0, 0.0), size=(1.0, 2.0, 1.0),
                            rotation=(1.0, 0.0, 0.0, 0.0), velocity=(0.0, 0.0),
                            detection_name="car", detection_score=score)

    gt, predictions = EvalBoxes(), EvalBoxes()
    for sample, x, error, score in (("a", 10.0, 0.1, 0.9), ("b", 20.0, 1.9, 0.8)):
        gt.add_boxes(sample, [box(x, sample, -1.0)])
        predictions.add_boxes(sample, [box(x + error, sample, score)])
    official = calc_tp(accumulate(gt, predictions, "car", center_distance, 2.0), 0.1, "trans_err")
    actual = recall_averaged_ate(np.array([0.9, 0.8]), np.array([True, True]), np.array([0.1, 1.9]), 2)
    assert abs(actual - official) < 1e-12


if __name__ == "__main__":
    for name, fn in sorted(globals().copy().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
