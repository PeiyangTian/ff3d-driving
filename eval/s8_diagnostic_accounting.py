"""Audit existing E5 train objectives and account for lost/gained recall hits. No new fits.

Usage: .venv/bin/python eval/s8_diagnostic_accounting.py --project /.../cs543
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

from s8_diagnostic_math import metric, paired
from s8_diagnostics import clean, display
from track_stats import scene_draws


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    p = args.project
    destination = p / "wt/s8/docs/results/s8/diagnosis/real"
    d = json.loads((destination / "diagnostics.json").read_text())
    assert not d["provenance"]["configuration"]["smoke"]
    out = p / "runs/s8/diagnosis" / d["provenance"]["tag"]
    orders = d["provenance"]["scene_orders"]
    results = {}
    for run, source in d["sources"].items():
        b = source["batch"]
        params = json.loads(Path(b["params"]).read_text())["keys"]["center_prior"]
        records = []
        for split in ("traincal", "val"):
            with np.load(out / f"{run.replace('/', '__')}__{split}.npz") as f:
                arrays = {k: f[k] for k in f.files}
            draws = scene_draws(len(orders[split]), 1000, 0)
            for label in ("car", "pedestrian"):
                mask = arrays["label"] == label
                scenes = arrays["scene"][mask].astype(int)
                single = np.minimum(arrays["err_single"][mask], 4)
                kf = np.minimum(arrays["err_kf"][mask], 4)
                if split == "traincal":
                    assert abs(np.mean(single) - params[label]["objective_single"]) < 1e-8
                    assert abs(np.mean(kf) - params[label]["objective_kf"]) < 1e-8
                records.append(dict(split=split, label=label, n=int(mask.sum()),
                    capped_mean_single=metric(single, scenes, draws), capped_mean_kf=metric(kf, scenes, draws),
                    paired_change=paired(kf, single, scenes, draws),
                    median_surface_radial=metric(arrays["surface_radial"][mask], scenes, draws, True),
                    median_prior_radial=metric(arrays["radial"][mask], scenes, draws, True),
                    radial_tail_above_4_percent=metric((np.abs(arrays["radial"][mask]) > 4) * 100, scenes, draws)))
        root = p / "root/outputs" / b["val_set"] / "eval/oracle_gt/rows/e5"
        csvs = {}
        for method in ("single", "kf", "kfs"):
            with (root / f"{run.replace('/', '_')}__center_prior__{method}.csv").open() as fh:
                csvs[method] = list(csv.DictReader(fh))
        assert all([(r["clip"], r["ann_token"]) for r in csvs[m]] == [
            (r["clip"], r["ann_token"]) for r in csvs["single"]] for m in ("kf", "kfs"))
        accounting = []
        scene_index = {s: i for i, s in enumerate(orders["val"])}
        draws = scene_draws(len(scene_index), 1000, 0)
        for label in ("car", "pedestrian"):
            for group in ("all", "static", "moving", "unknown"):
                indices = []
                for i, r in enumerate(csvs["single"]):
                    if r["label"] != label:
                        continue
                    speed = float(r["speed"]) if r["speed"] else np.nan
                    if (group == "all" or group == "unknown" and not np.isfinite(speed) or
                            group == "static" and np.isfinite(speed) and speed <= .5 or
                            group == "moving" and np.isfinite(speed) and speed > .5):
                        indices.append(i)
                scenes = np.array([scene_index[csvs["single"][i]["scene"]] for i in indices], int)
                a = np.array([float(csvs["single"][i]["err"]) < 2 for i in indices])
                for method in ("kf", "kfs"):
                    z = np.array([float(csvs[method][i]["err"]) < 2 for i in indices])
                    gain, loss = ~a & z, a & ~z
                    accounting.append(dict(label=label, group=group, method=method, n_gt=len(indices),
                        gained=int(gain.sum()), lost=int(loss.sum()), net=int(gain.sum() - loss.sum()),
                        single_r2=metric(a * 100, scenes, draws), fused_r2=metric(z * 100, scenes, draws),
                        paired_change_pp=paired(z * 100, a * 100, scenes, draws)))
        results[run] = dict(tier=source["tier"], fusion_tier=source["fusion_tier"], objectives_and_bias=records,
                            recall_accounting=accounting, fitted_parameters=params)
    payload = dict(provenance=dict(parent_tag=d["provenance"]["tag"], no_fits=True, cap_m=4,
                                    objective="mean min(BEV error,4), finite calibration measurements",
                                    uncertainty="1000 scene bootstrap draws, seed 0"), sources=results)
    (destination / "accounting.json").write_text(json.dumps(clean(payload), indent=1) + "\n")
    md = ["# Train objective and threshold-hit accounting", "",
          "No new fit or filter change. The existing fit optimizes mean error capped at 4 m, not R@2. "
          "Its KF grid does not include identity/single-frame fallback. Recomputed traincal objective "
          "values agree with the saved parameter files within 1e-8 m. Raw variances can be dominated by "
          "large errors; median signed radial errors are included to distinguish typical offset from mean bias.", "",
          "| source / class / split | input -> KF tier | finite n | capped mean single m [95%] | "
          "capped mean KF m [95%] | paired change m [95%] | median surface radial m [95%] | "
          "median prior radial m [95%] | abs radial >4 m % [95%] |", "|---|---|---:|---|---|---|---|---|---|"]
    for run, result in clean(results).items():
        for row in result["objectives_and_bias"]:
            cells = [f"{run} / {row['label']} / {row['split']}", result["tier"] + " -> " + result["fusion_tier"],
                     str(row["n"])]
            cells += [display(row[k]) for k in ("capped_mean_single", "capped_mean_kf", "paired_change",
                      "median_surface_radial", "median_prior_radial", "radial_tail_above_4_percent")]
            md.append("| " + " | ".join(cells) + " |")
    md += ["", "| source / class / motion / method | filter tier | GT n | gained hits | lost hits | net | "
           "paired R@2 change pp [95%] |", "|---|---|---:|---:|---:|---:|---|"]
    for run, result in clean(results).items():
        for row in result["recall_accounting"]:
            if row["group"] == "unknown" and row["n_gt"] == 0:
                continue
            md.append(f"| {run} / {row['label']} / {row['group']} / {row['method']} | {result['fusion_tier']} | "
                      f"{row['n_gt']} | {row['gained']} | {row['lost']} | {row['net']} | "
                      f"{display(row['paired_change_pp'])} |")
    (destination / "accounting.md").write_text("\n".join(md) + "\n")
    print(json.dumps(clean(results["lidar_oracle/native"]), indent=1))


if __name__ == "__main__":
    main()
