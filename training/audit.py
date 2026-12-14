"""Auditable data, source and runtime records for S7; no external experiment tracker.

Dataset image counts distinguish unique image files from clip-frame slots. Step records are appended after
every optimizer update, including work later replayed after a crash; checkpoint counters describe only the
retained optimization trajectory. Usage: imported by training/train.py.
"""
import hashlib
import importlib.metadata
import json
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

import numpy as np


def command(*args, cwd=None):
    return subprocess.check_output(args, cwd=cwd, text=True).strip()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def dataset_record(data):
    return dict(n_scenes=len(set(data.scenes)), n_clips=len(data.clip_ids),
                n_reference_images=len({p[-1] for p in data.paths}),
                n_clip_frame_slots=sum(map(len, data.paths)),
                n_unique_images=len({p for paths in data.paths for p in paths}),
                n_lidar_points=data.n_points, scenes=sorted(set(data.scenes)), clip_ids=data.clip_ids)


def scene_target_count(directory, scenes):
    """Only committed final files of the declared split count; atomic temporary files never do."""
    return sum((Path(directory) / f"{scene}.npz").is_file() for scene in scenes)


def manifest(args, train, held):
    import torch
    import vggt
    root = Path(__file__).resolve().parents[1]
    versions = {d.metadata["Name"]: d.version for d in importlib.metadata.distributions()}
    model_source = Path(next(iter(vggt.__path__))).resolve()
    target_files = sorted({Path(args.targets) / f"{s}.npz" for s in train.scenes + held.scenes})
    result = dict(time=time.strftime("%Y-%m-%dT%H:%M:%S%z"), command=shlex.join(sys.argv),
                  executable=sys.executable, python=sys.version, configuration=vars(args),
                  revision=command("git", "rev-parse", "HEAD", cwd=root),
                  dirty=command("git", "status", "--porcelain", cwd=root),
                  diff=command("git", "diff", "HEAD", cwd=root), dependencies=versions,
                  third_party_vggt={str(p.relative_to(model_source)): sha256(p) for p in model_source.rglob("*.py")},
                  numerics=dict(aggregator="bf16 autocast", heads="fp32", matmul_tf32=torch.backends.cuda.matmul.allow_tf32,
                                cudnn_tf32=torch.backends.cudnn.allow_tf32),
                  base_weights=str(Path(args.weights).resolve()),
                  base_sha256=sha256(Path(args.weights) / "model.safetensors"),
                  targets={str(p): sha256(p) for p in target_files},
                  train=dataset_record(train), heldout=dataset_record(held),
                  cuda_visible_devices=os.environ.get("CUDA_VISIBLE_DEVICES"),
                  gpu_inventory=command("nvidia-smi", "--query-gpu=index,uuid,name,driver_version", "--format=csv"))
    # Keep the first launch record immutable and record every later invocation separately.
    path = Path(args.run_dir) / "manifest.json"
    if path.exists():
        original = json.loads(path.read_text())
        for key in ("targets", "train", "heldout", "base_sha256"):
            if original[key] != result[key]:
                raise ValueError(f"resume changed {key}; use a new run directory")
        runtime_only = {"workers", "vram_gb", "log_every", "ckpt_every"}
        initial_config = {k: v for k, v in original["configuration"].items() if k not in runtime_only}
        resume_config = {k: v for k, v in result["configuration"].items() if k not in runtime_only}
        if initial_config != resume_config:
            raise ValueError("resume changed the scientific configuration; use a new run directory")
        path = Path(args.run_dir) / f"manifest_resume_{time.time_ns()}.json"
    path.write_text(json.dumps(result, indent=1) + "\n")
    return result


def exposure_record(data, seen_max_frames, presentations, frames, calibration_paths=()):
    seen = np.flatnonzero(seen_max_frames)
    observed = {p for i in seen for p in data.paths[i][-int(seen_max_frames[i]):]}
    return dict(clip_presentations=int(presentations), image_presentations=int(frames),
                n_observed_clips=int(len(seen)), n_observed_scenes=len({data.scenes[i] for i in seen}),
                n_observed_unique_images=len(observed),
                n_observed_unique_images_including_calibration=len(observed | set(calibration_paths)))
