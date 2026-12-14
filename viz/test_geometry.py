"""Synthetic smoke checks for visualization coordinates and selection; no dataset or scientific results."""
import unittest
from argparse import Namespace

import numpy as np
from common import (
    bev_xy,
    box_corners,
    center_value,
    in_footprint,
    method_spec,
    project_ego,
    provenance,
    valid_center,
)
from gallery import select
from video import scene_clips


class CoordinateTests(unittest.TestCase):
    def test_non_smoke_preview_provenance_is_supported(self):
        record = provenance(Namespace(set="val", out="preview"))
        self.assertFalse(record["smoke"])
        self.assertEqual(record["config"]["set"], "val")

    def test_explicit_per_class_keys_never_substitute_missing_estimates(self):
        method = method_spec("s2_val@vggt/mono_depth_focal:car>center_extent,pedestrian>center_q=Fitted", "val")
        car = {"label": "car", "center_extent": [12., 2., 1.], "center_q": [99., 99., 99.]}
        pedestrian = {"label": "pedestrian", "center_extent": [99., 99., 99.], "center_q": [8., -2., 1.]}
        self.assertEqual(center_value(car, method.key), [12., 2., 1.])
        self.assertEqual(center_value(pedestrian, method.key), [8., -2., 1.])
        self.assertFalse(valid_center({"label": "car", "center_q": [1., 2., 3.]}, method.key))
        self.assertFalse(valid_center({"label": "truck", "center_extent": [1., 2., 3.]}, method.key))

    def test_asymmetric_camera_roundtrip_and_handedness(self):
        # OpenCV z forward maps to ego x; camera x right maps to ego -y.
        transform = np.array([[0., 0., 1., 1.5], [-1., 0., 0., .2], [0., -1., 0., 1.7], [0., 0., 0., 1.]])
        f = {"T_ego_sensor": transform, "K": np.array([[1000., 0., 800.], [0., 990., 450.], [0., 0., 1.]])}
        camera = np.array([[2., 1., 20.], [-4., -1., 40.]])
        ego = camera @ transform[:3, :3].T + transform[:3, 3]
        uv, recovered = project_ego(ego, f)
        np.testing.assert_allclose(recovered, camera, atol=1e-12)
        np.testing.assert_allclose(uv, [[900, 499.5], [700, 425.25]], atol=1e-12)
        plotted = bev_xy([[10, 3, 0], [20, -4, 0]])
        np.testing.assert_array_equal(plotted, [[-3, 10], [4, 20]])

    def test_rotated_box_and_lidar_control(self):
        g = {"center": [12., 3., 1.], "wlh": [2., 6., 2.], "yaw": np.pi / 2}
        pts = np.array([[12., 5.9, 1.], [12.9, 3., 1.], [13.1, 3., 1.], [12., 6.1, 1.]])
        np.testing.assert_array_equal(in_footprint(pts, g), [True, True, False, False])
        corners = box_corners(g)
        np.testing.assert_allclose(corners[0], [11, 6], atol=1e-12)
        np.testing.assert_allclose(corners[0], corners[-1])


class SelectionTests(unittest.TestCase):
    def test_unlisted_video_frame_still_requires_predictions_when_context_exists(self):
        class FakeNusc:
            def __init__(self):
                self.scene = [{"name": "test", "first_sample_token": "s0"}]

            def get(self, table, token):
                if table == "sample":
                    i = int(token[1:])
                    return {"data": {"CAM_FRONT": f"cam{6 * i}"}, "next": f"s{i + 1}" if i < 2 else ""}
                i = int(token[3:])
                return {"prev": f"cam{i - 1}" if i else ""}

        class FakeData:
            def nusc(self):
                return FakeNusc()

            def load_clips(self):
                return []

        clips = scene_clips(FakeData(), "test")
        self.assertEqual([context for _, context, _ in clips], [False, False, True])
        self.assertFalse(any(declared for _, _, declared in clips))
        self.assertEqual(len(clips[2][0]["sample_data_tokens"]), 8)

    def test_misses_are_worst_and_strata_are_explicit(self):
        rows, contexts = [], {}
        for i, err in enumerate([1., 4., np.inf]):
            clip = f"clip{i}"
            token = f"token{i}"
            rows.append({"clip": clip, "ann_token": token, "label": "car", "err": err, "range": 35.,
                             "visibility": 1, "speed": 1., "night": False, "rain": False, "condition": "day_clear"})
            contexts[clip] = {"size": (1600, 900), "gt": {token: {"ann_token": token, "label": "car",
                                                                         "box2d": [0, 20, 100, 200], "center": [35, 0, 0]}}}
        a, b = select(rows, contexts), select(rows, contexts)
        self.assertEqual(a, b)
        self.assertEqual(next(e for e in a["entries"] if e["rule"] == "worst_far")["clip_id"], "clip2")
        self.assertEqual(next(e for e in a["entries"] if e["rule"] == "best_long_range")["clip_id"], "clip0")
        self.assertTrue(any(e.get("condition") == "rain" for e in a["unavailable"]))


if __name__ == "__main__":
    unittest.main()
