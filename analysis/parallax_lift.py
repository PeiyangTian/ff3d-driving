"""Execute the unchanged lifting stage for several E8 runs in one persistent metadata worker.

Usage: python analysis/parallax_lift.py --runs vggt_n1 vggt_n8 --scales lidar mono_depth_focal
                                      --shards 4 --shard 0
This avoids loading the full nuScenes metadata anew for every run/scale. The core lifting, cache
skipping and scene/timestamp conversions remain geometry/lift.py's; each worker owns one clip shard.
"""
import argparse
import os
import runpy
import sys
from pathlib import Path


def main():
    import fcntl

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--scales", nargs="+", required=True)
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--shard", type=int, default=0)
    args = ap.parse_args()
    assert args.shards >= 1 and 0 <= args.shard < args.shards
    os.environ["FF3D_SHARDS"] = str(args.shards)
    os.environ["FF3D_SHARD"] = str(args.shard)
    path = Path(__file__).resolve().parents[1] / "geometry/lift.py"
    sys.path.insert(0, str(path.parent))
    sys.path.insert(0, str(path.parent.parent / "datasets"))
    from nuscenes_io import OUT

    lock_path = (Path(OUT) / "lifted").resolve() / f".s12_locks/shard{args.shard}of{args.shards}.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock = lock_path.open("a+")
    fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
    original = sys.argv
    try:
        for run in args.runs:
            for scale in args.scales:
                print(f"lifting {run}/{scale}, shard {args.shard}/{args.shards}", flush=True)
                sys.argv = [str(path), run, scale, "oracle_gt"]
                runpy.run_path(str(path), run_name="__main__")
    finally:
        sys.argv = original
        lock.close()


if __name__ == "__main__":
    main()
