"""Synthetic geometry and compact print-layout bounds; no dataset/model access."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from compact_v6 import CLIPS, gallery, stage, surface_points
from common import project_ego
from apply_cached_v6 import cached_span


class SurfaceTests(unittest.TestCase):
    def test_z_depth_unprojection_and_camera_ego_round_trip(self):
        k = np.array([[7., .3, 2.1], [0, 9., 1.7], [0, 0, 1.]])
        t = np.array([[0., 0, 1, 3], [-1, 0, 0, -2], [0, -1, 0, 1.2], [0, 0, 0, 1]])
        depth = np.arange(20).reshape(4, 5).astype(float)
        depth[0, 3] = np.nan
        mask = np.zeros((4, 5), bool)
        mask[::2] = True
        points = surface_points(mask, depth, k, t)
        uv, camera = project_ego(points, {"K": k, "T_ego_sensor": t})
        v, u = np.nonzero(mask & np.isfinite(depth) & (depth > 0))
        np.testing.assert_allclose(uv, np.stack([u, v], axis=1), atol=1e-12)
        np.testing.assert_allclose(camera[:, 2], depth[v, u])
        limited = surface_points(mask, depth, k, t, limit=3)
        np.testing.assert_allclose(limited, points[np.linspace(0, len(points)-1, 3).astype(int)])

    def test_print_bounds_fonts_and_footer(self):
        item = dict(image=np.zeros((90, 160, 3), dtype=np.uint8), gt=[],
                    masks=dict(masks=np.zeros((0, 90, 160), bool), labels=[], track_ids=[]),
                    f=dict(size=(160, 90), K=np.eye(3), T_ego_sensor=np.eye(4)))
        items = [dict(item, clip=dict(clip_id=c)) for c in CLIPS]
        predictions = {c: [] for c in CLIPS}
        with TemporaryDirectory() as out:
            anchor = dict(center=[20., -4, 0], anchor=[18., -3, 0], eligible=True)
            a = stage(items[0], [anchor], np.ones((90, 160)), Path(out))
            b = gallery(items, predictions, predictions, Path(out))
        self.assertLessEqual(a['height_cm'], 5.5)
        self.assertLessEqual(b['height_cm'], 7)

    def test_score_control_uses_full_vectors_and_rejects_mismatch(self):
        cached = np.array([[.1, 0, 0, 3], [.8, 1, 0, 3], [.7, 0, 0, 3], [.2, 0, 1, 3]])
        result = cached_span(cached[1:3], cached)
        self.assertEqual(result['predictions'], 2)
        self.assertEqual(result['matching_spans'], [[1, 3]])
        changed = cached[1:3].copy()
        changed[1, 1] = 1
        with self.assertRaises(AssertionError):
            cached_span(changed, cached)


if __name__ == "__main__":
    unittest.main()
