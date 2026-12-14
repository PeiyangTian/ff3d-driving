"""Complete the 10/30/75/150-scene curves for the other five P1 source-scale runs.

The native UniDepth first curve runs first; all these fits share its predeclared
scene order and exclusion of fitted S2 inputs, with no GPU training.
"""
import argparse
import time
from pathlib import Path

from lift_head_curve import report
from lift_head_priority import MODELS
from lift_head_workflow import Workflow


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    master = Workflow(args.project, "learning_curves_more")
    master.wait_p1()
    p = master.p
    while not (p / "runs/s10/learning_curve/n150_score.done").exists():
        master.status("Other-source curves queued behind native UniDepth's 10/30/75/150-scene points")
        time.sleep(600)
    for model, runs in MODELS.items():
        if model == "unidepth_v2":
            continue
        for run in runs:
            name = run.replace("/", "_")
            flow = Workflow(p, f"learning_curve_{name}")
            source = f"s10_p1_{model}_val"
            prefix = f"s10_curve_{name}"
            completed = []
            for n in (10, 30, 75, 150):
                fit_set = f"{prefix}_n{n:03d}"
                val_set = fit_set + "_val"
                output = p / "root/outputs" / val_set
                for sub in ("masks", "recon", "cache", "features"):
                    flow.link(p / f"root/outputs/{source}/{sub}", output / sub)
                flow.link(p / f"root/outputs/{source}/lifted/oracle_gt/{run}", output / f"lifted/oracle_gt/{run}")
                folder = flow.r / f"n{n:03d}"
                folder.mkdir(exist_ok=True)
                center = p / f"runs/s10/priority/{model}/center_traincal.json"
                env = flow.env(fit_set, p / "runs/s1/lists/traincal.json", center)
                flow.command(f"n{n:03d}_fit", [flow.python, "training/lift_head_train.py", run, "--split", "train",
                             "--scene-list", str(p / f"runs/s10/extended/scenes_{n:03d}.json"), "--features-from",
                             f"s10_p1_{model}_traincal", "--without-s2", "--primary-only"], env)
                env = flow.env(val_set, p / "runs/s1/lists/val.json", center)
                flow.command(f"n{n:03d}_apply", [flow.python, "training/lift_head_apply.py", run,
                             "--src", source, "--heads", fit_set, "--positive-control"], env)
                flow.command(f"n{n:03d}_score", [flow.python, "training/lift_head_compare.py", run, "--project", str(p),
                             "--out", str(folder), "--keys", "center_head", "center_head_mlp", "center_head_shuffled"], env)
                completed.append(n)
            report(flow, completed, run, prefix, f"learning_curves/{name}")
            (flow.r / "complete.done").write_text("Four scene-budget points published\n")
    (master.r / "complete.done").write_text("All five additional source-scale curves published\n")


if __name__ == "__main__":
    main()
