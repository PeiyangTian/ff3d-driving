"""Released Sparse4D v3 test pipeline with its official Torch sampling fallback.

Temporal bank and RNG are checkpointed with each output block. Restart resumes
the exact temporal sequence, rather than skipping frames without their state.
"""
import argparse
import copy
import importlib
import importlib.metadata
import json
import os
import random
import sys
import time
from pathlib import Path

from s4_r_common import DATA, ROOT, SPECS, R, atomic_json, provenance, sha256, status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    os.environ["CUDA_DEVICE_ORDER"] = "PCI_BUS_ID"
    os.environ["CUDA_VISIBLE_DEVICES"] = "1"
    repo = ROOT / "repos/sparse4d-s4-r"
    os.chdir(repo)
    sys.path.insert(0, str(repo))
    import numpy as np
    import torch
    from mmcv import Config
    from mmcv.parallel import DataContainer, collate
    from mmcv.runner import load_checkpoint, wrap_fp16_model
    from mmdet.datasets import build_dataset
    from mmdet.models import build_detector

    importlib.import_module("projects.mmdet3d_plugin")
    torch.set_num_threads(4)
    torch.cuda.set_per_process_memory_fraction(18e9 / torch.cuda.get_device_properties(0).total_memory)
    random.seed(0)
    np.random.seed(0)
    torch.manual_seed(0)
    spec = SPECS["sparse4dv3"]
    cfg = Config.fromfile(str(repo / spec["config"]))
    assert cfg.data.train.ann_file.endswith("nuscenes_infos_train.pkl")
    released_pipeline = repr(cfg.data.test.pipeline)
    released_decoder = repr(cfg.model.head.decoder)
    cfg.data.test.ann_file = str(R / "val_legacy.pkl")
    cfg.data.test.data_root = str(DATA)
    cfg.data.test.test_mode = True
    # Both implementations are in the released source. No thresholds, crops,
    # temporal settings or learned weights change when using this fallback.
    cfg.model.use_deformable_func = False
    cfg.model.head.deformable_model.use_deformable_func = False
    destination = R / "sparse4dv3" / ("smoke" if args.smoke else "test")
    destination.mkdir(parents=True, exist_ok=True)
    weights = torch.load(spec["weights"], map_location="cpu", weights_only=False)
    state = weights["state_dict"]
    anchor = next(v for k, v in state.items() if k.removeprefix("module.") == "head.instance_bank.anchor")
    anchor_path = destination / "released_checkpoint_anchor.npy"
    np.save(anchor_path, anchor.numpy())
    cfg.model.head.instance_bank.anchor = str(anchor_path)
    # Build without fetching an initialization checkpoint: the complete public
    # checkpoint immediately replaces all backbone parameters.
    cfg.model.img_backbone.pretrained = None
    cfg.dump(str(destination / "resolved_config.py"))
    dataset = build_dataset(cfg.data.test)
    assert len(dataset) == 6019
    model = build_detector(cfg.model, test_cfg=cfg.get("test_cfg"))
    load_checkpoint(model, str(spec["weights"]), map_location="cpu", strict=True)
    if cfg.get("fp16") is not None:
        wrap_fp16_model(model)
    model.cuda().eval()

    def move(value, device):
        if isinstance(value, DataContainer):
            return value.data[0] if value.cpu_only else move(value.data[0], device)
        if isinstance(value, torch.Tensor):
            return value.to(device)
        if isinstance(value, dict):
            return {k: move(v, device) for k, v in value.items()}
        if isinstance(value, (tuple, list)):
            return type(value)(move(v, device) for v in value)
        return value

    bank_keys = ("cached_feature", "cached_anchor", "metas", "mask", "confidence", "temp_confidence", "instance_id", "prev_id")
    block_size = 64
    total = 1 if args.smoke else len(dataset)
    starts = list(range(0, total, block_size))
    began = time.time()
    for start in starts:
        target = destination / f"block_{start:06d}.pt"
        if target.exists():
            saved = torch.load(target, map_location="cpu", weights_only=False)
            for key, value in saved["bank"].items():
                setattr(model.head.instance_bank, key, move(value, "cuda"))
            random.setstate(saved["random"])
            np.random.set_state(saved["numpy"])
            torch.set_rng_state(saved["torch"])
            torch.cuda.set_rng_state(saved["cuda"])
            continue
        outputs = []
        with torch.no_grad():
            for index in range(start, min(start + block_size, total)):
                data = move(collate([dataset[index]], samples_per_gpu=1), "cuda")
                result = model(return_loss=False, rescale=True, **data)
                outputs.extend(move(result, "cpu"))
        bank = {key: move(copy.deepcopy(getattr(model.head.instance_bank, key)), "cpu") for key in bank_keys}
        payload = {"outputs": outputs, "bank": bank, "random": random.getstate(), "numpy": np.random.get_state(),
                   "torch": torch.get_rng_state(), "cuda": torch.cuda.get_rng_state()}
        temporary = target.with_suffix(".tmp")
        torch.save(payload, temporary)
        temporary.replace(target)
        status(f"R Sparse4Dv3 cached {min(start + block_size, total)}/{total} keyframes with temporal state.")
    assert repr(cfg.data.test.pipeline) == released_pipeline
    assert repr(cfg.model.head.decoder) == released_decoder
    atomic_json(destination / "test_manifest.json", {**provenance(), "command": sys.argv,
                "weights_sha256": sha256(spec["weights"]), "config": str(repo / spec["config"]),
                "upstream_revision": "4ec96edf0e7d9e80fbd75ef22e1d51a937d3a750",
                "training_split_evidence": cfg.data.train.ann_file, "frames": "causal recurrent keyframe bank; max gap 2 seconds",
                "precision": "released wrap_fp16_model test path", "test_pipeline": released_pipeline, "decoder": released_decoder,
                "operator": "released PyTorch grid_sample fallback; MMCV1.7 Python wrappers with prebuilt MMCV2.2 extension",
                "peak_torch_reserved_bytes": torch.cuda.max_memory_reserved(), "seconds_this_invocation": time.time() - began,
                "dependencies": {x: importlib.metadata.version(x) for x in ("torch", "mmcv", "mmdet", "numpy", "nuscenes-devkit")},
                "seed": 0, "smoke": args.smoke})
    if args.smoke:
        return
    outputs = []
    for start in starts:
        outputs.extend(torch.load(destination / f"block_{start:06d}.pt", map_location="cpu", weights_only=False)["outputs"])
    assert len(outputs) == 6019
    formatted, _ = dataset.format_results(outputs, str(destination / "formatted"), tracking=False)
    path = formatted["img_bbox"] if isinstance(formatted, dict) else formatted
    result = json.loads(Path(path).read_text())
    assert set(result["results"]) == set(json.loads((R / "val_tokens.json").read_text()))
    atomic_json(destination / "formatted_result.json", {"path": path, "sha256": sha256(path)})


if __name__ == "__main__":
    main()
