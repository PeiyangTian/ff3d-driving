"""Publish E8 tables, three figures, provenance and the current summary from measured report JSON.

Usage: python analysis/parallax_finalize.py mini|val <tag prefix> <model> [...]
Report directories are outputs/<set>/s12/report/<prefix>_<model>. No inference or fitting.
"""
import argparse
import hashlib
import importlib.metadata
import json
import math
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / "datasets")]
from nuscenes_io import OUT
from parallax import RATIO_CLIP
from parallax_plots import frames, moving, parallax

POSE_TIER_NOTE = "Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization)."


def read(path):
    return json.loads(Path(path).read_text())


def triple(v, signed=False):
    spec = "+.4f" if signed else ".4f"
    return f"{v[0]:{spec}} [{v[1]:{spec}}, {v[2]:{spec}}]"


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("split", choices=["mini", "val"])
    ap.add_argument("prefix")
    ap.add_argument("models", nargs="+")
    args = ap.parse_args()
    root = Path(__file__).resolve().parents[1]
    dest = root / "docs/results/s12" / args.split
    dest.mkdir(parents=True, exist_ok=True)
    report = Path(OUT) / "s12/report"
    specs = []
    depths, motions, trends = {}, {}, {}
    for model in args.models:
        src = report / f"{args.prefix}_{model}"
        folder = dest / model
        folder.mkdir(exist_ok=True)
        table_names = []
        for pattern in ["*.md", "*.json"]:
            for path in src.glob(pattern):
                if path.suffix == ".md":
                    (folder / path.name).write_text(POSE_TIER_NOTE + "\n\n" + path.read_text(), encoding="utf-8")
                    table_names.append(path.name)
                else:
                    shutil.copy2(path, folder / path.name)
        # Preserve the standard scorer's full recall thresholds alongside the compact R@2 breakdown.
        for path in (Path(OUT) / "eval/oracle_gt").glob(f"s12_{args.prefix}_{model}_*.md"):
            tier = "LiDAR-free" if "mono_depth" in path.name else "LiDAR"
            text = (f"Scale tier: **{tier}**. [Stage provenance](../manifest.json). Mini is smoke only.\n\n"
                    + POSE_TIER_NOTE + "\n\n")
            (folder / f"full_{path.name}").write_text(text + path.read_text())
            table_names.append(f"full_{path.name}")
        index = [f"# E8 {model}: current tables", "", f"Stage `{args.prefix}`. [Provenance](../manifest.json).", "",
                 "Only the tables linked below belong to the current report. Earlier staged snapshots may remain in this folder.", ""]
        index.extend(f"- [{name}]({name})" for name in sorted(table_names))
        (folder / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")
        specs.append(f"{model}={src}")
        depths[model] = read(next(src.glob("depth_*.json")))
        motions[model] = read(src / f"moving_{model}_n1_{model}_n8.json")
        trends[model] = read(src / f"parallax_{model}_n8_vs_{model}_n1.json")
    frames(str(dest / "frames.png"), specs)
    parallax(str(dest / "parallax.png"), [str(report / f"{args.prefix}_{m}" / f"parallax_{m}_n8_vs_{m}_n1.json")
                                        for m in args.models])
    moving(str(dest / "moving.png"), [str(report / f"{args.prefix}_{m}" / f"moving_{m}_n1_{m}_n8.json")
                                     for m in args.models])
    clips_path = Path(OUT) / "s12/clips_common.json"
    clips = read(clips_path)
    clip_summary = read(Path(OUT) / "s12/clips_summary.json")
    nscenes = len({c["scene"] for c in clips})
    status = git("status", "--porcelain")
    p = Path("/mnt/workspace/users/tianjun/research/cs543")
    manifests = {}
    for stream in ["s1", "s5"]:
        path = p / f"runs/{stream}/manifest.json"
        if path.exists():
            manifests[stream] = read(path)
    provenance = {
        "created": datetime.now().astimezone().isoformat(), "split": args.split,
        "smoke_only": args.split == "mini", "output_root": OUT, "tag_prefix": args.prefix,
        "git_revision": git("rev-parse", "HEAD"), "dirty": bool(status), "git_status": status,
        "clip_list": str(clips_path), "clip_sha256": hashlib.sha256(clips_path.read_bytes()).hexdigest(),
        "clips": len(clips), "scenes": nscenes, "models": args.models,
        "seed": 543, "bootstrap_seed": 0, "bootstrap_resamples": 1000, "bootstrap_unit": "scene",
        "python": sys.executable, "python_version": sys.version,
        "dependencies": dict(sorted((d.metadata["Name"], d.version) for d in importlib.metadata.distributions()
                                     if d.metadata["Name"])),
        "upstream_manifests": manifests,
        "recipe": "analysis/parallax_pipeline.py MODEL PREFIX_MODEL --jobs JOBS; analysis/parallax_finalize.py SPLIT PREFIX MODELS",
        "definitions": "HANDOVER.md fixed definitions; docs/interfaces.md S12 / E8",
        "gate": read(os.environ["FF3D_S12_GATE_SNAPSHOT"]) if os.environ.get("FF3D_S12_GATE_SNAPSHOT") else None,
        "center_params": read(os.environ["FF3D_CENTER_PARAMS"]) if os.environ.get("FF3D_CENTER_PARAMS") else None,
        "center_keys": os.environ.get("FF3D_S12_KEYS", "center_prior"),
        "startup_configuration": read(os.environ["FF3D_S12_STARTUP"]) if os.environ.get("FF3D_S12_STARTUP") else None,
        "cpu_pipeline_records": {model: read(Path(OUT) / f"s12/pipeline_done/{args.prefix}_{model}.json")
                                 for model in args.models
                                 if (Path(OUT) / f"s12/pipeline_done/{args.prefix}_{model}.json").exists()},
    }
    if os.environ.get("FF3D_S12_GATE_SNAPSHOT"):
        audit_path = Path(os.environ["FF3D_S12_GATE_SNAPSHOT"]).parent / "source_audit.json"
        if audit_path.exists():
            provenance["inference_source_audit"] = read(audit_path)
    input_audit_path = p / "runs/s12/full_input_readiness.json"
    if args.split == "val" and input_audit_path.exists():
        input_audit = read(input_audit_path)
        if clip_summary["base_clips"] == input_audit["clips"]:
            provenance["input_availability_audit"] = input_audit
    memory_note_path = p / "runs/s12/gpu_pid_accounting_note.json"
    if args.split == "val" and memory_note_path.exists():
        provenance["gpu_memory_accounting_note"] = read(memory_note_path)
    (dest / "manifest.json").write_text(json.dumps(provenance, indent=2) + "\n")
    shutil.copy2(clips_path, dest / "clips.json")
    shutil.copy2(Path(OUT) / "s12/clips_summary.json", dest / "clips_summary.json")
    expected = (provenance["gate"] or {}).get("expected_clips")
    base_count = clip_summary["base_clips"]
    partial = (nscenes < 150 or bool((provenance["gate"] or {}).get("partial", False))
               or (expected is not None and base_count != expected))
    label = "MINI SMOKE ONLY" if args.split == "mini" else "PARTIAL VAL" if partial else "VAL (paired subset)"
    lines = [f"# E8 — {label}", "", (f"{len(clips)} paired clips from {nscenes} scenes. All intervals below are 95% "
             "scene-bootstrap percentile intervals (1000 draws, seed 0). No model tuning or selection on val."), "",
             "Current full tables: " + ", ".join(f"[{m}]({m}/README.md)" for m in args.models) + ".", "",
             ("Scale tier: **LiDAR** for the following depth and motion diagnostics; ego-pose parallax and motion "
             "prediction use **odometry upper bound** metadata. Localization tables separately label the "
             "**LiDAR-free** metric-depth scale. Oracle masks use GT box prompts."), "",
             "| model | background points | n1 mean absolute log error | n8 | n8 − n1 (paired) | object-pixel points | object n8 − n1 |",
             "|---|---|---|---|---|---|---|"]
    for model, d in depths.items():
        bg = d[f"{model}_n8/diff_background"]
        ob = d[f"{model}_n8/diff_on_object"]
        lines.append(f"| {model} | {bg['n']} | {triple(d[f'{model}_n1/background']['all'])} | "
                     f"{triple(d[f'{model}_n8/background']['all'])} | {triple(bg['diff'], True)} | {ob['n']} | "
                     f"{triple(ob['diff'], True)} |")
    lines += ["", ("Paired localization change (n8 minus n1), `center_prior`, median BEV error in metres. "
              "Intervals resample scenes; medians condition on finite lifts, while full-table recall counts failures as misses."), "",
              "| model | class | objects | LiDAR scale | LiDAR-free: DAV2 Metric scale | LiDAR-free: UniDepth V2 scale |",
              "|---|---|---|---|---|---|"]
    for model in args.models:
        src = report / f"{args.prefix}_{model}"
        localization = {}
        for scale in ["lidar", "mono_depth_focal", "mono_depth.unidepth_v2"]:
            path = src / f"localization_s12_{args.prefix}_{model}_{scale}_center_prior.json"
            localization[scale] = read(path) if path.exists() else {}
        for cls in ["car", "pedestrian"]:
            cells = [localization[s].get(f"{cls}/all/{model}_n8/{s}", {})
                     for s in ["lidar", "mono_depth_focal", "mono_depth.unidepth_v2"]]
            values = [triple(c["d_err"], True) if "d_err" in c else "unavailable" for c in cells]
            lines.append(f"| {model} | {cls} | {cells[0].get('n', 0)} | " + " | ".join(values) + " |")
    lines += ["", ("Scale tier: **LiDAR**, with **odometry upper bound** motion prediction. Each observation is an "
              "object at one keyframe; repeated instances remain clustered within scenes."), "",
              "| model | moving objects | object predictions at clip bounds | n1 bias slope | n8 bias slope | slope of n8 − n1 |",
              "|---|---|---|---|---|---|"]
    for model, d in motions.items():
        g = d["groups"].get("moving, all", {})
        if f"{model}_n8" in g:
            bounds = [math.log(v) for v in RATIO_CLIP]
            nbound = sum(any(math.isclose(x, b, rel_tol=0, abs_tol=1e-12) for b in bounds)
                         for x in g[f"{model}_n8"]["x"])
            lines.append(f"| {model} | {g[f'{model}_n8']['n']} | {nbound} | {triple(g[f'{model}_n1']['slope'], True)} | "
                         f"{triple(g[f'{model}_n8']['slope'], True)} | {triple(g[f'diff:{model}_n8']['slope'], True)} |")
        else:
            lines.append(f"| {model} | fewer than 3 usable objects | unavailable | unavailable | unavailable | unavailable |")
    lines += ["", "Scale tier: **LiDAR**; geometry stratification uses **odometry upper bound** metadata.", "",
              "| model | 0–10 m parallax trend | 10–20 m | 20–40 m | over 40 m |", "|---|---|---|---|---|"]
    for model, d in trends.items():
        lines.append(f"| {model} | " + " | ".join(triple(t, True) for t in d["trend"]) + " |")
    lines += ["", ("Trend = slope of the paired error difference across parallax bins at fixed depth. Negative "
              "means larger gains at larger parallax. Cell counts and all individual intervals are in the model tables."), "",
              "![Frames and stride](frames.png)", "", "LiDAR scale; bands are 95% scene intervals. Shuffled context keeps the reference fixed.", "",
              "![Parallax at fixed depth](parallax.png)", "", ("LiDAR scale; lower panels are paired multi minus single error; "
              "dotted lines are the available single-image references, with their own LiDAR scale fits."), "",
              "![Measured versus predicted moving-object bias](moving.png)", "", ("LiDAR scale; one row per model, single/eight-frame controls. "
              "Right legends include paired slope intervals. Motion-direction, ego-speed and >=4 px sensitivity slopes are in the model tables."), "",
              "## Summary", ""]
    if args.split == "mini":
        lines += [("These measurements verify the E8 pipeline on mini; they are not scientific validation results. "
                  "All three actual eight-frame wrappers reproduce the standard cached depth exactly. The paired "
                  "sample contains 42 of 47 clips; five scene-start clips lack the stride-four history. More frames "
                  "reduce background error for VGGT and Pi3 in this smoke sample, while CUT3R's background error "
                  "increases. Object-pixel improvements are much smaller than the VGGT/Pi3 background gains. "
                  "Longer temporal baselines further lower their background error, but localization does not "
                  "improve uniformly across classes. CUT3R is sensitive to context order; VGGT/Pi3 are almost "
                  "unchanged by shuffling. The parallax table controls depth in broad strata, but also shows "
                  "substantial cell sparsity; it cannot establish a triangulation mechanism from five scenes."), "",
                  ("For moving objects the measured-versus-predicted bias slope is small compared with the "
                  "naive static-scene slope of one, and each paired eight-minus-one-frame slope interval contains "
                  "zero. This is a null control finding on mini, not evidence that moving objects are harmless "
                  "or that a model ignores geometry. The predictor uses interpolated annotations and ego poses; "
                  "near-focus-of-expansion sensitivity, clipping, mask contamination and the LiDAR/camera time "
                  "offset limit causal interpretation. Validation must report the same frozen definitions, "
                  "including null or flat trends, on the staged official-val paired subset.")]
    else:
        measurements = []
        for model in args.models:
            bg = depths[model][f"{model}_n8/diff_background"]["diff"]
            ob = depths[model][f"{model}_n8/diff_on_object"]["diff"]
            g = motions[model]["groups"].get("moving, all", {}).get(f"diff:{model}_n8")
            sentence = f"{model}: paired background change {triple(bg, True)} and object-pixel change {triple(ob, True)}. "
            if g:
                slope = g["slope"]
                null = " (interval includes zero)" if slope[1] <= 0 <= slope[2] else ""
                sentence += f"Added motion-bias slope {triple(slope, True)}{null}, n={g['n']}. "
            trends_here = trends[model]["trend"]
            resolved = sum(t[2] < 0 for t in trends_here)
            sentence += f"{resolved}/4 depth strata have negative parallax-trend intervals."
            direction_slopes = [motions[model]["groups"].get(f"moving, {direction}", {}).get(f"diff:{model}_n8")
                                for direction in ["lead", "oncoming", "crossing"]]
            available = [v["slope"] for v in direction_slopes if v]
            unresolved = sum(v[1] <= 0 <= v[2] for v in available)
            sentence += f" Directional paired-slope intervals include zero in {unresolved}/{len(available)} reported strata."
            measurements.append(sentence)
        lines += [" ".join(measurements), ""]
        lines += [("This is a descriptive validation measurement with the mini-frozen protocol. The paired "
                  "differences above directly test whether adding context improves depth and whether additional "
                  "moving-object bias follows naive static-scene triangulation. Read the paired intervals rather "
                  "than comparing marginal intervals. A flat trend or an interval containing zero is evidence "
                  "that this sample does not resolve the corresponding gain; it is not proof of a mechanism. "
                  "The frame/stride, class, range, ego-speed, static-object and order-control tables provide the "
                  "full breakdowns. A negative parallax trend is consistent with geometry but is not sufficient "
                  "to demonstrate triangulation because image position, appearance and residual depth variation "
                  "remain confounded. The single-frame motion slope is the appearance control, and the paired "
                  "slope is the additional association induced by context."), "",
                  (f"The current extraction/reconstruction stage covers {nscenes} scenes and {len(clips)} clips; "
                  "it must not be described as full validation unless the upstream gate is complete. All variants "
                  "use identical clip/object support, excluding histories unavailable in any stride. Results use "
                  "GT-prompted oracle masks and a background LiDAR scale, so their geometry accuracy is an upper "
                  "bound for a deployed LiDAR-free system. Metric monocular scale localization is separately "
                  "reported and uses no evaluation LiDAR for its fit. Predicted moving-object ratios are fixed "
                  "to [0.25,4], degenerate rays map to the upper cap and contexts below 0.5 m give no prediction. "
                  "Context-point visibility is not verified: these are counterfactual rays from box motion. "
                  "Annotation interpolation, clipped predictions, sparse LiDAR, camera/LiDAR timing and "
                  "scene-cluster uncertainty limit motion-mechanism claims. No val numbers select constants, "
                  "thresholds, variants or a preferred model.")]
    lines += ["", "## Provenance and deviations", "",
              (f"Code `{provenance['git_revision']}`; complete dirty state, weights/hashes, dependency versions, "
              "list hash and seeds: [manifest.json](manifest.json). The source run records are under "
              "`$P/runs/s12/`. Each model folder contains full depth, localization, pose, parallax and motion "
              "tables plus their machine-readable JSON. The `full_` localization tables retain every standard "
              "recall threshold (0.5/1/2/4 m); compact tables show R@2 and paired errors."), "",
              ("D1: on mini, before val, the previous implementation replaced skew-ray least squares with "
              "the epipolar-plane static-scene predictor (30328b8). Definitions stay fixed thereafter. "
              "D2: a real per-checkout NAS venv reuses the frozen shared dependencies through a read-only site "
              "path, avoiding a shared-environment mutation. D3: staged val coverage is partial until all upstream "
              "clips are ready. No scientific conclusion is drawn from mini. The S2 fitted key is conditional "
              "on official-train constants becoming available; `center_prior` is always reported. D4: persistent "
              "metadata workers replace repeated metadata loads; eight fresh lift JSONs and ten complete report "
              "JSONs exactly match the original pipeline on mini. Scene-multiplicity bootstraps pass four synthetic "
              "equivalence tests and reproduce three full mini report JSONs exactly. A concurrent CPU-lane smoke "
              "control reproduces ten mini VGGT report JSONs within 2.22e-16 (counts/labels exact), with exactly "
              "one computation and one reuse. Numerical definitions are unchanged.")]
    if provenance.get("input_availability_audit"):
        lines += ["", ("D5: full-cohort preparation uses S1's public official-val list after exhaustive required-cache "
                  "filename checks, exact record agreement with the earlier staged lists and sampled format controls. "
                  "The availability audit and raw S1 gate snapshot remain separate in the manifest; the general gate "
                  "was partial at the latest observation before preparation. This changes availability timing only. "
                  "Scientific definitions, standard eight-frame caches and the official split are unchanged.")]
    if provenance.get("gpu_memory_accounting_note"):
        lines += ["", ("D6: NVIDIA exposes host PIDs outside this container's PID view, so the added monitor cannot "
                  "attribute resident-memory peaks. Unattributed samples are unavailable rather than zero. "
                  "The tested per-worker torch allocation caps remain active; earlier standalone card-memory "
                  "checks remain recorded. GPU-hours measure shared reservation time. This limits resource-peak "
                  "auditing and does not change the measured model outputs or statistical definitions.")]
    (dest / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    summary = lines[lines.index("## Summary") + 2:lines.index("## Provenance and deviations")]
    if args.split == "val":
        summary = [" ".join(measurements), "",
                   ("Paired intervals quantify gains; an interval containing zero leaves the effect unresolved. "
                    "Negative parallax trends are consistent with geometry but do not establish triangulation. "
                    "The single-frame motion slope controls for appearance; the paired slope tests the additional "
                    "association from context. Frame/stride, class, range, ego-speed, static-object and shuffle "
                    "breakdowns are in the full tables."), "",
                   (("Coverage remains partial. " if partial else "All upstream validation scenes are covered by the paired subset. ")
                    + "GT-prompted masks and background LiDAR scale make these geometry diagnostics an upper bound. "
                    "LiDAR-free metric-depth localization is reported separately. Ego poses use LiDAR-map localization. "
                    "Box interpolation, unverified context visibility, clipped ratios, sparse LiDAR and timestamp "
                    "offsets limit the moving-object interpretation. No model training or parameter selection used val.")]
    (dest / "SUMMARY.md").write_text(f"# E8 — {label}\n\n{len(clips)} paired clips, {nscenes} scenes; "
            "LiDAR scale; ego-pose geometry is an odometry upper bound.\n\n" + "\n".join(summary)
            + "\n\n[Full tables, intervals and provenance](README.md).\n", encoding="utf-8")
    current = root / "docs/results/s12/README.md"
    body = "\n".join(lines)
    for asset in ["frames.png", "parallax.png", "moving.png", "manifest.json"]:
        body = body.replace(f"]({asset})", f"]({args.split}/{asset})")
    for model in args.models:
        body = body.replace(f"]({model}/README.md)", f"]({args.split}/{model}/README.md)")
    current.write_text("# S12 / E8 current results\n\n" + f"Current report: [{label}]({args.split}/README.md). "
                       "[Mini verification](mini/README.md) is smoke only.\n\n" + body + "\n", encoding="utf-8")
    print(dest)


if __name__ == "__main__":
    main()
