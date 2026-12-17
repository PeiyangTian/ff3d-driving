"""New final-render logic controls; no dataset reads or scientific result audits."""

import unittest

from final_render import composite_rows, playback_count, with_conditions


class FinalRenderTests(unittest.TestCase):
    def test_reference_timing_is_explicit_half_speed_at_twelve_encoded_fps(self):
        self.assertEqual(playback_count([0, 1000000, 2000000]), [24, 24, 24])
        self.assertEqual(playback_count([]), [])
        self.assertEqual(playback_count([0]), [24])

    def test_compact_s2_rows_get_metadata_weather_without_changing_errors(self):
        rows = [{"scene": "a", "err": 1.25}, {"scene": "b", "err": 9.0}]
        scenes = [
            {"name": "a", "description": "night and rain"},
            {"name": "b", "description": "train crossing"},
        ]
        enriched = with_conditions(rows, scenes)
        self.assertEqual(enriched[0]["condition"], "night")
        self.assertTrue(enriched[0]["rain"])
        self.assertEqual(enriched[1]["condition"], "day_clear")
        self.assertEqual(enriched[0]["err"], 1.25)
        self.assertNotIn("condition", rows[0])

    def test_composite_keys_keep_each_class_once_and_stable(self):
        car = {"clip": "b", "ann_token": "1", "label": "car"}
        ped = {"clip": "a", "ann_token": "2", "label": "pedestrian"}
        self.assertEqual(composite_rows([car, ped], [car, ped]), [ped, car])


if __name__ == "__main__":
    unittest.main()
