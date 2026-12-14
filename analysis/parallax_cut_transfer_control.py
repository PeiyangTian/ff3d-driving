"""Mini-only numerical/operational control for CUT3R's optional compact CPU transfer.

Uses one identical paired clip, every frame variant, the unchanged official model forward and FP32.
No scientific result or model/threshold fit. Run only with <=15 GB combined S12 GPU headroom.
Usage: python analysis/parallax_cut_transfer_control.py <result.json>
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "geometry"), str(ROOT / "datasets")]
from nuscenes_io import OUT, frame
from nuscenes_io import ROOT as DATA_ROOT
from recon_frames import CUT3RRunner, input_order


def main():
    assert os.environ.get("FF3D_NUSC_VERSION") == "v1.0-mini", "mini control only"
    variants = ["n1", "n2", "n4", "n8", "s2", "s4", "shuf"]
    records = {v: json.loads((Path(OUT) / f"s12/clips_{v}.json").read_text())[0] for v in variants}
    cid = records["n8"]["clip_id"]
    assert all(r["clip_id"] == cid for r in records.values())
    torch.manual_seed(543)
    torch.cuda.set_per_process_memory_fraction(4.5e9 / torch.cuda.get_device_properties(0).total_memory)
    runner = CUT3RRunner("cuda")
    tokens = list(dict.fromkeys(r["sample_data_tokens"][i] for r in records.values() for i in r["frames_used"]))
    views = runner.load([frame(t)["path"] for t in tokens])
    result = {"type": "mini smoke/control only", "clip_id": cid, "seed": 543, "allocator_cap_decimal_GB": 4.5,
              "forward_unchanged": True, "precision": "official inference FP32", "variants": {}}
    for v, record in records.items():
        sel = [tokens.index(record["sample_data_tokens"][i]) for i in input_order(record, False)]
        outputs = []
        seconds = []
        peaks = []
        for mode in ["0", "1"]:
            os.environ["FF3D_CUT3R_COMPACT_CPU"] = mode
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
            start = time.monotonic()
            arrays, poses = runner.run(views, sel)
            torch.cuda.synchronize()
            seconds.append(time.monotonic() - start)
            peaks.append(torch.cuda.max_memory_allocated() / 2 ** 20)
            outputs.append((arrays, poses))
        differences = {k: float(np.max(np.abs(outputs[0][0][k] - outputs[1][0][k]))) for k in ["depth", "conf"]}
        differences["poses"] = float(np.max(np.abs(outputs[0][1] - outputs[1][1])))
        assert all(value == 0 for value in differences.values()), (v, differences)
        if v == "n8":
            with np.load(Path(OUT) / f"recon/cut3r/{cid}.npz") as base:
                differences["standard_depth"] = float(np.max(np.abs(base["depth"] - outputs[1][0]["depth"])))
                assert differences["standard_depth"] == 0
        result["variants"][v] = {"max_absolute_differences": differences, "stock_then_compact_seconds": seconds,
                                 "stock_then_compact_peak_allocated_MiB": peaks}
        print(v, result["variants"][v], flush=True)
    result["wrapper_sha256"] = hashlib.sha256((ROOT / "geometry/recon_frames.py").read_bytes()).hexdigest()
    result["git_revision"] = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    result["git_status"] = subprocess.check_output(["git", "status", "--porcelain"], text=True)
    checkpoint = Path(DATA_ROOT) / "weights/cut3r_512_dpt_4_64.pth"
    digest = hashlib.sha256()
    with checkpoint.open("rb") as source:
        for chunk in iter(lambda: source.read(16 * 1024 ** 2), b""):
            digest.update(chunk)
    result["checkpoint"] = str(checkpoint)
    result["checkpoint_sha256"] = digest.hexdigest()
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
