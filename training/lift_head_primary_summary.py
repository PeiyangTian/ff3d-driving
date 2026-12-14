"""Publish one coherent P1 summary on identical S4 objects, preserving frozen source heads."""
import argparse
import csv
import json
import pickle
import shutil
import sys
from pathlib import Path

import numpy as np
from lift_head_priority import MODELS
from lift_head_workflow import Workflow, now, sha, write


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    flow = Workflow(args.project, "primary_summary")
    flow.wait_p1()
    p, w = flow.p, flow.w
    sys.path.insert(0, str(w / "geometry"))
    from s2_stats import SceneBootstrap, cell, interval
    clips = json.loads((p / "runs/s1/lists/val.json").read_text())
    boot = SceneBootstrap(sorted({c["scene"] for c in clips}), 1000, seed=0)
    ready, results, paired, audits = {}, {}, {}, {}
    md = ["# E6 current results", "",
          ("Primary comparison: S4's frozen detection-mode protocol on the same 2,887 clips / 150 val scenes: "
           "5,767 cars and 2,143 pedestrians. Matching repeats independently at each distance threshold; error "
           "medians condition on 4 m matches. All eligible GT objects remain in recall denominators. "
           "Intervals are 95%, 1,000 paired val-scene draws, seed 0, including empty clusters. "
           "The head is fitted only on the 150 selected traincal scenes, using grouped training CV. "
           "Oracle masks are privileged; these primary rows measure localization given a mask. "
           "LiDAR-free head rows use CAN speed; the trained detector references use camera/calibration inputs."), "",
          "| method / depth scale | tier | head / rule | class | N GT | R@2 [95%] | matched median BEV m [95%] |",
          "|---|---|---|---|---|---|---|"]
    reference_added = False
    support = ["", "## Training support and fixed controls", "",
               "| depth / scale | supervised train objects | nonempty train scenes / selected | nonempty train clips | head SHA256 |",
               "|---|---|---|---|---|"]
    delta = ["", "## Paired head improvement over centre rules", "",
             "Positive recall differences favor the head. These use every GT object, with paired scene draws.", "",
             "| depth / scale | tier | class | N GT | reference | GBT minus reference R@2 points [95%] |",
             "|---|---|---|---|---|---|"]
    controls = ["", "| depth / scale | tier | class | N GT | shuffled-target R@2 [95%] |",
                "|---|---|---|---|---|"]
    truth_table = ["", "## Truth conversion and input audit", "",
                   "Truth coverage is the available-anchor ceiling. Its errors check conversion only, not predictive accuracy.", "",
                   "| depth / scale | tier | class | N GT | anchors | anchor coverage [95%] | max truth error m |",
                   "|---|---|---|---|---|---|---|"]
    for model, runs in MODELS.items():
        folder = p / f"runs/s10/priority/{model}"
        target = w / f"docs/results/s10/priority/{model}"
        if not (folder / "s4_metrics.json").exists():
            env = flow.env(f"s10_p1_{model}_val", folder / "val.json", folder / "center_traincal.json")
            flow.command(f"{model}_restore_metrics", [flow.python, "training/lift_head_compare.py", *runs,
                         "--project", str(p), "--out", str(folder), "--cached-rows"], env)
        result = json.loads((folder / "s4_metrics.json").read_text())
        results[model] = result
        for name in ("s4_metrics.json", "s4_comparison.md"):
            shutil.copy2(folder / name, target / name)
        shutil.copy2(folder / "s4_metrics.json", target / "s4_comparison.json")
        for ext in ("png", "pdf"):
            for figure in ("importance", "calibration"):
                source = folder / "report" / f"{figure}.{ext}"
                if source.exists() and not (target / f"{figure}.{ext}").exists():
                    shutil.copy2(source, target / f"{figure}.{ext}")
        if not reference_added:
            for detector in ("pgd", "fcos3d"):
                for label in ("car", "pedestrian"):
                    row = result["rows"][f"{detector}:S4 detection"][label]
                    md.append(f"| {detector} | lidar_free | native detector | {label} | {row['n']} | "
                              f"{cell(row['metrics']['R@2'], True)} | {cell(row['metrics']['median_error'])} |")
            reference_added = True
        for run in runs:
            headpath = p / f"root/outputs/s10_p1_{model}_traincal/heads/oracle_gt/{run.replace('/', '__')}"
            meta = json.loads((headpath / "cv.json").read_text())["meta"]
            assert sha(headpath / "heads.pkl") == meta["sha256"]
            bundle = pickle.loads((headpath / "heads.pkl").read_bytes())
            if meta["tier"] == "lidar_free":
                assert all("ego_speed" not in head.cols for head in bundle["heads"].values()), "pose-speed leakage"
            for feature, digest in meta["feature_sha256"].items():
                assert sha(Path(feature)) == digest, "fitted features changed after training"
            with (p / f"root/outputs/s10_p1_{model}_val/eval/oracle_gt/rows/head_{run.replace('/', '_')}/{run.replace('/', '_')}+head__control_truth.csv").open() as f:
                truth = list(csv.DictReader(f))
            assert len(truth) == 7910
            audits[run] = {"head_sha256_valid": True, "feature_sha256_valid": True, "truth": {}}
            for label in ("car", "pedestrian"):
                selected = [r for r in truth if r["label"] == label]
                error = np.array([float(r["err"]) for r in selected])
                good = np.isfinite(error)
                maximum = float(error[good].max()) if good.any() else None
                assert maximum is not None and maximum < 1e-8, "truth conversion is not exact"
                coverage = interval(*boot.samples(good.astype(float), [r["scene"] for r in selected], "mean"))
                audits[run]["truth"][label] = {"n_gt": len(selected), "anchors": int(good.sum()),
                                               "coverage": coverage, "max_error_m": maximum}
                truth_table.append(f"| {run} | {meta['tier']} | {label} | {len(selected)} | {good.sum()} | "
                                   f"{cell(coverage, True)} | {maximum:.3e} |")
            if meta["tier"] == "lidar_free":
                available, missing = 0, 0
                for file in (p / f"root/outputs/s10_p1_{model}_val/features/oracle_gt/{run.replace('/', '__')}").glob("shard*.npz"):
                    with np.load(file) as features:
                        speed = features["X"][:, list(features["names"]).index("ego_speed_can")]
                        available += int(np.isfinite(speed).sum())
                        missing += int((~np.isfinite(speed)).sum())
                audits[run]["CAN_feature_rows"] = {"available": available, "missing": missing, "pose_fallback": False}
            ready[run] = {"heads": str(headpath / "heads.pkl"), "sha256": meta["sha256"],
                          "cv": str(headpath / "cv.json"), "cv_sha256": sha(headpath / "cv.json"),
                          "fit_objects": meta["n_objects"], "fit_scenes": meta["n_scenes"], "fit_clips": meta["n_clips"],
                          "selected_scenes": 150, "tier": meta["tier"], "val_set": f"s10_p1_{model}_val"}
            support.append(f"| {run} | {meta['n_objects']} | {meta['n_scenes']} / 150 | {meta['n_clips']} | `{meta['sha256']}` |")
            for label in ("car", "pedestrian"):
                fitted = "center_extent" if label == "car" else "center_q"
                for key in ("center", "center_prior", fitted, "center_head", "center_head_mlp"):
                    row = result["rows"][f"{run}/{key}:S4 detection"][label]
                    md.append(f"| {run} | {row['tier']} | {key} | {label} | {row['n']} | "
                              f"{cell(row['metrics']['R@2'], True)} | {cell(row['metrics']['median_error'])} |")
                shuf = result["rows"][f"{run}/center_head_shuffled:S4 detection"][label]
                controls.append(f"| {run} | {shuf['tier']} | {label} | {shuf['n']} | {cell(shuf['metrics']['R@2'], True)} |")
                def rows(key, folder=folder, run=run, label=label):
                    with (folder / f"s4_rows/{run.replace('/', '_')}__{key}__s10_s4.csv").open() as f:
                        return [r for r in csv.DictReader(f) if r["label"] == label]
                head = rows("center_head")
                for reference in ("center_prior", fitted):
                    ref = rows(reference)
                    assert [(r["clip"], r["ann_token"]) for r in head] == [(r["clip"], r["ann_token"]) for r in ref]
                    diff = np.array([int(r["hit@2"] == "True") - int(q["hit@2"] == "True") for r, q in zip(head, ref)]) * 100.
                    stat = interval(*boot.samples(diff, [r["scene"] for r in head], "mean"))
                    paired[f"{run}/{label}/{reference}"] = {"n": len(head), "tier": shuf["tier"], "R@2_points": stat}
                    delta.append(f"| {run} | {shuf['tier']} | {label} | {len(head)} | {reference} | {cell(stat, signed=True)} |")
    md += delta + support + controls + truth_table
    md += ["", ("Truth controls, all feature ablations, ranges/visibility/truncation, grouped-CV versus training errors, "
                "and oracle-identity diagnostics are in the per-source tables. Truth controls require an available "
                "anchor; missing depth still counts as a miss. Identity errors are unbounded and "
                "must not be compared directly with detector matched medians. S2 constants are frozen traincal "
                "copies; source-specific support is recorded in their JSONs. D4: median-only/depth-shape ablations "
                "also remove indirect S2 depth-shape cues. D5 is resolved for real runs by exact ego-BEV target "
                "projection at anchor height (schema 2), unlike the legacy mini smoke. D6: grouped CV conditions "
                "on upstream train-fitted priors; calibration is not nested. D7: complete per-model file audits "
                "can precede stale aggregate readiness gates. Validation was never used for selection."), ""]
    for model in MODELS:
        md += [(f"- {model}: [full tables](priority/{model}/tables.md), [S4 comparison](priority/{model}/s4_comparison.md), "
                f"[feature importance](priority/{model}/importance.png), [calibration](priority/{model}/calibration.png).")]
    md += ["", "[Frozen checkpoint, environment and split provenance](provenance/README.md).", "",
           ("Learning curves, extended train inference, final detector-mask heads and source matrices continue "
            "independently. Their published results are linked here as they finish."), ""]
    body = "\n".join(md)
    (w / "docs/results/s10/README.md").write_text(body)
    write(w / "docs/results/s10/primary_metrics.json", {"heads": ready, "paired_rules": paired,
          "sources": results, "audit": audits, "time": now(), "test_protocol": "S4 detection; all GT denominator"})
    write(p / "runs/s10/HEADS_READY.json", ready)
    (p / "runs/s10/README.md").write_text(body + "\nReproduction: COMMANDS.md; timestamped execution: STATUS.md.\n")
    flow.publish("docs/results/s10", "Report all primary E6 sources on identical full-val objects", body +
                 "\nDone: all four priority depth sources / six source-scale runs, full val and controls. "
                 "Pending: learning curves, S3 end-to-end transfer, combined source matrix, original CUT3R/best-CAN/odometry rows. "
                 "Head GPU hours: 0. Inference smoke/parity costs are separate under extended/; no GPU release is claimed while inference runs.\n")
    (flow.r / "complete.done").write_text(now())


if __name__ == "__main__":
    main()
