"""Run unchanged oracle-mask or UniDepth adapters in a bounded S10-owned output set.

Usage: .venv-unidepth/bin/python training/lift_head_gpu.py depth --project /.../cs543 --clips batch.json --gpu 0
The allocator is capped at 12 decimal GB, leaving context headroom within the authorized 15 GB share.
"""
import argparse
import hashlib
import json
import os
import runpy
import subprocess
import sys
import time
import zipfile
from datetime import datetime
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("stage", choices=("depth", "masks"))
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--clips", type=Path, required=True)
    ap.add_argument("--gpu", type=int, required=True)
    ap.add_argument("--set", default="s10_extra_train")
    ap.add_argument("--record", type=Path, required=True)
    ap.add_argument("--memory-gb", type=float, default=12)
    args = ap.parse_args()
    assert args.set.startswith("s10_") and 0 < args.memory_gb <= 12
    p, code = args.project, Path(__file__).resolve().parents[1]
    os.environ.update(CUDA_DEVICE_ORDER="PCI_BUS_ID", CUDA_VISIBLE_DEVICES=str(args.gpu),
        FF3D_ROOT=str(p / "root"), FF3D_NUSC_VERSION="v1.0-trainval",
        FF3D_DATAROOT=str(p.parent / "shared/data/nuscenes/full"), FF3D_OUTPUT_SET=args.set,
        FF3D_CLIPS=str(args.clips), FF3D_SEED="0", PYTHONHASHSEED="0", OMP_NUM_THREADS="1",
        OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", WANDB_MODE="disabled", WANDB_DISABLED="true",
        DO_NOT_TRACK="1", HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
        TORCH_HOME=str(p / "runs/s10/extended/torch_cache"))
    for k in ("FF3D_SHARDS", "FF3D_SHARD", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        os.environ.pop(k, None)
    sys.path[:0] = [str(p / "root/repos/s5_unidepth"), str(p / "root/repos/sam2"), str(code / "geometry")]
    import torch
    assert torch.cuda.is_available()
    torch.cuda.set_per_process_memory_fraction(args.memory_gb * 1e9 / torch.cuda.get_device_properties(0).total_memory)
    torch.manual_seed(0)
    torch.set_num_threads(2)
    before = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.used,memory.free", "--format=csv"], text=True)
    # Lossless ZIP level 1 changes only I/O cost, not any mask/depth array or inference setting.
    original_init = zipfile.ZipFile.__init__

    def fast_zip(self, file, mode="r", compression=0, allowZip64=True, compresslevel=None, **kwargs):
        if mode == "w" and compression == zipfile.ZIP_DEFLATED and compresslevel is None:
            compresslevel = 1
        original_init(self, file, mode, compression, allowZip64, compresslevel=compresslevel, **kwargs)

    zipfile.ZipFile.__init__ = fast_zip
    if args.stage == "depth":
        script = code / "geometry/recon_unidepth_v2.py"
        weights = p / "root/weights/s5_unidepth_v2/pytorch_model.bin"
        files = list((p / "root/weights/s5_unidepth_v2").glob("*.safetensors"))
        if files:
            weights = files[0]
        expected = "ba73d3de735302ccc64a50f1e557122050c4b1893e6060b28dba05d6af3e67c6"
        sys.argv = [str(script), str(args.clips), "--weights", str(p / "root/weights/s5_unidepth_v2"),
                    "--repo", str(p / "root/repos/s5_unidepth"), "--memory-gb", str(args.memory_gb)]
    else:
        script = code / "perception/export_masks.py"
        weights = p / "root/weights/sam2.1_hiera_large.pt"
        expected = "2647878d5dfa5098f2f8649825738a9345572bae2d4350a2468587ece47dd318"
        sys.argv = [str(script), "oracle_gt", str(args.clips)]
    digest = hashlib.sha256()
    with weights.open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            digest.update(chunk)
    if expected:
        assert digest.hexdigest() == expected, "checkpoint mismatch"
    args.record.parent.mkdir(parents=True, exist_ok=True)
    record = {"start": datetime.now().astimezone().isoformat(), "stage": args.stage, "set": args.set,
              "clips": str(args.clips), "clips_sha256": hashlib.sha256(args.clips.read_bytes()).hexdigest(),
              "gpu": args.gpu, "allocator_gb": args.memory_gb, "share_gb": 15, "seed": 0,
              "weights": str(weights), "weights_sha256": digest.hexdigest(), "argv": sys.argv,
              "python": sys.executable, "torch": torch.__version__, "zip_compression_level": 1,
              "gpu_before": before, "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(), "success": False}
    start = time.monotonic()
    try:
        runpy.run_path(str(script), run_name="__main__")
        record["success"] = True
    finally:
        record.update(seconds=time.monotonic() - start, end=datetime.now().astimezone().isoformat(),
                      max_allocated_gb=torch.cuda.max_memory_allocated() / 1e9,
                      max_reserved_gb=torch.cuda.max_memory_reserved() / 1e9)
        record["adapter_execution_hours"] = record["seconds"] / 3600
        args.record.write_text(json.dumps(record, indent=1) + "\n")


if __name__ == "__main__":
    main()
