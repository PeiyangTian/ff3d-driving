"""Q CPU-only invocation of the installed stock camera-formatter BEV NMS."""

import ast
import inspect
import json
import os
import sys
from pathlib import Path

os.environ["CUDA_VISIBLE_DEVICES"] = ""
import numpy as np
import torch
import mmcv
import mmdet3d
from mmengine.config import Config
from mmdet3d.evaluation.metrics.nuscenes_metric import NuScenesMetric
from mmdet3d.models.layers import box3d_multiclass_nms
from mmdet3d.structures import CameraInstance3DBoxes, xywhr2xyxyr
from nuscenes.eval.common.config import config_factory

P = Path("/mnt/workspace/users/tianjun/research/cs543")
R = P / "runs/s10/Q"
O = P / "root/outputs"


def installed_config():
    tree = ast.parse(inspect.getsource(NuScenesMetric))
    for method in tree.body[0].body:
        if not isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for node in ast.walk(method):
            if (
                isinstance(node, ast.Assign)
                and any(
                    isinstance(t, ast.Name) and t.id == "nms_cfg" for t in node.targets
                )
                and isinstance(node.value, ast.Call)
            ):
                try:
                    value = {
                        k.arg: ast.literal_eval(k.value) for k in node.value.keywords
                    }
                except (ValueError, TypeError):
                    continue
                if value.get("nms_thr") == 0.05 and value.get("max_per_frame") == 500:
                    return value, "NuScenesMetric." + method.name
    raise RuntimeError("Installed camera formatter NMS constants were not found")


def select(raw, native, cfg, ranges):
    n = len(raw["scores"])
    assert len(native) == n
    tensor = torch.tensor(raw["boxes_camera_bottom"], dtype=torch.float32).reshape(n, 9)
    labels = torch.tensor(raw["labels"], dtype=torch.long)
    scores = torch.tensor(raw["scores"], dtype=torch.float32)
    # The standard formatter filters each camera's gravity-centre ego range before NMS.
    keep = np.asarray(
        [
            np.linalg.norm(np.asarray(obj["center"])[:2]) <= ranges[obj["label"]]
            for obj in native
        ],
        bool,
    )
    indices = torch.arange(n, dtype=torch.long)[torch.from_numpy(keep)]
    tensor = tensor[indices]
    labels = labels[indices]
    scores = scores[indices]
    boxes = CameraInstance3DBoxes(tensor, box_dim=9)
    multiclass = torch.zeros(
        (len(indices), len(raw["classes"]) + 1), dtype=torch.float32
    )
    if len(indices):
        multiclass[torch.arange(len(indices)), labels] = scores
    output = box3d_multiclass_nms(
        boxes.tensor,
        xywhr2xyxyr(boxes.bev),
        multiclass,
        cfg.score_thr,
        cfg.max_per_frame,
        cfg,
        mlvl_dir_scores=indices,
    )
    return output[3].tolist()


def main():
    R.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(2)
    values, formatter = installed_config()
    cfg = Config(values)
    assert (
        cfg.use_rotate_nms
        and cfg.score_thr == 0.01
        and cfg.nms_thr == 0.05
        and cfg.max_per_frame == 500
    )
    # A same-class duplicate is suppressed; a different-class overlap survives on CPU.
    sample = dict(
        boxes_camera_bottom=[
            [0, 0, 10, 4, 1.5, 2, 0, 0, 0],
            [0.1, 0, 10, 4, 1.5, 2, 0, 0, 0],
            [0, 0, 10, 4, 1.5, 2, 0, 0, 0],
        ],
        labels=[0, 0, 7],
        scores=[0.9, 0.8, 0.7],
        classes=[
            "car",
            "truck",
            "trailer",
            "bus",
            "construction_vehicle",
            "bicycle",
            "motorcycle",
            "pedestrian",
            "traffic_cone",
            "barrier",
        ],
    )
    native = [
        dict(center=[10, 0, 0], label=sample["classes"][i]) for i in sample["labels"]
    ]
    ranges = config_factory("detection_cvpr_2019").class_range
    assert select(sample, native, cfg, ranges) == [0, 2]
    if "--smoke" in sys.argv:
        print(
            json.dumps(dict(CPU_control="passed", formatter=formatter, config=values))
        )
        return
    destination = R / "nms_front_indices.json"
    existing = json.loads(destination.read_text()) if destination.exists() else {}
    clips = json.loads((P / "runs/s4/val-clips.json").read_text())
    for model in ("pgd", "fcos3d"):
        selected = existing.setdefault(model, {})
        for i, clip in enumerate(clips):
            if clip["clip_id"] in selected:
                continue
            token = clip["sample_data_tokens"][clip["ref_index"]]
            raw = json.loads((O / f"s4_raw/{model}/{token}.json").read_text())
            native = json.loads(
                (
                    O / f"val/lifted/det3d/{model}/native/{clip['clip_id']}.json"
                ).read_text()
            )["objects"]
            selected[clip["clip_id"]] = select(raw, native, cfg, ranges)
            if i % 100 == 0:
                temp = destination.with_suffix(".tmp")
                temp.write_text(json.dumps(existing))
                temp.replace(destination)
        temp = destination.with_suffix(".tmp")
        temp.write_text(json.dumps(existing))
        temp.replace(destination)
    native_cfg = {}
    for model in ("pgd", "fcos3d"):
        path = O / f"s4_raw/{model}/provenance.json"
        native_cfg[model] = (
            json.loads(path.read_text()).get("test_cfg") if path.exists() else None
        )
    metadata = dict(
        formatter=formatter,
        function="mmdet3d.models.layers.box3d_multiclass_nms",
        nms_bev="installed nms_bev -> mmcv.ops.nms_rotated, CPU tensors",
        config=values,
        native_test_cfg=native_cfg,
        versions=dict(
            mmdet3d=mmdet3d.__version__, mmcv=mmcv.__version__, torch=torch.__version__
        ),
        CPU_control="same-class duplicate removed, other-class overlap retained",
        range_filter="standard class ranges before NMS, camera-time ego gravity centres",
        coordinates="retain exact original native objects by selected index; no pose/box conversion changes",
    )
    (R / "nms_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")


if __name__ == "__main__":
    main()
