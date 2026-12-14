"""Audit SAM 2 video files, scene-bootstrap retention/earlier-keyframe IoU, and draw 8-frame overlays.

Usage: python perception/check_video_masks.py --source oracle_gt_video --out /path/to/s3/p1_val
Missing files are reported explicitly. --require-complete fails if any declared clip is missing.
"""
import argparse
import json
import os
import sys
from pathlib import Path

import numpy as np
from common import atomic_json, box_iou, mask_box, sha256
from PIL import Image, ImageDraw

CODE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CODE / "datasets"))
from nuscenes_io import OUT, frame, ground_truth, load_clips, nusc


def interval(rows, numerator, denominator, seed=543, n_boot=1000):
    scenes = sorted({r["scene"] for r in rows})
    parts = np.asarray([[sum(r[numerator] for r in rows if r["scene"] == s),
                         sum(r[denominator] for r in rows if r["scene"] == s)] for s in scenes])
    if not len(parts) or parts[:, 1].sum() == 0:
        return {"value": None, "ci95": [None, None], "n": 0, "scenes": len(scenes)}
    rng = np.random.default_rng(seed)
    samples = parts[rng.integers(len(parts), size=(n_boot, len(parts)))].sum(1)
    values = samples[samples[:, 1] > 0, 0] / samples[samples[:, 1] > 0, 1]
    return {"value": float(parts[:, 0].sum() / parts[:, 1].sum()),
            "ci95": np.quantile(values, [0.025, 0.975]).tolist(), "n": int(parts[:, 1].sum()), "scenes": len(scenes)}


def overlay(clip, masks, union, out):
    canvas = Image.new("RGB", (2400, 736))
    colors = np.asarray([[230, 80, 70], [60, 160, 240], [250, 180, 30], [100, 220, 100],
                         [220, 100, 220], [90, 220, 220]], np.float32)
    for t, token in enumerate(clip["sample_data_tokens"]):
        image = np.asarray(Image.open(frame(token)["path"]).convert("RGB")).astype(np.float32)
        image[union[t]] = image[union[t]] * 0.75 + np.array([80, 240, 80]) * 0.25
        for k, m in enumerate(masks[t]):
            image[m] = image[m] * 0.55 + colors[k % len(colors)] * 0.45
        tile = Image.fromarray(np.uint8(np.clip(image, 0, 255))).resize((600, 338))
        x, y = (t % 4) * 600, (t // 4) * 368
        canvas.paste(tile, (x, y))
        ImageDraw.Draw(canvas).text((x + 8, y + 341), f"{clip['clip_id']} t={t} ref={clip['ref_index']} (green=all movable)")
    canvas.save(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", default="oracle_gt_video")
    ap.add_argument("--clips")
    ap.add_argument("--out", required=True)
    ap.add_argument("--overlays", type=int, default=10)
    ap.add_argument("--require-complete", action="store_true")
    args = ap.parse_args()
    clips = load_clips(args.clips)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, missing, failures, count = [], [], [], 0
    revisions, seeds, sam_hashes, reference_checks = {}, set(), set(), {"loaded": 0, "generated": 0}
    existing = [c["clip_id"] for c in clips if (Path(OUT) / "masks" / args.source / f"{c['clip_id']}.npz").exists()]
    overlay_ids = {existing[i] for i in np.linspace(0, len(existing) - 1, min(args.overlays, len(existing)), dtype=int)} if existing else set()
    for clip in clips:
        cid, ref = clip["clip_id"], clip["ref_index"]
        path = Path(OUT) / "masks" / args.source / f"{cid}.npz"
        if not path.exists():
            missing.append(cid)
            continue
        with np.load(path) as a:
            meta = json.loads(str(a["metadata"]))
            revision = meta["git_revision"]
            revisions[revision] = revisions.get(revision, 0) + 1
            seeds.add(meta.get("seed", meta["config"].get("seed", 543)))
            sam_hashes.add(meta["sam_sha256"])
            if meta["dirty"]:
                failures.append({"clip_id": cid, "error": "artifact generated from dirty code"})
            masks, scores, union = a["masks"], a["scores"], a["movable_union"]
            t, k, h, w = masks.shape
            assert t == len(clip["sample_data_tokens"]) and (w, h) == frame(clip["sample_data_tokens"][ref])["size"]
            assert masks.dtype == bool and union.shape == (t, h, w) and union.dtype == bool
            assert scores.shape == (t, k) and np.isfinite(scores).all()
            present = masks.reshape(t, k, -1).any(-1) if k else np.zeros((t, 0), bool)
            if not np.array_equal(scores > 0, present):
                failures.append({"clip_id": cid, "error": "presence and scores disagree"})
            base = Path(OUT) / "masks" / args.source.removesuffix("_video") / f"{cid}.npz"
            loaded = meta.get("reference_origin") == str(base)
            reference_checks["loaded" if loaded else "generated"] += 1
            if loaded:
                with np.load(base) as b:
                    if not np.array_equal(masks[ref], b["masks"][ref]):
                        failures.append({"clip_id": cid, "error": "reference changed"})
            row = {"clip_id": cid, "scene": clip["scene"], "objects": k,
                   "reference_present": int(present[ref].sum()), "all_frames": int(present.all(0).sum()),
                   "iou_sum": 0.0, "iou_n": 0, "keyframe_comparisons": []}
            if "gt_instance_tokens" in a:
                instances = a["gt_instance_tokens"].tolist()
                for index, token in enumerate(clip["sample_data_tokens"][:ref]):
                    if not nusc().get("sample_data", token)["is_key_frame"]:
                        continue
                    gt = {g["instance_token"]: g for g in ground_truth(token)}
                    for i, inst in enumerate(instances):
                        if inst in gt:
                            iou = float(box_iou([mask_box(masks[index, i])], [gt[inst]["box2d"]])[0, 0])
                            row["iou_sum"] += iou
                            row["iou_n"] += 1
                            row["keyframe_comparisons"].append({"instance_token": inst, "frame": index, "box_iou": iou})
            rows.append(row)
            if cid in overlay_ids:
                overlay(clip, masks, union, out / f"{count:02d}_{cid}.png")
                count += 1
    clip_path = args.clips or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json")
    summary = {"source": args.source, "declared": len(clips), "completed": len(rows), "missing": missing,
               "failures": failures, "clip_list": clip_path, "clip_list_sha256": sha256(clip_path),
               "all_frame_retention": interval(rows, "all_frames", "reference_present"),
               "reference_mask_success": interval(rows, "reference_present", "objects"),
               "earlier_keyframe_mean_box_iou": interval(rows, "iou_sum", "iou_n"), "rows": rows,
               "artifact_revisions": revisions, "seeds": sorted(seeds), "sam_sha256": sorted(sam_hashes),
               "reference_origins": reference_checks,
               "bootstrap": {"unit": "scene", "seed": 543, "samples": 1000}}
    atomic_json(out / "summary.json", summary)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("rows", "missing")}, indent=2))
    if failures or (args.require_complete and missing):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
