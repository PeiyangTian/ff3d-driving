"""Apply every P1 head to every P1 source, preserving all controls and feature ablations.

Aggregated S10 sets link frozen source features/heads read-only; all new predictions
and score rows belong to the matrix set. No fitting or validation selection occurs.
"""
import argparse
import shutil
from pathlib import Path

from lift_head_priority import MODELS
from lift_head_workflow import Workflow


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    flow = Workflow(args.project, "source_matrix")
    flow.wait_p1()
    p, w, r = flow.p, flow.w, flow.r
    runs = [run for group in MODELS.values() for run in group]
    val_set, head_set = "s10_p1_matrix_val", "s10_p1_matrix_heads"
    output = p / "root/outputs" / val_set
    for sub in ("masks", "recon", "cache"):
        flow.link(p / f"root/outputs/val/{sub}", output / sub)
    for model, group in MODELS.items():
        for run in group:
            flow.link(p / f"root/outputs/s10_p1_{model}_val/features/oracle_gt/{run.replace('/', '__')}",
                      output / f"features/oracle_gt/{run.replace('/', '__')}")
            flow.link(p / f"root/outputs/s10_p1_{model}_traincal/heads/oracle_gt/{run.replace('/', '__')}",
                      p / f"root/outputs/{head_set}/heads/oracle_gt/{run.replace('/', '__')}")
    env = flow.env(val_set, p / "runs/s1/lists/val.json")
    for model, group in MODELS.items():
        for run in group:
            flow.command("apply_" + run.replace("/", "_"), [flow.python, "training/lift_head_apply.py", run,
                         "--src", f"s10_p1_{model}_val", "--heads", head_set, "--positive-control",
                         "--cross", *[other for other in runs if other != run]], env)
    basic = ["center", "center_prior", "center_prior_fit", "center_bbox_ray", "center_extent", "center_q", "center_core",
             "center_head", "center_head_mlp", "center_head_no_ground", "center_head_median_only", "center_head_no_ring",
             "center_head_no_s2", "center_head_no_scale", "center_head_no_depth_shape", "center_head_class_only",
             "center_head_shuffled", "control_truth"]
    for start in range(0, len(runs), 4):
        jobs = []
        for run in runs[start:start + 4]:
            cross = [f"{key}_x_{other.replace('/', '_')}" for other in runs if other != run
                     for key in ("center_head", "center_head_no_scale", "center_head_no_depth_shape")]
            jobs.append(([flow.python, "training/lift_head_score.py", "oracle_gt", run + "+head", "--keys",
                          ",".join(basic + cross), "--split", "val", "--name", "head_" + run.replace("/", "_")],
                         dict(env, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")))
        flow.command(f"score_{start:02d}", [], env, parallel=jobs)
    flow.command("report", [flow.python, "training/lift_head_report.py", *runs, "--heads", head_set,
                 "--out", str(r / "report"), "--label", "REAL FULL VAL source matrix"], env)
    target = w / "docs/results/s10/source_matrix"
    target.mkdir(parents=True, exist_ok=True)
    for name in ("tables.md", "headline.md", "importance.png", "importance.pdf", "calibration.png", "calibration.pdf"):
        shutil.copy2(r / "report" / name, target / name)
    readme = w / "docs/results/s10/README.md"
    line = "[Train-source by test-source matrix](source_matrix/tables.md)"
    if line not in readme.read_text():
        with readme.open("a") as f:
            f.write(f"\n{line}: both classes; full features, no scale and no depth shape; tier labels and scene intervals.\n")
    body = ((target / "headline.md").read_text() + "\nFull controls, ablations and source matrices: "
            "docs/results/s10/source_matrix/tables.md. Frozen traincal heads; no refitting or val selection. "
            "Full val 2,887 clips/150 scenes; 5,767 cars and 2,143 pedestrians. GPU hours: 0. "
            "D6 upstream-calibration-conditioned CV and D7 complete-cache readiness apply. "
            "Reproduction commands and code hashes: runs/s10/source_matrix.\n")
    flow.publish("docs/results/s10/source_matrix", "Report full-val E6 source transfer matrices and controls", body)
    (r / "complete.done").write_text("Source matrix published\n")


if __name__ == "__main__":
    main()
