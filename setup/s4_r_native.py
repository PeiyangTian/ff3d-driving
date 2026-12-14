"""Resumable released-config MMDet3D test path, followed by its stock formatter.

Usage: .venv/bin/python setup/s4_r_native.py pgd [--smoke]
Uses Runner's model.test_step, dataset/test pipeline and NuScenesMetric, without
altering image processing or detector test settings. CPU blocks permit restart
without recomputing finished predictions. Smoke never runs scientific metrics.
"""
import argparse
import importlib.metadata
import json
import os
import sys
import time

from s4_r_common import (
    CAMERAS,
    DATA,
    REPO,
    ROOT,
    SPECS,
    R,
    atomic_json,
    provenance,
    sha256,
    status,
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", choices=("pgd", "fcos3d", "petr"))
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    os.environ["CUDA_DEVICE_ORDER"] = "PCI_BUS_ID"
    os.environ["CUDA_VISIBLE_DEVICES"] = "1"
    sys.path.insert(0, str(REPO))
    import torch
    from mmdet3d.structures import CameraInstance3DBoxes, Det3DDataSample
    from mmdet3d.utils import register_all_modules
    from mmengine.config import Config
    from mmengine.runner import Runner
    from mmengine.structures import InstanceData
    from torch.utils.data import DataLoader, Subset

    register_all_modules(init_default_scope=True)
    torch.set_num_threads(4)
    torch.cuda.set_per_process_memory_fraction(18e9 / torch.cuda.get_device_properties(0).total_memory)
    spec = SPECS[args.model]
    weights_sha = sha256(spec["weights"])
    assert weights_sha.startswith(spec.get("sha256", spec.get("prefix", "")))
    destination = R / args.model / ("smoke" if args.smoke else "test")
    destination.mkdir(parents=True, exist_ok=True)
    cfg = Config.fromfile(str(REPO / spec["config"]))
    def annotation_files(value):
        if isinstance(value, dict):
            return [str(v) for k, v in value.items() if k == "ann_file"] + [x for v in value.values() for x in annotation_files(v)]
        if isinstance(value, (tuple, list)):
            return [x for v in value for x in annotation_files(v)]
        return []
    train_annotations = annotation_files(cfg.train_dataloader.dataset)
    assert train_annotations and all("trainval" not in x and "train" in x for x in train_annotations), train_annotations
    original_test_cfg = repr(cfg.model.get("test_cfg"))
    original_pipeline = repr(cfg.test_dataloader.dataset.pipeline)
    # These are I/O/worker overrides only. The released model, test pipeline,
    # image sizes, NMS, score settings and class ordering are not changed.
    cfg.work_dir = str(destination / "runner")
    cfg.load_from = str(spec["weights"])
    cfg.test_dataloader.batch_size = 1
    cfg.test_dataloader.num_workers = 0 if args.smoke else 4
    cfg.test_dataloader.persistent_workers = not args.smoke
    ds = cfg.test_dataloader.dataset
    ds.data_root = str(DATA)
    ds.ann_file = str(R / "val_modern.pkl")
    ds.data_prefix = {"pts": "", **{c: "" for c in ("CAM_FRONT", "CAM_FRONT_RIGHT", "CAM_FRONT_LEFT",
                                                       "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT")}}
    ds.test_mode = True
    ds.load_eval_anns = False
    cfg.test_evaluator = {"type": "NuScenesMetric", "data_root": str(DATA),
                          "ann_file": str(R / "val_modern.pkl"), "format_only": True,
                          "jsonfile_prefix": str(destination / "formatted"),
                          "modality": {"use_camera": True, "use_lidar": False}, "metric": "bbox"}
    cfg.randomness = cfg.get("randomness", {"seed": 0})
    cfg.launcher = "none"
    cfg.env_cfg.dist_cfg = {"backend": "gloo"}
    assert repr(cfg.model.get("test_cfg")) == original_test_cfg
    assert repr(cfg.test_dataloader.dataset.pipeline) == original_pipeline
    cfg.dump(str(destination / "resolved_config.py"))
    runner = Runner.from_cfg(cfg)
    runner.load_or_resume()
    runner.model.eval()
    dataset = runner.test_dataloader.dataset
    total = len(dataset)
    expected = 6019 * (6 if args.model in ("pgd", "fcos3d") else 1)
    assert total == expected, (total, expected)
    block_size = 128
    smoke_count = 6 if args.model in ("pgd", "fcos3d") else 1
    starts = [0] if args.smoke else list(range(0, total, block_size))
    started = time.time()
    reused = 0

    def cached(index):
        if args.model == "petr":
            return None
        info = dataset.get_data_info(index)
        camera = next(iter(info["images"]))
        token = info["images"][camera]["sample_data_token"]
        folder = ROOT / "outputs/s4_raw" / args.model if camera == "CAM_FRONT" else ROOT / "outputs/s4_literature/pgd_raw" / camera
        if args.model == "fcos3d" and camera != "CAM_FRONT":
            return None
        path = folder / f"{token}.json"
        if not path.exists():
            return None
        raw = json.loads(path.read_text())
        assert raw["provenance"]["weights_sha256"] == weights_sha
        assert tuple(raw["classes"]) == tuple(dataset.metainfo["classes"])
        assert raw["sample_token"] == info["token"] and raw["camera_sample_data_token"] == token
        assert camera in CAMERAS and "attr_labels" in raw
        sample = Det3DDataSample()
        sample.set_metainfo({"sample_idx": index})
        sample.pred_instances = InstanceData()
        sample.pred_instances_3d = InstanceData(
            bboxes_3d=CameraInstance3DBoxes(torch.tensor(raw["boxes_camera_bottom"], dtype=torch.float32).reshape(-1, 9), box_dim=9),
            scores_3d=torch.tensor(raw["scores"], dtype=torch.float32),
            labels_3d=torch.tensor(raw["labels"], dtype=torch.long),
            attr_labels=torch.tensor(raw["attr_labels"], dtype=torch.long))
        return sample

    # Old outputs used the same official inference API/test_step. A fresh stock
    # dataset/test-step smoke must agree before reusing them to meet R1's budget.
    equivalence = R / args.model / "smoke/cache_equivalence.json"
    allow_reuse = not args.smoke and equivalence.exists() and json.loads(equivalence.read_text())["accepted"]
    for start in starts:
        target = destination / f"block_{start:06d}.pt"
        if target.exists():
            if not args.smoke or len(torch.load(target, map_location="cpu", weights_only=False)) == smoke_count:
                continue
            target.replace(target.with_suffix(".prior_single_image.pt"))
        end = min(start + (smoke_count if args.smoke else block_size), total)
        saved = {i: cached(i) for i in range(start, end)} if allow_reuse else {}
        missing = [i for i in range(start, end) if saved.get(i) is None]
        loader = DataLoader(Subset(dataset, missing), batch_size=1,
                            num_workers=0 if args.smoke else 2,
                            collate_fn=runner.test_dataloader.collate_fn,
                            pin_memory=False, persistent_workers=False)
        predictions = []
        with torch.inference_mode():
            for data in loader:
                result = runner.model.test_step(data)
                for sample in result:
                    pred = sample.pred_instances_3d
                    assert torch.isfinite(pred.bboxes_3d.tensor).all()
                    assert torch.isfinite(pred.scores_3d).all()
                    predictions.append(sample.to("cpu"))
        assert len(predictions) == len(missing)
        for i, sample in zip(missing, predictions):
            saved[i] = sample
        reused += end - start - len(missing)
        predictions = [saved[i] for i in range(start, end)]
        if args.smoke and args.model != "petr":
            previous = cached(start)
            assert previous is not None
            before, after = previous.pred_instances_3d, predictions[0].pred_instances_3d
            same_shape = before.bboxes_3d.tensor.shape == after.bboxes_3d.tensor.shape
            error = float(torch.max(torch.abs(before.bboxes_3d.tensor - after.bboxes_3d.tensor))) if len(before) and same_shape else None
            score_error = float(torch.max(torch.abs(before.scores_3d - after.scores_3d))) if len(before) and same_shape else None
            accepted = (same_shape and torch.equal(before.labels_3d, after.labels_3d)
                        and torch.equal(before.attr_labels, after.attr_labels)
                        and error is not None and error <= 1e-5 and score_error <= 1e-6)
            atomic_json(destination / "cache_equivalence.json", {"sample_idx": start, "max_box_difference": error,
                        "max_score_difference": score_error, "weights_sha256": weights_sha, "accepted": accepted})
        temporary = target.with_suffix(".tmp")
        torch.save(predictions, temporary)
        temporary.replace(target)
        status(f"R {args.model}: cached standard-test predictions {end}/{total}.")
    record = {**provenance(), "model": args.model, "smoke": args.smoke, "weights_sha256": weights_sha,
              "config": str(REPO / spec["config"]), "resolved_config_sha256": sha256(destination / "resolved_config.py"),
              "pipeline": original_pipeline, "test_cfg": original_test_cfg, "expected_test_items": total,
              "training_split_evidence": train_annotations,
              "randomness": dict(cfg.randomness),
              "dependencies": {x: importlib.metadata.version(x) for x in ("torch", "mmcv", "mmdet", "mmdet3d", "numpy", "nuscenes-devkit")},
              "reused_same_api_predictions_this_invocation": reused,
              "seconds_this_invocation": time.time() - started, "peak_torch_reserved_bytes": torch.cuda.max_memory_reserved(),
              "upstream_revision": "fe25f7a51d36e3702f961e198894580d83c4387b", "command": sys.argv,
              "device": str(torch.cuda.get_device_properties(0)), "precision": "released FP32 test path"}
    atomic_json(destination / "test_manifest.json", record)
    evaluator = runner.test_evaluator
    evaluator.dataset_meta = dataset.metainfo
    for start in starts:
        samples = torch.load(destination / f"block_{start:06d}.pt", map_location="cpu", weights_only=False)
        evaluator.process(data_samples=[sample.to_dict() for sample in samples], data_batch={})
    evaluator.evaluate(size=smoke_count if args.smoke else total)
    candidates = list((destination / "formatted").rglob("results_nusc.json"))
    assert len(candidates) == 1, candidates
    results = json.loads(candidates[0].read_text())
    tokens = json.loads((R / "val_tokens.json").read_text())
    expected_tokens = {tokens[0]} if args.smoke else set(tokens)
    assert set(results["results"]) == expected_tokens and len(tokens) == 6019
    assert all(len(value) <= 500 for value in results["results"].values())
    atomic_json(destination / "formatted_result.json", {"path": str(candidates[0]), "sha256": sha256(candidates[0])})


if __name__ == "__main__":
    main()
