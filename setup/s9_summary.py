"""Package measured E4 outputs for review, without selecting variants or drawing conclusions.

Usage: python setup/s9_summary.py --run-dir /P/runs/s9/mini --out docs/results/s9/mini
Run only after coordinator COMPLETE. Copies compact tables/figures and 2-3 examples, not caches.
Also writes an auditable control/memory/time summary. Mini remains explicitly smoke only.
"""
import argparse
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from s9_reporting import SCALE_TIERS, TIER_NOTE, coverage_info, coverage_text
from s9_utils import json_write


def cell(row):
    if row is None or not row["n"]:
        return "NA (n=0)"
    return (f"{row['delta']:+.8g} [{row['ci'][0]:+.8g}, {row['ci'][1]:+.8g}]; "
            f"n={row['n']}, scenes={row.get('scenes_with_data', row['scenes'])}/{row['scenes']} clusters")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    run, output = Path(args.run_dir), Path(args.out)
    if not (run / "COMPLETE").exists():
        ap.error("Coordinator has not completed")
    output.mkdir(parents=True, exist_ok=True)
    for filename in ("natural_zero_controls.json", "projection_visual_audit.json", "early_zero_control.json", "gpu_memory_observation.json"):
        if (run / filename).is_file():
            shutil.copy2(run / filename, output / filename)
    if (run / "review_boards/index.json").is_file():
        shutil.copy2(run / "review_boards/index.json", output / "review_board_index.json")
    manifest = json.loads((run / "manifest.json").read_text())
    smoke = manifest["config"]["arguments"]["set"] == "mini"
    out = Path(os.environ["FF3D_ROOT"]) / "outputs"
    if not smoke:
        out /= "val"
    clips = json.loads((run / "clips.json").read_text())
    coverage = manifest["config"].get("coverage") or coverage_info(clips, {"set": "mini smoke" if smoke else "val"})
    controls = {}
    if smoke:
        for model in ("vggt", "cut3r"):
            arrays = []
            for clip in clips:
                path = out / "recon" / f"{model}_s9_zero_memory_all_mean" / (clip["clip_id"] + ".npz")
                with np.load(path) as data:
                    control = json.loads(str(data["control"]))
                arrays.extend(control.values())
            controls[model] = {"clips": len(clips), "arrays": len(arrays),
                               "all_exact": all(a["exact"] for a in arrays),
                               "all_close": all(a["close"] for a in arrays),
                               "max_abs": max(a["max_abs"] for a in arrays)}
    records = [json.loads(p.read_text()) for p in run.glob("*.json")
               if p.name.startswith(("vggt_s9_", "cut3r_s9_"))]
    gpu_seconds = sum(r.get("seconds", 0) for r in records if r.get("gpu") is not None)
    device_seconds = 0.
    for gpu in {r["gpu"] for r in records if r.get("gpu") is not None}:
        intervals = sorted((datetime.fromisoformat(r["start"]).timestamp(), datetime.fromisoformat(r["end"]).timestamp())
                           for r in records if r.get("gpu") == gpu and "end" in r)
        end = -float("inf")
        for start, stop in intervals:
            device_seconds += max(0., stop-max(start, end))
            end = max(end, stop)
    measured = {"control": controls, "gpu_process_wall_seconds": gpu_seconds,
                "gpu_process_wall_hours": gpu_seconds/3600, "gpu_device_wall_hours": device_seconds/3600,
                "variant_peak_allocated_mib": {},
                "clip_list": clips, "coverage": coverage, "variant_coverage": {}, "run_manifest": manifest, "gpu_records": records}
    md = ["# E4 mini smoke hand-back" if smoke else "# E4 validation paired measurements", "",
          "Mini smoke only; these are pipeline checks, not scientific results." if smoke else
          "Validation measurements; fixed variants, no selection or tuning on validation.", "",
          ("Differences below are masked minus unmasked. 95% scene bootstrap (1000, seed 0). "
          "Diagnostics are macro clip means; full split cells and baseline/masked levels are in the per-variant tables."), "",
          coverage_text(coverage), "", TIER_NOTE, "",
          "| variant | declared cohort | rotation delta (deg), odometry upper bound | ATE delta (m), odometry upper bound | static AbsRel delta, LiDAR | ego within10 delta, odometry upper bound (LiDAR ref) | ground within10 delta, LiDAR-free (LiDAR ref) |",
          "|---|---|---|---|---|---|---|"]
    for folder in sorted((run / "tables").iterdir()):
        variant_config = json.loads((folder / "manifest.json").read_text())["config"]
        variant_clips = variant_config["clips"]
        variant_coverage = variant_config.get("coverage") or coverage_info(variant_clips, coverage)
        measured["variant_coverage"][folder.name] = variant_coverage
        rows = json.loads((folder / "summary.json").read_text())
        lookup = {(r["split"], r["metric"]): r for r in rows}
        selected = [lookup.get(("all", k)) for k in ("rotation_deg", "ate_m", "depth_abs_rel_0_80",
                                                       "ego_motion_within10", "ground_plane_within10")]
        md.append("| " + folder.name + " | " + coverage_text(variant_coverage) + " | " + " | ".join(cell(r) for r in selected) + " |")
        destination = output / folder.name
        destination.mkdir(exist_ok=True)
        for filename in ("table.md", "breakdowns.md", "summary.json", "splits.csv", "clips.csv", "changes.png", "manifest.json", "extremes.json", "extremes_counts.json"):
            shutil.copy2(folder / filename, destination / filename)
        examples = run / "examples" / folder.name
        for path in examples.glob("example_*.png"):
            shutil.copy2(path, destination / path.name)
        peak = []
        for clip in variant_clips:
            with np.load(out / "recon" / folder.name / (clip["clip_id"] + ".npz")) as data:
                peak.append(float(data["vram_mb"]))
        measured["variant_peak_allocated_mib"][folder.name] = max(peak)
    md += ["", "| context variant / scale / class / motion | scale tier | R@2 delta (fraction) | median error delta (m) |", "|---|---|---|---|"]
    for folder in sorted((run / "tables").iterdir()):
        if "_ctx_" not in folder.name:
            continue
        rows = json.loads((folder / "summary.json").read_text())
        lookup = {(r["split"], r["metric"]): r for r in rows}
        for scale in ("lidar", "ego_motion", "ground_plane"):
            for label in ("car", "pedestrian"):
                for motion in ("all", "static", "moving"):
                    split = f"all/{label}/{motion}/{scale}"
                    md.append(f"| {folder.name}/{scale}/{label}/{motion} | {SCALE_TIERS[scale]} | " +
                              cell(lookup.get((split, "recall2"))) + " | " + cell(lookup.get((split, "err"))) + " |")
    if controls:
        md += ["", "Zero-area controls compare native depth/conf/intrinsics (where present)/poses; timing/memory excluded. Scale tier is not applicable to this plumbing control.",
               "", "| model | clips | arrays | exact | close | maximum absolute difference |", "|---|---|---|---|---|---|"]
        for model, r in controls.items():
            md.append(f"| {model} | {r['clips']} | {r['arrays']} | {r['all_exact']} | {r['all_close']} | {r['max_abs']} |")
    if (run / "natural_zero_controls.json").is_file():
        natural = json.loads((run / "natural_zero_controls.json").read_text())
        measured["natural_zero_controls"] = natural
        md += ["", "Naturally zero effective input areas provide an additional native-array control without extra inference.",
               "This is deterministic equality checking; confidence intervals and metric scale tiers do not apply. Weight identities and source revisions are in natural_zero_controls.json.", "",
               "| variant | declared clips/scenes | zero-input clips/scenes | arrays | exact | close | max absolute difference |",
               "|---|---|---|---|---|---|---|"]
        for name, value in natural["variants"].items():
            md.append(f"| {name} | {value['declared_clips']}/{value['declared_scenes']} | " +
                      f"{value['zero_input_clips']}/{value['zero_input_scenes']} | {value['arrays']} | " +
                      f"{value['all_exact']} | {value['all_close']} | {value['max_abs']} |")
    md += ["", f"GPU device wall time (union of worker intervals, including load/I/O): {device_seconds} seconds = {device_seconds/3600} GPU-hours.",
           f"GPU process wall time: {gpu_seconds} seconds = {gpu_seconds/3600} process-hours (concurrent workers counted separately).",
           "This sum covers command records in this run directory; any failed/replaced GPU attempts must be added separately.",
           "", f"Code revision: `{manifest['git_revision']}`; dirty={manifest['dirty']}; seed={manifest['seed']}.",
           "Full provenance, commands, masks, galleries and execution logs remain in the server run record."]
    (output / "README.md").write_text("\n".join(md) + "\n")
    json_write(output / "measurements.json", measured)
    shutil.copy2(run / "clips.json", output / "clips.json")
    shutil.copy2(output / "README.md", run / "HANDBACK.md")
    print(output / "README.md")


if __name__ == "__main__":
    main()
