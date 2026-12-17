"""Complete the source matrix with all frozen priority and secondary heads; no refits.

Yields to learning-curve and ready detector-transfer priorities. Oracle identity
scoring preserves all GT denominators; its unbounded errors are not S4 matched errors.
Usage: python training/lift_head_matrix_all.py --project /.../cs543 [--report-only]
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

import numpy as np
from lift_head_priority import MODELS
from lift_head_workflow import Workflow, sha, write


def report(flow, runs, val_set, head_set):
    sys.path.insert(0, str(flow.w / "geometry"))
    import lift_head_report as renderer
    from lift_head import tier_of
    rows, cohorts, audits = {}, {}, {}
    for run in runs:
        folder = flow.p / f"root/outputs/{val_set}/eval/oracle_gt/rows/head_{run.replace('/', '_')}"
        tag = run.replace("/", "_") + "+head__"
        rows[run] = {f.stem[len(tag):]: renderer.read_rows(f) for f in sorted(folder.glob(tag + "*.csv"))}
        cohorts[run] = json.loads((folder / "cohort.json").read_text())
        assert len(cohorts[run]["scenes"]) == 150 and len(cohorts[run]["clips"]) == 2887
        truth = rows[run]["control_truth"]
        assert len(truth) == 7910
        assert {label: sum(r["label"] == label for r in truth) for label in ("car", "pedestrian")} == {"car": 5767, "pedestrian": 2143}
        identity = [(r["clip"], r["ann_token"]) for r in truth]
        assert all([(r["clip"], r["ann_token"]) for r in values] == identity for values in rows[run].values())
        finite = np.array([r["err"] for r in truth])
        finite = finite[np.isfinite(finite)]
        assert len(finite) and finite.max() < 1e-8, (run, finite.max())
        head = flow.p / f"root/outputs/{head_set}/heads/oracle_gt/{run.replace('/', '__')}"
        audits[run] = {"meta": json.loads((head / "cv.json").read_text())["meta"], "heads_sha256": sha(head / "heads.pkl"),
                       "N_GT": 7910, "truth_anchors": len(finite), "max_truth_error_m": float(finite.max()),
                       "row_sha256": {f.name: sha(f) for f in folder.glob("*.csv")}}
    target = flow.r / "report"
    target.mkdir(exist_ok=True)
    md = ["# All-source E6 transfer matrix", "",
          ("All frozen priority and secondary traincal heads; no refits or val selection. Official val: 2,887 clips / "
           "150 scenes, 5,767 cars and 2,143 pedestrians. Oracle masks and fixed annotation identities are used. "
           "Errors condition on finite estimates and are unbounded; they must not be compared with S4's 4 m "
           "matched medians. Missing estimates count as recall misses. Intervals use 1,000 paired scene draws, "
           "seed 0, including empty clusters. LiDAR-free test columns use CAN speed even when applying a head "
           "trained on pose speed. D6: grouped head CV conditions on upstream traincal calibration."), "",
          ("Each cell reports its own test-source support. The source-specific available-anchor positive control "
           "passed below 1e-8 m; counts and head/row hashes are retained in provenance.json. Full features, "
           "no-scale and strict no-depth-shape heads are compared for both classes. Primary and secondary "
           "tables retain their other ablations and controls."), "",
          "| training source | tier | supervised scenes | training clips | training objects | cars | pedestrians |",
          "|---|---|---|---|---|---|---|"]
    for run in runs:
        m = audits[run]["meta"]
        md.append(f"| {run} | {tier_of(run)} | {m['n_scenes']} | {m['n_clips']} | {m['n_objects']} | "
                  f"{m['n_by_class'].get('car', 0)} | {m['n_by_class'].get('pedestrian', 0)} |")
    md += [""] + renderer.cross_matrix(runs, rows, {r: tier_of(r) for r in runs}, 1000, cohorts)
    (target / "tables.md").write_text("\n".join(md) + "\n")
    write(target / "provenance.json", audits)
    headline = ["# All-source matrix checkpoint", "",
                ("726 source/feature/class cells: 11 train sources x 11 test sources x 3 feature policies x 2 classes. "
                 "Full val, 2,887 clips/150 scenes. The following full-feature diagonals and two predeclared "
                 "CUT3R/native transfers are illustrative fixed rows, not validation-selected winners. "
                 "Oracle identities, unbounded finite errors; 1,000 scene draws, seed0. No new fits or GPU use."), "",
                "| trained on | tested on | test tier | class | N GT (contributing scenes) | R@2 [95%] | median BEV m [95%] |",
                "|---|---|---|---|---|---|---|"]
    examples = [(run, run) for run in runs] + [("cut3r/lidar", "unidepth_v2/native"), ("unidepth_v2/native", "cut3r/lidar")]
    for train, test in examples:
        renderer.SCENE_ORDER = cohorts[test]["scenes"]
        key = "center_head" if train == test else "center_head_x_" + train.replace("/", "_")
        for label in ("car", "pedestrian"):
            values = renderer.stats([r for r in rows[test][key] if r["label"] == label], 1000)
            headline.append(f"| {train} | {test} | {tier_of(test)} | {label} | {values[0]} | {values[4]} | {values[6]} |")
    (target / "headline.md").write_text("\n".join(headline) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True, type=Path)
    ap.add_argument("--report-only", action="store_true")
    args = ap.parse_args()
    flow = Workflow(args.project, "source_matrix_all")
    p, w, r = flow.p, flow.w, flow.r
    val_set, head_set = "s10_all_matrix_val", "s10_all_matrix_heads"
    if (r / "complete.done").exists():
        return
    while not all((p / f"runs/s10/{name}/complete.done").exists() for name in ("learning_curve", "secondary", "source_matrix")):
        flow.status("All-source matrix queued behind extended learning curve and secondary publication; no resources held")
        time.sleep(600)
    parents = {run: (f"s10_p1_{model}_val", f"s10_p1_{model}_traincal") for model, group in MODELS.items() for run in group}
    for run in json.loads((p / "runs/s10/secondary/cohort.json").read_text())["runs"]:
        assert run not in parents
        parents[run] = ("s10_secondary_val", "s10_secondary_traincal")
    runs = list(parents)
    assert len(runs) == 11
    if args.report_only:
        report(flow, runs, val_set, head_set)
        return

    def priority():
        while (p / "runs/s10/detector_transfer/pinned_mask_inputs.json").exists() and not (p / "runs/s10/detector_transfer/primary_transfer.done").exists():
            flow.status("All-source matrix yields to ready primary detector transfers; no CPU/GPU held")
            time.sleep(600)

    flow.sync()
    output = p / f"root/outputs/{val_set}"
    for sub in ("masks", "recon", "cache"):
        flow.link(p / f"root/outputs/val/{sub}", output / sub)
    for run, (val, head) in parents.items():
        flow.link(p / f"root/outputs/{val}/features/oracle_gt/{run.replace('/', '__')}", output / f"features/oracle_gt/{run.replace('/', '__')}")
        flow.link(p / f"root/outputs/{head}/heads/oracle_gt/{run.replace('/', '__')}", p / f"root/outputs/{head_set}/heads/oracle_gt/{run.replace('/', '__')}")
    env = flow.env(val_set, p / "runs/s1/lists/val.json")
    for run, (val, _) in parents.items():
        priority()
        flow.command("apply_" + run.replace("/", "_"), [flow.python, "training/lift_head_apply.py", run, "--src", val,
                     "--heads", head_set, "--positive-control", "--cross", *[other for other in runs if other != run]], env)
    for start in range(0, len(runs), 4):
        priority()
        jobs = []
        for run in runs[start:start+4]:
            keys = ["center_head", "center_head_no_scale", "center_head_no_depth_shape", "control_truth"]
            keys += [f"{key}_x_{other.replace('/', '_')}" for other in runs if other != run
                     for key in ("center_head", "center_head_no_scale", "center_head_no_depth_shape")]
            jobs.append(([flow.python, "training/lift_head_score.py", "oracle_gt", run+"+head", "--keys", ",".join(keys),
                          "--split", "val", "--name", "head_"+run.replace("/", "_")], env))
        flow.command(f"score_{start:02d}", [], env, parallel=jobs)
    priority()
    flow.command("report", [flow.python, "training/lift_head_matrix_all.py", "--project", str(p), "--report-only"], env)
    target = w / "docs/results/s10/source_matrix_all"
    target.mkdir(parents=True, exist_ok=True)
    for name in ("tables.md", "provenance.json", "headline.md"):
        shutil.copy2(r / "report" / name, target / name)
    line = "[All eleven source/scale transfer matrices](source_matrix_all/tables.md)"
    readme = w / "docs/results/s10/README.md"
    if line not in readme.read_text():
        with readme.open("a") as f:
            f.write(f"\n{line}: CUT3R, priority models and all three scale tiers; both classes, three feature policies.\n")
    body = ((target / "headline.md").read_text() + "\nFull matrices: docs/results/s10/source_matrix_all/tables.md. "
            "Frozen traincal heads, no new fits. GPU hours0. "
            "Commands and hashes: runs/s10/source_matrix_all.\n")
    flow.publish("docs/results/s10/source_matrix_all", "Report combined eleven-source E6 transfer matrices", body)
    (r / "complete.done").write_text("All-source matrices published\n")


if __name__ == "__main__":
    main()
