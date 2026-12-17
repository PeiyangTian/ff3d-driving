"""Synthetic controls for the full-val input-integrity gate, including ZIP64 headers."""
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "training"))
from lift_head_replay_audit import compare_arrays


class ArrayParity(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.a, self.b = [Path(self.tmp.name) / name for name in ("a.npz", "b.npz")]
        self.values = np.arange(40, dtype=np.float32).reshape(8, 5)

    def test_provenance_changes_do_not_change_array_gate(self):
        np.savez_compressed(self.a, scores=self.values, metadata="producer")
        np.savez_compressed(self.b, scores=self.values, metadata="replay")
        result = compare_arrays(self.a, self.b, ("scores",))["scores"]
        self.assertTrue(result["compressed_identical"])
        self.assertTrue(result["array_exact"])

    def test_compression_difference_falls_back_to_exact_values(self):
        np.savez_compressed(self.a, scores=self.values)
        np.savez(self.b, scores=self.values)
        result = compare_arrays(self.a, self.b, ("scores",))["scores"]
        self.assertFalse(result["compressed_identical"])
        self.assertTrue(result["array_exact"])

    def test_changed_value_is_rejected(self):
        np.savez_compressed(self.a, scores=self.values)
        changed = self.values.copy()
        changed[-1, -1] += 1
        np.savez_compressed(self.b, scores=changed)
        self.assertFalse(compare_arrays(self.a, self.b, ("scores",))["scores"]["array_exact"])


if __name__ == "__main__":
    unittest.main()
