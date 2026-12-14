"""Synthetic checks for accepting only the immutable list certified by S3 partial readiness.

Usage: python tests/test_s9_watch.py
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "setup"))
from s9_watch import numbered_handback, partial_s3_clip_map


def test_handback_reservation_never_overwrites_another_writer():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "HANDBACK_1.md").write_text("existing")
        original = Path.open

        def competing_writer(path, mode="r", *args, **kwargs):
            if mode == "x" and path.name == "HANDBACK_2.md":
                path.write_text("concurrent writer")
                raise FileExistsError(path)
            return original(path, mode, *args, **kwargs)

        with patch.object(Path, "open", competing_writer):
            target = numbered_handback(root, "our result")
        assert target.name == "HANDBACK_3.md"
        assert (root / "HANDBACK_1.md").read_text() == "existing"
        assert (root / "HANDBACK_2.md").read_text() == "concurrent writer"
        assert target.read_text() == "our result"


def test_partial_certification_requires_hash_and_exact_counts():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        source, marker = root / "clips.json", root / "gate.json"
        clips = [{"clip_id": "a", "scene": "scene-a"}, {"clip_id": "b", "scene": "scene-b"}]
        source.write_text(json.dumps(clips))
        gate = {"partial": True, "sources": ["movable_union_gdino_v1"], "clip_list": str(source),
                "clip_list_sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "clips": 2, "scenes": 2}
        marker.write_text(json.dumps(gate))
        _, declared = partial_s3_clip_map(marker)
        assert set(declared) == {"a", "b"}
        for change in ({"partial": False}, {"sources": []}, {"clips": 3}, {"scenes": 1}, {"clip_list_sha256": "invalid"}):
            marker.write_text(json.dumps({**gate, **change}))
            try:
                partial_s3_clip_map(marker)
            except (ValueError, RuntimeError):
                pass
            else:
                raise AssertionError("Invalid certification accepted: " + str(change))
        source.write_text(json.dumps([clips[0], clips[0]]))
        marker.write_text(json.dumps({**gate, "scenes": 1,
                                     "clip_list_sha256": hashlib.sha256(source.read_bytes()).hexdigest()}))
        try:
            partial_s3_clip_map(marker)
        except ValueError:
            pass
        else:
            raise AssertionError("Duplicate clip ids accepted")


if __name__ == "__main__":
    tests = [(name, fn) for name, fn in sorted(globals().items()) if name.startswith("test_") and callable(fn)]
    for name, fn in tests:
        fn()
        print("ok", name)
    print(len(tests), "watcher tests passed (synthetic)")
