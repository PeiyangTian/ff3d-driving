"""Shared bookkeeping for S4 item R; no model or training code."""
import datetime
import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path

P = Path("/mnt/workspace/users/tianjun/research/cs543")
R = P / "runs/s4/R"
CODE = P / "wt/s4"
ROOT = P / "root"
DATA = P.parent / "shared/data/nuscenes/full"
REPO = ROOT / "repos/mmdetection3d-s4-hopper"
PYTHON = P / "envs/mmdet3d-hopper/bin/python"
OLD_PYTHON = P / "envs/s4-sparse4d/bin/python"
CAMERAS = ("CAM_FRONT", "CAM_FRONT_RIGHT", "CAM_FRONT_LEFT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT")
HARD_STOP = datetime.datetime(2026, 12, 15, 12, tzinfo=datetime.timezone(datetime.timedelta(hours=8))).timestamp()
R1_STOP = datetime.datetime(2026, 12, 14, 20, tzinfo=datetime.timezone(datetime.timedelta(hours=8))).timestamp()
SPECS = {
    "pgd": {"year": 2021, "config": "configs/pgd/pgd_r101-caffe_fpn_head-gn_16xb2-2x_nus-mono3d_finetune.py",
            "weights": ROOT / "weights/mono3d/pgd.pth", "sha256": "5ec7c1cd12d34bb5cd9d3fd950204b561c78d0a6424a88bd8a11af324b559ff8",
            "reference": {"mAP": 0.35842, "NDS": 0.42492}, "backbone": "R101-DCN", "input_size": [1600, 900]},
    "fcos3d": {"year": 2021, "config": "configs/fcos3d/fcos3d_r101-caffe-dcn_fpn_head-gn_8xb2-1x_nus-mono3d_finetune.py",
               "weights": ROOT / "weights/mono3d/fcos3d.pth", "sha256": "8d806dc2ecae85bc8eaba1f16dccdf03459317ca6aed7984cfda33c2a2bc33a8",
               "reference": {"mAP": 0.32127, "NDS": 0.39484}, "backbone": "R101-DCN", "input_size": [1600, 900]},
    "petr": {"year": 2022, "config": "projects/PETR/configs/petr_vovnet_gridmask_p4_800x320.py",
             "weights": ROOT / "weights/s4_R/petr-e2191752.pth", "prefix": "e2191752",
             "url": "https://download.openmmlab.com/mmdetection3d/v1.1.0_models/petr/petr_vovnet_gridmask_p4_800x320-e2191752.pth",
             "reference_url": "https://download.openmmlab.com/mmdetection3d/v1.1.0_models/petr/20221222_232156.log",
             "published_source": "https://github.com/open-mmlab/mmdetection3d/blob/v1.4.0/projects/PETR/README.md",
             "reference": {"mAP": 0.383, "NDS": 0.435}, "backbone": "VoVNet-99", "input_size": [800, 320]},
    "sparse4dv3": {"year": 2023, "config": "projects/configs/sparse4dv3_temporal_r50_1x8_bs6_256x704.py",
                   "weights": ROOT / "weights/s4_R/sparse4dv3_r50.pth", "prefix": "",
                   "url": "https://github.com/HorizonRobotics/Sparse4D/releases/download/v3.0/sparse4dv3_r50.pth",
                   "reference_url": "https://github.com/HorizonRobotics/Sparse4D/releases/download/v3.0/sparse4dv3_r50.log",
                   "published_source": "https://github.com/HorizonRobotics/Sparse4D/tree/v3.0",
                   "reference": {"mAP": 0.4646, "NDS": 0.5637}, "backbone": "ResNet-50", "input_size": [704, 256]},
}


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def atomic_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, suffix=".tmp", delete=False) as f:
        json.dump(value, f, allow_nan=False, default=str)
        name = f.name
    os.replace(name, path)


def stamp():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()


def status(message):
    R.mkdir(parents=True, exist_ok=True)
    line = stamp() + " " + message
    print(line, flush=True)
    with (P / "runs/s4/STATUS.md").open("a") as f:
        f.write(line + "\n")


def provenance():
    return {"revision": subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip(),
            "dirty": subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True).strip(),
            "timestamp": stamp()}
