"""Run existing lift.py methods in order, retaining the nuScenes metadata cache per CPU shard.

Usage: python geometry/s2_lift_batch.py MODEL MASK METHOD [METHOD ...] --log-prefix /logs/lift_SET_MODEL_
FF3D_CLIPS/FF3D_SHARDS/FF3D_SHARD and the frozen parameter environment are unchanged.
Each invocation executes the unchanged lift.py entry point, including skip-existing. Fusion dependencies
are clip-local, so ordered methods in each shard need no barrier between the other shards.
"""
import argparse
import contextlib
import os
import runpy
import sys
from pathlib import Path


def run_batch(model, mask_source, methods, log_prefix):
    script = Path(__file__).with_name("lift.py")
    shard = os.environ.get("FF3D_SHARD", "0")
    previous = sys.argv
    try:
        for method in methods:
            log = Path(f"{log_prefix}{method}_{shard}.log")
            log.parent.mkdir(parents=True, exist_ok=True)
            sys.argv = [str(script), model, method, mask_source]
            with log.open("w") as output, contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                runpy.run_path(str(script), run_name="__main__")
            print(f"shard {shard}: {model}/{method} finished", flush=True)
    finally:
        sys.argv = previous


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model")
    parser.add_argument("mask_source")
    parser.add_argument("methods", nargs="+")
    parser.add_argument("--log-prefix", required=True)
    args = parser.parse_args()
    run_batch(args.model, args.mask_source, args.methods, args.log_prefix)
