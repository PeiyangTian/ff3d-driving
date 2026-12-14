"""E4 reporting metadata only: scale/alignment tiers and explicit declared-list coverage."""
import json
import math
import os
from pathlib import Path

SCALE_TIERS = {"lidar": "LiDAR", "ego_motion": "odometry upper bound", "ground_plane": "LiDAR-free"}
TIER_NOTE = ("Scale/alignment tiers: LiDAR; odometry upper bound (dataset ego poses from LiDAR-map localization); "
             "LiDAR-free (ground plane). Ego/ground ratio diagnostics use a LiDAR-fitted reference. "
             "Pose rows use the dataset-pose evaluation reference/Sim(3) alignment; their tier does not mean "
             "ego poses were fed to the neural model. Rotation, direction and AUC are scale invariant.")


def coverage_info(clips, parent=None):
    if parent is None:
        source = os.environ.get("FF3D_S9_COHORT_META")
        parent = json.loads(Path(source).read_text()) if source else {}
    label = parent.get("set") or ("mini smoke" if os.environ.get("FF3D_NUSC_VERSION", "v1.0-mini") == "v1.0-mini"
                                  else "val")
    n, scenes = len(clips), len({c["scene"] for c in clips})
    expected, expected_scenes = parent.get("expected_clips"), parent.get("expected_scenes")
    partial = label == "mini smoke" or expected is None or expected_scenes is None or n != expected or scenes != expected_scenes
    return {"set": label, "clips": n, "scenes": scenes, "partial": partial,
            "expected_clips": expected, "expected_scenes": expected_scenes}


def coverage_text(info):
    status = "PARTIAL clip list" if info["partial"] else "full intended sampled clip list"
    expected = (f"; intended {info['expected_clips']} clips / {info['expected_scenes']} scenes"
                if info.get("expected_clips") is not None and info.get("expected_scenes") is not None else "")
    return f"Set: {info['set']}; {status}: {info['clips']} clips / {info['scenes']} scenes{expected}."


def metric_tier(row):
    metric = row["metric"]
    if row["unit"] == "object":
        return SCALE_TIERS[row["split"].rsplit("/", 1)[-1]]
    if metric.startswith("depth_"):
        return "LiDAR"
    if metric.startswith("ground_plane_"):
        return "LiDAR-free"
    return "odometry upper bound"


def annotate_rows(rows):
    for row in rows:
        row["scale_tier"] = metric_tier(row)
        row["scale_reference"] = ("LiDAR-fitted scale" if row["metric"].startswith(("ego_motion_", "ground_plane_"))
                                  else "dataset ego poses" if row["unit"] == "clip" and not row["metric"].startswith("depth_")
                                  else "annotation/LiDAR evaluation reference")
    return rows


def signed_extremes(rows, metric, limit=20):
    """Up to limit actual decreases/increases; never fill a direction with zero/opposite-sign changes."""
    eligible = []
    for row in rows:
        baseline, masked = float(row[f"{metric}_0"]), float(row[f"{metric}_1"])
        if math.isfinite(baseline) and math.isfinite(masked):
            eligible.append({**row, "delta": masked-baseline})
    eligible.sort(key=lambda r: r["delta"])
    negative = [r for r in eligible if r["delta"] < 0]
    positive = [r for r in reversed(eligible) if r["delta"] > 0]
    selected = {"decreased": negative[:limit], "increased": positive[:limit]}
    counts = {"eligible": len(eligible), "excluded": len(rows)-len(eligible), "decreased": len(negative),
              "increased": len(positive), "unchanged": sum(r["delta"] == 0 for r in eligible),
              "shown_decreased": len(selected["decreased"]), "shown_increased": len(selected["increased"])}
    return selected, counts


def render_tables(path, rows, manifest):
    path = Path(path)
    config = manifest["config"]
    coverage = config.get("coverage") or coverage_info(config["clips"], {"set": "mini smoke"})
    title = f"{config['masked']} minus {config['baseline']}"
    note = (f"Paired 95% scene bootstrap ({config.get('boot', 1000)} draws, seed 0), jointly resampling declared scenes "
            "including empty clusters. Diagnostics weight clips equally; localization pools the same objects. "
            "Recall/within10 values are fractions. Error medians require finite values in both runs. "
            "Display precision is eight significant digits; JSON/CSV retain measured precision.")
    if coverage["scenes"] < 2:
        note += " One scene: bootstrap intervals are degenerate and do not estimate between-scene uncertainty."
    if coverage["set"] == "mini smoke":
        note += " Mini smoke only: no scientific conclusion follows from this set."
    header = [coverage_text(coverage), "", TIER_NOTE, "", note, "",
              "| split / metric | scale/alignment tier | unit | n | scenes with data / clusters | baseline | masked | delta [95% CI] |",
              "|---|---|---|---|---|---|---|---|"]

    def line(row):
        prefix = (f"| {row['split']} / {row['metric']} | {row['scale_tier']} | {row['unit']} | {row['n']} | "
                  f"{row.get('scenes_with_data', row['scenes'])}/{row['scenes']} | ")
        return prefix + (f"{row['baseline']:.8g} | {row['masked']:.8g} | "
                         f"{row['delta']:+.8g} [{row['ci'][0]:+.8g}, {row['ci'][1]:+.8g}] |" if row["n"] else
                         "NA | NA | NA |")

    main = ["# E4 paired: " + title, "", *header]
    main.extend(line(r) for r in rows if r["n"] and (r["split"] == "all" or r["split"].startswith("all/")))
    (path / "table.md").write_text("\n".join(main) + "\n")
    display = {"rotation_deg", "direction_deg", "auc30", "ate_m", "depth_abs_rel_0_80", "depth_delta1_0_80",
               "ego_motion_ratio", "ego_motion_within10", "ground_plane_ratio", "ground_plane_within10", "err", "recall2"}
    splits = ["# E4 splits: " + title, "", *header]
    splits.extend(line(r) for r in rows if r["split"].startswith(("dynamic/", "ego/")) and r["metric"] in display)
    (path / "breakdowns.md").write_text("\n".join(splits) + "\n")
