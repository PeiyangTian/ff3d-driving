"""Synthetic checks only: python perception/test_common.py."""
import unittest

import numpy as np
from common import box_iou, mask_box, nms
from detector import map_label


class TestPerception(unittest.TestCase):
    def test_boxes_and_nms(self):
        boxes = np.asarray([[1, 2, 5, 8], [1, 2, 5, 8], [1, 2, 5, 8]])
        np.testing.assert_allclose(box_iou(boxes, boxes), 1)
        self.assertEqual(nms(boxes, ["car", "car", "truck"], [0.8, 0.9, 0.7]).tolist(), [1, 2])
        mask = np.zeros((10, 10), bool)
        mask[2:8, 1:5] = True
        self.assertEqual(mask_box(mask), boxes[0].tolist())
        self.assertEqual(mask_box(~np.ones_like(mask)), [0, 0, 0, 0])

    def test_labels(self):
        self.assertEqual(map_label("construction vehicle"), "construction_vehicle")
        self.assertEqual(map_label("a person"), "pedestrian")
        self.assertEqual(map_label("truck"), "truck")
        self.assertIsNone(map_label("carpet"))
        self.assertEqual(map_label("car pedestrian", baseline=True), "car")

    def test_backward_propagation(self):
        import torch
        from export_video_masks import propagate

        class FakeVideo:
            def add_new_mask(self, state, frame_idx, obj_id, mask):
                assert frame_idx == 2 and obj_id == 0

            def propagate_in_video(self, state, start_frame_idx, reverse):
                assert start_frame_idx == 2 and reverse
                for index in (2, 1, 0):
                    yield index, [0], torch.full((1, 1, 3, 4), 1.0 if index == 1 else -1.0)

        reference = np.zeros((2, 3, 4), bool)
        reference[0, 1, 2] = True
        masks, scores = propagate(FakeVideo(), {"num_frames": 3}, reference, [0.8, 0.7], 2)
        np.testing.assert_array_equal(masks[2], reference)
        np.testing.assert_allclose(scores, [[0, 0], [0.8, 0], [0.8, 0]])
        masks, scores = propagate(FakeVideo(), {"num_frames": 3}, reference[:0], [], 2)
        self.assertEqual(masks.shape, (3, 0, 3, 4))
        self.assertEqual(scores.shape, (3, 0))

    def test_detector_matching_positive_control(self):
        from detector_experiment import match_2d
        gt = [{"ann_token": "a", "label": "car", "box2d": [1, 2, 5, 8], "range": 10, "num_pts": 1, "center_in_image": True},
              {"ann_token": "b", "label": "pedestrian", "box2d": [8, 2, 10, 8], "range": 10, "num_pts": 1, "center_in_image": True},
              {"ann_token": "c", "label": "truck", "box2d": [12, 2, 20, 8], "range": 10, "num_pts": 1, "center_in_image": True}]
        pred = {"boxes": np.asarray([g["box2d"] for g in gt]), "labels": np.asarray(["car", "pedestrian", "car"]), "scores": np.ones(3)}
        matched, status = match_2d(pred, gt)
        self.assertEqual(matched, {0: 0, 1: 1})
        self.assertEqual(status, ["tp", "tp", "fp"])
        pred["labels"][2] = "truck"
        self.assertEqual(match_2d(pred, gt)[1], ["tp", "tp", "ignored"])

    def test_track_association(self):
        from tracks import associate
        previous = [{"label": "car", "global_center": [0, 0, 0], "timestamp": 0},
                    {"label": "pedestrian", "global_center": [10, 0, 0], "timestamp": 0}]
        current = [{"label": "pedestrian", "global_center": [11, 0, 0]},
                   {"label": "car", "global_center": [2, 0, 0]}, {"label": "car", "global_center": [100, 0, 0]}]
        self.assertEqual(associate(previous, current, 1_000_000, {"car": 5, "pedestrian": 2}), [(0, 1), (1, 0)])
        self.assertEqual(associate(previous, current, 2_000_000, {"car": 5, "pedestrian": 2}), [])

    def test_paired_zoom_control(self):
        from report_zoom import paired_groups
        clips = [{"clip_id": "a", "scene": "one"}, {"clip_id": "b", "scene": "two"},
                 {"clip_id": "c", "scene": "empty"}]
        before = [{"clip_id": c, "ann_token": c, "label": "car", "range": 35, "hit": hit}
                  for c, hit in (("a", 0), ("b", 1))]
        after = [dict(r, hit=1) for r in before]
        result = paired_groups(before, after, clips)[0]["delta_recall"]
        self.assertEqual(result["n"], 2)
        self.assertEqual(result["scenes"], 3)
        self.assertEqual(result["value"], .5)
        self.assertEqual(result["ci95"], [0, 1])
        identical = paired_groups(before, before, clips)[0]["delta_recall"]
        self.assertEqual(identical["value"], 0)
        self.assertEqual(identical["ci95"], [0, 0])
        with self.assertRaises(ValueError):
            paired_groups(before, after[::-1], clips)

    def test_track_global_frame(self):
        from tracks import to_global
        transform = np.asarray([[0, -1, 0, 10], [1, 0, 0, 20], [0, 0, 1, 2], [0, 0, 0, 1]], float)
        np.testing.assert_allclose(to_global([3, 4, 5], transform), [6, 23, 7])
        other_ego = np.eye(4)
        other_ego[:3, 3] = [1, 2, 3]
        np.testing.assert_allclose(to_global([5, 21, 4], other_ego), to_global([3, 4, 5], transform))

    def test_fit_split_guard(self):
        from unittest.mock import patch

        from detector_experiment import fit
        for output, version in (("val", "v1.0-trainval"), ("traincal", "v1.0-mini")):
            with patch.dict("os.environ", {"FF3D_OUTPUT_SET": output, "FF3D_NUSC_VERSION": version}), self.assertRaises(RuntimeError):
                fit(None, [])

    def test_oracle_video_localization_positive_control(self):
        import json
        import sys
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from unittest.mock import patch

        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "eval"))
        import localization
        clip = {"clip_id": "c", "scene": "synthetic"}
        gt = {"ann_token": "g", "label": "car", "center": [10., 1., 0.], "range": 10., "visibility": 4, "speed": 0.}
        ctx = {"c": {"scored": [gt], "ignore": [], "camera_xy": [0., 0.], "ego_speed": 0.,
                     "dynamic_share": 0., "night": False, "rain": False, "condition": "day_clear", "location": "synthetic"}}
        with TemporaryDirectory() as tmp, patch.object(localization, "OUT", tmp):
            for x in (10., 20.):
                rows_by_source = []
                for source in ("oracle_gt", "oracle_gt_video"):
                    path = Path(tmp) / "lifted" / source / "lidar_oracle/native/c.json"
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(json.dumps({"objects": [{"label": "car", "center": [x, 1., 0.], "score": 1., "gt_ann_token": "g"}]}))
                    rows, detection = localization.evaluate("lidar_oracle/native", "center", source, [clip], ctx)
                    self.assertIsNone(detection)
                    self.assertEqual(rows[0]["err"], x - 10.)
                    self.assertEqual(rows[0]["hit@4"], x == 10.)
                    rows_by_source.append(rows)
                self.assertEqual(rows_by_source[0], rows_by_source[1])


if __name__ == "__main__":
    unittest.main()
