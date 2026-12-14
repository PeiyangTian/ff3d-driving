"""Resolve a fixed clip list to relative sensor paths for cheap incremental availability checks.

Usage: python datasets/write_input_requirements.py clips.json inputs.json
No sensor files are read; metadata version and dataroot come from the standard FF3D variables.
"""
import hashlib
import json
import os
from pathlib import Path
import statistics
import sys

from nuscenes_io import DATAROOT, VERSION, nusc

source, target = map(Path, sys.argv[1:3])
clips = json.loads(source.read_text())
n = nusc()
entries = []
gaps, spans, camera_minus_lidar = [], [], []
kind = os.environ.get("FF3D_OUTPUT_SET", "")
if kind in ("val", "traincal"):
    from nuscenes.utils.splits import create_splits_scenes
    allowed = set(create_splits_scenes()["val" if kind == "val" else "train"])
else:
    allowed = {scene["name"] for scene in n.scene}
assert len({c["clip_id"] for c in clips}) == len(clips), "Duplicate clip IDs"
assert {c["scene"] for c in clips} <= allowed, "Clip split leakage"
if kind in ("val", "traincal"):
    assert len({c["scene"] for c in clips}) == 150, "Requirements must describe the complete intended split"
for clip in clips:
    frames = [n.get("sample_data", token) for token in clip["sample_data_tokens"]]
    assert len(frames) == 8 and clip["ref_index"] == 7
    ref = frames[-1]
    assert ref["is_key_frame"] and all(f["channel"] == "CAM_FRONT" for f in frames)
    assert all(n.get("scene", n.get("sample", f["sample_token"])["scene_token"])["name"] == clip["scene"] for f in frames)
    assert all(frames[i]["prev"] == frames[i - 1]["token"] for i in range(1, len(frames)))
    delta = [frames[i]["timestamp"] - frames[i - 1]["timestamp"] for i in range(1, len(frames))]
    assert min(delta) > 0, "Non-causal or duplicate image timestamps"
    gaps.extend(delta)
    spans.append(ref["timestamp"] - frames[0]["timestamp"])
    lidar = n.get("sample", ref["sample_token"])["data"]["LIDAR_TOP"]
    camera_minus_lidar.append(ref["timestamp"] - n.get("sample_data", lidar)["timestamp"])
    inputs = [n.get("sample_data", token)["filename"] for token in clip["sample_data_tokens"] + [lidar]]
    entries.append(dict(clip=clip, inputs=inputs))
target.parent.mkdir(parents=True, exist_ok=True)
stats = lambda values: dict(min=min(values), median=statistics.median(values), max=max(values))  # noqa: E731
audit = dict(clips=len(clips), scenes=len({c["scene"] for c in clips}), split_checked=kind,
             frames=8, reference_index=7, causal=True, channel="CAM_FRONT", timestamps="microseconds",
             image_gap_us=stats(gaps), clip_span_us=stats(spans), camera_minus_lidar_us=stats(camera_minus_lidar))
temp = target.with_suffix(target.suffix + ".tmp")
temp.write_text(json.dumps(dict(version=VERSION, dataroot=DATAROOT, clip_list=str(source), metadata_audit=audit,
                      clip_list_sha256=hashlib.sha256(source.read_bytes()).hexdigest(), entries=entries), indent=1) + "\n")
temp.replace(target)
print(len(entries), "clip input requirements ->", target)
