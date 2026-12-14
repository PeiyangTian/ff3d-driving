"""Extend the delivered persistence/NIS diagnosis to completed fixed S10 head comparisons.

Usage: .venv/bin/python eval/s8_head_residuals.py --project /.../cs543 --batch-tag <tag>
Replays immutable val measurements and the existing OOF-traincal noise fit. No fitting or selection.
Raw extracted arrays stay on NAS; tables/JSON go to docs/results/s8/diagnosis/heads/<batch-tag>.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from s8_batches import CODE, digest, now
from track_stats import scene_draws


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--batch-tag", required=True)
    args = ap.parse_args()
    p = args.project
    assert Path(sys.prefix).resolve() == (p / "wt/s8/.venv").resolve()
    assert len(args.batch_tag) == 16 and set(args.batch_tag) <= set("0123456789abcdef")
    bdir = p / "runs/s8/batches" / args.batch_tag
    b = json.loads((bdir / "completed.json").read_text())
    assert b["source"] == "s10" and b["keys"] == ["center_head"] and not b["smoke"]
    os.environ.update(FF3D_ROOT=str(p / "root"), FF3D_OUTPUT_SET="s8_cache_trainval",
                      FF3D_NUSC_VERSION="v1.0-trainval", CUDA_VISIBLE_DEVICES="",
                      FF3D_DATAROOT=str(p.parent / "shared/data/nuscenes/full"))
    # Dataset constants bind at import time; configure the real split before importing the replay.
    from s8_diagnostic_math import variance_split
    from s8_diagnostics import auto_summary, clean, contexts, display, extract, motion_consistency, save
    from tracks import method_tier, scale_tier
    import nuscenes_io
    assert nuscenes_io.VERSION == "v1.0-trainval"
    assert Path(nuscenes_io.DATAROOT) == p.parent / "shared/data/nuscenes/full"
    out = p / "runs/s8/diagnosis/heads" / b["tag"]
    destination = CODE / "docs/results/s8/diagnosis/heads" / b["tag"]
    if (out / "DONE.json").exists():
        return
    out.mkdir(parents=True, exist_ok=True)
    clips = json.loads((bdir / "val_clips.json").read_text())
    context, order, nusc = contexts(clips, "val")
    data, maxima = extract(p, b, "val", clips, context, nusc, "center_head", out)
    draws = scene_draws(len(order), 1000, 0)
    profile = []
    for label in ("car", "pedestrian"):
        mask = data["label"] == label
        profile.append(dict(label=label, n_finite=int(mask.sum()),
            radial=variance_split(data["radial"][mask], data["track"][mask],
                                  data["scene"][mask].astype(int), draws, 3),
            autocorrelation=auto_summary(data, mask, draws)))
    provenance = dict(batch=b, key="center_head", command=sys.argv, measured=now(),
        revision=subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip(),
        dirty=subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True),
        clips_sha256=digest(clips), scenes=order, bootstrap_draws=1000, bootstrap_seed=0,
        device="CPU", precision="NumPy float64", replay_max_error_m=maxima)
    result = clean(dict(provenance=provenance, profile=profile, motion=motion_consistency(data, draws)))
    save(out / "diagnostics.json", result)
    save(destination / "diagnostics.json", result)
    md = [f"# S8 head residuals: {b['run']}", "",
          f"{len(clips)} val references / {len(order)} scenes. Measurement key: center_head. "
          f"Noise fitted on {b['n_train']} OOF traincal references / {b['train_scenes']} official-train scenes. "
          "No head, filter or diagnostic coefficient is fitted on val. Intervals: 95% scene bootstrap, "
          "1000 draws, seed 0. Exact saved-score support and replay are verified. "
          "[Full JSON](diagnostics.json), [fusion comparison](../../../val/" + b["tag"] + "/README.md).", "",
          "Variance uses tracks with at least three finite scored observations. Between-track means "
          "contain finite-track noise; within-track variation can contain correlated drift. The split is "
          "descriptive, not an identified irreducible-bias fraction. Lag-one pairs have gaps <=1.5 s.", "",
          "| class | input tier | observations / tracks | between-track variance % [95%] | "
          "raw lag-one rho [95%] | demeaned rho [95%] | median pair gap s [95%] |",
          "|---|---|---:|---|---|---|---|"]
    for row in result["profile"]:
        v, a = row["radial"], row["autocorrelation"]
        md.append(f"| {row['label']} | {scale_tier(b['run'])} | {v['n']} / {v['tracks']} | "
                  f"{display(v['between_fraction'], True)} | {display(a['raw']['rho'])} | "
                  f"{display(a['demeaned']['rho'])} | {display(a['gap_seconds'])} |")
    md += ["", "| class / motion | filter tier | finite / updates | mean NIS [95%] | "
           "radial 95% coverage [95%] | KF signed lag change m [95%] |",
           "|---|---|---:|---|---|---|"]
    for row in result["motion"]:
        if row["group"] not in ("static", "moving"):
            continue
        c = row["consistency"]
        md.append(f"| {row['label']} / {row['group']} | {method_tier(b['run'], 'kf')} | "
                  f"{row['n_finite']} / {c['n_updates']} | {display(c['mean_nis'])} | "
                  f"{display(c['radial_95_coverage'])} | "
                  f"{display(row['methods']['kf']['delta_lag_m'])} |")
    md += ["", "NIS is measured before gating/inflation/restart. Its nominal mean is 2 only under an "
           "unbiased Gaussian measurement and correct motion model. Static/moving error and lag, GT-input "
           "and strict-stationary controls, coverage and reset rates are in JSON. GT-conditioned controls "
           "are LiDAR oracle diagnostics; ordinary free-input fusion is an odometry upper bound.", ""]
    body = "\n".join(md)
    (destination / "README.md").write_text(body)
    run = p / "runs/s8"
    number = max([int(f.stem.split("_")[1]) for f in run.glob("HANDBACK_*.md")] + [0]) + 1
    handback = (f"# S8 hand-back {number}: fixed-head residual audit, {now()}\n\n" + body +
                f"\nRevision {provenance['revision']} on s/s8; dirty={provenance['dirty']!r}. "
                f"Exact replay maximum errors (metres): {maxima}. Tables and full provenance: "
                f"{destination.relative_to(CODE)}. Raw arrays: {out}. Command: "
                f".venv/bin/python eval/s8_head_residuals.py --project {p} --batch-tag {b['tag']}. "
                "D9: CV-selected settings conditional on upstream calibration, not nested CV. "
                "D10: descriptive variance split, not identified irreducible bias. "
                "D11: GT-conditioned controls are LiDAR oracle diagnostics. No fitting, no val selection. "
                "GPU-hours 0. Remaining producer dependencies are tracked in priority_state.json and STATUS.md.\n")
    (run / f"HANDBACK_{number}.md").write_text(handback)
    with (run / "STATUS.md").open("a") as fh:
        fh.write(f"\n- {now()} Published HANDBACK_{number}: head residual audit {b['run']}, "
                 f"{len(clips)} val references / {len(order)} scenes, exact replay; GPU-hours 0.\n")
    cohort = CODE / "docs/results/s8/val" / b["tag"] / "README.md"
    link = f"[Residual persistence and innovation audit](../../diagnosis/heads/{b['tag']}/README.md)."
    if cohort.exists() and link not in cohort.read_text():
        cohort.write_text(cohort.read_text() + "\n" + link + "\n")
    save(out / "DONE.json", dict(completed=now(), report=str(destination)))
    print(now(), "DONE head residuals", b["tag"], flush=True)


if __name__ == "__main__":
    main()
