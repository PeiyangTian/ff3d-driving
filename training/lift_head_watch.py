"""Run E6 on frozen, gate-approved real cohorts; poll dependencies at most once per ten minutes.

Usage (server): nohup .venv/bin/python training/lift_head_watch.py --project /.../cs543 > .../watch.log 2>&1 &
CPU only. Each cohort is immutable and every successful phase has a restart marker. Validation never selects
settings. Staged reports are explicitly partial; complete means the full S1 intended clip lists were used.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=1) + "\n")
    temp.replace(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--poll", type=int, default=600)
    ap.add_argument("--once", action="store_true")
    args = ap.parse_args()
    assert args.poll >= 600
    p = args.project
    w, run = p / "wt/s10", p / "runs/s10"
    excludes = run / "git-excludes"
    excludes.write_text(".venv/\nconfig/paths.local.json\n")
    os.environ.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.excludesFile", GIT_CONFIG_VALUE_0=str(excludes))
    author = subprocess.check_output(["git", "log", "-1", "--format=%an%n%ae"], cwd=w, text=True).splitlines()
    for role in ("AUTHOR", "COMMITTER"):
        os.environ.setdefault(f"GIT_{role}_NAME", author[0])
        os.environ.setdefault(f"GIT_{role}_EMAIL", author[1])
    lock = run / "watch.pid"
    if lock.exists():
        cmdline = Path("/proc") / lock.read_text().strip() / "cmdline"
        if cmdline.exists() and b"lift_head_watch.py" in cmdline.read_bytes():
            raise RuntimeError("S10 watcher already running")
    lock.write_text(str(os.getpid()) + "\n")
    from nuscenes.utils.splits import train, val

    def status(message):
        print(now(), message, flush=True)
        with (run / "STATUS.md").open("a") as fh:
            fh.write(f"\n- {now()} {message}\n")

    def gate(name):
        path = p / "gates" / name
        return json.loads(path.read_text()) if path.exists() else {}

    def prepare():
        gates = {f"{s}_{k}": gate(f"{s}_{k}_recon_ready") for s in ("s1", "s5")
                 for k in ("traincal", "val")}
        if not all(gates[f"s1_{k}"] for k in ("traincal", "val")):
            return None, "waiting for S1 traincal and val gates"
        params = {name: (p / f"runs/s2/params/{name}_traincal.json").read_bytes()
                  for name in ("center", "depth", "scale_fusion")}
        parsed = {k: json.loads(v) for k, v in params.items()}
        assert parsed["center"]["split"] == "train"
        best = dict(line.split()[:2] for line in (p / "runs/s2/best_free_traincal.txt").read_text().splitlines()
                    if line.strip() and not line.startswith("#"))
        runs = ["lidar_oracle/native"]
        for model in ("vggt", "cut3r"):
            if not (p / f"runs/s2/state/traincal_{model}").exists():
                return None, f"waiting for S2 traincal fit of {model}"
            if not all(model in gates[f"s1_{k}"].get("models", []) for k in ("traincal", "val")):
                return None, f"waiting for S1 {model} gates"
            free = best[model]
            # Resolve tiers before touching validation numbers; free choice is S2's traincal-only choice.
            sys.path.insert(0, str(w / "geometry"))
            from lift_head import tier_of
            assert tier_of(f"{model}/{free}") == "lidar_free", (model, free)
            runs += [f"{model}/lidar", f"{model}/ego_or_ground", f"{model}/{free}"]
        extended = all(all(m in gates[f"s5_{k}"].get("models", []) for m in ("unidepth_v2", "pi3"))
                       for k in ("traincal", "val"))
        if extended:
            for model in ("unidepth_v2", "pi3"):
                if not (p / f"runs/s2/state/traincal_{model}").exists():
                    return None, f"waiting for S2 traincal depth quantiles of {model}"
            runs += ["unidepth_v2/native", "pi3/lidar", "pi3/mono_depth.unidepth_v2"]
        runs = list(dict.fromkeys(runs))
        cohorts, intended, allowed = {}, {}, {"traincal": set(train), "val": set(val)}
        for kind in ("traincal", "val"):
            intended[kind] = json.loads((p / f"runs/s1/lists/{kind}.json").read_text())
            assert {c["scene"] for c in intended[kind]} <= allowed[kind]
            approved = {c["clip_id"] for c in json.loads(Path(gates[f"s1_{kind}"]["clip_list"]).read_text())}
            root = p / f"root/outputs/{kind}"
            models = {r.split("/")[0] for r in runs} - {"lidar_oracle"}
            for r in runs:
                scale = r.split("/")[1]
                if scale.startswith(("fused_", "mono_depth")):
                    models.add(scale.split(".")[1] if "." in scale else "dav2_metric")
            ready = {m: {f.stem for f in (root / "recon" / m).glob("*.npz")} for m in models}
            masks = {f.stem for f in (root / "masks/oracle_gt").glob("*.npz")}
            cohorts[kind] = [c for c in intended[kind] if c["clip_id"] in approved & masks
                             and all(c["clip_id"] in ready[m] for m in models)]
        if len({c["scene"] for c in cohorts["traincal"]}) < 5 or len({c["scene"] for c in cohorts["val"]}) < 3:
            return None, "waiting for >=5 traincal and >=3 val scenes with the required caches"
        signature = {"runs": runs, "clips": cohorts, "params": {k: digest(v) for k, v in params.items()}}
        ident = digest(json.dumps(signature, sort_keys=True).encode())[:12]
        folder = run / "cohorts" / ident
        folder.mkdir(parents=True, exist_ok=True)
        for name, raw in params.items():
            (folder / f"{name}_traincal.json").write_bytes(raw)
        shutil.copy2(p / "runs/s2/best_free_traincal.txt", folder / "best_free_traincal.txt")
        shutil.copy2(p / "runs/s1/manifest.json", folder / "weights_s1.json")
        shutil.copy2(w / "docs/results/s5/WEIGHTS.md", folder / "weights_s5.md")
        for kind, clips in cohorts.items():
            write(folder / f"{kind}.json", clips)
        complete = {kind: len(cohorts[kind]) == len(intended[kind]) for kind in cohorts}
        meta = {"id": ident, "created": now(), "runs": runs, "extended": extended, "complete": complete,
                    "counts": {k: {"clips": len(v), "scenes": len({c["scene"] for c in v}), "expected": len(intended[k])}
                            for k, v in cohorts.items()}, "parameters": signature["params"],
                    "clip_sha256": {k: digest((folder / f"{k}.json").read_bytes()) for k in cohorts}, "gates": gates,
                    "weights_manifest": str(p / "runs/s1/manifest.json"),
                    "weights_manifest_sha256": digest((p / "runs/s1/manifest.json").read_bytes()),
                    "s5_weights_sha256": digest((w / "docs/results/s5/WEIGHTS.md").read_bytes()),
                    "seed": 543, "gpu_hours": 0}
        if not (folder / "cohort.json").exists():
            write(folder / "cohort.json", meta)
        previous = [json.loads(f.read_text()) for f in (run / "cohorts").glob("*/cohort.json")
                    if (f.parent / "published.done").exists()]
        if previous and not (folder / "published.done").exists():
            latest = max(previous, key=lambda m: m["created"])
            growth = any(meta["counts"][k]["clips"] >= 2 * latest["counts"][k]["clips"] for k in cohorts)
            newly_full = any(complete[k] and not latest["complete"][k] for k in cohorts)
            if not (growth or newly_full or (extended and not latest["extended"])):
                return None, "waiting for a doubled cohort, newly complete split, or the S5 gates"
        return (folder, meta), None

    def execute(folder, meta):
        if (run / "BLOCKED.md").exists():
            (run / "BLOCKED.md").replace(run / f"RESOLVED_{datetime.now().strftime('%Y%m%dT%H%M%S')}.md")
        env = dict(os.environ, FIT_SET="traincal", FIT_SPLIT="train", EVAL_SET="val", EVAL_SPLIT="val",
                   FIT_OUTPUT_SET=f"s10_e6_{meta['id']}_traincal", EVAL_OUTPUT_SET=f"s10_e6_{meta['id']}_val",
                   FIT_CLIPS=str(folder / "traincal.json"), EVAL_CLIPS=str(folder / "val.json"),
                   CENTER_PARAMS=str(folder / "center_traincal.json"), DEPTH_PARAMS=str(folder / "depth_traincal.json"),
                   FUSION_PARAMS=str(folder / "scale_fusion_traincal.json"), RUNS=" ".join(meta["runs"]),
                   REPORT_DIR=str(folder / "report"), NPROC="4", TRAIN_JOBS="1", CUDA_VISIBLE_DEVICES="",
                   LABEL="REAL, " + ("full" if all(meta["complete"].values()) else "PARTIAL") + f", cohort {meta['id']}")
        for phase in ("link", "lift_fit", "features_fit", "train", "lift_eval", "features_eval", "apply", "eval", "report"):
            if (folder / f"{phase}.done").exists():
                continue
            with (folder / f"{phase}.log").open("a") as log:
                # The server checkout's origin is the NAS bare repository, never GitHub.
                pull = subprocess.run(["git", "pull", "--no-rebase", "--no-edit", "origin", "final"], cwd=w, stdout=log, stderr=log, check=False)
                if pull.returncode:
                    raise RuntimeError(f"integration merge failed before {phase}; inspect {folder}/{phase}.log")
                status(f"E6 {meta['id']} {phase}: {meta['counts']}, {len(meta['runs'])} runs, CPU only")
                command = ["bash", "training/lift_head_server.sh", phase]
                started = time.monotonic()
                result = subprocess.run(command, cwd=w, env=env, stdout=log, stderr=log, check=False)
                write(folder / f"{phase}.json", {"command": command, "start": now(), "seconds": time.monotonic() - started,
                       "returncode": result.returncode, "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=w,
                       text=True).strip(), "environment": {k: env[k] for k in env if k in
                       ("FIT_CLIPS", "EVAL_CLIPS", "FIT_OUTPUT_SET", "EVAL_OUTPUT_SET", "RUNS", "CENTER_PARAMS",
                        "DEPTH_PARAMS", "FUSION_PARAMS", "NPROC", "TRAIN_JOBS", "LABEL")}})
                if result.returncode:
                    raise RuntimeError(f"{phase} failed ({result.returncode}); inspect {folder}/{phase}.log")
                (folder / f"{phase}.done").write_text(now() + "\n")
        publish = w / "docs/results/s10" / meta["id"]
        publish.mkdir(parents=True, exist_ok=True)
        for name in ("tables.md", "headline.md", "importance.png", "calibration.png"):
            shutil.copy2(folder / "report" / name, publish / name)
        write(publish / "cohort.json", {k: v for k, v in meta.items() if k != "gates"})
        text = (f"# E6 learned lifting head: current real-data results\n\n"
                f"Cohort `{meta['id']}`; {'full' if all(meta['complete'].values()) else 'PARTIAL staged'} official "
                f"traincal to val. Counts: `{json.dumps(meta['counts'])}`. Seed 543; CPU only, 0 GPU-hours. "
                f"Train-scene grouped CV selects settings; val reports only.\n\n"
                f"[All tables, counts and scene-bootstrap intervals]({meta['id']}/tables.md). "
                f"[Feature importance]({meta['id']}/importance.png); [calibration]({meta['id']}/calibration.png).\n\n"
                f"Frozen lists, S2 parameters, commands and logs: `{folder}`. "
                "The mini smoke remains separate in E6_mini_smoke.md.\n")
        text += "\n" + (folder / "report/headline.md").read_text()
        (w / "docs/results/s10/README.md").write_text(text)
        number_file = folder / "handback_number"
        if number_file.exists():
            number = int(number_file.read_text())
        else:
            old = sorted(run.glob("HANDBACK_*.md"))
            number = max([int(f.stem.split("_")[1]) for f in old] + [0]) + 1
            number_file.write_text(str(number))
        handback = (f"# S10 hand-back {number} ({now()})\n\n" + text + "\n"
                    "D3: staged reports use the currently gate-approved common cohort and explicitly state coverage.\n"
                    "D4: median-only/no-depth-shape remove depth-shape S2 keys as well as direct quantile features; "
                    "other group ablations remove their explicit features (geometry can still encode related cues).\n"
                    "D5: polar targets and CV use camera x-z BEV; the shared scorer uses ego x-y BEV. "
                    "The truth control quantifies the small pitch/height conversion residual.\n\n"
                    "D6: head CV is scene-grouped but conditional on S2's full traincal-fitted constants and "
                    "traincal-selected scales; it is not a nested re-fit of upstream S2 calibration. "
                    "CV can be optimistic; final val remains untouched by all fitting and selection.\n\n"
                    "Shared-file change: docs/interfaces.md documents the head artifact fields. "
                    "No GPU share held; no models or logs uploaded. Full measurements follow.\n\n"
                    + (folder / "report/tables.md").read_text())
        (run / f"HANDBACK_{number}.md").write_text(handback)
        if f"## Real cohort {meta['id']} " not in (run / "README.md").read_text():
            with (run / "README.md").open("a") as fh:
                fh.write(f"\n## Real cohort {meta['id']} ({now()})\n" + text)
        subprocess.run(["git", "add", "docs/results/s10"], cwd=w, check=True)
        changed = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=w, check=False).returncode
        if changed:
            subprocess.run(["git", "commit", "-m", f"Report E6 real-data cohort {meta['id']} with scene intervals"], cwd=w, check=True)
        revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=w, text=True).strip()
        subprocess.run(["git", "push", "origin", "HEAD:s/s10"], cwd=w, check=True)
        (run / "MERGE_REQUEST").write_text(f"{revision}\nE6 real-data tables, feature importance and calibration for "
                                           f"cohort {meta['id']}.\nCoverage: {meta['counts']}; grouped train CV, "
                                           "report-only val, explicit tiers and controls.\n")
        (folder / "published.done").write_text(revision + "\n")
        status(f"Published E6 {meta['id']} as {revision}; hand-back {number}; continuing dependencies")

    while True:
        try:
            prepared, message = prepare()
            if prepared:
                folder, meta = prepared
                if not (folder / "published.done").exists():
                    execute(folder, meta)
                if all(meta["complete"].values()) and meta["extended"]:
                    status("E6 full core and S5 cohorts complete; no GPU held")
                    break
            else:
                status(message)
        except (OSError, ValueError, KeyError, AssertionError, RuntimeError, subprocess.CalledProcessError) as exc:
            status(f"BLOCKED: {type(exc).__name__}: {exc}")
            (run / "BLOCKED.md").write_text(f"{now()}\n{type(exc).__name__}: {exc}\n"
                                            "Watcher retries in ten minutes; inspect the named log.\n")
        if args.once:
            break
        time.sleep(args.poll)


if __name__ == "__main__":
    main()
