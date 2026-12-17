"""New fair-metric selection and legend-only body-edit controls; synthetic, no result audit."""

import unittest

import numpy as np
from video_v5 import LEGEND_TOP, assemble, replace_legend


class VideoCardTests(unittest.TestCase):
    def test_recall_and_AP_are_selected_from_distinct_protocol_fields(self):
        stats = lambda x: {"value": x, "low": x - 0.01, "high": x + 0.01}
        stage = {
            "summary": [
                {
                    "method": m,
                    "label": c,
                    "range": "all",
                    "n": 3,
                    "stats": {"R@2": stats(0.6)},
                }
                for m in ["Metric3D_primary150", "head150"]
                for c in ["car", "pedestrian"]
            ]
        }
        fair = {
            "F1": [
                {
                    "method": "pgd_R1",
                    "label": c,
                    "range": "all",
                    "n": 3,
                    "metrics": {"R@2": stats(0.45)},
                }
                for c in ["car", "pedestrian"]
            ],
            "F2": [
                {
                    "method": m,
                    "label": c,
                    "n_gt": 3,
                    "AP2_interval": stats(0.4),
                    "default_recall": 0.99,
                }
                for m in ["pgd", "fcos3d", "pipeline"]
                for c in ["car", "pedestrian"]
            ],
        }
        confidence = {
            "choices": {"150": {"selected_scenes": 150, "chosen": "probability"}},
            "metrics": {
                "150/probability": {
                    c: {"AP2": stats(0.5)} for c in ["car", "pedestrian"]
                }
            },
        }
        metric = {
            "metrics": {
                "Metric3D_150": {
                    c: {"AP2": stats(0.55), "n_gt": 3} for c in ["car", "pedestrian"]
                }
            },
            "choice": {"rule": "train-only"},
        }
        cards = assemble(stage, fair, confidence, metric, 150, 10)
        self.assertEqual(
            cards["given_mask_recall_at_2m"][2]["classes"]["car"]["value"], 0.45
        )
        self.assertEqual(
            cards["end_to_end_AP_at_2m"][2]["classes"]["car"]["value"], 0.4
        )
        self.assertEqual(
            cards["end_to_end_AP_at_2m"][1]["classes"]["car"]["value"], 0.5
        )
        self.assertEqual(len(cards["given_mask_recall_at_2m"]), 3)
        self.assertEqual(len(cards["end_to_end_AP_at_2m"]), 4)

    def test_body_edit_leaves_all_scene_pixels_above_legend_untouched(self):
        frame = np.zeros((1080, 8, 3), dtype=np.uint8)
        strip = np.full((1080 - LEGEND_TOP, 8, 3), 100, dtype=np.uint8)
        result = replace_legend(frame, strip)
        self.assertFalse(result[:LEGEND_TOP].any())
        self.assertTrue((result[LEGEND_TOP:] == 100).all())
        self.assertFalse(frame.any())


if __name__ == "__main__":
    unittest.main()
