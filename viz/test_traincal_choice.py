"""Synthetic decision and pending-gate controls; no scientific model selection."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from traincal_choice import winner


class TraincalChoiceTests(unittest.TestCase):
    def test_fixed_point_estimate_and_lexical_tie_rule(self):
        table = [{"model": "vggt", "scale": "ground_plane", "car_recall_at_2_m": .5},
                 {"model": "pi3", "scale": "mono_depth_focal", "car_recall_at_2_m": .6},
                 {"model": "cut3r", "scale": "mono_depth_focal", "car_recall_at_2_m": .6}]
        self.assertEqual(winner(table)["model"], "cut3r")

    def test_absent_producer_gates_cannot_create_a_decision(self):
        base = Path(os.environ["FF3D_ROOT"]) / "outputs/s13_visuals/traincal_choice_tests"
        base.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=base) as temp:
            root = Path(temp) / "project/root"
            root.mkdir(parents=True)
            out = Path(temp) / "decision"
            env = dict(os.environ, FF3D_ROOT=str(root))
            subprocess.run([sys.executable, str(Path(__file__).with_name("traincal_choice.py")), "--out", str(out)],
                           check=True, env=env, capture_output=True)
            self.assertFalse((out / "PIPELINE_CHOICE.json").exists())
            self.assertEqual(json.loads((out / "pending.json").read_text())["status"], "pending")


if __name__ == "__main__":
    unittest.main()
