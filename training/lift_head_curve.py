"""Scene-budget curve on frozen native UniDepth: 10/30/75/150/300/700 official train scenes.

S2-fitted inputs are excluded at every budget. The nested order was frozen before
these fits; each budget selects its own GBT/MLP settings by grouped training CV.
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

import numpy as np
from lift_head_workflow import Workflow, sha, write


def combine(workflow):
    p = workflow.p
    destination = p / "root/outputs/s10_train700/features/oracle_gt/unidepth_v2__native"
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / "shard000of001.npz"
    if path.exists():
        return
    sources = [p / f"root/outputs/{s}/features/oracle_gt/unidepth_v2__native" for s in
               ("s10_p1_unidepth_v2_traincal", "s10_extra_train")]
    parts = []
    hashes = {}
    for source in sources:
        files = sorted(source.glob("shard*.npz"))
        assert len(files) == 4
        for f in files:
            parts.append(dict(np.load(f)))
            hashes[str(f)] = sha(f)
    for part in parts:
        assert np.array_equal(part["names"], parts[0]["names"])
        assert np.array_equal(part["s2_keys"], parts[0]["s2_keys"])
    arrays = {k: parts[0][k] if k in ("names", "s2_keys") else np.concatenate([d[k] for d in parts])
              for k in parts[0]}
    keys = list(zip(arrays["clip"], arrays["track_id"]))
    assert len(keys) == len(set(keys)), "training feature sets must be disjoint"
    scenes = json.loads((p / "runs/s10/extended/scenes_700.json").read_text())
    assert set(arrays["scene"]) <= set(scenes)
    np.savez_compressed(path, **arrays)
    write(path.with_suffix(".npz.json"), {"schema": 2, "sources_sha256": hashes,
          "n_objects": len(keys), "nonempty_scenes": len(set(arrays["scene"])), "sha256": sha(path)})


def report(workflow, budgets, run="unidepth_v2/native", prefix="s10_curve_unidepth", relative="learning_curve"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    p, r = workflow.p, workflow.r
    target = workflow.w / "docs/results/s10" / relative
    target.mkdir(parents=True, exist_ok=True)
    records = {}
    sys.path.insert(0, str(workflow.w / "geometry"))
    from lift_head import tier_of
    tier = tier_of(run)
    speed = "CAN speed; dataset pose speed is excluded" if tier == "lidar_free" else "dataset ego-pose speed (LiDAR-map localization)"
    md = [f"# {run} learning curve ({tier})", "",
          ("One frozen, seeded, nested training-scene order (seed 543); oracle masks and frozen depth. "
          "All S2-fitted features are excluded, including at 150 scenes, so these points use a different "
           f"recipe from the primary full-feature head. Inputs include {speed}. "
          "Each point independently chooses hyperparameters using five scene-grouped training folds. "
          "Full val is reporting only; S4 frozen detection matching, all GT denominators, "
          "95% intervals from 1,000 val-scene draws. These intervals condition on this one training order, "
           "and do not measure variation across training subsets. Detector reference rows use the same objects."), "",
          "| selected train scenes | supervised scenes | nonempty train clips | training objects | class | head | tier | N val GT | R@2 [95%] | matched median m [95%] |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    from s2_stats import cell
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.1), sharey=True)
    for budget in budgets:
        folder = r / f"n{budget:03d}"
        result = json.loads((folder / "s4_metrics.json").read_text())
        cv = json.loads((p / f"root/outputs/{prefix}_n{budget:03d}/heads/oracle_gt/{run.replace('/', '__')}/cv.json").read_text())
        records[str(budget)] = {"fit": cv["meta"], "comparison": result}
        for label in ("car", "pedestrian"):
            for key in ("center_head", "center_head_mlp", "center_head_shuffled"):
                row = result["rows"][f"{run}/{key}:S4 detection"][label]
                md.append(f"| {budget} | {cv['meta']['n_scenes']} | {cv['meta']['n_clips']} | {cv['meta']['n_objects']} | {label} | {key} | {tier} | "
                          f"{row['n']} | {cell(row['metrics']['R@2'], True)} | {cell(row['metrics']['median_error'])} |")
        shutil.copy2(folder / "s4_comparison.md", target / f"n{budget:03d}.md")
    for ax, label in zip(axes, ("car", "pedestrian")):
        for key, title in (("center_head", "GBT"), ("center_head_mlp", "MLP"), ("center_head_shuffled", "Shuffled targets")):
            stats = [records[str(n)]["comparison"]["rows"][f"{run}/{key}:S4 detection"][label]["metrics"]["R@2"]
                     for n in budgets]
            y = np.array([s["value"] for s in stats]) * 100
            ax.errorbar(budgets, y, yerr=np.array([[s["value"] - s["low"], s["high"] - s["value"]] for s in stats]).T * 100,
                        marker="o", capsize=3, label=title)
        for model, style in (("pgd", ":"), ("fcos3d", "--")):
            stat = records[str(budgets[0])]["comparison"]["rows"][f"{model}:S4 detection"][label]["metrics"]["R@2"]
            ax.axhline(stat["value"] * 100, color="grey", ls=style, label=model.upper())
        ax.set(title=label.capitalize(), xlabel="Selected training scenes", xscale="log", ylim=(0, 100))
        ax.set_xticks(budgets, labels=[str(n) for n in budgets])
        ax.grid(alpha=.2)
    axes[0].set_ylabel("Full-val recall at 2 m (%)")
    axes[1].legend(fontsize=8, loc="lower right")
    fig.suptitle(f"{run}: training-scene budget\n{tier}, oracle masks, no S2-fitted features", fontsize=11)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(target / f"learning_curve.{ext}", dpi=180, bbox_inches="tight")
    plt.close(fig)
    md += ["", ("Training lists and dependency/feature/checkpoint hashes are in each fit metadata and command record. "
                "No head training uses a GPU. Extension inference cost is recorded separately in runs/s10/extended."), ""]
    body = "\n".join(md)
    (target / "README.md").write_text(body)
    write(target / "metrics.json", records)
    readme = workflow.w / "docs/results/s10/README.md"
    marker = f"[{run} learning curve]({relative}/README.md)"
    if marker not in readme.read_text():
        with readme.open("a") as f:
            f.write(f"\n{marker}: grouped training CV, S2-fitted inputs excluded.\n")
    workflow.publish(f"docs/results/s10/{relative}", f"Report {run} scene-budget curve through {max(budgets)} scenes", body)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    flow = Workflow(args.project, "learning_curve")
    flow.wait_p1()
    p, r = flow.p, flow.r
    source = "s10_p1_unidepth_v2_val"
    val_clips = p / "runs/s1/lists/val.json"
    train_clips = p / "runs/s1/lists/traincal.json"
    completed = []
    for n in (10, 30, 75, 150, 300, 700):
        if n > 150 and not (r / "extra_features.done").exists():
            while not (p / "runs/s10/extended/inference_complete.json").exists():
                flow.status("Curve points 300/700 wait for complementary train-only masks/depth; no CPU/GPU held")
                time.sleep(600)
            extra = p / "runs/s10/extended/extra550_clips.json"
            env = flow.env("s10_extra_train", extra)
            jobs = [([flow.python, "geometry/lift.py", "unidepth_v2", "native", "oracle_gt"],
                     dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
            flow.command("extra_lift", [], env, parallel=jobs)
            jobs = [([flow.python, "training/lift_head_features.py", "unidepth_v2/native", "--src", "s10_extra_train"],
                     dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
            flow.command("extra_features", [], env, parallel=jobs)
        if n > 150:
            combine(flow)
        fit_set = f"s10_curve_unidepth_n{n:03d}"
        val_set = fit_set + "_val"
        out = p / "root/outputs" / val_set
        for sub in ("masks", "recon", "cache", "features"):
            flow.link(p / "root/outputs" / source / sub, out / sub)
        flow.link(p / f"root/outputs/{source}/lifted/oracle_gt/unidepth_v2/native",
                  out / "lifted/oracle_gt/unidepth_v2/native")
        folder = r / f"n{n:03d}"
        folder.mkdir(exist_ok=True)
        env = flow.env(fit_set, train_clips if n <= 150 else p / "runs/s10/extended/train700_all.json")
        flow.command(f"n{n:03d}_fit", [flow.python, "training/lift_head_train.py", "unidepth_v2/native", "--split", "train",
                     "--scene-list", str(p / f"runs/s10/extended/scenes_{n:03d}.json"), "--features-from",
                     "s10_p1_unidepth_v2_traincal" if n <= 150 else "s10_train700", "--without-s2", "--primary-only"], env)
        env = flow.env(val_set, val_clips)
        flow.command(f"n{n:03d}_apply", [flow.python, "training/lift_head_apply.py", "unidepth_v2/native",
                     "--src", source, "--heads", fit_set, "--positive-control"], env)
        flow.command(f"n{n:03d}_score", [flow.python, "training/lift_head_compare.py", "unidepth_v2/native", "--project", str(p),
                     "--out", str(folder), "--keys", "center_head", "center_head_mlp", "center_head_shuffled"], env)
        completed.append(n)
        if n in (150, 300, 700):
            flow.sync()
            report(flow, completed)
    flow.status("Native UniDepth learning curve complete through all 700 official training scenes")
    (r / "complete.done").write_text("700-scene curve published\n")


if __name__ == "__main__":
    main()
