"""Extract published validation metrics without copying training progress logs.

Usage: .venv/bin/python setup/s4-literature.py --sources /.../runs/s4/sources
  --weights /.../weights/mono3d --output /.../runs/s4/literature.json
"""
import argparse
import hashlib
import json
from pathlib import Path

BASES = {
    "fcos3d": "https://download.openmmlab.com/mmdetection3d/v0.1.0_models/fcos3d/"
    "fcos3d_r101_caffe_fpn_gn-head_dcn_2x8_1x_nus-mono3d_finetune/"
    "fcos3d_r101_caffe_fpn_gn-head_dcn_2x8_1x_nus-mono3d_finetune_20210717_095645",
    "pgd": "https://download.openmmlab.com/mmdetection3d/v1.0.0_models/pgd/"
    "pgd_r101_caffe_fpn_gn-head_2x16_2x_nus-mono3d_finetune/"
    "pgd_r101_caffe_fpn_gn-head_2x16_2x_nus-mono3d_finetune_20211114_162135",
}
PREFIXES = {"fcos3d": "8d806dc2", "pgd": "5ec7c1cd"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, required=True)
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    results = {}
    for model, base in BASES.items():
        path = args.sources / f"{model}.log.json"
        if not path.exists():
            import urllib.request
            with urllib.request.urlopen(base + ".log.json", timeout=60) as response:
                path.write_bytes(response.read())
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        val = [row for row in rows if row.get("mode") == "val"][-1]
        metrics = {k: v for k, v in val.items() if k.startswith("img_bbox_NuScenes/")}
        digest = hashlib.sha256()
        with (args.weights / f"{model}.pth").open("rb") as stream:
            for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
                digest.update(block)
        checksum = digest.hexdigest()
        assert checksum.startswith(PREFIXES[model]), checksum
        results[model] = {"model_zoo": f"https://github.com/open-mmlab/mmdetection3d/blob/v1.4.0/configs/{model}/README.md",
                              "log_source": base + ".log.json", "checkpoint_source": base + "-" + PREFIXES[model] + ".pth",
                              "checkpoint_path": str(args.weights / f"{model}.pth"), "sha256": checksum,
                              "val_epoch": val["epoch"], "metrics": metrics}
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    for model, value in results.items():
        print(model, value["sha256"], {k: v for k, v in value["metrics"].items()
                                     if k.endswith(("/mAP", "/NDS", "/car_trans_err", "/pedestrian_trans_err"))})


if __name__ == "__main__":
    main()
