"""Collect completed S3 facts/tables/figures; never publish partial scientific results as complete.

Usage: python perception/collect_results.py --project /mnt/workspace/users/tianjun/research/cs543
Writes docs/results/s3/summary.md and tables/figures plus the live run README. Does not commit or release
the GPU; the implementer verifies completion and does those steps explicitly.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from common import atomic_json, sha256


def read(path):
    return json.loads(Path(path).read_text())


def cell(r, percent=True):
    if r["value"] is None:
        return "NA"
    factor = 100 if percent else 1
    return f"{factor*r['value']:.3f} [{factor*r['ci95'][0]:.3f}, {factor*r['ci95'][1]:.3f}]"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True)
    args = ap.parse_args()
    project = Path(args.project)
    run = project / "runs/s3"
    p1, p23 = run / "p1", run / "p23"
    completed = [read(p1 / "complete.json"), read(p23 / "complete.json")]
    gate = read(project / "gates/s3_video_masks_ready")
    clips = read(p1 / "val_all.json")
    assert gate["clips"] == len(clips)
    assert sha256(p1 / "val_all.json") == sha256(p23 / "val_all.json")
    assert sha256(p1 / "traincal_all.json") == sha256(p23 / "traincal_all.json")
    if not (p23 / "calibration_report/results.json").exists():
        env = dict(os.environ, FF3D_OUTPUT_SET="traincal", FF3D_NUSC_VERSION="v1.0-trainval", CUDA_VISIBLE_DEVICES="")
        for key in ("FF3D_SHARDS", "FF3D_SHARD"):
            env.pop(key, None)
        subprocess.run([sys.executable, str(Path(__file__).with_name("report_calibration.py")), "--config",
                        str(p23 / "detector_config.json"), "--out", str(p23 / "calibration_report")], env=env, check=True)
    if not (p23 / "zoom_val/results.json").exists():
        env = dict(os.environ, FF3D_OUTPUT_SET="val", CUDA_VISIBLE_DEVICES="")
        for key in ("FF3D_SHARDS", "FF3D_SHARD"):
            env.pop(key, None)
        subprocess.run([sys.executable, str(Path(__file__).with_name("report_zoom.py")), "--input",
                        str(p23 / "p2_val/results.json"), "--out", str(p23 / "zoom_val")], env=env, check=True)
    dest = Path(__file__).resolve().parent.parent / "docs/results/s3"
    (dest / "tables").mkdir(parents=True, exist_ok=True)
    manifest = {"completed": completed, "gate": gate, "weights": read(run / "weights_checked.json"),
                "dependency_freeze": str(project / "envs/ff3d.freeze.txt"),
                "dependency_freeze_sha256": sha256(project / "envs/ff3d.freeze.txt"), "tables": {}}
    md = ["# S3 completed results", "", f"Val: {len(clips)} clips / {len({c['scene'] for c in clips})} scenes.",
          "Intervals are 95% scene-bootstrap intervals, 1,000 draws, seed 543. Mini smoke results are separate.",
          f"Val P1 gate: {gate['time']}. P1 completed: {completed[0]['time']}. P2/P3 completed: {completed[1]['time']}.", "",
          "## P1 masks on every frame", "", "| set | source | N reference masks | all-frame retention % [95% CI] | N earlier keyframe checks | mean box IoU [95% CI] |", "|---|---|---:|---|---:|---|"]
    for split in ("val", "traincal"):
        for source in ("oracle_gt_video", "gdino_sam2_video", "gdino2_sam2_video"):
            folder = p23 / f"p1_final_{split}" if source == "gdino2_sam2_video" else p1 / f"audit_{split}_{source}"
            data = read(folder / "summary.json")
            assert not data["failures"] and not data["missing"] and data["declared"] == data["completed"]
            ret, iou = data["all_frame_retention"], data["earlier_keyframe_mean_box_iou"]
            md.append(f"| {split} | {source} | {ret['n']} | {cell(ret)} | {iou['n']} | {cell(iou, False)} |")
            manifest["tables"][f"p1_{split}_{source}"] = {k: v for k, v in data.items() if k not in ("rows", "missing")}
            if split == "val":
                fig = dest / "figures/val" / source
                fig.mkdir(parents=True, exist_ok=True)
                for path in folder.glob("*.png"):
                    shutil.copy2(path, fig / path.name)
    two = read(p23 / "p2_val/results.json")
    md += ["", "## P2 detector recall", "", "Same-class, score-ordered one-to-one matching at 2D IoU >=0.3.", "",
           "The scored range ends at 50 m for cars and 40 m for pedestrians; the displayed 30–50 m pedestrian bin therefore covers only 30–40 m.", "",
           "| source | class | N GT | recall % [95% CI] | N detections | precision % [95% CI] |", "|---|---|---:|---|---:|---|"]
    for source, data in two["results"].items():
        for label in ("car", "pedestrian"):
            r = next(x["recall"] for x in data["recall"] if x["label"] == label and x["group"] == "overall")
            prec = data["precision"][label]
            md.append(f"| {source} | {label} | {r['n']} | {cell(r)} | {prec['n']} | {cell(prec)} |")
    ceiling = read(p23 / "ceiling_val/results.json")
    md += ["", "LiDAR-in-mask ceiling below uses the existing localization scorer and its broader ignore rule; full 0.5/1/2/4 m, precision, AP and paired tables are linked below.", "",
           "| source | class | N GT | R@4 m with centre prior, % [95% CI] |", "|---|---|---:|---|"]
    for source, data in ceiling["results"].items():
        for label in ("car", "pedestrian"):
            r = data["center_prior"][label]["4.0"]
            md.append(f"| {source} | {label} | {r['n_gt']} | {cell(r['recall'])} |")
    md += ["", "## P3 scene identities", "", "| source | class | N consecutive matched pairs | continuity % [95% CI] | switches | N links | correct-link precision % [95% CI] |", "|---|---|---:|---|---:|---:|---|"]
    for name in ("p3_val", "p3_val_oracle"):
        data = read(p23 / name / "summary.json")
        for label, r in data["by_class"].items():
            md.append(f"| {data['source']} | {label} | {r['continuity']['n']} | {cell(r['continuity'])} | {r['switches']} | {r['association_precision']['n']} | {cell(r['association_precision'])} |")
    for name, folder, stem in (("calibration_traincal", p23 / "calibration_report", "results"),
                              ("zoom_val", p23 / "zoom_val", "results"),
                              ("detector_val", p23 / "p2_val", "results"), ("ceiling_val", p23 / "ceiling_val", "results"),
                              ("tracks_val", p23 / "p3_val", "summary"), ("tracks_val_oracle", p23 / "p3_val_oracle", "summary")):
        data = read(folder / f"{stem}.json")
        provenance = data["provenance"]
        manifest["tables"][name] = provenance
        body = (folder / f"{stem}.md").read_text()
        if name == "detector_val":
            body += "\nScored ranges: car <=50 m, pedestrian <=40 m. The 30–50 m pedestrian bin includes only scored pedestrians through 40 m.\n"
        body += (f"\nCode `{provenance['git_revision']}`, dirty `{provenance['dirty']}`; seed 543.\n"
                 f"Clip list `{provenance['clip_list']}`, SHA256 `{provenance['clip_list_sha256']}`.\n"
                 f"Command: `{json.dumps(provenance['command'])}`. Weights/dependencies: [provenance.json](../provenance.json).\n")
        (dest / "tables" / f"{name}.md").write_text(body)
    for name in ("detector_config.json", "detector_config.json.trials.json", "detector_config_low.json", "track_config.json"):
        shutil.copy2(p23 / name, dest / name)
    windows = []
    for path in run.rglob("worker_*.json"):
        r = read(path)
        if r.get("gpu") == 1 and "end_epoch" in r:
            windows.append([r["start_epoch"], r["end_epoch"]])
    # These initial exploratory windows use file timestamps, not estimated GPU compute time.
    for name in ("p1_smoke", "p1_mini", "smoke_p2"):
        pid, log = run / f"{name}.pid", run / f"{name}.log"
        if pid.exists() and log.exists():
            windows.append([pid.stat().st_mtime, log.stat().st_mtime])
    for name in ("smoke_complete", "final_checks"):
        if (run / f"{name}_end.txt").exists():
            windows.append([datetime.fromisoformat((run / f"{name}_{k}.txt").read_text().strip()).timestamp() for k in ("start", "end")])
    merged = []
    for start, end in sorted(windows):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    gpu_hours = sum(b - a for a, b in merged) / 3600
    manifest["gpu_activity_windows"] = {"hours": gpu_hours, "intervals": merged,
                                           "definition": "Union of logged GPU-worker wall intervals plus recorded initial smoke windows; includes CPU/I/O during GPU jobs, excludes unmetered development probes. Not GPU kernel time."}
    md += ["", "## Audit and limits", "", f"Recorded GPU1 activity windows: {gpu_hours:.6f} h (definition and raw intervals in provenance.json). A few short development probes were not metered; this is not an exact total GPU allocation bill.",
           "D1: frozen environment lacks SAM2's optional connected-component extension; official fallback skips that postprocessing.",
           "D2: the P1 three-hour and P2 eight-hour targets were missed. Initial sensor availability and the subsequent P1-first serialized GPU queue limited progress. Use STATUS.md and the gate/completion times above as evidence of completion.",
           "D3: revised phrase-token class assignment differs from baseline free-text assembly; full/zoom uses a common frozen config. The low-score variant is separate from the F2 operating point.",
           "D4: a few short development probes were not GPU-wall-time metered; the recorded activity-window total is partial, not an exact allocation bill.",
           "D5: actual full-set camera metadata has median 100 ms frame spacing, rather than nominal 12 Hz; gaps reach 250 ms on val and 300.008 ms on traincal. The unchanged S1 lists remain consecutive and causal; no resampling was applied.",
           "The optional alternative detector was not run. Visibility is panorama-level; night/rain are scene-description flags. Track continuity is conditional on detections in both references; P2 recall records misses.",
           "Overlay figures were generated for ten clips per source. Manual visual inspection covered one initial mini clip; supplemental image-viewer transport failed. Numerical audits covered the full declared sets.",
           "Shared changes outside perception/: docs/interfaces.md additions, geometry/lift.py's one-line zero-prior fallback for unscored classes, and four oracle-source-family checks in eval/localization.py. Legacy scoring, car/pedestrian priors and baseline outputs are preserved.", "",
           "Full tables: [traincal wording trials](tables/calibration_traincal.md), [2D detector](tables/detector_val.md), [paired zoom effect](tables/zoom_val.md), [3D ceiling](tables/ceiling_val.md), [tracks](tables/tracks_val.md), [oracle identity control](tables/tracks_val_oracle.md).",
           "Run record: `/mnt/workspace/users/tianjun/research/cs543/runs/s3/`. Outputs: `$FF3D_ROOT/outputs/{val,traincal}/masks/` and `tracks/`. Branch: `s/s3`; code revisions are in provenance.json."]
    atomic_json(dest / "provenance.json", manifest)
    (dest / "summary.md").write_text("\n".join(md) + "\n")
    entry = dest / "README.md"
    if entry.exists():
        entry.write_text(entry.read_text().replace("P1 validation is complete; see [P1 results](p1_val.md). Full traincal, detector and track results are\n**pending pipeline completion**.",
                                                  "Full val/traincal processing is complete; see [completed results](summary.md)."))
    (run / "README.md").write_text((dest / "summary.md").read_text() + "\n\nLocal repository tables and figures: docs/results/s3/. See COMMANDS.md and STATUS.md.\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
