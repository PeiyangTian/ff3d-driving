"""Freeze a neutral RGB fill using only official-train scenes in the declared mini smoke list.

Usage: python setup/s9_mean.py --out /run/mean.json
Each distinct causal RGB image contributes every 16th pixel per axis; arithmetic mean rounded to
the nearest uint8. Fail if any selected scene is outside official train. Never reads val for a choice.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from nuscenes.utils.splits import create_splits_scenes
from PIL import Image

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry")]
from nuscenes_io import frame, load_clips
from s9_utils import json_write, metadata

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--out", required=True)
args = ap.parse_args()
target = Path(args.out)
if target.exists():
    raise SystemExit("Frozen mean already exists; reuse it")
train = set(create_splits_scenes()["train"])
clips = [c for c in load_clips() if c["scene"] in train]
tokens = sorted({t for c in clips for t in c["sample_data_tokens"]})
total, count = np.zeros(3, np.float64), 0
for token in tokens:
    rgb = np.asarray(Image.open(frame(token)["path"]).convert("RGB"))[::16, ::16]
    total += rgb.sum((0, 1))
    count += rgb.shape[0]*rgb.shape[1]
if not count:
    raise SystemExit("No official train pixels")
json_write(target, {"rgb_uint8": np.rint(total/count).astype(int).tolist(), "rgb_float": (total/count).tolist(),
                        "scenes": sorted({c["scene"] for c in clips}), "frame_tokens": tokens, "sampled_pixels": count,
                        "metadata": metadata({"stride": 16, "split": "official train only", "source": "mini smoke clips"})})
print(target, total/count, count)
