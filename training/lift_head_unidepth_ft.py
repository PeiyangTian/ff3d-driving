"""Unattended S14-cache follow-up: traincal head, full-val paired range tables."""
import csv
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np

from lift_head_workflow import Workflow, cpu_slot

P = Path("/mnt/workspace/users/tianjun/research/cs543")
R = P / "runs/s10"
RUN = "unidepth_v2_ft/native"
TABLE = P / "wt/s10/docs/results/s10/budget/C_unidepth_ft.md"
STAGE = "setup"


class QuietWorkflow(Workflow):
    def status(self, message):
        print(message, flush=True)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=1) + "\n")
    temp.replace(path)


def read_rows(path):
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        for key in ("err", "radial", "lateral", "range"):
            row[key] = float(row[key])
        for key in tuple(row):
            if key.startswith("hit@"):
                row[key] = float(row[key] == "True")
    return rows


def report(folder):
    sys.path.insert(0, str(P / "wt/s10/geometry"))
    from s2_stats import SceneBootstrap, cell, interval, object_summary

    clips = json.loads((P / "runs/s4/val-clips.json").read_text())
    scenes = sorted({clip["scene"] for clip in clips})
    bootstrap = SceneBootstrap(scenes, 1000, seed=0)
    paths = {
        "fine_tuned": folder / "s4_rows/unidepth_v2_ft_native__center_head__s10_s4.csv",
        "zero_shot": R / "priority/unidepth_v2/s4_rows/unidepth_v2_native__center_head__s10_s4.csv",
        **{model: P / f"root/outputs/val/eval/det3d/s4/{model}_native__center_prior.csv"
           for model in ("pgd", "fcos3d")},
    }
    rows = {name: read_rows(path) for name, path in paths.items()}
    def identity(row):
        return row["clip"], row["ann_token"], row["label"]
    keys = [identity(row) for row in rows["fine_tuned"]]
    assert len(keys) == 7910
    for name in ("zero_shot", "pgd", "fcos3d"):
        mapping = {identity(row): row for row in rows[name]}
        rows[name] = [mapping[key] for key in keys]
    output = {"clips": len(clips), "scenes": len(scenes), "bootstrap_draws": 1000,
              "bootstrap_seed": 0, "rows": []}
    md = ["# Fine-tuned UniDepth V2: traincal head on full val", "",
          ("S14's single-image unidepth_v2_ft uses native scale. Its depth fine-tuning used official train "
           "scenes outside traincal and LiDAR depth supervision. The lifting head uses traincal only, primary "
           "features, CAN speed, and five scene-grouped training folds. GBT settings are selected using training "
           "CV only; val is reporting only. Zero-shot UniDepth uses the frozen primary traincal head."), "",
          ("Oracle masks are privileged inputs for both lifting heads. Both are LiDAR-free at inference, with "
           "LiDAR-supervised depth fine-tuning explicitly distinguished from zero-shot depth. PGD and FCOS3D "
           "use their original camera detector outputs. All methods use S4's frozen detection matching on "
           "the same 2,887 val clips / 150 scenes, 5,767 cars and 2,143 pedestrians. Every eligible GT object "
           "remains in recall denominators, including missing estimates. Error medians condition on 4 m "
           "matches. Intervals use 1,000 paired val-scene draws, seed 0, including empty scenes."), "",
          "| range m | class | N GT | fine-tuned R@2 [95%] | zero-shot R@2 [95%] | paired FT minus zero points [95%] | PGD R@2 [95%] | FCOS3D R@2 [95%] | fine-tuned matched median m [95%] |",
          "|---|---|---|---|---|---|---|---|---|"]
    bins = [("all", 0, np.inf), ("0-10", 0, 10), ("10-20", 10, 20),
            ("20-30", 20, 30), ("30-40", 30, 40), ("40+", 40, np.inf)]
    for title, lo, hi in bins:
        for label in ("car", "pedestrian"):
            chosen = [i for i, row in enumerate(rows["fine_tuned"])
                      if row["label"] == label and lo <= row["range"] < hi]
            if not chosen:
                md.append(f"| {title} | {label} | 0 | -- | -- | -- | -- | -- | -- |")
                continue
            selections = {name: [values[i] for i in chosen] for name, values in rows.items()}
            stats = {name: object_summary(values, bootstrap) for name, values in selections.items()}
            a, b = selections["fine_tuned"], selections["zero_shot"]
            delta = 100 * np.array([x["hit@2"] - y["hit@2"] for x, y in zip(a, b)])
            paired = interval(*bootstrap.samples(delta, [row["scene"] for row in a], "mean"))
            output["rows"].append({"range": title, "class": label, "n": len(chosen),
                                   "metrics": stats, "paired_R@2_points": paired})
            md.append(f"| {title} | {label} | {len(chosen)} | "
                      + " | ".join([cell(stats["fine_tuned"]["R@2"], True),
                                    cell(stats["zero_shot"]["R@2"], True), cell(paired, signed=True),
                                    cell(stats["pgd"]["R@2"], True), cell(stats["fcos3d"]["R@2"], True),
                                    cell(stats["fine_tuned"]["median_error"])]) + " |")
    TABLE.parent.mkdir(parents=True, exist_ok=True)
    TABLE.write_text("\n".join(md) + "\n")
    write(TABLE.with_suffix(".json"), output)


def main():
    global STAGE
    while not (P / "gates/s14_recon_ready").exists():
        time.sleep(600)
    flow = QuietWorkflow(P, "budget_4")
    sets = {split: f"s10_unidepth_ft_{split}" for split in ("traincal", "val")}
    for split, output_set in sets.items():
        flow.sync()
        out = P / "root/outputs" / output_set
        for sub in ("masks", "recon", "cache"):
            flow.link(P / f"root/outputs/{split}/{sub}", out / sub)
        env = flow.env(output_set, P / f"runs/s1/lists/{split}.json")
        STAGE = f"{split}_lift"
        jobs = [([flow.python, "geometry/lift.py", "unidepth_v2_ft", "native", "oracle_gt"],
                 dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
        flow.command(STAGE, [], env, parallel=jobs)
        STAGE = f"{split}_features"
        jobs = [([flow.python, "training/lift_head_features.py", RUN, "--src", output_set],
                 dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
        flow.command(STAGE, [], env, parallel=jobs)
    STAGE = "train"
    env = flow.env(sets["traincal"], P / "runs/s1/lists/traincal.json")
    flow.command(STAGE, [flow.python, "training/lift_head_budget.py", "--fit-run", RUN,
                        "--mask-source", "oracle_gt"], env)
    STAGE = "apply"
    env = flow.env(sets["val"], P / "runs/s1/lists/val.json")
    flow.command(STAGE, [flow.python, "training/lift_head_apply.py", RUN, "--src", sets["val"],
                        "--heads", sets["traincal"]], env)
    STAGE = "score"
    folder = R / "budget_4/scored"
    flow.command(STAGE, [flow.python, "training/lift_head_compare.py", RUN, "--project", str(P),
                        "--out", str(folder), "--keys", "center_head"], env)
    STAGE = "table"
    flow.sync()
    with cpu_slot(P):
        report(folder)
    readme = P / "wt/s10/docs/results/s10/README.md"
    with readme.open("a") as stream:
        stream.write("\n[Fine-tuned UniDepth head: paired full-val range table](budget/C_unidepth_ft.md).\n")
    with (R / "STATUS.md").open("a") as stream:
        stream.write(f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished S14 UniDepth fine-tuned head and paired range table; docs/results/s10/budget/C_unidepth_ft.md. CPU-only.\n")
    previous_failure = R / "FAILED_4"
    if previous_failure.exists():
        previous_failure.replace(R / "FAILED_4_RESOLVED")
    write(P / "gates/s10_done_4", {"table": str(TABLE), "finished": time.strftime('%Y-%m-%dT%H:%M:%S%z')})


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        attempts = R / "budget_4_attempts.json"
        counts = json.loads(attempts.read_text()) if attempts.exists() else {}
        counts[STAGE] = counts.get(STAGE, 0) + 1
        write(attempts, counts)
        write(R / "FAILED_4", {"step": STAGE, "attempt": counts[STAGE], "error": str(error),
                               "traceback": traceback.format_exc()})
        raise
