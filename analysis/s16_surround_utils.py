"""Manifest, memory-budget and one-shot ETA helpers for S16 surround depth."""
import json
import math
import os
from pathlib import Path

import numpy as np

CAMERAS = ("CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT")


def inference_item(row):
    """Use this image's calibrated-sensor K; never substitute another camera's K."""
    assert row["camera_channel"] in CAMERAS
    k = np.asarray(row["K"], float)
    assert k.shape == (3, 3) and np.isfinite(k).all() and min(k[0, 0], k[1, 1]) > 0
    assert np.allclose(k[2], [0, 0, 1])
    return dict(id=row["sample_data_token"], path=row["image_path"], K=k.tolist(), ref=0)


def write_manifest(path, rows, metadata):
    """Every JSONL record is an image; the first image also carries the exact scene list."""
    assert rows and len({r["sample_data_token"] for r in rows}) == len(rows)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp.jsonl")
    with tmp.open("w") as f:
        for i, row in enumerate(rows):
            value = dict(row)
            if i == 0:
                value["manifest_metadata"] = metadata
            f.write(json.dumps(value, separators=(",", ":"))+"\n")
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(path)


def shards(rows, count):
    assert count >= 1 and len({r["sample_data_token"] for r in rows}) == len(rows)
    return [rows[i::count] for i in range(count)]


def worker_count(free_mib, peak_reserved_mib, non_torch_mib):
    per_worker = peak_reserved_mib+max(1024., non_torch_mib)+1024.
    return max(0, min(6, int((free_mib-4096)//per_worker)))


def projection(elapsed, required_new, completed_new):
    assert elapsed > 0 and 0 <= completed_new <= required_new
    rate = completed_new/elapsed
    total = elapsed if completed_new == required_new else elapsed+(required_new-completed_new)/rate if rate else math.inf
    return dict(elapsed_seconds=elapsed, required_new=required_new, completed_new=completed_new,
                new_images_per_second=rate, projected_total_seconds=total if math.isfinite(total) else None,
                exceeds_six_hours=not math.isfinite(total) or total > 6*3600)
