"""Synthetic regression tests for thresholding empty detector-mask archives."""

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "training"))
from lift_head_mask_filter import filter_mask_arrays


class MaskFilter(unittest.TestCase):
    def archive(self, scores):
        n = len(scores)
        return dict(
            masks=np.ones((2, n, 3, 4), dtype=bool),
            scores=np.asarray([scores, scores], dtype=np.float32).reshape(2, n),
            boxes=np.arange(n * 4).reshape(n, 4),
            labels=np.full(n, "car"),
            track_ids=np.arange(n),
            metadata=np.asarray("unchanged"),
        )

    def test_zero_proposals_preserves_empty_shapes(self):
        original = self.archive([])
        result = filter_mask_arrays(original, 1, lambda _: 0.2)
        for key in original:
            np.testing.assert_array_equal(result[key], original[key])
            self.assertEqual(result[key].shape, original[key].shape)

    def test_all_proposals_below_threshold(self):
        result = filter_mask_arrays(self.archive([0.1]), 1, lambda _: 0.2)
        self.assertEqual(result["masks"].shape, (2, 0, 3, 4))
        self.assertEqual(result["scores"].shape, (2, 0))
        self.assertEqual(result["boxes"].shape, (0, 4))
        self.assertEqual(result["labels"].shape, (0,))
        self.assertEqual(result["track_ids"].shape, (0,))

    def test_threshold_is_inclusive_and_columns_stay_aligned(self):
        original = self.archive([0.1, 0.25, 0.5])
        result = filter_mask_arrays(original, 1, lambda _: 0.25)
        for key in ("masks", "scores"):
            np.testing.assert_array_equal(result[key], original[key][:, [1, 2]])
        for key in ("boxes", "labels", "track_ids"):
            np.testing.assert_array_equal(result[key], original[key][[1, 2]])
        np.testing.assert_array_equal(result["metadata"], original["metadata"])


if __name__ == "__main__":
    unittest.main()
