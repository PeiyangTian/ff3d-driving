"""Synthetic tests of surround bookkeeping; no depth-model or scientific claims."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from s16_surround_utils import inference_item, projection, shards, worker_count, write_manifest


class SurroundTest(unittest.TestCase):
    def row(self, index=0, camera="CAM_FRONT", fx=1250.):
        return dict(sample_token=f"sample{index}", camera_channel=camera, sample_data_token=f"sd{index}",
                    image_path=f"samples/{camera}/{index}.jpg", cache_path=f"recon/metric3d_v2/sd{index}.npz",
                    K=[[fx, 0, 800], [0, fx, 450], [0, 0, 1]])

    def test_back_keeps_its_own_intrinsics(self):
        front = inference_item(self.row())
        back = inference_item(self.row(1, "CAM_BACK", 810.))
        self.assertEqual(front["K"][0][0], 1250.)
        self.assertEqual(back["K"][0][0], 810.)
        self.assertGreater(2*np.arctan(1600/(2*back["K"][0][0])),
                           2*np.arctan(1600/(2*front["K"][0][0])))

    def test_manifest_contains_only_image_records(self):
        rows = [self.row(i) for i in range(2)]
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"manifest.jsonl"
            write_manifest(path, rows, dict(scene_names=["scene-0001"], images=2))
            records = [json.loads(s) for s in path.read_text().splitlines()]
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["manifest_metadata"]["scene_names"], ["scene-0001"])
        self.assertTrue(all(r["sample_token"] and r["cache_path"] for r in records))

    def test_one_writer_per_shard(self):
        rows = [self.row(i) for i in range(13)]
        groups = shards(rows, 4)
        keys = [r["sample_data_token"] for g in groups for r in g]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(set(keys), {r["sample_data_token"] for r in rows})
        with self.assertRaises(AssertionError):
            shards([self.row(), self.row()], 2)

    def test_memory_budget(self):
        self.assertEqual(worker_count(81000, 16000, 1500), 4)
        self.assertEqual(worker_count(81000, 24000, 2000), 2)
        self.assertEqual(worker_count(1000, 16000, 1500), 0)

    def test_projection_and_stop_limit(self):
        self.assertFalse(projection(600, 33000, 3000)["exceeds_six_hours"])
        self.assertTrue(projection(600, 33000, 500)["exceeds_six_hours"])
        self.assertTrue(projection(600, 33000, 0)["exceeds_six_hours"])
        self.assertEqual(projection(600, 3000, 3000)["projected_total_seconds"], 600)
        self.assertEqual(projection(600, 0, 0)["projected_total_seconds"], 600)


if __name__ == "__main__":
    unittest.main()
