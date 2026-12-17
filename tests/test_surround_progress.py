"""Regression: NAS errno 523 in progress telemetry must not kill model workers."""

import errno
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "training"))
from surround_progress import ShardCounts, best_effort


class CounterPath:
    def __init__(self):
        self.error = None
        self.count = 17

    def __str__(self):
        return "shard0"

    def read_text(self):
        if self.error:
            raise self.error
        return '{"done": %d}' % self.count


class Progress(unittest.TestCase):
    def test_523_retains_last_reliable_count(self):
        path, counts = CounterPath(), ShardCounts()
        self.assertEqual(counts.total([path]), 17)
        path.error = OSError(523, "NAS transient")
        self.assertEqual(counts.total([path]), 17)
        path.error = None
        path.count = 5
        self.assertEqual(counts.total([path]), 17)

    def test_permission_error_is_not_hidden(self):
        path = CounterPath()
        path.error = PermissionError(errno.EACCES, "denied")
        with self.assertRaises(PermissionError):
            ShardCounts().total([path])

    def test_telemetry_write_can_lag(self):
        def unavailable():
            raise OSError(523, "NAS transient")

        self.assertFalse(best_effort(unavailable))
        self.assertTrue(best_effort(lambda: None))


if __name__ == "__main__":
    unittest.main()
