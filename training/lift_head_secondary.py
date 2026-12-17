"""Finish the original E6 CUT3R, train-selected CAN fusion and odometry-upper-bound rows.

Planner's four-source priority and first four scene-budget points run first. S2's
training-only selected free scales and all calibration JSONs are frozen on entry.
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

from lift_head_workflow import Workflow, sha, write


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    flow = Workflow(args.project, "secondary")
    flow.wait_p1()
    p, w, r = flow.p, flow.w, flow.r
    while not (p / "runs/s10/learning_curve/n150_score.done").exists():
        flow.status("Original CUT3R/CAN/odometry variants queued behind the first UniDepth scene-budget curve")
        time.sleep(600)
    cohorts = {kind: json.loads((p / f"runs/s1/lists/{kind}.json").read_text()) for kind in ("traincal", "val")}
    for stem in ("center", "depth", "scale_fusion"):
        destination = r / f"{stem}_traincal.json"
        if not destination.exists():
            shutil.copy2(p / f"runs/s2/params/{stem}_traincal.json", destination)
    best_path = r / "best_free_traincal.txt"
    if not best_path.exists():
        shutil.copy2(p / "runs/s2/best_free_traincal.txt", best_path)
    best = dict(line.split() for line in best_path.read_text().splitlines() if line.strip())
    sys.path.insert(0, str(w / "geometry"))
    from lift_head import tier_of
    assert all(tier_of(f"{m}/{best[m]}") == "lidar_free" for m in ("cut3r", "vggt"))
    runs = ["cut3r/lidar", f"cut3r/{best['cut3r']}", f"vggt/{best['vggt']}", "cut3r/ego_motion", "vggt/ego_motion"]
    required = {"cut3r", "vggt"}
    for model in ("cut3r", "vggt"):
        scale = best[model].removesuffix("_rc")
        if scale.startswith(("fused_", "mono_depth")):
            required.add(scale.split(".", 1)[1] if "." in scale else "dav2_metric")
    while any(not (p / f"root/outputs/{kind}/recon/{model}/{c['clip_id']}.npz").exists()
              for kind, clips in cohorts.items() for model in required for c in clips):
        flow.status(f"Secondary E6 waits for complete {sorted(required)} caches; no resources held")
        time.sleep(600)
    write(r / "cohort.json", {"runs": runs, "traincal": {"clips": 2898, "scenes": 150},
          "val": {"clips": 2887, "scenes": 150}, "S2_selected_scales": best,
          "frozen_parameter_sha256": {str(f): sha(f) for f in r.glob("*_traincal.*")},
          "priority": "original E6 variants after planner P1 and native UniDepth 10/30/75/150 points",
          "ego_motion_tier": "odometry_upper_bound (dataset poses use LiDAR-map localization)"})
    env = flow.env("s10_secondary_traincal", p / "runs/s1/lists/traincal.json", r / "center_traincal.json")
    env.update(FIT_SET="traincal", FIT_SPLIT="train", EVAL_SET="val", EVAL_SPLIT="val",
               FIT_CLIPS=str(p / "runs/s1/lists/traincal.json"), EVAL_CLIPS=str(p / "runs/s1/lists/val.json"),
               FIT_OUTPUT_SET="s10_secondary_traincal", EVAL_OUTPUT_SET="s10_secondary_val",
               CENTER_PARAMS=str(r / "center_traincal.json"), DEPTH_PARAMS=str(r / "depth_traincal.json"),
               FUSION_PARAMS=str(r / "scale_fusion_traincal.json"), RUNS=" ".join(runs),
               REPORT_DIR=str(r / "report"), LABEL="REAL FULL VAL CUT3R and scale-tier variants", NPROC="4", TRAIN_JOBS="1")
    env.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    for phase in ("link", "lift_fit", "features_fit", "train", "lift_eval", "features_eval", "apply", "eval", "report"):
        flow.command(phase, ["bash", "training/lift_head_server.sh", phase], env)
    score_env = flow.env("s10_secondary_val", p / "runs/s1/lists/val.json", r / "center_traincal.json")
    flow.command("s4_score", [flow.python, "training/lift_head_compare.py", *runs, "--project", str(p), "--out", str(r)], score_env)
    target = w / "docs/results/s10/secondary"
    target.mkdir(parents=True, exist_ok=True)
    for name in ("tables.md", "headline.md", "importance.png", "importance.pdf", "calibration.png", "calibration.pdf"):
        shutil.copy2(r / "report" / name, target / name)
    for name in ("cohort.json", "s4_comparison.md", "s4_metrics.json", "best_free_traincal.txt"):
        shutil.copy2(r / name, target / name)
    readme = w / "docs/results/s10/README.md"
    line = "[Original E6 CUT3R and scale tiers](secondary/tables.md)"
    if line not in readme.read_text():
        with readme.open("a") as f:
            f.write(f"\n{line}: train-selected CAN fusion and dataset-odometry upper bounds, all ablations/controls.\n")
    body = (target / "headline.md").read_text() + "\nS4 matched comparison: " + (target / "s4_comparison.md").read_text()
    flow.publish("docs/results/s10/secondary", "Report original E6 CUT3R and explicit scale-tier variants", body +
                 "\nFitting: official traincal only, scene-grouped CV conditional on frozen upstream training priors (D6). "
                 "Complete per-model cache audit (D7). GPU hours for head fits: 0. Shared change: same S3 zero-prior "
                 "fallback for non-target labels in geometry/lift.py; car/pedestrian behavior unchanged.\n")
    (r / "complete.done").write_text("Original E6 secondary variants published\n")


if __name__ == "__main__":
    main()
