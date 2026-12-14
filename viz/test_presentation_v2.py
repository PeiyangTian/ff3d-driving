"""New presentation counter/coordinate controls only; no result-table audit."""

import unittest

import numpy as np
from presentation_v2 import head_matches, lidar_clusters


class PresentationTests(unittest.TestCase):
    def test_counter_is_strict_class_aware_and_filters_prediction_ranges(self):
        gt = [
            {"label": "car", "center": [10.0, 0.0, 0.0]},
            {"label": "pedestrian", "center": [20.0, 0.0, 0.0]},
            {"label": "car", "center": [49.0, 0.0, 0.0]},
        ]
        preds = [
            {"label": "car", "center_head": [11.9, 0.0, 0.0], "score": 0.9},
            {"label": "pedestrian", "center_head": [22.0, 0.0, 0.0], "score": 0.8},
            {"label": "car", "center_head": [50.5, 0.0, 0.0], "score": 0.7},
        ]
        self.assertEqual(head_matches(gt, preds), {0: 0})

    def test_lidar_centre_uses_camera_median_then_reference_ego_transform(self):
        transform = np.array(
            [
                [0.0, 0.0, 1.0, 1.5],
                [-1.0, 0.0, 0.0, 0.2],
                [0.0, -1.0, 0.0, 1.7],
                [0.0, 0.0, 0.0, 1.0],
            ]
        )
        xyz = np.array([[1.0, 2.0, 10.0], [3.0, 4.0, 20.0]])
        ego = xyz @ transform[:3, :3].T + transform[:3, 3]
        item = {
            "uv": np.array([[0.0, 0.0], [1.0, 0.0]]),
            "xyz": xyz,
            "ego": ego,
            "f": {"T_ego_sensor": transform},
            "masks": {
                "masks": np.array([[[True, True]]]),
                "labels": ["car"],
                "track_ids": [7],
            },
        }
        clusters = lidar_clusters(item)
        self.assertEqual(clusters[0][0], 7)
        np.testing.assert_allclose(clusters[0][2], [16.5, -1.8, -1.3])


if __name__ == "__main__":
    unittest.main()
