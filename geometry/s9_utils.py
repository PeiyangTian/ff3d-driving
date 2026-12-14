"""E4 input painting and audit helpers. Original RGB pixels precede native model preprocessing."""
import hashlib
import importlib.metadata
import json
import os
import subprocess
import tempfile
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image, ImageFilter

CODE = Path(__file__).resolve().parents[1]


def code_revision():
    """A detached source archive has an explicit identity; the working checkout uses Git."""
    frozen = CODE / "REVISION"
    if frozen.exists():
        return frozen.read_text().strip(), False
    revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
    dirty = bool(subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True))
    return revision, dirty


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def metadata(config):
    """Every new cache carries enough provenance to identify its execution."""
    versions = {}
    for name in ("numpy", "torch", "Pillow", "opencv-python", "nuscenes-devkit"):
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            pass
    revision, dirty = code_revision()
    return {"timestamp": datetime.now(timezone(timedelta(hours=8))).isoformat(),
                "git_revision": revision, "dirty": dirty,
                "seed": int(os.environ.get("FF3D_SEED", "543")), "config": config, "dependencies": versions,
                "environment": {k: v for k, v in os.environ.items() if k.startswith("FF3D_") or k in
                             ("CUDA_VISIBLE_DEVICES", "VRAM_FRACTION", "PYTHONHASHSEED")}}


def save_npz(path, **arrays):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp.npz")
    np.savez_compressed(temp, **arrays)
    temp.replace(path)


def read_union(path, shape, key="movable_union"):
    with np.load(path) as data:
        union = data[key]
    if union.shape != shape or union.dtype != bool:
        raise ValueError(f"Bad union {path}: {union.shape}, {union.dtype}, expected {shape}, bool")
    return union


def paint(rgb, mask, fill, mean_rgb):
    """Zero area returns identical pixels; lossless PNG prevents JPEG recompression changes."""
    if not mask.any():
        return rgb
    result = rgb.copy()
    if fill == "mean":
        result[mask] = np.asarray(mean_rgb, np.uint8)
    elif fill == "blur":
        blurred = np.asarray(Image.fromarray(rgb).filter(ImageFilter.GaussianBlur(radius=25)))
        result[mask] = blurred[mask]
    else:
        raise ValueError(fill)
    return result


@contextmanager
def painted_paths(paths, union, ref, mode, fill, mean_rgb, temp_root):
    """Reference and empty frames use their original file, including in the zero control."""
    with tempfile.TemporaryDirectory(prefix="s9_rgb_", dir=temp_root) as folder:
        output = []
        for i, path in enumerate(paths):
            mask = union[i] if mode == "all" or i != ref else np.zeros_like(union[i])
            if mask.any():
                rgb = np.asarray(Image.open(path).convert("RGB"))
                target = str(Path(folder) / f"{i}.png")
                Image.fromarray(paint(rgb, mask, fill, mean_rgb)).save(target)
                output.append(target)
            else:
                output.append(path)
        yield output


@contextmanager
def painted_open(paths, union, ref, mode, fill, mean_rgb):
    """Supply exactly the painted RGB to native PIL loaders without creating NAS image files.

    Only this single-threaded worker's PIL open is patched; model resizing/cropping/normalization
    stays untouched. Empty masks use the original opener. Native-loader tensor equivalence to the
    PNG route is checked in setup/s9_transport_check.py before using this transport.
    """
    original_open = Image.open
    masks = {str(Path(p)): union[i] for i, p in enumerate(paths) if mode == "all" or i != ref}

    def open_image(path, *args, **kwargs):
        image = original_open(path, *args, **kwargs)
        mask = masks.get(str(Path(path))) if isinstance(path, (str, Path)) else None
        if mask is None or not mask.any():
            return image
        if image.getexif().get(274, 1) != 1:
            raise ValueError("Input has EXIF rotation; mask alignment requires explicit handling")
        rgb = np.asarray(image.convert("RGB"))
        image.close()
        return Image.fromarray(paint(rgb, mask, fill, mean_rgb))

    with patch("PIL.Image.open", new=open_image):
        yield paths


def dilated(mask, margin=5):
    return cv2.dilate(mask.astype(np.uint8), np.ones((2 * margin + 1,) * 2, np.uint8)).astype(bool)


def dynamic_bin(share):
    return "none" if share == 0 else "0-2%" if share <= .02 else "2-10%" if share <= .10 else ">10%"


def scene_paired(values, scenes, stat=np.mean, boot=1000, seed=0, scene_order=None):
    """Pair before resampling: values have shape (N,2), baseline then masked."""
    values, scenes = np.asarray(values, float).reshape(-1, 2), np.asarray(scenes)
    keep = np.isfinite(values).all(1)
    values, scenes = values[keep], scenes[keep]
    if not len(values):
        return {"n": 0, "scenes": len(scene_order) if scene_order is not None else 0, "scenes_with_data": 0,
                "baseline": None, "masked": None, "delta": None, "ci": [None, None]}
    scenes_with_data = len(np.unique(scenes))
    unique = np.asarray(scene_order) if scene_order is not None else np.unique(scenes)
    groups = [values[scenes == s] for s in unique]
    rng = np.random.default_rng(seed)
    indices = rng.integers(len(groups), size=(boot, len(groups)))
    if stat is np.mean:
        sums = np.asarray([g.sum(0) for g in groups])
        counts = np.asarray([len(g) for g in groups])
        total = counts[indices].sum(1)
        paired_sum = sums[indices].sum(1)
        deltas = (paired_sum[total > 0, 1] - paired_sum[total > 0, 0]) / total[total > 0]
    else:
        deltas = []
        for ix in indices:
            sample = np.concatenate([groups[i] for i in ix])
            if len(sample):
                deltas.append(stat(sample[:, 1]) - stat(sample[:, 0]))
    a, b = (float(stat(values[:, i])) for i in range(2))
    return {"n": len(values), "scenes": len(unique), "scenes_with_data": scenes_with_data,
                "baseline": a, "masked": b, "delta": b-a,
                "ci": np.percentile(deltas, [2.5, 97.5]).tolist()}


def json_write(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, indent=2, allow_nan=True) + "\n")
