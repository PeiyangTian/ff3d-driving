"""Warm unchanged GT and occlusion-filtered LiDAR caches for one explicit clip shard.

Usage: FF3D_CLIPS=/batch/clips.json FF3D_SHARDS=12 FF3D_SHARD=0 python setup/cache_inputs.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
from nuscenes_io import ground_truth, lidar_in_camera, load_clips  # noqa: E402

for i, clip in enumerate(load_clips()):
    token = clip["sample_data_tokens"][clip["ref_index"]]
    ground_truth(token)
    uv, xyz = lidar_in_camera(token)
    if i % 25 == 0:
        print(clip["clip_id"], len(uv), "projected LiDAR points", flush=True)
