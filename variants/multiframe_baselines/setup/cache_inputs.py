"""Warm unchanged GT and occlusion-filtered LiDAR caches for one explicit clip shard.

Usage: FF3D_CLIPS=/batch/clips.json FF3D_SHARDS=12 FF3D_SHARD=0 python setup/cache_inputs.py
"""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
from nuscenes_io import ground_truth, lidar_in_camera, load_clips  # noqa: E402

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--gt-only", action="store_true", help="prepare metadata-only GT before sensor archives arrive")
args = ap.parse_args()

for i, clip in enumerate(load_clips()):
    token = clip["sample_data_tokens"][clip["ref_index"]]
    ground_truth(token)
    uv = None if args.gt_only else lidar_in_camera(token)[0]
    if i % 25 == 0:
        print(clip["clip_id"], "GT cached" if uv is None else f"{len(uv)} projected LiDAR points", flush=True)
