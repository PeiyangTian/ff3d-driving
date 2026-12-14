"""Synthetic checks for depth sample reuse and scene grouping; no dataset is loaded."""
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
import depth  # noqa: E402


def test_scene_grouping():
    data = dict(scene=np.array(["a", "a", "b", "b", "a", "c"]),
                background=np.array([True, False, True, True, True, False]),
                pred=np.array([1., 9., 3., 4., 6., 2.]), lidar=np.array([1., 2., 2., 4., 3., 2.]))
    grouped = depth.background_by_scene(data)
    for scene in ("a", "b", "c"):
        mask = data["background"] & (data["scene"] == scene)
        original = depth.depth_errors(data["pred"][mask], data["lidar"][mask])
        for metric, value in original.items():
            assert grouped[scene][metric] == value or np.isnan(grouped[scene][metric]) and np.isnan(value)
    assert depth.background_by_scene({k: v[:0] for k, v in data.items()}) == {}


def test_sample_reuse():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        clips = [dict(clip_id="one", scene="a"), dict(clip_id="missing_scale", scene="b")]
        lidar = {"one": ((4, 3), np.array([0, 1, 3]), np.array([0, 1, 2]), np.array([1., 6., 12.]),
                         np.array([False, True, False]), np.array([True, False, True]))}
        for model, multiplier in (("first", 1), ("second", 3)):
            (root / f"recon/{model}").mkdir(parents=True)
            np.savez(root / f"recon/{model}/one.npz", depth=np.arange(1, 13, dtype=np.float32).reshape(3, 4) * multiplier)
            for method, scale in (("a", 1.0), ("b", 2.0)):
                target = root / f"lifted/oracle_gt/{model}/{method}"
                target.mkdir(parents=True)
                (target / "one.json").write_text(json.dumps(dict(scale=scale)))
                (target / "missing_scale.json").write_text(json.dumps(dict(scale=None)))
        sampled = {}
        with patch.object(depth, "OUT", str(root)), patch.object(depth.np, "load", wraps=np.load) as reader:
            for model, multiplier in (("first", 1), ("second", 3)):
                for method, scale in (("a", 1.0), ("b", 2.0)):
                    actual = depth.collect(f"{model}/{method}", "oracle_gt", clips, lidar, sampled)
                    np.testing.assert_array_equal(actual["pred"], np.array([1., 6., 12.]) * multiplier * scale)
                    np.testing.assert_array_equal(actual["lidar"], [1., 6., 12.])
                    np.testing.assert_array_equal(actual["scene"], ["a", "a", "a"])
            assert reader.call_count == 2


def test_correction_is_per_run_and_preserves_raw_samples():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "recon/model").mkdir(parents=True)
        np.savez(root / "recon/model/one.npz", depth=np.array([[1., 2., 4.]], np.float32))
        curve = dict(kind="power", gamma=2.0, d0=2.0)
        specs = (("corrected", dict(scale=2.0, depth_correction=curve), [2., 8., 32.]),
                 ("plain", dict(scale=3.0), [3., 6., 12.]))
        for method, metadata, _ in specs:
            target = root / f"lifted/oracle_gt/model/{method}"
            target.mkdir(parents=True)
            (target / "one.json").write_text(json.dumps(metadata))
        clips = [dict(clip_id="one", scene="a")]
        lidar = {"one": ((3, 1), np.arange(3), np.zeros(3, int), np.array([1., 2., 4.]),
                         np.zeros(3, bool), np.ones(3, bool))}
        sampled = {}
        with patch.object(depth, "OUT", str(root)), patch.object(depth.np, "load", wraps=np.load) as reader:
            for method, _, expected in specs:
                actual = depth.collect(f"model/{method}", "oracle_gt", clips, lidar, sampled)
                np.testing.assert_array_equal(actual["pred"], expected)
            np.testing.assert_array_equal(sampled["model", "one"], [1., 2., 4.])
            assert reader.call_count == 1


if __name__ == "__main__":
    test_scene_grouping()
    test_sample_reuse()
    test_correction_is_per_run_and_preserves_raw_samples()
    print("3 depth cache tests passed")
