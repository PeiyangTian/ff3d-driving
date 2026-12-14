"""Audit naturally zero-area val inputs against the unmasked native caches, without new inference.

Usage: python setup/s9_zero_control.py --run-dir /P/runs/s9/val/phase_...
For ctx masking only the seven context-frame shares matter. Exact-zero inputs are selected solely
from saved input-mask shares, never accuracy; all arrays use recon_masked.compare's existing tolerances.
Requires completed paired tables so every variant's declared cohort is immutable and explicit.
"""
import argparse
import json
import os
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from recon_masked import compare
from s9_utils import json_write, metadata


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    args = ap.parse_args()
    run = Path(args.run_dir)
    if not (run / "COMPLETE").exists():
        ap.error("Wait for the completed paired phase before auditing every variant")
    manifest = json.loads((run / "manifest.json").read_text())
    label = manifest["config"]["arguments"]["set"]
    out = Path(os.environ["FF3D_ROOT"]) / "outputs"
    if label == "val":
        out /= "val"
    report = {"set": "mini smoke" if label == "mini" else label,
              "control": "effective input mask area exactly zero; no additional inference",
              "scale_tier": "not applicable (native numerical arrays)",
              "rtol": 1e-5, "atol": 1e-6, "audit_provenance": metadata(vars(args)), "variants": {}}
    for table in sorted((run / "tables").iterdir()):
        config = json.loads((table / "manifest.json").read_text())["config"]
        baseline, masked, clips = config["baseline"], config["masked"], config["clips"]
        controls, revisions, weight_records = [], {}, {}
        for clip in clips:
            path = out / "recon" / masked / (clip["clip_id"] + ".npz")
            with np.load(path) as cache:
                shares = cache["dynamic_share"]
                inference = json.loads(str(cache["metadata"]))
                revision = inference["git_revision"]
                revisions[revision] = revisions.get(revision, 0) + 1
                weights = json.dumps(inference["config"].get("weights"), sort_keys=True)
                weight_records[weights] = weight_records.get(weights, 0) + 1
                if len(shares) != len(clip["sample_data_tokens"]) or inference["frame_tokens"] != clip["sample_data_tokens"]:
                    raise ValueError("Cached input frame definition differs: " + str(path))
                effective = shares[:clip["ref_index"]] if inference["config"]["mode"] == "ctx" else shares
                if np.any(effective):
                    continue
                arrays = {key: cache[key] for key in ("depth", "conf", "K_pred", "cam_to_world") if key in cache}
            result = compare(arrays, out / "recon" / baseline / path.name)
            controls.append({"clip_id": clip["clip_id"], "scene": clip["scene"],
                             "inference_revision": inference["git_revision"], "arrays": result})
        values = [value for control in controls for value in control["arrays"].values()]
        report["variants"][masked] = {"declared_clips": len(clips), "declared_scenes": len({c["scene"] for c in clips}),
                                      "inference_revisions": revisions,
                                      "recorded_weight_identities": [{"weights": json.loads(key), "clips": value}
                                                                      for key, value in weight_records.items()],
                                      "zero_input_clips": len(controls), "zero_input_scenes": len({c["scene"] for c in controls}),
                                      "arrays": len(values), "all_exact": all(v["exact"] for v in values) if values else None,
                                      "all_close": all(v["close"] for v in values) if values else None,
                                      "max_abs": max((v["max_abs"] for v in values), default=None), "controls": controls}
    if not report["variants"]:
        raise RuntimeError("No completed variant tables found")
    json_write(run / "natural_zero_controls.json", report)
    failed = [name for name, result in report["variants"].items() if result["all_close"] is False]
    if failed:
        raise RuntimeError("Zero-input caches differ beyond the existing tolerance: " + str(failed))
    print({name: {k: v for k, v in value.items() if k != "controls"} for name, value in report["variants"].items()})


if __name__ == "__main__":
    main()
