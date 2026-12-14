"""Unattended planner-budget finish: final reference masks and val recall only.

Usage: ff3d_set val; python perception/finish_budget.py --project $P
Writes gates/s3_det_masks_ready then gates/s3_done_1, or runs/s3/FAILED_1.
No video, tracks, extra ablations, audits or polling of running experiments.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from common import atomic_json, gpu_group, sha256


def main(project):
    run = project / "runs/s3"
    folder = run / "finish_1"
    folder.mkdir(parents=True, exist_ok=True)
    driver_revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    config_path = run / "p23/detector_config.json"
    while not config_path.exists():
        time.sleep(60)
    config = json.loads(config_path.read_text())
    revision = config["provenance"]["git_revision"]
    code = run / "p23" / ("code_" + revision[:12])
    lists = {s: run / "p23" / f"{s}_all.json" for s in ("val", "traincal")}
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    for key in ("FF3D_SHARDS", "FF3D_SHARD", "FF3D_CLIPS"):
        env.pop(key, None)

    def command(name, argv, split, gpu=False):
        worker_env = dict(env, FF3D_OUTPUT_SET=split, CUDA_VISIBLE_DEVICES="1" if gpu else "")
        for attempt in (1, 2):
            with (folder / f"{name}_{attempt}.log").open("w") as log:
                result = subprocess.run([sys.executable, str(code / "perception/detector_experiment.py"), *argv],
                                        cwd=code, env=worker_env, stdout=log, stderr=subprocess.STDOUT)
            if result.returncode == 0:
                return
        raise RuntimeError(f"{name} failed twice; see {folder}/{name}_2.log")

    counts = {}
    for split, path in lists.items():
        clips = json.loads(path.read_text())
        masks = project / "root/outputs" / split / "masks/gdino2_sam2"
        if any(not (masks / f"{c['clip_id']}.npz").exists() for c in clips):
            with gpu_group(project):
                command(f"{split}_masks", ["masks", "--clips", str(path), "--config", str(config_path),
                                           "--mode", "zoom", "--source", "gdino2_sam2", "--memory-gb", "7"], split, True)
        if any(not (masks / f"{c['clip_id']}.npz").exists() for c in clips):
            raise RuntimeError(f"{split} reference mask inputs remain missing after the fill step")
        counts[split] = {"clips": len(clips), "scenes": len({c['scene'] for c in clips}),
                         "mask_directory": str(masks), "clip_list": str(path), "clip_sha256": sha256(path)}
    gate = dict(source="gdino2_sam2", sets=counts, detector_config_sha256=sha256(config_path))
    atomic_json(project / "gates/s3_det_masks_ready", gate)
    command("val_recall", ["report", "--clips", str(lists["val"]), "--sources", "gdino2_sam2",
                            "--out", str(folder / "recall")], "val")
    report = json.loads((folder / "recall/results.json").read_text())
    rows = [r for r in report["results"]["gdino2_sam2"]["recall"]
            if r["group"] == "overall" or r["group"].startswith(("range_", "visibility_"))]
    def cell(r):
        return "NA" if r["value"] is None else f"{100*r['value']:.3f} [{100*r['ci95'][0]:.3f}, {100*r['ci95'][1]:.3f}]"
    md = ["# Final frozen detector: validation recall", "", "2,887 clips / 150 official val scenes; Grounding DINO + SAM2 reference masks.",
          "Same-class score-ordered IoU >=0.3 matching. 95% scene-bootstrap intervals: 1,000 draws, seed 543.",
          "Thresholds and wording were frozen on traincal. Car range <=50 m; pedestrian <=40 m.", "",
          "| class | group | N GT | recall % [95% CI] |", "|---|---|---:|---|"]
    md += [f"| {r['label']} | {r['group']} | {r['recall']['n']} | {cell(r['recall'])} |" for r in rows]
    md += ["", f"Inference/report source: `{revision}`. Frozen configuration SHA256: `{sha256(config_path)}`.",
           f"Val clip SHA256: `{counts['val']['clip_sha256']}`. Weights and dependencies are in final_detector_provenance.json.",
           "Planner budget steer ended remaining video/track work. Original P1 video sources and movable unions were already complete on both sets."]
    dest = Path(__file__).resolve().parent.parent / "docs/results/s3"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "final_detector_recall.md").write_text("\n".join(md) + "\n")
    atomic_json(dest / "final_detector_provenance.json", dict(gate=gate, provenance=report["provenance"],
                detector_config=config, driver_revision=driver_revision, report_rows=rows))
    handback = ["S3 finished under planner budget scope.", "Reference masks: val 2,887/150 scenes; traincal 2,898/150 scenes. Gate: s3_det_masks_ready."]
    handback += [f"Val {r['label']}: recall {cell(r['recall'])}%, N={r['recall']['n']}." for r in rows if r["group"] == "overall"]
    handback += ["Range/visibility table: docs/results/s3/final_detector_recall.md. Scene bootstrap, 1,000 draws, seed543.",
                 "Already complete: original oracle/detector P1 video masks and movable unions on val+traincal; val gate 22:33:28, both-set P1 completion 02:48:26 UTC+8.",
                 "Remaining final-detector videos/tracks stopped by budget order; no full-set track result claimed.",
                 f"Frozen config: names; source {revision[:12]}; branch s/s3. Run: {folder}. GPU share released."]
    (folder / "HANDBACK.md").write_text("\n".join(handback) + "\n")
    entry = dest / "README.md"
    entry.write_text("# S3 planner-budget finish\n\n[Final detector recall](final_detector_recall.md). Final reference masks are complete on val/traincal; `s3_det_masks_ready`.\n\nOriginal P1 video work was already complete: [val results](p1_val.md). Remaining final-detector video and tracks stopped by planner order.\n")
    (project / "gpu/s3.txt").write_text("GPU1 released; S3 planner-budget scope finished. No further S3 video, tracks or GPU jobs.\n")
    atomic_json(project / "gates/s3_done_1", dict(driver_revision=driver_revision, table=str(dest / "final_detector_recall.md"),
                handback=str(folder / "HANDBACK.md"), reference_gate=str(project / "gates/s3_det_masks_ready")))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    try:
        main(args.project)
    except Exception as error:
        (args.project / "gpu/s3.txt").write_text("GPU1 released after S3 budget-driver failure; no further jobs queued.\n")
        atomic_json(args.project / "runs/s3/FAILED_1", {"error": str(error), "driver": "finish_budget.py"})
        raise
