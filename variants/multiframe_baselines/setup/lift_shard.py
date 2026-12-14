"""Run the original lifting variants on one fixed clip shard, reusing loaded dataset metadata.

Usage: FF3D_SHARDS=24 FF3D_SHARD=0 python setup/lift_shard.py oracle_gt
FF3D_CLIPS must name the immutable availability list for this batch. No algorithm is changed here.
"""
import argparse
import gc
import json
from pathlib import Path
import runpy
import sys
import traceback

POSE_MODELS = ("vggt", "cut3r", "mast3r", "monst3r")
SCALES = ("lidar", "ego_motion", "ego_or_ground", "mono_depth_focal", "ground_plane", "mono_depth")


def variants():
    runs = ["lidar_oracle/native"]
    runs.extend(f"{model}/{scale}" for model in POSE_MODELS for scale in SCALES)
    runs.extend(f"{model}/native" for model in ("cut3r", "mast3r"))
    runs.extend(f"dav2_metric/{scale}" for scale in ("lidar", "mono_depth_focal", "ground_plane", "native"))
    return runs


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", choices=("oracle_gt", "gdino_sam2"))
    args = ap.parse_args()
    stage = Path(__file__).resolve().parents[1] / "geometry/lift.py"
    errors = []
    for variant in variants():
        model, scale = variant.split("/")
        sys.argv = [str(stage), model, scale, args.source]
        try:
            runpy.run_path(str(stage), run_name="__main__")
        except Exception as exc:
            errors.append(dict(run=variant, error=repr(exc)))
            traceback.print_exc()
        finally:
            # runpy function globals can retain the last clip's large mask arrays in a cycle.
            gc.collect()
    if errors:
        print("FAILED_VARIANTS", json.dumps(errors), flush=True)
        raise SystemExit(1)
