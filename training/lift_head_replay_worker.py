"""Run frozen S3 inference math, annotate its actual environment, and record allocator peaks."""
import argparse
import hashlib
import importlib
import json
import runpy
import sys
import time
from pathlib import Path

import torch


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--code", required=True, type=Path)
    ap.add_argument("--record", required=True, type=Path)
    ap.add_argument("args", nargs=argparse.REMAINDER)
    args = ap.parse_args()
    argv = args.args[1:] if args.args[:1] == ["--"] else args.args
    sys.path.insert(0, str(args.code / "perception"))
    common = importlib.import_module("common")
    original_provenance = common.provenance
    freeze = args.code.parent / "environment.freeze.txt"

    def actual_provenance(*values, **options):
        result = original_provenance(*values, **options)
        result["producer_dependency_freeze"] = {"path": result["dependency_freeze"],
                                                "sha256": result["dependency_freeze_sha256"]}
        result["dependency_freeze"] = str(freeze)
        result["dependency_freeze_sha256"] = hashlib.sha256(freeze.read_bytes()).hexdigest()
        result["S10_replay"] = {"deviation": "D8", "wrapper_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                                "change": "actual environment metadata only; frozen producer inference math"}
        return result

    common.provenance = actual_provenance
    sys.argv = [str(args.code / "perception/detector_experiment.py"), *argv]
    start = time.monotonic()
    try:
        runpy.run_path(sys.argv[0], run_name="__main__")
    finally:
        args.record.write_text(json.dumps({"seconds": time.monotonic() - start,
            "max_allocated_gb": torch.cuda.max_memory_allocated() / 1e9,
            "max_reserved_gb": torch.cuda.max_memory_reserved() / 1e9,
            "argv": sys.argv}, indent=1))


if __name__ == "__main__":
    main()
