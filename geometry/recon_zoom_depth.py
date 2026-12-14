"""Frozen UniDepth V2 crop inference; used by analysis/s15_zoom.py.

Uses the shared ff3d Python with read-only fallback dependencies already frozen
by S10/G1. No dependency installation and no changes to upstream model code.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

from zoom_depth import blend_log, crop_intrinsics, shape_record, tile_boxes


class ZoomDepth:
    def __init__(self, project):
        self.project = Path(project)
        overlays = sorted((self.project / "wt/s10/.venv-unidepth/lib").glob("python*/site-packages"))
        sys.path.extend(map(str, overlays))
        sys.path.insert(0, str(self.project / "root/repos/s5_unidepth"))
        from unidepth.models import UniDepthV2

        assert torch.cuda.is_available() and torch.version.cuda.startswith("12.")
        torch.manual_seed(543)
        torch.set_num_threads(4)
        torch.cuda.set_per_process_memory_fraction(27e9 / torch.cuda.get_device_properties(0).total_memory)
        self.weights = str(self.project / "root/weights/s5_unidepth_v2")
        self.model = UniDepthV2.from_pretrained(self.weights, strict=True).eval().requires_grad_(False).cuda()
        self.model.resolution_level = 9
        self.observed = []
        self.model.pixel_encoder.register_forward_pre_hook(self._observe)
        self.seconds = 0.
        self.overlays = list(map(str, overlays))

    def _observe(self, module, inputs):
        self.observed.append(list(inputs[0].shape[-2:]))

    def single(self, rgb, K):
        with torch.inference_mode():
            pred = self.model.infer(torch.from_numpy(np.ascontiguousarray(rgb)).permute(2, 0, 1).cuda(),
                                    torch.tensor(K, dtype=torch.float32, device="cuda"))
            depth = pred["depth"].squeeze().float().cpu().numpy()
            self.last_intrinsics = pred["intrinsics"].squeeze().float().cpu().numpy()
        assert depth.shape == rgb.shape[:2] and np.isfinite(depth).all() and (depth > 0).all()
        return depth

    def image(self, rgb, K, variant, base):
        torch.cuda.synchronize()
        torch.cuda.reset_peak_memory_stats()
        start = time.monotonic()
        self.observed = []
        boxes = tile_boxes(rgb.shape[:2], K, variant) if variant in ("Z2", "Z3") else []
        records, depths, global_intrinsics = [], [], []
        full_shape = shape_record(rgb.shape[:2], K, self.model.shape_constraints)
        for box in boxes:
            x0, y0, x1, y1 = box
            k = crop_intrinsics(K, box)
            crop = rgb[y0:y1, x0:x1]
            depths.append(self.single(crop, k))
            reported = self.last_intrinsics.copy()
            reported[0, 2] += x0
            reported[1, 2] += y0
            global_intrinsics.append(reported)
            rec = shape_record(crop.shape[:2], k, self.model.shape_constraints)
            rec.update(box_xyxy=box, K_crop=k.tolist(), effective_zoom_xy=[
                rec["actual_xy_scale"][i] / full_shape["actual_xy_scale"][i] for i in (0, 1)])
            records.append(rec)
        depth = blend_log(base, boxes, depths, variant == "Z3") if boxes else self.single(rgb, K)
        torch.cuda.synchronize()
        seconds = time.monotonic() - start
        self.seconds += seconds
        expected = [r["model_hw"] for r in records] if boxes else [full_shape["model_hw"]]
        assert self.observed == expected, (self.observed, expected)
        metadata = dict(variant=variant, seed=543, input_frames=1, weights=self.weights,
                        input_intrinsics=np.asarray(K).tolist(), original_hw=list(rgb.shape[:2]),
                        reported_intrinsics=(np.mean(global_intrinsics, axis=0) if boxes else
                                             self.last_intrinsics).tolist(),
                        depth_type="z", units="metres; native model scale", RGB=True,
                        full_shape=full_shape, crops=records, observed_encoder_hw=self.observed,
                        precision="official infer fp16 autocast; float32 restored depth/log blend",
                        inference_inputs="reference RGB and calibrated K only",
                        band_rule="cy +/- H/6, clipped to image; Z0 outside; sine-squared fade",
                        crop_K_rule="K_crop = translation(-left,-top) @ K; official infer handles resize",
                        seconds=seconds, peak_allocated_bytes=torch.cuda.max_memory_allocated())
        return depth, metadata


def save(path, depth, metadata):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp.npz")
    np.savez_compressed(temporary, depth=depth, seconds=metadata["seconds"],
                        K_pred=np.array(metadata["reported_intrinsics"], np.float32),
                        vram_mb=metadata["peak_allocated_bytes"] / 2**20,
                        metadata_json=json.dumps(metadata, sort_keys=True))
    temporary.replace(path)
