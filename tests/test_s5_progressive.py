"""CPU controls for incremental sensor availability and completed-cache cohort selection.
Usage: python tests/test_s5_progressive.py
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "setup"))
from s5_progressive import available, cached, gpu_priority, pending


def test_availability_requires_every_camera_and_lidar_file():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        clips = [{"clip_id": "a", "scene": "train-scene"}, {"clip_id": "b", "scene": "val-scene"}]
        requirements = {"dataroot": folder, "entries": [
            {"clip": c, "inputs": [f"{c['clip_id']}_{i}" for i in range(9)]} for c in clips]}
        for c in clips:
            for i in range(8):
                (root / f"{c['clip_id']}_{i}").write_bytes(b"camera")
        assert available(requirements) == []
        (root / "a_8").touch()
        assert available(requirements) == []  # An empty projected-sensor source is not ready.
        (root / "a_8").write_bytes(b"lidar")
        assert available(requirements) == clips[:1]
        (root / "b_8").write_bytes(b"lidar")
        assert available(requirements) == clips
        (root / "a_3").unlink()
        assert available(requirements) == clips[1:]


def test_cache_selection_ignores_partial_and_out_of_cohort_files():
    with tempfile.TemporaryDirectory() as folder:
        project = Path(folder)
        cache = project / "root/outputs/val/recon/pi3"
        cache.mkdir(parents=True)
        for name in ("a.npz", "b.tmp.npz", "train_scene.npz"):
            (cache / name).write_bytes(b"cache-selection-control")
        clips = [{"clip_id": "a"}, {"clip_id": "b"}, {"clip_id": "missing"}]
        assert cached(project, "val", "pi3", clips) == clips[:1]
        assert cached(project, "traincal", "pi3", clips) == []


def test_reference_only_readiness_does_not_imply_multiview_or_scoring_readiness():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        clip = {"clip_id": "a", "ref_index": 7, "sample_data_tokens": [str(i) for i in range(8)]}
        req = {"dataroot": folder, "entries": [{"clip": clip, "inputs": [str(i) for i in range(9)]}]}
        (root / "7").write_bytes(b"reference")
        assert available(req, "reference") == [clip]
        assert available(req, "images") == available(req) == []
        for i in range(7):
            (root / str(i)).write_bytes(b"past-camera-image")
        assert available(req, "images") == [clip]
        assert available(req) == []
        (root / "8").write_bytes(b"lidar")
        assert available(req) == [clip]


def test_concurrent_writers_reserve_disjoint_clips_and_keep_sets_separate():
    clips = [{"clip_id": c} for c in ["a", "b", "c", "d"]]
    active = [{"set": "val", "model": "pi3", "reserved_clip_ids": ["b", "c"]},
              {"set": "traincal", "model": "pi3", "reserved_clip_ids": ["d"]}]
    assert pending(clips, {"a"}, active, "val", "pi3") == [{"clip_id": "d"}]
    assert pending(clips, {"a"}, active, "val", "unidepth_v2") == clips[1:]


def test_traincal_lane_starts_after_both_core_val_caches_and_releases_when_done():
    counts = {"val/unidepth_v2": 2887, "val/pi3": 2886}
    assert gpu_priority("gpu1", counts)[0][0] == "val"
    counts["val/pi3"] = 2887
    assert gpu_priority("gpu1", counts)[0][0] == "traincal"
    assert gpu_priority("gpu0", counts)[0][0] == "val"
    counts.update({"traincal/unidepth_v2": 2898, "traincal/pi3": 2898})
    assert gpu_priority("gpu1", counts)[0][0] == "val"


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
