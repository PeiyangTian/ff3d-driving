"""Propagate reference masks backwards with SAM 2 video; detect all movable classes on every frame.

Usage: python perception/export_video_masks.py [--clips clips.json] [--limit 2] [--sources oracle_gt gdino_sam2]
Writes only new *_video sources and movable_union_gdino_v1. Existing single-frame outputs are read-only.
"""
import argparse
import gc
import json
import os
import sys
import tempfile
import time
import zipfile
from pathlib import Path

import numpy as np
import torch
from common import atomic_npz, provenance, seed_all, sha256
from detector import BASE_PROMPT, MOVABLE_PROMPT, Detector
from PIL import Image
from sam2.build_sam import build_sam2_video_predictor
from sam2.sam2_image_predictor import SAM2ImagePredictor

CODE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "eval")]
from gt_filter import scored
from nuscenes_io import OUT, ROOT, frame, ground_truth, load_clips

SAM_CONFIG = "configs/sam2.1/sam2.1_hiera_l.yaml"


def segment(predictor, image, boxes):
    if not len(boxes):
        return np.zeros((0, image.height, image.width), bool)
    predictor.set_image(np.array(image))
    parts = []
    for begin in range(0, len(boxes), 16):
        batch = np.asarray(boxes[begin:begin + 16], np.float32)
        masks = predictor.predict(box=batch, multimask_output=False)[0]
        parts.append(masks.reshape(len(batch), image.height, image.width).astype(bool))
    return np.concatenate(parts)


def propagate(predictor, state, reference_masks, reference_scores, ref):
    """Preserve prompt masks exactly; SAM's >0 logit test controls presence on other frames."""
    t, k = state["num_frames"], len(reference_masks)
    masks = np.zeros((t, k, *reference_masks.shape[-2:]), bool)
    masks[ref] = reference_masks
    active = np.flatnonzero(reference_masks.reshape(k, -1).any(1)) if k else []
    if len(active):
        for i in active:
            predictor.add_new_mask(state, frame_idx=ref, obj_id=int(i), mask=reference_masks[i])
        for index, ids, logits in predictor.propagate_in_video(state, start_frame_idx=ref, reverse=True):
            if not torch.isfinite(logits).all():
                raise ValueError(f"Non-finite video logits in frame {index}")
            if index != ref:
                masks[index, ids] = (logits[:, 0] > 0).cpu().numpy()
    present = masks.reshape(t, k, -1).any(-1) if k else np.zeros((t, 0), bool)
    scores = present.astype(np.float32) * np.asarray(reference_scores, np.float32)[None]
    return masks, scores


def reference(source, clip, image, sam, detector):
    path = Path(OUT) / "masks" / source / f"{clip['clip_id']}.npz"
    if path.exists():
        # Legacy writers are not atomic. If S1 is still writing this file, wait for its zip footer.
        for attempt in range(30):
            try:
                with np.load(path) as a:
                    result = {key: a[key] for key in ("track_ids", "labels", "boxes", "gt_ann_tokens", "gt_instance_tokens") if key in a}
                    result["reference_masks"] = a["masks"][clip["ref_index"]]
                    result["reference_scores"] = a["scores"][clip["ref_index"]]
                return result, str(path)
            except (zipfile.BadZipFile, EOFError, ValueError):
                if attempt == 29:
                    raise
                time.sleep(1)
    if source == "oracle_gt":
        gt = scored(ground_truth(clip["sample_data_tokens"][clip["ref_index"]]))
        r = {"boxes": np.asarray([g["box2d"] for g in gt], np.float32).reshape(-1, 4),
                 "labels": np.asarray([g["label"] for g in gt], str), "reference_scores": np.ones(len(gt), np.float32),
                 "gt_ann_tokens": np.asarray([g["ann_token"] for g in gt], str),
                 "gt_instance_tokens": np.asarray([g["instance_token"] for g in gt], str)}
    elif source == "gdino_sam2":
        r = detector.detect(image, BASE_PROMPT)
        r["reference_scores"] = r.pop("scores")
        r.pop("text_labels")
    else:
        raise FileNotFoundError(f"Final detector reference masks must exist first: {path}")
    r["reference_masks"] = segment(sam, image, r["boxes"])
    r["track_ids"] = np.arange(len(r["labels"]))
    return r, "generated with original reference recipe"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--clips")
    ap.add_argument("--sources", nargs="+", default=["oracle_gt", "gdino_sam2"])
    ap.add_argument("--limit", type=int)
    ap.add_argument("--seed", type=int, default=543)
    ap.add_argument("--skip-unavailable", action="store_true")
    ap.add_argument("--memory-gb", type=float, default=23.0, help="Allocator cap in decimal GB; budget includes all workers")
    args = ap.parse_args()
    seed_all(args.seed)
    torch.cuda.set_per_process_memory_fraction(args.memory_gb * 1e9 / torch.cuda.get_device_properties(0).total_memory)
    clips = load_clips(args.clips)
    if args.limit:
        clips = clips[:args.limit]
    ckpt = f"{ROOT}/weights/sam2.1_hiera_large.pt"
    meta = provenance(vars(args), args.clips or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json"))
    meta.update(sam_checkpoint=ckpt, sam_sha256=sha256(ckpt), video_precision="bfloat16", reference_precision="float32",
                image_mapping="RGB; original pixels -> SAM square 1024 -> original resolution; DINO processor maps boxes back",
                union_prompt=MOVABLE_PROMPT, union_thresholds=[0.35, 0.25], scores="reference score if nonempty, else zero")
    print(json.dumps(meta), flush=True)
    video = build_sam2_video_predictor(SAM_CONFIG, ckpt, device="cuda").eval()
    sam = SAM2ImagePredictor(video)
    detector = Detector()
    for clip in clips:
        start = time.monotonic()
        cid = clip["clip_id"]
        targets = {s: Path(OUT) / "masks" / f"{s}_video" / f"{cid}.npz" for s in args.sources}
        union_path = Path(OUT) / "masks/movable_union_gdino_v1" / f"{cid}.npz"
        if all(p.exists() for p in targets.values()) and union_path.exists():
            continue
        paths = [frame(t)["path"] for t in clip["sample_data_tokens"]]
        if not all(Path(p).exists() for p in paths):
            if args.skip_unavailable:
                print(json.dumps({"clip_id": cid, "status": "unavailable"}), flush=True)
                continue
            raise FileNotFoundError(next(p for p in paths if not Path(p).exists()))
        images = [Image.open(p).convert("RGB") for p in paths]
        ref = clip["ref_index"]
        if ref != len(paths) - 1:
            raise ValueError("This stage requires a causal clip ending at its reference frame")
        with torch.inference_mode():
            if union_path.exists():
                with np.load(union_path) as a:
                    union = a["movable_union"]
            else:
                union = []
                counts = []
                for image in images:
                    d = detector.detect(image, MOVABLE_PROMPT)
                    union.append(segment(sam, image, d["boxes"]).any(0))
                    counts.append(len(d["boxes"]))
                union = np.stack(union)
                atomic_npz(union_path, movable_union=union, counts=np.asarray(counts),
                           metadata=np.asarray(json.dumps(meta)))
            # JPEG symlinks live in temporary RAM storage, avoiding eight small NAS writes per clip.
            temp_root = "/dev/shm" if Path("/dev/shm").exists() else None
            with tempfile.TemporaryDirectory(prefix="s3_video_", dir=temp_root) as tmp:
                for i, path in enumerate(paths):
                    os.symlink(path, f"{tmp}/{i:06d}.jpg")
                for source, target in targets.items():
                    if target.exists():
                        continue
                    r, origin = reference(source, clip, images[ref], sam, detector)
                    sam.reset_predictor()
                    with torch.autocast("cuda", dtype=torch.bfloat16):
                        state = video.init_state(tmp, offload_video_to_cpu=True, offload_state_to_cpu=True)
                        masks, scores = propagate(video, state, r.pop("reference_masks"), r.pop("reference_scores"), ref)
                        video.reset_state(state)
                        del state
                    atomic_npz(target, **r, masks=masks, scores=scores, movable_union=union,
                               metadata=np.asarray(json.dumps(dict(meta, reference_origin=origin))),
                               seconds=np.asarray(time.monotonic() - start),
                               vram_mb=np.asarray(torch.cuda.max_memory_allocated() / 2**20))
                    print(json.dumps({"clip_id": cid, "source": source + "_video", "tracks": len(r["labels"]),
                                          "seconds": time.monotonic() - start,
                                          "vram_mb": torch.cuda.max_memory_allocated() / 2**20}), flush=True)
                    del masks
                    gc.collect()
        for image in images:
            image.close()


if __name__ == "__main__":
    main()
