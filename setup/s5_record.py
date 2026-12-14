"""Record and execute one auditable S5 command; caller detaches this wrapper.

Usage: .venv/bin/python setup/s5_record.py --record-dir RUNS --tag pi3_mini \
  --clips CLIPS --weights WEIGHT --source-repo REPO --source-sha SHA -- \
  .venv/bin/python geometry/recon_pi3.py CLIPS --weights WEIGHT
Environment variables recorded here contain only public experiment configuration.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
import subprocess
import time
from datetime import UTC, datetime
from pathlib import Path


def sha256(path):
    with open(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--record-dir", type=Path, required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--clips", type=Path, required=True)
    ap.add_argument("--weights", type=Path, required=True)
    ap.add_argument("--expected-weight-sha256", help="official LFS hash; checked before starting the child")
    ap.add_argument("--source-repo", required=True)
    ap.add_argument("--source-sha", required=True)
    ap.add_argument("command", nargs=argparse.REMAINDER)
    args = ap.parse_args()
    command = args.command[1:] if args.command[0] == "--" else args.command
    revision_file = Path("REVISION")
    status = "" if revision_file.exists() else subprocess.check_output(["git", "status", "--porcelain"], text=True)
    revision = (revision_file.read_text().strip() if revision_file.exists() else
                subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip())
    weights = [args.weights] if args.weights.is_file() else sorted(args.weights.glob("*.safetensors"))
    weight_records = [{"path": str(p), "bytes": p.stat().st_size, "sha256": sha256(p)} for p in weights]
    if args.expected_weight_sha256 and (len(weight_records) != 1 or
                                       weight_records[0]["sha256"] != args.expected_weight_sha256):
        ap.error(f"checkpoint does not match official SHA256 {args.expected_weight_sha256}: {weight_records}")
    record = {"started_utc": datetime.now(UTC).isoformat(), "cwd": str(Path.cwd()),
              "code_commit": revision,
              "dirty": bool(status), "git_status": status,
              "tracked_dirty": False if revision_file.exists() else bool(subprocess.check_output(
                  ["git", "status", "--porcelain", "--untracked-files=no"])),
              "command": command, "clips": str(args.clips), "clips_sha256": sha256(args.clips),
              "n_clips": len(json.loads(args.clips.read_text())),
              "weights": weight_records, "expected_weight_sha256": args.expected_weight_sha256,
              "source_repo": args.source_repo, "source_sha": args.source_sha,
              "dependencies": {d.metadata["Name"]: d.version for d in importlib.metadata.distributions()},
              "configuration": {k: os.environ.get(k) for k in ["FF3D_ROOT", "CUDA_VISIBLE_DEVICES", "CUDA_DEVICE_ORDER",
                                                              "FF3D_NUSC_VERSION", "FF3D_DATAROOT", "FF3D_OUTPUT_SET",
                                                              "FF3D_CLIPS", "FF3D_SHARDS", "FF3D_SHARD", "TORCH_HOME",
                                                              "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
                                                              "MKL_NUM_THREADS", "OPENCV_FOR_THREADS_NUM",
                                                              "WANDB_MODE", "HF_HUB_OFFLINE",
                                                              "HF_ENDPOINT", "PYTORCH_CUDA_ALLOC_CONF"]},
              "seed": 0, "gpu_budget_gb": 30,
              "torch_allocator_cap_gb": float(command[command.index("--memory-gb") + 1]) if "--memory-gb" in command else 27}
    args.record_dir.mkdir(parents=True, exist_ok=True)
    dest = args.record_dir / f"{args.tag}.json"
    dest.write_text(json.dumps(record, indent=2))
    start = time.monotonic()
    result = subprocess.run(command, check=False)
    record.update(exit_code=result.returncode, elapsed_seconds=time.monotonic() - start,
                  finished_utc=datetime.now(UTC).isoformat())
    dest.write_text(json.dumps(record, indent=2))
    raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
