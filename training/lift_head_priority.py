"""Planner-priority E6 runner: publish each ready depth source on full val before secondary work.

Usage: .venv/bin/python -u training/lift_head_priority.py --project /.../cs543
Complete cache audits may precede an aggregate upstream gate; this is recorded explicitly (D7).
No model, threshold, feature set or hyperparameter is selected from validation.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import time
from datetime import datetime
from pathlib import Path

MODELS = {
    "unidepth_v2": ["unidepth_v2/native"],
    "pi3": ["pi3/lidar", "pi3/mono_depth.unidepth_v2"],
    "vggt": ["vggt/lidar", "vggt/mono_depth.unidepth_v2"],
    "lidar_oracle": ["lidar_oracle/native"],
}


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def write(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1) + "\n")
    tmp.replace(path)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--models", nargs="+", default=list(MODELS))
    args = ap.parse_args()
    p, w = args.project, args.project / "wt/s10"
    root, record = p / "root", p / "runs/s10/priority"
    record.mkdir(parents=True, exist_ok=True)
    os.environ.update(CUDA_VISIBLE_DEVICES="", GIT_AUTHOR_NAME="juntian", GIT_AUTHOR_EMAIL="ff3d-research-client",
                      GIT_COMMITTER_NAME="juntian", GIT_COMMITTER_EMAIL="ff3d-research-client")
    python = str(w / ".venv/bin/python")
    from nuscenes.utils.splits import train, val

    cohorts = {k: json.loads((p / f"runs/s1/lists/{k}.json").read_text()) for k in ("traincal", "val")}
    assert len(cohorts["traincal"]) == 2898 and len(cohorts["val"]) == 2887
    assert {c["scene"] for c in cohorts["traincal"]} <= set(train)
    assert {c["scene"] for c in cohorts["val"]} <= set(val)

    def status(message):
        print(now(), message, flush=True)
        with (p / "runs/s10/STATUS.md").open("a") as f:
            f.write(f"\n- {now()} {message}\n")

    def command(argv, folder, tag, env):
        marker = folder / f"{tag}.done"
        if marker.exists():
            return
        with (folder / f"{tag}.log").open("a") as log:
            pull = subprocess.run(["git", "pull", "--quiet", "--no-rebase", "--no-edit", "origin", "final"], cwd=w,
                                  env=env, stdout=log, stderr=log, check=False)
            if pull.returncode:
                raise RuntimeError(f"final merge failed before {tag}")
            status(f"P1 {folder.name}: {tag}")
            start = time.monotonic()
            result = subprocess.run(argv, cwd=w, env=env, stdout=log, stderr=log, check=False)
            write(folder / f"{tag}.command.json", {"argv": argv, "environment": {k: v for k, v in env.items()
                  if k.startswith(("FF3D_", "FIT_", "EVAL_")) or k in ("RUNS", "CENTER_PARAMS", "NPROC", "REPORT_DIR")},
                  "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=w, text=True).strip(),
                  "seconds": time.monotonic() - start, "returncode": result.returncode, "finished": now()})
            if result.returncode:
                raise RuntimeError(f"{tag} failed: {folder}/{tag}.log")
        marker.write_text(now() + "\n")

    def publish(folder, model):
        target = w / f"docs/results/s10/priority/{model}"
        target.mkdir(parents=True, exist_ok=True)
        for name in ("tables.md", "headline.md", "importance.png", "calibration.png"):
            shutil.copy2(folder / "report" / name, target / name)
        for name in ("importance.pdf", "calibration.pdf"):
            if (folder / "report" / name).exists():
                shutil.copy2(folder / "report" / name, target / name)
        for name in ("cohort.json", "center_traincal.json"):
            shutil.copy2(folder / name, target / name)
        for name in ("s4_comparison.md", "s4_comparison.json"):
            if (folder / name).exists():
                shutil.copy2(folder / name, target / name)
        body = ["# E6 current results", "", ("Full official val: 2,887 clips / 150 scenes. "
                "Training uses the 150 traincal scenes. Oracle-mask results are conditional on oracle masks; "
                "the S4 comparison separately uses detection-mode matching and errors conditional on 4 m matches. "
                "Validation is reporting only. Results are published source by source in planner priority order."), ""]
        for item in MODELS:
            done = w / f"docs/results/s10/priority/{item}/headline.md"
            if done.exists():
                body += [f"## {item}", "", done.read_text(),
                         f"[Full tables](priority/{item}/tables.md) · [S4 comparison](priority/{item}/s4_comparison.md)", ""]
        (w / "docs/results/s10/README.md").write_text("\n".join(body))
        n = max([int(f.stem.split("_")[1]) for f in (p / "runs/s10").glob("HANDBACK_*.md")] + [0]) + 1
        text = (f"# S10 hand-back {n}: full-val {model}, {now()}\n\n" + "\n".join(body)
                + "\nD3: complete 150-scene traincal and val lists, no availability subset. "
                "D6: CV conditions on upstream S2 train priors; not nested upstream calibration. "
                "D7: per-model full-cache audits replace waiting for aggregate gates. "
                "Missing S2 depth quantiles are fitted by geometry/fit_center.py on traincal only, in an S10 copy. "
                "S2 class dimensions/offsets are unchanged and their original support is recorded in the copied JSON. "
                "GPU-hours for these heads: 0. Source artifacts and reproducible commands: " + str(folder) + ".\n\n")
        if (folder / "s4_comparison.md").exists():
            text += (folder / "s4_comparison.md").read_text()
        (p / f"runs/s10/HANDBACK_{n}.md").write_text(text)
        subprocess.run(["git", "add", "docs/results/s10"], cwd=w, check=True)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=w, check=False).returncode:
            subprocess.run(["git", "commit", "-m", f"Report full-val E6 {model} heads against S4 detectors"], cwd=w, check=True)
        revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=w, text=True).strip()
        subprocess.run(["git", "push", "origin", "HEAD:s/s10"], cwd=w, check=True)
        (p / "runs/s10/MERGE_REQUEST").write_text(f"{revision}\nFull-val E6 {model}: grouped traincal CV, "
             "heads, fitted S2 rules and paired S4 detector comparisons.\n2,887 clips / 150 val scenes; "
             "source-specific tables/figures, controls, tier labels, counts and scene intervals.\n")
        (folder / "published.done").write_text(revision)
        status(f"Published {model} full-val tables: {revision}, HANDBACK_{n}")

    def ready(model):
        required = {model} - {"lidar_oracle"}
        if model in ("pi3", "vggt"):
            required.add("unidepth_v2")
        for kind, clips in cohorts.items():
            source = root / f"outputs/{kind}"
            for sub in ["masks/oracle_gt"] + [f"recon/{m}" for m in required]:
                if any(not (source / sub / f"{c['clip_id']}.npz").is_file() for c in clips):
                    return False
        return True

    pending = list(args.models)
    while pending:
        for model in list(pending):
            folder = record / model
            folder.mkdir(parents=True, exist_ok=True)
            if (folder / "published.done").exists():
                pending.remove(model)
                continue
            if not ready(model):
                continue
            try:
                params = folder / "center_traincal.json"
                if not params.exists():
                    shutil.copy2(p / "runs/s2/params/center_traincal.json", params)
                for kind, clips in cohorts.items():
                    write(folder / f"{kind}.json", clips)
                env = dict(os.environ, FIT_SET="traincal", FIT_SPLIT="train", EVAL_SET="val", EVAL_SPLIT="val",
                    FIT_CLIPS=str(folder / "traincal.json"), EVAL_CLIPS=str(folder / "val.json"),
                    FIT_OUTPUT_SET=f"s10_p1_{model}_traincal", EVAL_OUTPUT_SET=f"s10_p1_{model}_val",
                    CENTER_PARAMS=str(params), RUNS=" ".join(MODELS[model]), REPORT_DIR=str(folder / "report"),
                    LABEL=f"REAL FULL VAL, traincal150, {model}", NPROC="4", TRAIN_JOBS="1")
                pipeline = ["bash", "training/lift_head_server.sh"]
                if model != "lidar_oracle" and model not in json.loads(params.read_text()).get("depth_quantile", {}):
                    boot = dict(env, FIT_OUTPUT_SET=f"s10_p1_{model}_bootstrap", CENTER_PARAMS=str(folder / "unfitted.json"),
                                RUNS=f"lidar_oracle/native {model}/lidar")
                    command(pipeline + ["link", "lift_fit"], folder, "quantile_inputs", boot)
                    fit_env = dict(env, FF3D_ROOT=str(root), FF3D_OUTPUT_SET=boot["FIT_OUTPUT_SET"],
                        FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(p.parent / "shared/data/nuscenes/full"),
                        FF3D_CLIPS=env["FIT_CLIPS"])
                    command([python, "geometry/fit_center.py", str(params), "--split", "train", "--quantiles", model],
                            folder, "quantile_fit", fit_env)
                write(folder / "cohort.json", {"model": model, "runs": MODELS[model], "time": now(),
                    "traincal": {"clips": 2898, "scenes": 150, "sha256": sha(folder / "traincal.json")},
                    "val": {"clips": 2887, "scenes": 150, "sha256": sha(folder / "val.json")},
                    "parameter_sha256": sha(params), "readiness": "all expected per-model cache/mask files audited; D7",
                    "seed": 543, "cpu_workers": 4, "gpu_hours": 0})
                for phase in ("link", "lift_fit", "features_fit", "train", "lift_eval", "features_eval", "apply", "eval", "report"):
                    command(pipeline + [phase], folder, phase, env)
                score_env = dict(env, FF3D_ROOT=str(root), FF3D_OUTPUT_SET=env["EVAL_OUTPUT_SET"],
                    FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(p.parent / "shared/data/nuscenes/full"),
                    FF3D_CLIPS=env["EVAL_CLIPS"])
                command([python, "training/lift_head_compare.py", *MODELS[model], "--project", str(p),
                         "--out", str(folder)], folder, "s4_comparison", score_env)
                publish(folder, model)
                pending.remove(model)
            except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
                status(f"P1 {model} failed; continuing independent sources: {exc}")
                (folder / "BLOCKED.md").write_text(f"{now()} {exc}\n")
        if pending:
            status(f"P1 pending: {pending}")
            time.sleep(600)
    status("P1 requested full-val source heads complete; proceed to learning curves and S3 mask transfer")


if __name__ == "__main__":
    main()
