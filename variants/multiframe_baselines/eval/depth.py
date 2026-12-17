"""Depth of the reference frame against LiDAR, after the scale that was used for lifting.

Reads the cached depth (outputs/recon/<model>/<clip_id>.npz, key `depth`), the scale stored in
outputs/lifted/<mask_source>/<run>/<clip_id>.json, the masks, and the keyframe LiDAR sweep with the occlusion
filter of datasets/nuscenes_io.py.
  background  LiDAR pixels more than 5 px from every mask: the pixels the LiDAR scale is fitted on
  objects     LiDAR pixels inside a mask
Writes outputs/eval/<mask_source>/depth.md and depth.json (the binned values, for plotting;
another name with --name or FF3D_EVAL_NAME).
Usage: python eval/depth.py <mask_source> <model>/<scale_method> [...] [--name NAME]"""
import argparse
import json
import os
import sys

import cv2
import numpy as np

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", d) for d in ("datasets", "geometry")]
from depth_calib import correct  # noqa: E402
from metrics import depth_errors  # noqa: E402
from nuscenes_io import OUT, frame, lidar_in_camera, load_clips  # noqa: E402

RANGE_BINS = ((0, 10), (10, 20), (20, 30), (30, 50))
MARGIN_PX = 5  # same margin around the masks as geometry/lift.py keeps out of the scale fit


def collect(run, mask_source, clips, lidar, sampled=None):
    """LiDAR depth, scaled predicted depth, and where each LiDAR pixel lies, pooled over the clips."""
    sampled = {} if sampled is None else sampled
    model = run.split("/")[0]
    out = dict(lidar=[], pred=[], on_object=[], background=[], scene=[])
    for clip in clips:
        with open(f"{OUT}/lifted/{mask_source}/{run}/{clip['clip_id']}.json") as fh:
            lifted = json.load(fh)
        scale = lifted["scale"]
        if scale is None:  # the scale method failed on this clip
            continue
        (W, H), lu, lv, z, on_object, background = lidar[clip["clip_id"]]
        cache_key = model, clip["clip_id"]
        if cache_key not in sampled:
            with np.load(f"{OUT}/recon/{model}/{clip['clip_id']}.npz") as recon:
                sampled[cache_key] = cv2.resize(recon["depth"], (W, H), interpolation=cv2.INTER_NEAREST)[lv, lu]
        depth = sampled[cache_key] * scale
        if lifted.get("depth_correction"):  # `<scale>_rc` runs: the range correction lift.py applied
            depth = correct(depth, lifted["depth_correction"])
        ok = depth > 0
        out["lidar"].append(z[ok])
        out["pred"].append(depth[ok])
        out["on_object"].append(on_object[ok])
        out["background"].append(background[ok])
        out["scene"].append(np.full(ok.sum(), clip["scene"]))
    return {k: np.concatenate(v) for k, v in out.items()}


def background_by_scene(data):
    """Group contiguous point spans once, preserving point order even for interleaved scenes."""
    scene = data["scene"]
    if not len(scene):
        return {}
    edges = np.r_[0, np.flatnonzero(scene[1:] != scene[:-1]) + 1, len(scene)]
    groups = {}
    for lo, hi in zip(edges[:-1], edges[1:]):
        pred, gt = groups.setdefault(str(scene[lo]), ([], []))
        bg = data["background"][lo:hi]
        pred.append(data["pred"][lo:hi][bg])
        gt.append(data["lidar"][lo:hi][bg])
    return {s: depth_errors(np.concatenate(pred), np.concatenate(gt)) for s, (pred, gt) in groups.items()}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mask_source")
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--name", default=os.environ.get("FF3D_EVAL_NAME", "depth"))
    args = ap.parse_args()
    mask_source, runs = args.mask_source, args.runs
    clips = load_clips()
    lidar = {}
    kernel = np.ones((2 * MARGIN_PX + 1,) * 2, np.uint8)
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        uv, xyz = lidar_in_camera(f["token"])
        lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
        with np.load(f"{OUT}/masks/{mask_source}/{clip['clip_id']}.npz") as masks:
            covered = masks["masks"][clip["ref_index"]].any(0)
        background = ~cv2.dilate(covered.astype(np.uint8), kernel).astype(bool)
        # Decode and project mask membership once, rather than once per model/scale combination.
        lidar[clip["clip_id"]] = (f["size"], lu, lv, xyz[:, 2], covered[lv, lu], background[lv, lu])

    md = [f"# Depth against LiDAR, masks = {mask_source}, {len(clips)} reference frames", "",
          "Predicted depth is multiplied by the scale used for lifting. `median ratio` is predicted / LiDAR.", ""]
    summary = {}
    sampled = {}  # Scales reuse exactly the same nearest-neighbour depth samples at LiDAR pixels.
    for run in runs:
        d = collect(run, mask_source, clips, lidar, sampled)
        summary[run] = {}
        md += [f"## {run}", "", "| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |", "|---|---|---|---|---|"]
        for where in ("background", "on_object"):
            for lo, hi in ((0, 80),) + RANGE_BINS:
                m = d[where] & (d["lidar"] >= lo) & (d["lidar"] < hi)
                e = depth_errors(d["pred"][m], d["lidar"][m])
                summary[run][f"{where}/{lo}-{hi}"] = e
                if e["n"]:
                    md.append(f"| {where.replace('on_object', 'objects')} / {lo}–{hi} | {e['n']} | {e['abs_rel']:.3f} | "
                              f"{e['delta1']:.1%} | {e['median_ratio']:.3f} |")
        by_scene = background_by_scene(d)
        scenes = sorted(by_scene)
        md += ["", "| background AbsRel by scene | " + " | ".join(scenes) + " |", "|---|" + "---|" * len(scenes),
               "| | " + " | ".join(f"{by_scene[s]['abs_rel']:.3f}" for s in scenes) + " |", ""]
    os.makedirs(f"{OUT}/eval/{mask_source}", exist_ok=True)
    with open(f"{OUT}/eval/{mask_source}/{args.name}.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    with open(f"{OUT}/eval/{mask_source}/{args.name}.json", "w") as fh:
        json.dump(summary, fh, indent=1)
    print("\n".join(md))
