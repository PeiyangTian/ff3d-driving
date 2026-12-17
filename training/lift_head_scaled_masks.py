"""Preserve frozen present-threshold SAM batches; segment new low boxes separately.

This changes scheduling/cache reuse only. It calls the producer's unmodified
selection and SAM segment functions, with the original model/settings/batch16.
The 50-image control always recomputes the present prompts independently.
"""

import argparse
import importlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", required=True, type=Path)
    parser.add_argument("--record", required=True, type=Path)
    parser.add_argument("--clips", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--present-config", required=True)
    parser.add_argument("--source", default="gdino2_sam2")
    parser.add_argument("--memory-gb", type=float, default=5)
    parser.add_argument("--fresh-present", action="store_true")
    args = parser.parse_args()
    sys.path.insert(0, str(args.code / "perception"))
    producer = importlib.import_module("detector_experiment")
    producer.seed_all(543)
    torch.cuda.set_per_process_memory_fraction(
        args.memory_gb * 1e9 / torch.cuda.get_device_properties(0).total_memory
    )
    low_config = json.loads(Path(args.config).read_text())
    present_config = json.loads(Path(args.present_config).read_text())
    selected = producer.load_clips(args.clips)
    sampler = producer.SAM2ImagePredictor(
        producer.build_sam2(
            producer.SAM_CONFIG,
            f"{producer.ROOT}/weights/sam2.1_hiera_large.pt",
            device="cuda",
        ).eval()
    )
    options = {
        key: str(value) if isinstance(value, Path) else value
        for key, value in vars(args).items()
    }
    meta = producer.provenance(options, args.clips)
    freeze = args.code.parent / "environment.freeze.txt"
    meta.update(
        dependency_freeze=str(freeze),
        dependency_freeze_sha256=producer.sha256(freeze),
        detector_configuration=low_config,
        scheduling="Present prompts retain original ordering/batch16 boundaries; low-only prompts segmented separately; original selector and SAM segment unmodified.",
    )
    started = time.monotonic()
    try:
        for clip in selected:
            target = (
                Path(producer.OUT) / "masks" / args.source / (clip["clip_id"] + ".npz")
            )
            if target.exists():
                continue
            with np.load(
                producer.proposal_path(low_config["prompt"], "zoom", clip)
            ) as proposals:
                low = producer.select_proposals(proposals, low_config)
                present = producer.select_proposals(proposals, present_config)
            slots, used = [], set()
            for label, box, score in zip(
                present["labels"], present["boxes"], present["scores"]
            ):
                matches = [
                    i
                    for i, (a, b, c) in enumerate(
                        zip(low["labels"], low["boxes"], low["scores"])
                    )
                    if i not in used
                    and a == label
                    and c == score
                    and np.array_equal(b, box)
                ]
                assert matches, (
                    clip["clip_id"],
                    "present proposal absent from low threshold union",
                )
                slots.append(matches[0])
                used.add(matches[0])
            new = [i for i in range(len(low["labels"])) if i not in used]
            image = Image.open(
                producer.frame(clip["sample_data_tokens"][clip["ref_index"]])["path"]
            ).convert("RGB")
            old_masks = None
            if not args.fresh_present:
                project = Path(producer.ROOT).parent
                for split in ("traincal", "val"):
                    cached = (
                        project
                        / f"root/outputs/{split}/masks/{args.source}/{clip['clip_id']}.npz"
                    )
                    if not cached.exists():
                        continue
                    with np.load(cached) as archive:
                        assert len(archive["labels"]) == len(present["labels"])
                        assert np.array_equal(archive["labels"], present["labels"])
                        assert np.array_equal(archive["boxes"], present["boxes"])
                        old_masks = archive["masks"][clip["ref_index"]].copy()
                    break
            if old_masks is None:
                old_masks = producer.segment(sampler, image, present["boxes"])
            added_masks = producer.segment(sampler, image, low["boxes"][new])
            total = len(low["labels"])
            masks = np.zeros(
                (len(clip["sample_data_tokens"]), total, image.height, image.width),
                bool,
            )
            if slots:
                masks[clip["ref_index"], slots] = old_masks
            if new:
                masks[clip["ref_index"], new] = added_masks
            scores = np.zeros((len(clip["sample_data_tokens"]), total), np.float32)
            scores[clip["ref_index"]] = low["scores"]
            producer.atomic_npz(
                target,
                masks=masks,
                scores=scores,
                boxes=low["boxes"],
                labels=low["labels"],
                track_ids=np.arange(total),
                metadata=np.asarray(
                    json.dumps(dict(meta, present_masks_recomputed=args.fresh_present))
                ),
            )
            print(
                clip["clip_id"],
                len(slots),
                "present;",
                len(new),
                "new low boxes",
                flush=True,
            )
    finally:
        args.record.write_text(
            json.dumps(
                dict(
                    seconds=time.monotonic() - started,
                    max_allocated_gb=torch.cuda.max_memory_allocated() / 1e9,
                    max_reserved_gb=torch.cuda.max_memory_reserved() / 1e9,
                    fresh_present=args.fresh_present,
                ),
                indent=1,
            )
        )


if __name__ == "__main__":
    main()
