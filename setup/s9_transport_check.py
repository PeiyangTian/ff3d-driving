"""Synthetic plumbing and mini-only native-loader equivalence: memory paint versus lossless PNG.

Usage: python setup/s9_transport_check.py --mean-json /run/mean.json --out /run/transport_check.json
Compares every native input tensor for 4 mini clips x 2 models x all/context x mean/blur, including
the stationary crossing case and non-keyframes. No model forward pass or GPU used.
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

import torch
from vggt.utils.load_fn import load_and_preprocess_images

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry")]
from nuscenes_io import OUT, ROOT, frame, load_clips
from s9_utils import json_write, metadata, painted_open, painted_paths, read_union

sys.path[:0] = [f"{ROOT}/repos/CUT3R", f"{ROOT}/repos/CUT3R/src"]
from src.dust3r.utils.image import load_images

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--mean-json", required=True)
ap.add_argument("--out", required=True)
args = ap.parse_args()
mean = json.loads(Path(args.mean_json).read_text())["rgb_uint8"]
clips = [c for c in load_clips() if c["clip_id"] in
         ("scene-0061_CAM_FRONT_004", "scene-0103_CAM_FRONT_004", "scene-0553_CAM_FRONT_036", "scene-1094_CAM_FRONT_004")]
records = []
with tempfile.TemporaryDirectory(dir=Path(args.out).parent) as temp:
    for clip in clips:
        frames = [frame(t) for t in clip["sample_data_tokens"]]
        paths = [f["path"] for f in frames]
        W, H = frames[0]["size"]
        union = read_union(Path(OUT) / "masks/s9_oracle_moving_v1" / (clip["clip_id"] + ".npz"), (len(paths), H, W))
        for mode in ("all", "ctx"):
            for fill in ("mean", "blur"):
                with painted_paths(paths, union, clip["ref_index"], mode, fill, mean, temp) as png:
                    expected_vggt = load_and_preprocess_images(png)
                    expected_cut3r = torch.cat([d["img"] for d in load_images(png, 512, verbose=False)])
                with painted_open(paths, union, clip["ref_index"], mode, fill, mean) as memory:
                    actual_vggt = load_and_preprocess_images(memory)
                    actual_cut3r = torch.cat([d["img"] for d in load_images(memory, 512, verbose=False)])
                for name, expected, actual in (("vggt", expected_vggt, actual_vggt), ("cut3r", expected_cut3r, actual_cut3r)):
                    exact = torch.equal(expected, actual)
                    records.append({"clip": clip["clip_id"], "mode": mode, "fill": fill, "model": name,
                                    "exact": exact, "max_abs": float((expected-actual).abs().max())})
                    assert exact, records[-1]
json_write(args.out, {"metadata": metadata({"clips": clips}), "records": records, "all_exact": True})
print(len(records), "native loader comparisons exactly equal (mini plumbing only)")
