"""Produce S7 auditable tables, condition/paired scene intervals, transfer check, handback and merge request.

Runs only after selected checkpoints and all standard val stages are frozen. Reads the standard scorer's
per-object CSVs; all intervals resample scenes (1000 replicates, seed 543), with the same objects paired.
Depth monitor intervals use point-weighted AbsRel and the median of scene-median depth ratios, explicitly
separate from eval/depth.py's pooled background/mask statistics. No parameter is selected here.
"""
import csv
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / "eval"), str(W / "datasets"), str(W / "training")]
from evaluate_s7 import PY, ROOT, RUNS, P, link, stage  # noqa: E402
from nuscenes_io import nusc, scene_conditions  # noqa: E402
from scene_stats import BOOT, SEED, finite_median, interval, pair_stats, row_stats  # noqa: E402

DOCS = W / "docs/results/s7"


def cell(value, ci, percent=False):
    factor = 100 if percent else 1
    return f"{factor * value:.4f} [{factor * ci[0]:.4f}, {factor * ci[1]:.4f}]"


def tier(run):
    scale = run.split("/", 1)[1]
    return "LiDAR" if scale == "lidar" or run.startswith("lidar_oracle/") else "odometry upper bound" if scale == "ego_or_ground" else "LiDAR-free at inference"


def read_rows(path):
    with open(path) as fh:
        rows = list(csv.DictReader(fh))
    for row in rows:
        row["err"] = float(row["err"])
        for tau in ("0.5", "1", "2", "4"):
            row[f"hit@{tau}"] = float(row[f"hit@{tau}"].lower() == "true")
    return rows


def localization(frozen):
    paths = ROOT / "outputs/s7_val/eval/oracle_gt/rows/s7_final"
    tables = {}
    for path in paths.glob("*.csv"):
        run, key = path.stem.split("__")
        # model names contain underscores; the only scale separator is the last model component before the scale.
        model = next(m for m in ("vggt_ft_metric", "vggt_ft_shape", "lidar_oracle", "vggt") if run.startswith(m + "_"))
        tables[model + "/" + run[len(model) + 1:], key] = read_rows(path)
    clips = json.loads(Path(frozen["clips"]).read_text())
    scenes = sorted({c["scene"] for c in clips})
    conditions = {s["name"]: scene_conditions(s["description"])["condition"] for s in nusc().scene}
    md = ["# Final val localization", "", "Oracle masks; same fixed train-derived centre constants for zero-shot and adapted VGGT.",
          "Native ft_metric uses LiDAR supervision during training. All percentages have 95% scene-bootstrap intervals;",
          f"{BOOT} resamples, seed {SEED}. Error medians use lifted objects; misses remain misses in recall.", "",
          "| run | scale tier | centre | class | objects | lifted | scenes with objects / clusters | R@1 (%) | R@2 (%) | R@4 (%) | median BEV error (m) |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    result = dict(rows={}, paired={}, conditions={})
    for (run, key), rows in sorted(tables.items()):
        if key not in ("center_prior", "center_extent", "center_q"):
            continue
        for label in ("car", "pedestrian"):
            sel = [r for r in rows if r["label"] == label]
            if not sel:
                continue
            stat = row_stats(sel, scenes)
            result["rows"][f"{run}|{key}|{label}"] = stat
            cells = [cell(**stat[field], percent=field != "err") for field in ("hit@1", "hit@2", "hit@4", "err")]
            md.append(f"| {run} | {tier(run)} | {key} | {label} | {stat['n']} | {stat['n_lifted']} | "
                      f"{stat['n_scenes_with_objects']} / {len(scenes)} | " + " | ".join(cells) + " |")
    comparisons = [(f"vggt_ft_shape/{s}", f"vggt/{s}") for s in frozen["scales"]]
    comparisons += [("vggt_ft_metric/lidar", "vggt/lidar"), ("vggt_ft_metric/native", "vggt/native"),
                    ("vggt_ft_metric/native", "vggt/mono_depth_focal")]
    md += ["", "## Paired differences, adapted minus zero-shot", "", "Recall differences are percentage points.", "",
           "| pair | scale tier | centre | class | objects | scene clusters | ΔR@1 | ΔR@2 | ΔR@4 | Δ median error (m) |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for a, b in comparisons:
        for key in ("center_prior", "center_extent", "center_q"):
            for label in ("car", "pedestrian"):
                ra, rb = ([r for r in tables[run, key] if r["label"] == label] for run in (a, b))
                if not ra:
                    continue
                stat = pair_stats(ra, rb, scenes)
                result["paired"][f"{a}-{b}|{key}|{label}"] = stat
                cells = [cell(**stat[f], percent=f != "err") for f in ("hit@1", "hit@2", "hit@4", "err")]
                md.append(f"| {a} minus {b} | {tier(a)} | {key} | {label} | {len(ra)} | {len(scenes)} | " + " | ".join(cells) + " |")
    md += ["", "## Conditions, fixed `center_prior`", "",
           "| run | tier | condition | class | objects | scene clusters | R@2 (%) | median error (m) |",
           "|---|---|---|---|---|---|---|---|"]
    for run in ("vggt/lidar", "vggt/mono_depth_focal", "vggt_ft_metric/native", "vggt_ft_metric/lidar",
                "vggt_ft_shape/lidar", "vggt_ft_shape/mono_depth_focal"):
        for cond in ("day_clear", "night", "rain"):
            clusters = [s for s in scenes if conditions[s] == cond]
            for label in ("car", "pedestrian"):
                sel = [r for r in tables[run, "center_prior"] if r["label"] == label and r["scene"] in clusters]
                if not sel:
                    continue
                stat = row_stats(sel, clusters)
                result["conditions"][f"{run}|{cond}|{label}"] = stat
                md.append(f"| {run} | {tier(run)} | {cond} | {label} | {len(sel)} | {len(clusters)} | "
                          + cell(**stat["hit@2"], percent=True) + " | " + cell(**stat["err"]) + " |")
    (DOCS / "localization.md").write_text("\n".join(md) + "\n")
    (DOCS / "localization.json").write_text(json.dumps(result, indent=1) + "\n")
    return result


def monitor_tables():
    val = json.loads((RUNS / "score/val_cached.json").read_text())
    data = {("val", m): d for m, d in val.items()}
    for model in val:
        data["heldout_train", model] = json.loads((RUNS / f"score/{model}_heldout.json").read_text())
    md = ["# All-point monitor: held-out train versus val", "",
          "These use all occlusion-filtered LiDAR pixels (and 3D-box membership for car/pedestrian), matching the",
          "held-out monitor. They differ from the standard background/mask table. Raw has no test-time scale;",
          "aligned uses a per-image median LiDAR scale, an oracle diagnostic. Intervals resample scenes.", "",
          "| set | model | alignment tier | point subset | clips | scenes | points | AbsRel [95% CI] | delta1 (%) [95% CI] |",
          "|---|---|---|---|---|---|---|---|---|"]
    result = {}
    range_md = ["# Far-range compression", "", "Median of per-scene median predicted/LiDAR ratios, with scene-bootstrap intervals.",
                "Depth bins are camera z-depth in metres. Localization range bins use ego-frame BEV distance.",
                "This scene-level statistic avoids letting high-return scenes dominate the diagnostic; pooled ratios",
                "with the standard background LiDAR fit are in s7_depth.md. Native zero-shot VGGT is in arbitrary units.", "",
                "| set | model | alignment tier | point subset | range (m) | points | scenes with points | scene-median ratio [95% CI] |",
                "|---|---|---|---|---|---|---|---|"]
    for (split, model), d in data.items():
        scenes = sorted(d["per_scene"])
        for mode in ("raw", "aligned"):
            scale_tier = "LiDAR oracle per image" if mode == "aligned" else "LiDAR-free at inference, native units"
            for label in ("all", "car", "pedestrian"):
                n = np.array([d["per_scene"][s][mode][f"{label}/n"] for s in scenes], dtype=float)
                indices = [np.array([i]) for i in range(len(scenes))]
                measures = {}
                for field in ("abs_rel", "delta1"):
                    value = np.array([d["per_scene"][s][mode][f"{label}/{field}"] for s in scenes])
                    weighted = np.nan_to_num(value * n, nan=0)
                    def stat(idx):
                        idx = idx.astype(int)
                        return weighted[idx].sum() / n[idx].sum() if n[idx].sum() else float("nan")
                    measures[field] = dict(value=d[mode][f"{label}/{field}"], ci=interval(indices, stat))
                result[f"{split}|{model}|{mode}|{label}"] = dict(n_points=int(n.sum()), n_scenes=len(scenes), **measures)
                md.append(f"| {split} | {model} | {scale_tier} | {label} | {d['n_clips']} | {len(scenes)} | {int(n.sum())} | "
                          + cell(**measures["abs_rel"]) + " | " + cell(**measures["delta1"], percent=True) + " |")
                for bin_name in ("0-10", "10-20", "20-30", "30-50", "50-80"):
                    values = np.array([d["per_scene"][s][mode].get(f"{label}/ratio_{bin_name}", np.nan) for s in scenes])
                    counts = [d["per_scene"][s][mode].get(f"{label}/n_{bin_name}", 0) for s in scenes]
                    if not np.isfinite(values).any():
                        continue
                    def ratio_stat(idx):
                        return finite_median(values[idx.astype(int)])
                    rec = dict(value=finite_median(values), ci=interval(indices, ratio_stat), n_points=int(sum(counts)),
                               n_scenes_with_points=int(np.isfinite(values).sum()))
                    result[f"{split}|{model}|{mode}|{label}|{bin_name}"] = rec
                    range_md.append(f"| {split} | {model} | {scale_tier} | {label} | {bin_name} | {sum(counts)} | "
                                    f"{np.isfinite(values).sum()} | " + cell(rec["value"], rec["ci"]) + " |")
    range_md += ["", "## Paired shape changes at 30–50 m, after per-image median alignment", "",
                 "Same scenes and LiDAR pixels. Negative change in |ratio−1| means less far-range multiplicative bias.", "",
                 "| set | adapted model | scale tier | class | matched LiDAR pixels | scenes with points / clusters | Δ median scene ratio | Δ median absolute ratio bias |",
                 "|---|---|---|---|---|---|---|---|"]
    for split in ("heldout_train", "val"):
        base = data[split, "vggt"]
        scenes = sorted(base["per_scene"])
        indices = [np.array([i]) for i in range(len(scenes))]
        for model in ("vggt_ft_metric", "vggt_ft_shape"):
            adapted = data[split, model]
            assert sorted(adapted["per_scene"]) == scenes
            for label in ("all", "car", "pedestrian"):
                key = f"{label}/ratio_30-50"
                a = np.array([adapted["per_scene"][s]["aligned"][key] for s in scenes])
                b = np.array([base["per_scene"][s]["aligned"][key] for s in scenes])
                na = np.array([adapted["per_scene"][s]["aligned"][f"{label}/n_30-50"] for s in scenes])
                nb = np.array([base["per_scene"][s]["aligned"][f"{label}/n_30-50"] for s in scenes])
                assert np.array_equal(na, nb), "paired depth diagnostics have different LiDAR sample counts"
                common = np.isfinite(a) & np.isfinite(b)
                a[~common], b[~common] = np.nan, np.nan
                def difference(idx):
                    i = idx.astype(int)
                    return finite_median(a[i]) - finite_median(b[i])
                def bias_change(idx):
                    i = idx.astype(int)
                    return finite_median(np.abs(a[i] - 1)) - finite_median(np.abs(b[i] - 1))
                all_idx = np.arange(len(scenes))
                rec = dict(ratio=dict(value=difference(all_idx), ci=interval(indices, difference)),
                           absolute_bias=dict(value=bias_change(all_idx), ci=interval(indices, bias_change)),
                           n_scene_clusters=len(scenes), n_scenes_with_points=int(common.sum()),
                           n_matched_lidar_pixels=int(na[common].sum()))
                result[f"paired_far|{split}|{model}|{label}"] = rec
                range_md.append(f"| {split} | {model} | LiDAR oracle per image | {label} | {rec['n_matched_lidar_pixels']} | "
                                f"{rec['n_scenes_with_points']} / {len(scenes)} | " + cell(**rec["ratio"]) +
                                " | " + cell(**rec["absolute_bias"]) + " |")
    (DOCS / "heldout_val_depth.md").write_text("\n".join(md) + "\n")
    (DOCS / "range_compression.md").write_text("\n".join(range_md) + "\n")
    (DOCS / "depth_monitor.json").write_text(json.dumps(result, indent=1) + "\n")


def kitti(frozen):
    source = ROOT / "outputs/kitti"
    clips = source / "clips.json"
    if not clips.exists():
        (DOCS / "kitti_transfer.md").write_text("KITTI transfer not run: S6 clip list was absent.\n")
        return
    env = dict(os.environ, FF3D_OUTPUT_SET="s7_kitti", FF3D_CLIPS=str(clips), VRAM_FRACTION="0.26")
    env.pop("CKPT", None)
    out = ROOT / "outputs/s7_kitti"
    out.mkdir(exist_ok=True)
    link(out / "recon/vggt", source / "recon/vggt")
    link(out / "lidar", source / "lidar")
    gpu = int(os.environ["CUDA_VISIBLE_DEVICES"])
    env["CKPT"] = frozen["checkpoints"]["vggt_ft_metric"]["path"]
    stage("kitti_ft_metric_recon", [str(PY), "geometry/recon_vggt_ft.py", "vggt_ft_metric"], env, gpu)
    stage("kitti_transfer_score", [str(PY), "eval/depth_kitti.py", "vggt", "vggt_ft_metric", "--fits", "native", "static",
                                    "--clips", str(clips), "--out", str(out / "eval/transfer")], env)
    shutil.copy2(out / "eval/transfer/summary.md", DOCS / "kitti_transfer.md")
    path = DOCS / "kitti_transfer.md"
    path.write_text("Scale tier for every table: `static` = LiDAR oracle; `native` = LiDAR-free at inference. "
                    "The metric model was trained with nuScenes LiDAR supervision.\n\n" + path.read_text())
    for model in ("vggt", "vggt_ft_metric"):
        path = out / "eval/transfer" / f"{model}.json"
        rec = json.loads(path.read_text())
        if rec["missing"]:
            raise ValueError(f"KITTI {model}: {rec['missing']} missing caches")
        shutil.copy2(path, DOCS / f"kitti_{model}.json")


def main():
    frozen = json.loads((RUNS / "frozen/final.json").read_text())
    localization(frozen)
    monitor_tables()
    kitti(frozen)
    accounting = json.loads((DOCS / "training_accounting.json").read_text())
    stages = [json.loads(r) for r in (RUNS / "reporting_stages.jsonl").read_text().splitlines()]
    (DOCS / "reporting_commands.json").write_text(json.dumps(dict(completed_stages=stages,
        finalizer_command=[sys.executable, *sys.argv], finalizer_cwd=str(W),
        finalizer_timing_note="The enclosing CPU-only final_report stage ends after committing these artifacts; its complete timing remains in runs/s7/reporting_stages.jsonl."), indent=1) + "\n")
    measured = sum(d["allocated_gpu_hours"] for d in accounting.values()) + sum(r["allocated_gpu_hours"] for r in stages)
    smoke_file = RUNS / "smoke/takeover_stages.jsonl"
    smoke_hours = sum(json.loads(r)["allocated_gpu_hours"] for r in smoke_file.read_text().splitlines()) if smoke_file.exists() else 0
    lines = ["# S7 completed results", "", "Both recommended VGGT runs completed 20,000 optimizer steps.",
             "Checkpoint selection used only the fixed 30 held-out official train scenes; val was evaluated after selection froze.",
             "", "| run | train scenes | clips | unique images available | unique images used, including scale fit | clip-frame slots | optimization image presentations | selected step | process wall seconds | GPU-hours |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    calibration_notes = []
    for name, a in accounting.items():
        train, exposure = a["manifest"]["train"], a["exposure"]
        lines.append(f"| {name} | {train['n_scenes']} | {train['n_clips']} | {train['n_unique_images']} | "
                     f"{exposure['n_observed_unique_images_including_calibration']} | {train['n_clip_frame_slots']} | "
                     f"{exposure['image_presentations']} | {exposure['best']['step']} | {a['process_wall_seconds']:.6f} | {a['allocated_gpu_hours']:.9f} |")
        if exposure.get("metric_scale_calibration"):
            calibration = exposure["metric_scale_calibration"]
            calibration_notes += [f"Metric scale initialization used {calibration['n_reference_images']} train reference images, "
                      f"{calibration['n_unique_images']} unique context images and {calibration['n_clip_frame_slots']} frame slots (seed 1); separate from optimizer presentations."]
    lines += ["", *calibration_notes]
    lines += ["", "Restart accounting distinguishes retained updates from completed work that was replayed:", "",
              "| run | retained steps | completed updates including replay | replayed updates | image presentations including replay | first start | last end | calendar seconds including downtime |",
              "|---|---|---|---|---|---|---|---|"]
    for name, a in accounting.items():
        lines.append(f"| {name} | {a['exposure']['steps']} | {a['completed_optimizer_updates_including_replay']} | "
                     f"{a['replayed_optimizer_updates']} | {a['image_presentations_including_replay']} | "
                     f"{a['first_attempt_start']} | {a['last_attempt_end']} | {a['calendar_elapsed_seconds']} |")
    lines += ["", "Calendar duration uses recorded wall-clock timestamps (one-second precision); process wall time uses a monotonic timer. "
              "Resumes preserve seeded batches and augmentations; GPU kernels were not forced deterministic, so replayed losses need not be bitwise identical."]
    for name, a in accounting.items():
        if a["exposure"]["best"]["step"] == 0:
            lines += ["", f"{name}: step 0 was selected. No trained checkpoint improved its held-out selection criterion; this row cannot establish a fine-tuning benefit."]
        if a["n_attempts"] != a["n_finished_attempts"]:
            lines += ["", f"{name}: {a['n_attempts'] - a['n_finished_attempts']} attempt(s) lack an end record (for example a hard process kill). "
                      "The reported measured GPU-hours are a lower bound; exact total allocation is unavailable for those attempts."]
    depth = json.loads((DOCS / "s7_depth.json").read_text())
    lines += ["", "Val background depth at 30–50 m (pooled standard-path diagnostic):"]
    for run in ("vggt/lidar", "vggt_ft_metric/native", "vggt_ft_shape/lidar"):
        d = depth[run]["background/30-50"]
        lines += [f"- {run}: predicted/LiDAR ratio {d['median_ratio']:.9f}, AbsRel {d['abs_rel']:.9f}, n={d['n']} points."]
    lines += ["", f"Val: {frozen['n_scenes']} scenes, {frozen['n_clips']} clips/reference images, "
              f"{frozen['n_unique_images']} unique images and {frozen['n_clip_frame_slots']} clip-frame slots.",
              f"Measured main training/reporting allocation: {measured:.9f} GPU-hours; audited successor smoke: {smoke_hours:.9f} GPU-hours.",
              "GPU-hours are elapsed process hours on shared GPUs, including loading/monitoring, not utilisation-weighted time.",
              "The predecessor's smoke compute was recorded only approximately (about 1 GPU-hour); an exact historical total is unavailable.",
              "", "[Training curves](training_curves.png), [exact accounting](training_accounting.json),",
              "[localization with paired scene intervals](localization.md), [all standard centre keys and breakdowns](s7_final.md),",
              "[standard background/object depth](s7_depth.md), [range compression](range_compression.md),",
              "[held-out versus val](heldout_val_depth.md), [pose](s7_pose.md), [KITTI transfer](kitti_transfer.md),",
              "[frozen provenance](provenance.json), [reporting commands and timings](reporting_commands.json). Machine-readable JSON retains full precision.", "",
              "D1 private per-checkout environment; D2 reference supervision only; D3 last contiguous frame subsets;",
              "D4 batch size varies with frame count; D5 monitor object pixels use 3D-box membership; D6 held-out every second eligible keyframe;",
              "D7 fixed initial metric constant; D8 augmentation seeded by training seed/epoch/clip for deterministic replay;",
              "D9 zero-shot traincal centre constants transferred unchanged to adapted model names; if S2's file is absent, use train mean dimensions, original fixed priors and median depth for all models. Quantiles are not refitted for adapted models;",
              "D10 val evaluated after final training, superseding the older intermediate-val instruction;",
              "D11 native metric inference uses LiDAR training supervision and is labelled separately from zero-shot deployment scale sources.",
              "D12 differentiating the per-image median removes spurious global-scale gradients for even point counts/tied residuals; shape-loss forward values are unchanged. This correction preceded both main runs.",
              "KITTI follows S6's block-bootstrap protocol and inherits its raw-recording frame mapping, single-sweep and histogram-quantile limitations.",
              "", "No val metrics selected model weights, centre constants, scale methods, or hyperparameters."]
    (DOCS / "README.md").write_text("\n".join(lines) + "\n")
    # Commit only S7-owned deliverables; pushing is explicitly to the NAS bare repository, never GitHub.
    subprocess.run(["git", "add", "docs/results/s7"], cwd=W, check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=W).returncode:
        subprocess.run(["git", "commit", "-m", "Report completed VGGT fine-tuning and paired scene evaluation"], cwd=W, check=True)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip()
    subprocess.run(["git", "push", str(P / "ff3d.git"), "HEAD:s/s7"], cwd=W, check=True)
    (RUNS / "MERGE_REQUEST").write_text(commit + "\nS7: completed ft_metric/ft_shape training with exact counts, checkpoint hashes, wall time and GPU-hours.\n"
                                       "Final standard-path val localization, depth/range/condition diagnostics and paired scene-bootstrap tables; training curves and KITTI transfer.\n")
    handback = ["# S7 hand-back: completed training and reporting", "", f"Commit {commit}, branch s/s7.",
                "Done: both main runs and selected-checkpoint standard val chain. Head-only/full-aggregator ablations not run.",
                f"Outputs: {ROOT}/outputs/s7_val and s7_kitti; checkpoints {ROOT}/weights/ft; run record {RUNS}.", "",
                *(DOCS / "README.md").read_text().splitlines(), "", *(DOCS / "localization.md").read_text().splitlines(),
                "", *(DOCS / "range_compression.md").read_text().splitlines()]
    numbered = [int(p.stem.split("_")[-1]) for p in RUNS.glob("HANDBACK_*.md") if p.stem.split("_")[-1].isdigit()]
    handback_path = RUNS / f"HANDBACK_{max(numbered, default=0) + 1}.md"
    handback_path.write_text("\n".join(handback) + "\n")
    (RUNS / "latest_handback.txt").write_text(str(handback_path) + "\n")
    shutil.copy2(DOCS / "README.md", RUNS / "README.md")
    (RUNS / "REPORTING_COMPLETE").write_text(datetime.now().astimezone().isoformat() + "\n")


if __name__ == "__main__":
    main()
