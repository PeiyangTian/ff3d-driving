"""Synthetic contract tests for the large-list cache producer; no scientific results."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from s16_cache import exact_depth, inspect_cache


class CacheTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)

    def write(self, name, depth=None, **extra):
        meta = dict(model="metric3d_v2", depth_type="z", units="metres, native metric scale",
                    original_wh=[5, 3], saved_wh=[5, 3], input_order=[7])
        meta.update(extra)
        path = self.root / name
        np.savez_compressed(path, depth=np.ones((3, 5), np.float32) if depth is None else depth,
                            seconds=0.25, vram_mb=100., metadata_json=json.dumps(meta))
        return path

    def test_original_resolution_native_contract(self):
        info = inspect_cache(self.write("a.npz"), 7)
        self.assertEqual(info["shape"], [3, 5])
        self.assertEqual(info["dtype"], "float32")
        self.assertEqual(info["seconds"], 0.25)

    def test_wrong_frame_units_and_shape_fail(self):
        for fields in (dict(input_order=[0]), dict(depth_type="ray_distance"), dict(units="arbitrary"),
                       dict(saved_wh=[4, 3]), dict(model="unidepth_v2")):
            with self.assertRaises(AssertionError):
                inspect_cache(self.write("bad.npz", **fields), 7)

    def test_float32_required(self):
        with self.assertRaises(AssertionError):
            inspect_cache(self.write("fp16.npz", np.ones((3, 5), np.float16)))

    def test_required_keys(self):
        path = self.root / "missing.npz"
        np.savez_compressed(path, depth=np.ones((3, 5), np.float32))
        with self.assertRaises(AssertionError):
            inspect_cache(path)

    def test_parity_is_exact_not_tolerance(self):
        a, b = self.write("a.npz"), self.write("b.npz")
        self.assertTrue(exact_depth(a, b)["exact_equal"])
        changed = np.ones((3, 5), np.float32)
        changed[0, 0] = np.nextafter(np.float32(1), np.float32(2))
        with self.assertRaises(AssertionError):
            exact_depth(a, self.write("c.npz", changed))


if __name__ == "__main__":
    unittest.main()
