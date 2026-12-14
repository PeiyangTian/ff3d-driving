"""Small, model-independent helpers for perception stages."""
import hashlib
import importlib.metadata
import json
import os
import random
import subprocess
import sys
import uuid
from contextlib import contextmanager
from datetime import UTC
from pathlib import Path

import numpy as np


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic_npz(path, **arrays):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f"{path.name}.{uuid.uuid4().hex}.tmp.npz")
    np.savez_compressed(temp, **arrays)
    os.replace(temp, path)


def atomic_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f"{path.name}.{uuid.uuid4().hex}.tmp")
    temp.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    os.replace(temp, path)


def seed_all(seed):
    import torch
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def provenance(config, clip_path=None):
    import torch
    code = Path(__file__).resolve().parent.parent
    git = lambda *a: subprocess.check_output(["git", "-C", str(code), *a], text=True).strip()
    revision = (code / "REVISION").read_text().strip() if (code / "REVISION").exists() else git("rev-parse", "HEAD")
    dirty = False if (code / "REVISION").exists() else bool(git("status", "--porcelain"))
    root = Path(os.environ["FF3D_ROOT"])
    manifest = root.parent / "runs/s1/manifest.json"
    weights = []
    if manifest.exists():
        weights = [r for r in json.loads(manifest.read_text())["weights"]
                   if r["repo"] in ("IDEA-Research/grounding-dino-base", "facebook/sam2.1-hiera-large",
                                    "depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf")]
    freeze = root.parent / "envs/ff3d.freeze.txt"
    return {"git_revision": revision, "dirty": dirty, "weights": weights, "seed": config.get("seed", 543), "bootstrap_seed": 543,
                "dependency_freeze": str(freeze), "dependency_freeze_sha256": sha256(freeze) if freeze.exists() else None,
                "command": sys.argv, "config": config, "python": sys.version,
                "dependencies": {p: importlib.metadata.version(p) for p in
                              ("numpy", "torch", "transformers", "SAM-2", "nuscenes-devkit", "pillow")},
                "cuda": torch.version.cuda, "torch_build": torch.__version__,
                "device": torch.cuda.get_device_name() if torch.cuda.is_available() else "cpu",
                "clip_list": clip_path, "clip_list_sha256": sha256(clip_path) if clip_path else None,
                "environment": {k: os.environ.get(k) for k in ("FF3D_ROOT", "CUDA_VISIBLE_DEVICES", "CUDA_DEVICE_ORDER", "FF3D_NUSC_VERSION",
                             "FF3D_DATAROOT", "FF3D_OUTPUT_SET", "FF3D_SHARDS", "FF3D_SHARD", "PYTHONHASHSEED")}}


def box_iou(boxes, other):
    a, b = np.asarray(boxes).reshape(-1, 4), np.asarray(other).reshape(-1, 4)
    lo = np.maximum(a[:, None, :2], b[None, :, :2])
    hi = np.minimum(a[:, None, 2:], b[None, :, 2:])
    inter = np.maximum(hi - lo, 0).prod(-1)
    area = np.maximum(a[:, 2:] - a[:, :2], 0).prod(-1)
    area_b = np.maximum(b[:, 2:] - b[:, :2], 0).prod(-1)
    return inter / np.maximum(area[:, None] + area_b[None] - inter, 1e-12)


def mask_box(mask):
    y, x = np.nonzero(mask)
    return [int(x.min()), int(y.min()), int(x.max() + 1), int(y.max() + 1)] if len(x) else [0, 0, 0, 0]


def nms(boxes, labels, scores, threshold=0.5):
    order = np.argsort(-np.asarray(scores), kind="stable")
    keep = []
    while len(order):
        i = int(order[0])
        keep.append(i)
        rest = order[1:]
        overlap = box_iou(np.asarray(boxes)[[i]], np.asarray(boxes)[rest])[0]
        order = rest[(overlap <= threshold) | (np.asarray(labels)[rest] != labels[i])]
    return np.asarray(keep, int)


@contextmanager
def gpu_group(project, priority=False):
    """Serialize S3 worker groups; P1 gets the next available group while sensor files arrive."""
    import fcntl
    import time
    folder = Path(project) / "runs/s3"
    marker = folder / "p1_priority"
    if priority:
        marker.touch()
    try:
        if not priority:
            while marker.exists():
                time.sleep(10)
        with open(folder / "gpu.lock", "a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            from datetime import datetime
            label = "P1 video masks" if priority else "P2/P3 perception"
            while True:
                raw = subprocess.check_output(["nvidia-smi", "--id=1", "--query-gpu=memory.total,memory.free,uuid",
                                               "--format=csv,noheader,nounits"], text=True).strip()
                total, free, device_uuid = [v.strip() for v in raw.split(",")]
                check = {"time": datetime.now(UTC).isoformat(), "gpu": 1, "phase": label,
                         "total_mib": int(total), "free_mib": int(free), "uuid": device_uuid}
                with open(folder / "gpu_checks.jsonl", "a") as log:
                    log.write(json.dumps(check) + "\n")
                if int(free) * 2**20 >= 25e9:
                    break
                time.sleep(30)
            claim = Path(project) / "gpu/s3.txt"
            claim.write_text(f"GPU1; S3 <=25 GB total; {label}; up to three workers at 7 decimal GB allocator cap each, "
                             f"plus CUDA contexts; acquired {datetime.now(UTC).isoformat()}; "
                             "end condition: current recorded batch finishes; P1 has next-group priority.\n")
            try:
                yield
            finally:
                claim.write_text(f"GPU1; S3 batch idle/released {datetime.now(UTC).isoformat()}; "
                                 "future batches may reacquire <=25 GB until stream completes; see runs/s3/STATUS.md.\n")
                fcntl.flock(lock, fcntl.LOCK_UN)
    finally:
        if priority:
            marker.unlink(missing_ok=True)
