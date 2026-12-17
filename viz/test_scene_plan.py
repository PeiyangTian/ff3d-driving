"""Synthetic scene-selection and NPZ-header controls; not scientific results."""
import json
import os
import tempfile
import unittest
from pathlib import Path

import numpy as np
from scene_plan import mask_header, median_scenes


class ScenePlanTests(unittest.TestCase):
    def test_median_scene_counts_misses_and_uses_lower_median(self):
        rows = []
        for scene, errors in (("a", [1., np.inf]), ("b", [2., 2.]), ("c", [1., 1.]), ("d", [3., 3.])):
            for i, err in enumerate(errors):
                rows.append({"scene": scene, "clip": f"{scene}{i}", "err": err, "condition": "day_clear"})
        result = median_scenes(rows)
        json.dumps(result, allow_nan=False)
        self.assertEqual(result["selected"][0]["scene"], "b")
        self.assertEqual(result["selected"][0]["rank_zero_based"], 1)
        self.assertEqual(result["ranked_scenes"]["day_clear"][-1]["median_status"], "miss")
        self.assertEqual({x["condition"] for x in result["unavailable"]}, {"rain", "night"})

    def test_bad_errors_and_inconsistent_conditions_are_rejected(self):
        for value in (np.nan, -1.):
            with self.assertRaises(ValueError):
                median_scenes([{"scene": "a", "clip": "a", "err": value, "condition": "night"}])
        with self.assertRaises(ValueError):
            median_scenes([{"scene": "a", "clip": "a", "err": 1., "condition": "night"},
                           {"scene": "a", "clip": "b", "err": 2., "condition": "rain"}])

    def test_header_validates_temporal_pixel_shape_and_boolean_dtype(self):
        base = Path(os.environ["FF3D_ROOT"]) / "outputs/s13_visuals/scene_plan_tests"
        base.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=base) as folder:
            path = Path(folder) / "mask.npz"
            np.savez_compressed(path, masks=np.zeros((8, 2, 9, 16), bool))
            self.assertEqual(mask_header(path, (8, 9, 16))["status"], "ok")
            self.assertEqual(mask_header(path, (8, 16, 9))["status"], "invalid_shape_or_dtype")
            np.savez_compressed(path, masks=np.zeros((8, 2, 9, 16), np.uint8))
            self.assertEqual(mask_header(path, (8, 9, 16))["status"], "invalid_shape_or_dtype")
            path.write_bytes(b"invalid zip")
            self.assertEqual(mask_header(path, (8, 9, 16))["status"], "invalid_archive")


if __name__ == "__main__":
    unittest.main()
