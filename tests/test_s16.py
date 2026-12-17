"""Synthetic S16 controls; these are never scientific results."""
import sys
import os
import json
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from s16_math import Bootstrap, align_indices, log_median, metric3d_checkpoint_keys, range_median


class S16Test(unittest.TestCase):
    def test_metric3d_checkpoint_allowlist(self):
        missing = ["depth_model.encoder.mask_token", "depth_model.encoder.norm.weight", "depth_model.encoder.norm.bias"]
        metric3d_checkpoint_keys(missing, [], True)
        with self.assertRaises(AssertionError):
            metric3d_checkpoint_keys(missing+["depth_model.encoder.blocks.0.weight"], [], True)
        with self.assertRaises(AssertionError):
            metric3d_checkpoint_keys(missing, [], False)
        with self.assertRaises(AssertionError):
            metric3d_checkpoint_keys([], ["unknown.weight"], True)

    def test_metric_log_median(self):
        np.testing.assert_allclose(log_median([[[1, 0]], [[4, 0]]]), [[2, 0]])
        np.testing.assert_allclose(log_median([[[2, 0]], [[4, 8]], [[100, 16]]]), [[4, np.sqrt(128)]], rtol=3e-6)

    def test_missing_majority(self):
        np.testing.assert_allclose(log_median([[[2]], [[0]], [[np.nan]]]), 0)

    def test_range_only_and_missing(self):
        p = np.array([[[3., 4.], [np.nan, np.nan]], [[6., 8.], [2., 0.]], [[9., 12.], [4., 0.]]])
        result = range_median(p)
        np.testing.assert_allclose(result[0], [6, 8])
        self.assertTrue(np.isnan(result[1]).all())

    def test_identity(self):
        np.testing.assert_equal(align_indices(["a", "b"], ["1", "2"], ["b"], ["2"]), [-1, 0])
        with self.assertRaises(AssertionError):
            align_indices([], [], ["a", "a"], ["1", "1"])
        empty = align_indices([], [], [], [])
        self.assertEqual(np.empty((0, 2))[empty].shape, (0, 2))

    def test_paired_bootstrap_empty_clusters(self):
        b = Bootstrap(["a", "a", "b"], ["a", "b", "empty"])
        self.assertEqual(b.mean(np.zeros(3), np.ones(3, bool)), [0., 0., 0.])
        self.assertEqual(b.median(np.array([2., 2., np.inf]), np.ones(3, bool)), [2., 2., 2.])
        self.assertEqual(b.weights.shape, (1000, 3))
        self.assertEqual(b.median_difference(np.array([2., 2., np.inf]), np.array([1., 1., np.inf]),
                                            np.ones(3, bool)), [1., 1., 1.])

    @unittest.skipUnless(os.environ.get("S16_REAL_SMOKE") == "1", "server-only two-image procedural smoke")
    def test_two_real_images(self):
        root = Path("/mnt/workspace/users/tianjun/research/cs543")
        work = Path(__file__).resolve().parents[1]
        sys.path[:0] = [str(work / p) for p in ("geometry", "datasets")]
        import cv2
        from PIL import Image
        from lift import ERODE_PX, MIN_PIXELS, robust_center, unproject
        from g1_transfer import camera2_shift, portable_features, project
        dataset = root.parent / "shared/data/kitti_object"
        image_ids = (dataset / "ImageSets/val.txt").read_text().split()[:2]
        tested = 0
        for image_id in image_ids:
            with Image.open(dataset / f"training/image_2/{image_id}.png") as im:
                rgb = np.array(im.convert("RGB"))
            calib = (dataset / f"training/calib/{image_id}.txt").read_text().splitlines()
            P2 = np.array([float(x) for x in next(s for s in calib if s.startswith("P2:")).split()[1:]]).reshape(3, 4)
            K = P2[:, :3]
            h, w = rgb.shape[:2]
            self.assertEqual(rgb.shape[2], 3)
            # A synthetic cuboid face on a real image/calibration is a procedural
            # shape/unit/coordinate control, never a measured depth result.
            depth = np.full((h, w), 20., np.float32)
            mk = np.zeros((h, w), bool)
            mk[h//3:2*h//3, w//3:2*w//3] = True
            np.testing.assert_allclose(log_median([depth]*3), depth, rtol=2e-6, atol=1e-6)
            eroded = cv2.erode(mk.astype(np.uint8), np.ones((2*ERODE_PX+1,)*2, np.uint8)).astype(bool)
            if eroded.sum() < MIN_PIXELS:
                eroded = mk
            points = unproject(eroded, depth, K)
            anchor = robust_center(points)[0]
            features = portable_features(mk, eroded, np.zeros_like(mk), depth, anchor, K, "car")
            self.assertIsNotNone(features)
            self.assertEqual(features.shape, (22,))
            np.testing.assert_allclose(points[:, 2], 20)
            camera2 = np.array([[2., -1., 20.]])
            uv, _ = project(camera2-camera2_shift(P2), P2)
            expected = (camera2 @ K.T)
            np.testing.assert_allclose(uv, expected[:, :2]/expected[:, 2:], atol=1e-8)
            tested += 1
        self.assertEqual(tested, 2)
        destination = root / "runs/s16/development_smoke.json"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(dict(synthetic_depth_and_masks=True, scientific_result=False, images=2,
            checks=["real RGB/calibration shapes", "metric median identity", "G1 portable shapes", "full P2 camera translation"],
            seed=543, images_used=image_ids)))


if __name__ == "__main__":
    unittest.main()
