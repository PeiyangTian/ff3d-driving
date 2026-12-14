"""Synthetic routing controls; real replay gates separately check producer array parity."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "training"))
from lift_head_scoring_view import target_objects
from lift_head_transfer import SOURCE, dependencies, ready
from lift_head_workflow import sha, write


class Routing(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.p = Path(self.temp.name)
        self.f = SimpleNamespace(p=self.p, r=self.p / "runs/s10/detector_transfer")
        self.f.r.mkdir(parents=True)
        self.config = self.p / "runs/s3/p23/detector_config.json"
        write(self.config, {})
        self.cohorts = {"traincal": [{"clip_id": "train"}], "val": [{"clip_id": "val"}]}
        self.touch(self.p / f"root/outputs/traincal/masks/{SOURCE}/train.npz")

    def touch(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()

    def replay(self):
        root = self.p / "runs/s10/producer_replay"
        write(root / "official_parity.json", [{"exact": True}])
        val = self.p / f"root/outputs/s10_s3_recipe_val/masks/{SOURCE}"
        self.touch(val / "val.npz")
        record = {"config_sha256": sha(self.config), "official_parity_sha256": sha(root / "official_parity.json"),
                  "traincal": str(self.p / f"root/outputs/traincal/masks/{SOURCE}"), "val": str(val)}
        write(root / "ready.json", record)
        return root

    def test_missing_never_pins(self):
        self.assertFalse(ready(self.f, self.cohorts))
        self.assertFalse((self.f.r / "pinned_mask_inputs.json").exists())

    def test_complete_producer_takes_precedence(self):
        self.replay()
        self.touch(self.p / f"root/outputs/val/masks/{SOURCE}/val.npz")
        self.assertTrue(ready(self.f, self.cohorts))
        record = json.loads((self.f.r / "pinned_mask_inputs.json").read_text())
        self.assertEqual(record["source"], "S3 producer")
        self.assertTrue(ready(self.f, self.cohorts))

    def test_replay_still_requires_official_traincal(self):
        self.replay()
        train = self.p / f"root/outputs/traincal/masks/{SOURCE}/train.npz"
        train.unlink()
        self.assertFalse(ready(self.f, self.cohorts))
        self.touch(train)
        self.assertTrue(ready(self.f, self.cohorts))
        record = json.loads((self.f.r / "pinned_mask_inputs.json").read_text())
        self.assertIn("D8", record["source"])

    def test_tampered_parity_rejected(self):
        root = self.replay()
        write(root / "official_parity.json", [{"exact": False}])
        with self.assertRaises(AssertionError):
            ready(self.f, self.cohorts)
        self.assertFalse((self.f.r / "pinned_mask_inputs.json").exists())

    def test_can_fusion_does_not_use_pose_scale(self):
        required = dependencies("cut3r/fused_weighted_can")
        self.assertIn("cut3r/ego_motion_can", required)
        self.assertNotIn("cut3r/ego_motion", required)
        self.assertEqual(dependencies("unidepth_v2/native"), [])

    def test_named_metric_dependency_is_preserved(self):
        required = dependencies("vggt/fused_weighted_can.unidepth_v2_rc")
        self.assertIn("vggt/mono_depth.unidepth_v2", required)
        self.assertNotIn("vggt/mono_depth_focal", required)


class ScoringClasses(unittest.TestCase):
    def test_non_target_without_fitted_key_preserves_target_scores_and_order(self):
        car = {"label": "car", "track_id": 8, "score": .4, "center_head": [1., 2., 3.]}
        ped = {"label": "pedestrian", "track_id": 3, "score": .4, "center_head": [3., 2., 1.]}
        context = {"label": "truck", "track_id": 1, "center": [0., 0., 0.]}
        original = [car, context, ped]
        kept, excluded = target_objects(original, {"car", "pedestrian"}, ["center_head"])
        self.assertEqual(kept, [car, ped])
        self.assertIs(kept[0], car)
        self.assertIs(kept[1], ped)
        self.assertEqual(excluded, {"truck": 1})
        self.assertEqual(original, [car, context, ped])

    def test_missing_target_key_is_not_silently_filtered(self):
        with self.assertRaises(AssertionError):
            target_objects([{"label": "car", "track_id": 4}], {"car", "pedestrian"}, ["center_head"])


if __name__ == "__main__":
    unittest.main()
