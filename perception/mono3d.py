"""Run the official MMDetection3D mono3D API, keeping all post-NMS detections.

Usage: CUDA_VISIBLE_DEVICES=1 .venv/bin/python perception/mono3d.py --model fcos3d
  --repo /.../mmdetection3d-s4 --weights /.../fcos3d.pth --data-root /.../nuscenes/full
  --version v1.0-trainval --split val --output /.../outputs/s4_raw/fcos3d
Missing sensor files are counted, not treated as empty predictions. Re-run to fill them in.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from det3d import atomic_json

CONFIGS = {
    "fcos3d": "fcos3d/fcos3d_r101-caffe-dcn_fpn_head-gn_8xb2-1x_nus-mono3d_finetune.py",
    "pgd": "pgd/pgd_r101-caffe_fpn_head-gn_16xb2-2x_nus-mono3d_finetune.py",
}
CHECKPOINT_PREFIXES = {"fcos3d": "8d806dc2", "pgd": "5ec7c1cd"}


def git(*args):
    return subprocess.check_output(["git", "-C", str(CODE), *args], text=True).strip()


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def complete_image(path):
    """A tar extraction may expose the filename before its JPEG payload is complete."""
    try:
        stat = path.stat()
        if stat.st_size < 4 or time.time() - stat.st_mtime < 2:
            return False
        with path.open("rb") as stream:
            stream.seek(-2, 2)
            return stream.read() == b"\xff\xd9"
    except OSError:
        return False


def main():
    process_started = time.time()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True, choices=CONFIGS)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--version", default="v1.0-trainval")
    parser.add_argument("--split", default="val", choices=("val", "mini_val"))
    parser.add_argument("--camera", default="CAM_FRONT", choices=("CAM_FRONT", "CAM_FRONT_RIGHT", "CAM_BACK_RIGHT",
                                                                 "CAM_BACK", "CAM_BACK_LEFT", "CAM_FRONT_LEFT"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--memory-gb", type=float, default=18.0, help="Torch allocator cap, leaving context headroom")
    args = parser.parse_args()
    os.environ.setdefault("WANDB_MODE", "disabled")
    import mmdet3d
    import torch
    from mmdet3d.apis import inference_mono_3d_detector, init_model
    from nuscenes.nuscenes import NuScenes
    from nuscenes.utils.splits import create_splits_scenes
    from pyquaternion import Quaternion

    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    torch.set_num_threads(4)
    torch.cuda.set_per_process_memory_fraction(args.memory_gb * 1e9 / torch.cuda.get_device_properties(0).total_memory)
    args.output.mkdir(parents=True, exist_ok=True)
    config = args.repo / "configs" / CONFIGS[args.model]
    assert Path(mmdet3d.__file__).resolve().parents[1] == args.repo.resolve(), mmdet3d.__file__
    checkpoint_sha256 = sha256(args.weights)
    assert checkpoint_sha256.startswith(CHECKPOINT_PREFIXES[args.model]), checkpoint_sha256
    model = init_model(str(config), str(args.weights), device="cuda:0")
    assert not model.training
    classes = list(model.dataset_meta["classes"])
    provenance = {"command": sys.argv, "revision": git("rev-parse", "HEAD"), "dirty": git("status", "--porcelain"),
                      "started_unix": process_started,
                      "seed": args.seed, "precision": "fp32", "eval_mode": True, "weights": str(args.weights),
                      "weights_sha256": checkpoint_sha256, "config": str(config),
                      "config_sha256": hashlib.sha256(model.cfg.pretty_text.encode()).hexdigest(),
                      "dependencies": {p: importlib.metadata.version(p) for p in
                                    ("torch", "torchvision", "mmcv", "mmengine", "mmdet", "mmdet3d", "numpy")},
                      "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
                      "device": str(torch.cuda.get_device_properties(0)),
                      "test_cfg": dict(model.cfg.model.test_cfg), "image_loader": "official BGR pipeline",
                      "data_preprocessor": dict(model.cfg.model.data_preprocessor),
                      "mmdet3d_module": mmdet3d.__file__,
                      "upstream_revision": (args.repo / ".ff3d-revision").read_text().strip()
                      if (args.repo / ".ff3d-revision").exists() else None,
                      "torch_backends": {"cudnn_allow_tf32": torch.backends.cudnn.allow_tf32,
                                         "matmul_allow_tf32": torch.backends.cuda.matmul.allow_tf32,
                                         "cudnn_benchmark": torch.backends.cudnn.benchmark,
                                         "cudnn_deterministic": torch.backends.cudnn.deterministic},
                      "input_resize": "official config; calibrated original intrinsics; model rescale=True"}
    atomic_json(args.output / "provenance.json", provenance)
    (args.output / "resolved-config.py").write_text(model.cfg.pretty_text)
    nusc = NuScenes(args.version, dataroot=str(args.data_root), verbose=False)
    scenes = {s["token"] for s in nusc.scene if s["name"] in create_splits_scenes()[args.split]}
    samples = [s for s in nusc.sample if s["scene_token"] in scenes]
    counts = {"total": len(samples), "existing": 0, "missing": 0, "inferred": 0}
    started = time.time()
    with tempfile.TemporaryDirectory(prefix="s4-infer-", dir=args.output) as temporary:
        info = Path(temporary) / "camera.json"
        for sample in samples:
            token = sample["data"][args.camera]
            target = args.output / f"{token}.json"
            if target.exists():
                counts["existing"] += 1
                continue
            sd = nusc.get("sample_data", token)
            image = args.data_root / sd["filename"]
            if not complete_image(image):
                counts["missing"] += 1
                continue
            cs = nusc.get("calibrated_sensor", sd["calibrated_sensor_token"])
            calibration = np.eye(4)
            calibration[:3, :3] = Quaternion(cs["rotation"]).rotation_matrix
            calibration[:3, 3] = cs["translation"]
            info.write_text(json.dumps({"data_list": [{"images": {args.camera: {
                "cam2img": cs["camera_intrinsic"], "img_path": str(image)}}}]}))
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
            tick = time.time()
            with torch.inference_mode():
                result = inference_mono_3d_detector(model, str(image), str(info), cam_type=args.camera)
            torch.cuda.synchronize()
            seconds = time.time() - tick
            pred = result.pred_instances_3d.to("cpu")
            assert result.metainfo["ori_shape"][:2] == (sd["height"], sd["width"])
            raw = {"model": args.model, "camera": args.camera, "camera_sample_data_token": token, "sample_token": sample["token"],
                       "timestamp": sd["timestamp"], "classes": classes, "image": str(image),
                       "K": cs["camera_intrinsic"], "T_ego_sensor": calibration.tolist(),
                       "boxes_camera_bottom": pred.bboxes_3d.tensor.numpy().tolist(),
                       "labels": pred.labels_3d.numpy().tolist(), "scores": pred.scores_3d.numpy().tolist(),
                       "seconds": seconds, "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
                       "peak_reserved_bytes": torch.cuda.max_memory_reserved(),
                       "image_mapping": {k: np.asarray(result.metainfo[k]).tolist() for k in
                                      ("ori_shape", "img_shape", "pad_shape", "batch_input_shape", "scale_factor",
                                       "cam2img", "flip", "flip_direction") if k in result.metainfo},
                       "provenance": {"revision": provenance["revision"], "dirty": provenance["dirty"],
                                       "weights_sha256": provenance["weights_sha256"], "seed": args.seed}}
            if "attr_labels" in pred:
                raw["attr_labels"] = pred.attr_labels.numpy().tolist()
            atomic_json(target, raw)
            counts["inferred"] += 1
            print(json.dumps(dict(token=token, boxes=len(raw["scores"]), seconds=seconds,
                                  peak_bytes=raw["peak_reserved_bytes"], **counts)), flush=True)
            if args.limit and counts["inferred"] >= args.limit:
                break
    counts["wall_seconds"] = time.time() - started
    counts["process_wall_seconds"] = time.time() - process_started
    atomic_json(args.output / "coverage.json", counts)
    print(json.dumps(counts), flush=True)


if __name__ == "__main__":
    main()
