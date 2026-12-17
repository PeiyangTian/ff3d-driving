"""Record D1: allow tested MMCV 2.2 in two private package version guards only.

Usage: python setup/s4-relax-mmcv.py --mmdet-init PATH --mmdet3d-init PATH --record DIR
This changes no detector, tensor, decoding, or NMS implementation. Both original
files, their SHA256 values, and exact diffs are retained. Use only after CUDA ops pass.
"""
import argparse
import difflib
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--mmdet-init", type=Path, required=True)
parser.add_argument("--mmdet3d-init", type=Path, required=True)
parser.add_argument("--record", type=Path, required=True)
args = parser.parse_args()
args.record.mkdir(parents=True, exist_ok=True)
result = {}
for name, path in (("mmdet", args.mmdet_init), ("mmdet3d", args.mmdet3d_init)):
    original = path.read_text()
    source = "mmcv_maximum_version = '2.2.0'"
    target = "mmcv_maximum_version = '2.3.0'"
    if target in original:
        continue
    assert original.count(source) == 1, str(path)
    patched = original.replace(source, target)
    (args.record / f"{name}-init.original.py").write_text(original)
    (args.record / f"{name}-guard.patch").write_text("".join(difflib.unified_diff(
        original.splitlines(True), patched.splitlines(True), fromfile=str(path), tofile=str(path))))
    path.write_text(patched)
    result[name] = {"path": str(path), "before_sha256": hashlib.sha256(original.encode()).hexdigest(),
                    "after_sha256": hashlib.sha256(patched.encode()).hexdigest()}
if result:
    (args.record / "D1-package-patches.json").write_text(json.dumps(result, indent=2) + "\n")
