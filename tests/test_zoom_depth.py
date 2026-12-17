"""Synthetic unit tests only: pinhole rays, blending, shapes and exact clusters."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from zoom_depth import blend_log, cluster_samples, crop_intrinsics, shape_record, tile_boxes


class ZoomTest(unittest.TestCase):
    def test_rays(self):
        K = np.array([[1200., 0, 810], [0, 1200, 480], [0, 0, 1]])
        box = (400, 225, 1200, 675)
        pixel = np.array([623., 350., 1.])
        cropped = pixel - [box[0], box[1], 0]
        np.testing.assert_allclose(np.linalg.solve(K, pixel),
                                   np.linalg.solve(crop_intrinsics(K, box), cropped))

    def test_blend(self):
        K = np.array([[100., 0, 80], [0, 100, 45], [0, 0, 1]])
        base = np.full((90, 160), 7., np.float32)
        for variant in ("Z2", "Z3"):
            boxes = tile_boxes(base.shape, K, variant)
            tiles = [np.full((b[3] - b[1], b[2] - b[0]), 7.) for b in boxes]
            np.testing.assert_allclose(blend_log(base, boxes, tiles, variant == "Z3"), base, rtol=1e-6)
        boxes = [(0, 0, 160, 90)] * 2
        out = blend_log(base, boxes, [np.full_like(base, 4), np.full_like(base, 16)])
        np.testing.assert_allclose(out, 8, rtol=1e-6)
        boxes = tile_boxes(base.shape, K, "Z3")
        out = blend_log(base, boxes, [np.full((b[3]-b[1], b[2]-b[0]), 20) for b in boxes], True)
        np.testing.assert_allclose(out[0], 7, rtol=1e-6)

    def test_official_shape(self):
        constraints = dict(ratio_bounds=[.5, 2.5], pixels_min=200000, pixels_max=600000)
        K = np.array([[1266., 0, 816], [0, 1266, 491], [0, 0, 1]])
        r = shape_record((900, 1600), K, constraints)
        self.assertEqual(r["model_hw"], [588, 1036])
        self.assertEqual(len(tile_boxes((900, 1600), K, "Z2")), 9)
        self.assertEqual(len(tile_boxes((900, 1600), K, "Z3")), 5)

    def test_exact_bootstrap(self):
        rng = np.random.default_rng(9)
        v = np.round(rng.normal(size=80), 1)
        v[3] = np.nan
        c = rng.integers(0, 5, len(v))
        w = rng.multinomial(6, np.ones(6) / 6, size=37)
        for kind in ("mean", "median"):
            point, samples = cluster_samples(v, c, w, kind)
            func = np.nanmedian if kind == "median" else np.nanmean
            explicit = [func(np.repeat(v, row[c])) if row[c].sum() else np.nan for row in w]
            np.testing.assert_allclose(samples, explicit, equal_nan=True)
            self.assertAlmostEqual(point, func(v))


if __name__ == "__main__":
    unittest.main()
