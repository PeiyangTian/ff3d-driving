"""CPU-only S2 staged-gate watcher, frozen generations, measured hand-backs and merge requests.

Usage: .venv/bin/python setup/s2_watch.py --project /.../cs543 [--once] [--poll 600]
Uses only S1/S5 gates to authorize model caches; each generation freezes a model's traincal/val
cohorts and fitted parameters. It never trains, downloads, pushes to GitHub, or touches other streams.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from s2_compat import export_full_output_aliases, export_parameters  # noqa: E402

TZ = timezone(timedelta(hours=8))
MODELS = ("dav2_metric", "vggt", "cut3r", "mast3r", "monst3r", "pi3", "unidepth_v2")
S5 = {"pi3", "unidepth_v2"}
POSE = {"vggt", "cut3r", "mast3r", "monst3r", "pi3"}


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def read(path, default=None):
    return json.loads(Path(path).read_text()) if Path(path).exists() else default


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=1) + "\n")
    temp.replace(path)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def intended_cohort(project, kind):
    requirements = read(project / f"runs/s1/lists/{kind}.inputs.json")
    assert requirements and requirements["metadata_audit"]["split_checked"] == kind
    return [e["clip"] for e in requirements["entries"]]


def gated_cohort(project, gate, kind):
    if not gate:
        return []
    source = gate.get("clip_list") or gate.get("cohort")
    if not source:
        raise ValueError(f"{kind} gate does not identify a cohort")
    clips = read(source)
    intended = intended_cohort(project, kind)
    allowed = {c["clip_id"]: c for c in intended}
    assert all(c == allowed.get(c["clip_id"]) for c in clips), "gate cohort differs from the frozen S1 list"
    if gate.get("clip_list_sha256"):
        assert hashlib.sha256(Path(source).read_bytes()).hexdigest() == gate["clip_list_sha256"]
    return clips


def snapshot(project, gates, model):
    train_gate = gates.get(f"{'s5' if model in S5 else 's1'}_traincal_recon_ready")
    val_gate = gates.get(f"{'s5' if model in S5 else 's1'}_val_recon_ready")
    if not all(g and model in g.get("models", []) for g in (train_gate, val_gate)):
        return None
    mono = "unidepth_v2" if model in POSE and all(
        "unidepth_v2" in (gates.get(f"s5_{s}_recon_ready") or {}).get("models", [])
        for s in ("traincal", "val")) else ""
    cohorts = {}
    for kind, gate in (("traincal", train_gate), ("val", val_gate)):
        clips = gated_cohort(project, gate, kind)
        baseline = gates.get(f"s1_{kind}_recon_ready")
        if not baseline or "oracle_gt" not in baseline.get("masks", []):
            return None
        baseline_ids = {c["clip_id"] for c in gated_cohort(project, baseline, kind)}
        clips = [c for c in clips if c["clip_id"] in baseline_ids]
        if mono:
            certified_mono = gates[f"s5_{kind}_recon_ready"]
            mono_ids = {c["clip_id"] for c in gated_cohort(project, certified_mono, kind)}
            clips = [c for c in clips if c["clip_id"] in mono_ids]
        if model in POSE:
            if "dav2_metric" not in baseline.get("models", []):
                return None
        needs = [model] + (["dav2_metric"] if model in POSE else []) + ([mono] if mono else [])
        root = project / f"root/outputs/{kind}"
        clips = [c for c in clips if (root / f"masks/oracle_gt/{c['clip_id']}.npz").is_file()
                 and all((root / f"recon/{n}/{c['clip_id']}.npz").is_file() for n in needs)]
        if not clips:
            return None
        cohorts[kind] = clips
    return dict(model=model, mono=mono, cohorts=cohorts,
                full={s: len(cohorts[s]) == len(intended_cohort(project, s))
                      for s in cohorts}, gates=gates)


def run_command(argv, cwd, log=None, env=None):
    if log:
        with Path(log).open("w") as f:
            subprocess.run(argv, cwd=cwd, env=env, check=True, stdin=subprocess.DEVNULL,
                           stdout=f, stderr=subprocess.STDOUT)
        return ""
    return subprocess.check_output(argv, cwd=cwd, text=True).strip()


def integrate_final(project, worktree):
    bare = str(project / "ff3d.git")
    assert not run_command(["git", "status", "--porcelain", "--untracked-files=no"], worktree), "dirty tracked checkout"
    for attempt in range(3):
        run_command(["git", "fetch", bare, "s/s2"], worktree)
        run_command(["git", "merge", "--no-edit", "FETCH_HEAD"], worktree)
        run_command(["git", "fetch", bare, "final"], worktree)
        run_command(["git", "merge", "--no-edit", "FETCH_HEAD"], worktree)
        try:
            run_command(["git", "push", bare, "HEAD:s/s2"], worktree)
            return run_command(["git", "rev-parse", "HEAD"], worktree)
        except subprocess.CalledProcessError:
            if attempt == 2:
                raise
            # A control-plane fix can reach the bare branch after our fetch. Preserve both histories.
    raise AssertionError("unreachable Git synchronization state")


def source_identity(worktree):
    paths = ["geometry/center.py", "geometry/fit_center.py", "geometry/lift.py", "geometry/depth_calib.py",
             "geometry/scale_fusion.py", "geometry/can_odometry.py", "geometry/s2_stats.py", "eval/s2_tables.py",
             "datasets/nuscenes_io.py", "eval/localization.py", "eval/gt_filter.py", "eval/metrics.py", "setup/s2_server.sh",
             "geometry/s2_lift_batch.py", "geometry/s2_compat.py"]
    return {p: hashlib.sha256((worktree / p).read_bytes()).hexdigest() for p in paths}


def promote_merge_request(run):
    """Never replace a request while the integrator may be testing that exact hash."""
    pending, following = run / "MERGE_REQUEST", run / "MERGE_REQUEST_NEXT"
    if not pending.exists() and following.exists():
        following.replace(pending)


def queue_merge_request(run, body):
    following = run / "MERGE_REQUEST_NEXT"
    temporary = run / "MERGE_REQUEST_NEXT.tmp"
    temporary.write_text(body)
    temporary.replace(following)
    promote_merge_request(run)


def publish_training_parameters(project, run, revision, status):
    before = read(run / "compatibility.json", {}).get("id")
    try:
        result = export_parameters(project, revision)
        if result and result["id"] != before:
            status(f"Exported train-only legacy parameter bundle {result['id']}; models {list(result['models'])}; "
                   "immutable source/parameter hashes in compatibility.json")
    except Exception as error:
        status(f"Compatibility export failed: {error}; scientific generations preserved")
        with (run / "BLOCKED.md").open("a") as f:
            f.write(f"\n- {now()} Parameter compatibility export: {error}. Scientific model phases continue.\n")


def execute_generation(project, worktree, run, spec, tag, status):
    folder = run / "generations" / tag
    folder.mkdir(parents=True, exist_ok=True)
    if not (folder / "generation.json").exists():
        write(folder / "generation.json", spec)
    cohorts = folder / "cohorts"
    for kind, clips in spec["cohorts"].items():
        if not (cohorts / f"{kind}.json").exists():
            write(cohorts / f"{kind}.json", clips)
        assert read(cohorts / f"{kind}.json") == clips, "attempt to change a frozen cohort"
    workers = int(os.environ.get("S2_NPROC", "12"))  # Previous hand-over's CPU allowance; no GPU is used.
    assert 1 <= workers <= 12
    env = dict(os.environ, S2_PROJECT=str(project), S2_RUN=str(folder), S2_TAG=tag,
               S2_COHORT_DIR=str(cohorts), MODELS=spec["model"], MONO=spec["mono"], NPROC=str(workers),
               CUDA_VISIBLE_DEVICES="", PYTHONHASHSEED="543", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
               MKL_NUM_THREADS="1", WANDB_MODE="disabled", DO_NOT_TRACK="1", HF_HUB_DISABLE_TELEMETRY="1")
    python = str(worktree / ".venv/bin/python")
    if not (folder / "dependencies.txt").exists():
        run_command([python, "-m", "pip", "freeze"], worktree, folder / "dependencies.txt")
    for source, target in ((project / "runs/s1/manifest.json", folder / "source_weights_s1.json"),
                           (worktree / "docs/results/s5/WEIGHTS.md", folder / "source_weights_s5.md")):
        if not target.exists():
            shutil.copyfile(source, target)
    manifest = read(folder / "provenance.json") or {"start": now(), "model": spec["model"], "full": spec["full"], "seed_ransac_bootstrap": 0,
                "seed_environment": 543, "python": python, "phases": [], "gpu_hours": 0,
                "frozen_dependencies": str(project / "envs/ff3d/lib/python3.11/site-packages"),
                "source_weights_s1": str(folder / "source_weights_s1.json"),
                "source_weights_s5": str(folder / "source_weights_s5.md")}
    phases = ("link", "center", "lists_fit", "quantiles", "sources", "fits", "variants", "choose",
              "val_oracle", "lists_eval", "val_lifts", "val_evals")
    for phase in phases:
        if (folder / f"done_{phase}").exists():
            continue
        promote_merge_request(run)
        if (run / "PAUSE").exists():
            status(f"{tag}: paused before {phase}; current subprocesses have finished")
            while (run / "PAUSE").exists():
                time.sleep(30)
        revision = integrate_final(project, worktree)
        command = ["bash", str(worktree / "setup/s2_server.sh"), phase]
        record = dict(phase=phase, revision=revision, dirty=False, command=command, start=now())
        status(f"{tag}: {phase}, revision {revision[:12]}")
        manifest["phases"].append(record)
        record["environment"] = {k: env[k] for k in ("S2_PROJECT", "S2_RUN", "S2_TAG", "S2_COHORT_DIR", "MODELS", "MONO", "NPROC")}
        run_command(["nvidia-smi", "--query-gpu=index,name,memory.used,memory.total", "--format=csv"],
                    worktree, folder / f"gpu_before_{phase}.txt")
        record["gpu_markers"] = {p.name: p.read_text() for p in (project / "gpu").glob("*.txt")}
        with (run / "COMMANDS.md").open("a") as f:
            f.write(f"\n## {now()} {tag} / {phase} at {revision}\n\n```bash\n"
                    + " ".join(f"{k}={v!r}" for k, v in record["environment"].items())
                    + " " + " ".join(command) + "\n```\n")
        write(folder / "provenance.json", manifest)
        started = time.monotonic()
        run_command(command, worktree, folder / f"{phase}.log", env)
        record["end"] = now()
        record["elapsed_seconds"] = time.monotonic() - started
        (folder / f"done_{phase}").write_text(now() + "\n")
        write(folder / "provenance.json", manifest)
        if phase == "choose":
            publish_training_parameters(project, run, revision, status)
    manifest["end"] = now()
    write(folder / "provenance.json", manifest)
    return folder


def publish(project, worktree, run, spec, folder, status):
    integrate_final(project, worktree)
    model, tag = spec["model"], folder.name
    target = worktree / "docs/results/s2/stages" / tag
    target.mkdir(parents=True, exist_ok=True)
    for source in (folder / "tables" / model).glob("*.md"):
        shutil.copyfile(source, target / source.name)
    for name in ("headline.json", "scale_sources.json"):
        shutil.copyfile(folder / "tables" / model / name, target / name)
    meta = read(folder / "tables" / model / "manifest.json")
    meta["clip_list"] = str(folder / "cohorts/val.json")
    meta["clip_list_sha256"] = hashlib.sha256((folder / "cohorts/val.json").read_bytes()).hexdigest()
    meta.pop("clips")
    meta["choices"].pop("clips", None)
    meta.update(full=spec["full"], generation=str(folder), provenance=str(folder / "provenance.json"), gpu_hours=0)
    write(target / "manifest.json", meta)
    for path in (folder / "params").glob("*.json"):
        content = read(path)
        if path.name == "best_centers.json":
            for value in content.values():
                value.pop("clips", None)
        write(target / path.name, content)
    state = read(run / "published.json", {})
    state[model] = dict(tag=tag, full=spec["full"], updated=now(), directory=str(target), generation=str(folder))
    write(run / "published.json", state)
    publish_training_parameters(project, run, run_command(["git", "rev-parse", "HEAD"], worktree), status)
    summary = ["# S2 current measured results", "",
               "Fits and selections use official traincal scenes only; val is reporting only. "
               "These tables use oracle_gt masks; LiDAR-free labels describe the scale source, not the mask pipeline. "
               "Every numeric cell below gives its 95% scene bootstrap interval. Staged cohorts are explicitly "
               "partial until all 2898 traincal / 2887 val clips are covered. No GPU is used.", "",
               "The class-specific centre keys maximize traincal R@1 at LiDAR scale, ties by median error. "
               "The LiDAR-free source maximizes traincal clips within 10% of the per-clip LiDAR scale, "
               "missing estimates counting as misses. All choices are frozen before val scoring.", ""]
    summary += ["[Real-data GT-centre positive control](positive_control/README.md) is a coordinate/evaluator "
                "diagnostic, separate from model results. [Split-membership audit](split_audit.json) records "
                "the mini development exposure.", ""]
    if (worktree / "docs/results/s2/PROTOCOL.md").exists():
        summary += ["[Protocol and bin definitions](PROTOCOL.md) specify oracle masks, scored objects, "
                    "background regions and conditional paired-error intervals.", ""]
    if (worktree / "docs/results/s2/train_class_priors/README.md").exists():
        summary += ["[Official-train class priors with scene intervals](train_class_priors/README.md) "
                    "give the annotation-weighted dimensions used by E1.", ""]
    if (worktree / "docs/results/s2/early_ceiling/README.md").exists():
        summary += ["[Early E1 LiDAR ceiling](early_ceiling/README.md) reports all estimators, paired gains "
                    "and the prior-development exclusion sensitivity on its frozen staged cohort.", ""]
    for name in MODELS:
        if name not in state:
            summary += [f"{name}: no completed table yet; the watcher continues when authorized by its gates.", ""]
            continue
        entry = state[name]
        summary += [f"## {name}: {'complete intended cohort' if all(entry['full'].values()) else 'PARTIAL staged cohort'}", "",
                    f"[All tables and provenance](stages/{entry['tag']}/manifest.json); "
                    f"[centre estimators](stages/{entry['tag']}/centre_estimators.md), "
                    f"[E1 x E2](stages/{entry['tag']}/E1xE2.md), "
                    f"[scale sources](stages/{entry['tag']}/scale_sources.md), "
                    f"[error decomposition](stages/{entry['tag']}/error_decomposition.md), "
                    f"[three-way comparison](stages/{entry['tag']}/three_scale_comparison.md), "
                    f"[depth correction](stages/{entry['tag']}/depth_correction.md), "
                    f"[traincal range stability](stages/{entry['tag']}/traincal_range_stability.md).", "",
                    (Path(entry["directory"]) / "headline.md").read_text(), ""]
    summary += ["## Deviations and limits", "",
                "D1: estimator forms/inlier rules were developed on mini_train; mini smoke numbers are not scientific results. "
                "D2: mini_val was used for plumbing smoke checks. D3: centre offsets are fitted from LiDAR surfaces "
                "on traincal. D4: mask occlusion detection sees only neighboring masks. D5: class-size scale uses "
                "the scored object masks and train class heights, without test annotations. D6: dataset ego poses "
                "are LiDAR-map localized and belong to the odometry upper-bound tier. D7: the private real NAS "
                ".venv reads frozen S1 dependencies through a recorded .pth; no shared package is changed. "
                "D8: depth summary statistics weight clips equally; the older mini table pooled pixels. "
                "Partial data availability can change the scene mix; do not rank models across different cohorts.", "",
                "D9: mini_train scene-0553 is in official trainval val (the brief's train label is incorrect). "
                "The old mini estimator-development work therefore exposed an official val scene, and mini_val "
                "scenes 0103/0916 were inspected for smoke reporting. Real fits and selections use official train only. "
                "The development_exclusion.md sensitivity tables exclude all three exposed val scenes without reselection.", "",
                "D10: wheel odometry averages the rear wheels, whereas the official CAN tutorial illustrates the front-left wheel. "
                "It integrates path length over camera times, uses CAN message-receipt timestamps without a fitted offset, "
                "and approximates the camera-translation chord distance. Wheel slip/timing/turns can affect scale. "
                "Units and the 0.305 m radius follow the [official CAN tutorial]"
                "(https://www.nuscenes.org/tutorials/can_bus_tutorial.html); timestamp semantics follow the "
                "[official CAN README](https://github.com/nutonomy/nuscenes-devkit/blob/master/python-sdk/nuscenes/can_bus/README.md).", "",
                "D11 (legacy consumers only): compatibility parameters keep the first VGGT class offsets/fallbacks "
                "as a common base and merge each model's first completed train-only quantile/depth/fusion fit. "
                "Per-model cohorts and hashes are retained in the export. Consumer re-lifts are a separate "
                "configuration; these S2 tables always use their own frozen generation parameters. Once all "
                "model training cohorts are complete, the export upgrades to their checked common full base.", "",
                "Native Pi3 units are never assumed metric. Constant scale is a LiDAR-free-at-test reference "
                "calibrated once from traincal LiDAR. UniDepth V2 is added as a scale source only when both S5 "
                "gates authorize its caches. All large outputs, raw rows and immutable cohorts remain on NAS.", ""]
    (worktree / "docs/results/s2/README.md").write_text("\n".join(summary), encoding="utf-8")
    run_command(["git", "add", "docs/results/s2/README.md", str(target)], worktree)
    if run_command(["git", "diff", "--cached", "--name-only"], worktree):
        run_command(["git", "commit", "-m", f"Record measured S2 {model} results on the frozen staged cohort"], worktree)
    revision = integrate_final(project, worktree)
    queue_merge_request(run, f"{revision}\nMeasured S2 E1-E3 tables for {model}; traincal selection, val reporting.\n"
                        f"Scene intervals and paired comparisons; {tag}. Shared geometry/lift.py change is I/O-only: "
                        "lidar_in_camera runs only for lidar_oracle or base_method==lidar. Defaults and backward "
                        "compatibility are preserved: CLI defaults, original scale-method names, centre formulas, "
                        "numerical outputs and output schema are unchanged (exact 39-file parity/no-access control). "
                        "Shared docs/interfaces.md documents paired finite counts and exports/D11; "
                        "see MERGE_REQUEST_DETAILS.md.\n")
    number = len(list(run.glob("HANDBACK_*.md"))) + 1
    handback = [f"# S2 hand-back {number} ({now()})", "", f"Branch s/s2; commit {revision}.", "",
                f"Completed measured E1-E3 for {model}, cohort {tag}; full flags {spec['full']}. "
                "The remaining models/cohort expansions continue automatically as gates change.", "",
                (folder / "tables" / model / "headline.md").read_text(), "",
                f"Tables: {target}. Raw outputs: {project / 'root/outputs' / ('s2_val_' + tag)}. "
                f"Run record, commands, parameters, cohorts, dependency versions: {folder}. "
                "Deviations D1-D11 and limits are in docs/results/s2/README.md. GPU-hours: 0. "
                "S2 holds no GPU share; no data/models/logs were uploaded to external services.", ""]
    (run / f"HANDBACK_{number}.md").write_text("\n".join(handback), encoding="utf-8")
    shutil.copyfile(worktree / "docs/results/s2/README.md", run / "README.md")
    status(f"Published {tag}; commit {revision}; hand-back {number}; merge request queued")
    return revision


def read_inflight(run):
    entry = read(run / "inflight.json")
    if entry is None:
        return None
    model, tag, signature = entry["model"], entry["tag"], entry["signature"]
    assert model in MODELS and tag == f"{model}_{signature}"
    assert len(signature) == 12 and all(c in "0123456789abcdef" for c in signature)
    spec = entry.get("spec") or read(run / "generations" / tag / "generation.json")
    assert spec and spec["model"] == model, "checkpoint does not identify its frozen generation"
    return entry, spec


def run_generation(project, worktree, run, spec, tag, signature, status):
    write(run / "inflight.json", dict(model=spec["model"], tag=tag, signature=signature, spec=spec))
    folder = execute_generation(project, worktree, run, spec, tag, status)
    revision = publish(project, worktree, run, spec, folder, status)
    done = read(run / "successor_state.json", {})
    done[spec["model"]] = dict(signature=signature, full=spec["full"], mono=spec["mono"],
                              revision=revision, folder=str(folder), end=now())
    write(run / "successor_state.json", done)
    (run / "inflight.json").unlink(missing_ok=True)
    return done


def record_failure(run, model, error, status):
    status(f"FAILED {model}: {type(error).__name__}: {error}; preserving generation logs, continuing other models")
    with (run / "BLOCKED.md").open("a") as f:
        f.write(f"\n- {now()} {model}: {type(error).__name__}: {error}. No planner reply required; retry after fix.\n")
    if (run / "inflight.json").exists():
        shutil.copyfile(run / "inflight.json", run / "failed_checkpoint.json")
        (run / "inflight.json").unlink()


def poll_gates(project, run, status):
    gates = {name: read(project / "gates" / name) for name in (
        "s1_traincal_recon_ready", "s1_val_recon_ready", "s5_traincal_recon_ready", "s5_val_recon_ready")}
    (run / "last_gate_poll").write_text(str(time.time()) + "\n")
    summary = {name: None if gate is None else {k: gate.get(k) for k in ("clips", "scenes", "partial", "models")}
               for name, gate in gates.items()}
    write(run / "gates_latest.json", dict(updated=now(), gates=summary))
    status("Gate snapshot: " + json.dumps(summary, separators=(",", ":")))
    return gates


def completed_full_protocol(done):
    if set(done) != set(MODELS) or not all(all(entry["full"].values()) for entry in done.values()):
        return False
    for model in POSE:
        mono = done[model].get("mono")
        if mono is None:
            mono = read(Path(done[model]["folder"]) / "generation.json")["mono"]
        if mono != "unidepth_v2":
            return False  # A gate can open after an earlier full model was visited in this loop.
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--poll", type=int, default=600)
    parser.add_argument("--once", action="store_true")
    args = parser.parse_args()
    assert args.poll >= 600, "gate polling interval must be at least ten minutes"
    project, run = args.project.resolve(), args.project.resolve() / "runs/s2"
    worktree = project / "wt/s2"
    assert read(worktree / "config/paths.local.json")["runs"] == str(run)
    (worktree / "README.md").read_text()
    lock = (run / "successor.lock").open("w")
    import fcntl
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    (run / "successor.pid").write_text(str(os.getpid()) + "\n")
    (project / "gpu/s2.txt").write_text(f"S2: CPU-only; no GPU reserved; 0 GPU-hours; {now()}\n")

    def status(message):
        line = f"- {now()} {message}\n"
        print(line, end="", flush=True)
        with (run / "STATUS.md").open("a") as f:
            f.write(line)
        with (run / "logs/pipeline.log").open("a") as f:
            f.write(line)

    status("Started successor watcher; exact paired scene intervals and frozen staged cohorts")
    try:
        recovery = read_inflight(run)
        if recovery:
            entry, spec = recovery
            status(f"Resuming {entry['tag']} from completed phase markers and its frozen cohorts")
            run_generation(project, worktree, run, spec, entry["tag"], entry["signature"], status)
    except Exception as error:
        record_failure(run, "checkpoint recovery", error, status)
    while datetime.now(TZ) < datetime(2026, 12, 16, 18, tzinfo=TZ):
        promote_merge_request(run)
        poll_record = run / "last_gate_poll"
        if poll_record.exists():
            remaining = float(poll_record.read_text()) + args.poll - time.time()
            if remaining > 0:
                time.sleep(remaining)
        gates = poll_gates(project, run, status)
        identity = source_identity(worktree)
        done = read(run / "successor_state.json", {})
        # Give every model an initial measured hand-back before refreshing earlier partial cohorts.
        order = sorted(MODELS, key=lambda m: m in done)
        for model in order:
            try:
                # A model can take hours; do not keep later models on the gate snapshot from its start.
                if time.time() - float(poll_record.read_text()) >= args.poll:
                    gates = poll_gates(project, run, status)
                spec = snapshot(project, gates, model)
                if not spec:
                    continue
                signature = digest(dict(model=model, mono=spec["mono"], cohorts=spec["cohorts"], source=identity))[:12]
                if done.get(model, {}).get("signature") == signature:
                    continue
                tag = f"{model}_{signature}"
                done = run_generation(project, worktree, run, spec, tag, signature, status)
            except Exception as error:
                record_failure(run, model, error, status)
        if completed_full_protocol(done):
            export_parameters(project, revision=run_command(["git", "rev-parse", "HEAD"], worktree))
            export_full_output_aliases(project, read(run / "published.json"))
            write(project / "gates/s2_traincal_fitted", done)
            write(project / "gates/s2_val_tables", done)
            status("All seven models complete on intended traincal/val cohorts; CPU-only, no GPU share held")
            break
        if args.once:
            break
        status("Waiting for the next staged cohort; gate polling interval 600 seconds")
        time.sleep(args.poll)


if __name__ == "__main__":
    main()
