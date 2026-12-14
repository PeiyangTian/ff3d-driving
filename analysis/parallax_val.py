"""Run E8 on staged official-val gates, preserving every stage and reusing completed inference.

Launch detached after activation, from the S12 checkout:
  python analysis/parallax_val.py --watch > $P/runs/s12/val_watch.log 2>&1
Checks gates at most once per 600 seconds. No training, threshold selection or GitHub push.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

P = Path("/mnt/workspace/users/tianjun/research/cs543")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "datasets"))
RUN = P / "runs/s12"
BASE = P / "root/outputs/val"
VARIANTS = ["n1", "n2", "n4", "s2", "s4", "shuf"]


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(value)
    tmp.replace(path)


def status(message):
    line = f"- {datetime.now().astimezone().isoformat()}: {message}\n"
    with (RUN / "STATUS.md").open("a") as fh:
        fh.write(line)
    print(line, flush=True)


def command(args, env=None, log=None):
    with (RUN / "COMMANDS.md").open("a") as fh:
        fh.write(f"\n`{datetime.now().astimezone().isoformat()}`: `{subprocess.list2cmdline(args)}`")
        if env:
            fh.write(f"; FF3D_OUTPUT_SET={env.get('FF3D_OUTPUT_SET')}")
        fh.write("\n")
    if log:
        with Path(log).open("w") as fh:
            subprocess.run(args, env=env, stdout=fh, stderr=subprocess.STDOUT, check=True)
    else:
        subprocess.run(args, env=env, check=True)


def release():
    write(P / "gpu/s12.txt", f"GPU0; S12 released; {datetime.now().astimezone().isoformat()}; no owned GPU worker\n")


def gpu_usage():
    attempts = list((RUN / "stages").glob("*/gpu_attempt_*.json"))
    seconds = sum(read(p)["reserved_seconds"] for p in attempts)
    legacy = 0.0
    for path in (RUN / "stages").glob("*/inference_timing.json"):
        data = read(path)
        if "gpu_reserved_seconds" not in data:
            legacy += data["wall_seconds"]
    report = {"shared_gpu_wall_hours": (seconds + legacy) / 3600,
              "reserved_seconds": seconds, "legacy_elapsed_seconds": legacy,
              "note": "shared GPU0 reservation time, not exclusive GPU compute; legacy stages include job setup/IO"}
    write(RUN / "gpu_usage.json", json.dumps(report, indent=2) + "\n")
    return report


def gpu_ready(required_mib=16000):
    snapshot = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.used,memory.total,utilization.gpu",
                                        "--format=csv,noheader,nounits"], text=True)
    markers = "\n".join(p.name + ": " + p.read_text() for p in sorted((P / "gpu").glob("*.txt")))
    with (RUN / "gpu_launch_checks.log").open("a") as fh:
        fh.write(f"\n{datetime.now().astimezone().isoformat()}\n{snapshot}\n{markers}\n")
    card = next(row for row in snapshot.splitlines() if row.split(",")[0].strip() == "0")
    _, used, total, _ = [float(v.strip()) for v in card.split(",")]
    return total - used >= required_mib


def owned_gpu_mib(pids):
    if not pids:
        return 0.0
    note = RUN / "gpu_pid_accounting_note.json"
    if pids and note.exists() and read(note).get("pid_namespace") == os.readlink("/proc/self/ns/pid"):
        return None
    snapshot = subprocess.check_output(["nvidia-smi", "--query-compute-apps=pid,used_memory",
                                        "--format=csv,noheader,nounits"], text=True)
    resident = {int(row.split(",")[0]): float(row.split(",")[1].strip())
                for row in snapshot.splitlines() if row.strip()}
    if not pids.issubset(resident):
        return None
    return sum(resident[pid] for pid in pids)


def inference(models, env, stage):
    needs = {"vggt": 11000, "cut3r": 6000, "pi3": 10000}
    # CUT3R is the longer worker. Divide its clips between the two compatible memory pairs.
    # CV measured 14.28 decimal GB; Pi3's 8 GB + CUT3R's 4.5 GB torch caps leave more headroom.
    paired_cut = all(m in models for m in ["vggt", "cut3r", "pi3"])
    phases = []
    if "vggt" in models:
        phase = [("vggt", 1, 0)]
        if "cut3r" in models:
            phase.append(("cut3r", 2 if paired_cut else 1, 0))
        phases.append(phase)
    if "pi3" in models:
        phase = []
        if "cut3r" in models and (paired_cut or "vggt" not in models):
            phase.append(("cut3r", 2 if paired_cut else 1, 1 if paired_cut else 0))
        phase.append(("pi3", 1, 0))
        phases.append(phase)
    if models == ["cut3r"]:
        # Once the other models are cached, two disjoint CUT workers use only 9 GB in torch caps.
        phases.append([("cut3r", 2, 0), ("cut3r", 2, 1)])
    assert phases
    initial = 16000 if len(phases[0]) == 2 else needs[phases[0][0][0]]
    while not gpu_ready(initial):
        status(f"GPU0 has <{initial} MiB free; delaying S12 launch, share remains released")
        time.sleep(60)
    write(P / "gpu/s12.txt", f"GPU0; S12 <=15 GB total; staged E8 val {stage}; "
          f"{datetime.now().astimezone().isoformat()}; ends when current inference batch finishes\n")
    reserved_start = time.monotonic()
    success = False
    jobs = []
    peak_mib = 0.0
    attributed_samples = unattributed_samples = 0
    try:
        for phase in phases:
            required = 16000 if len(phase) == 2 else needs[phase[0][0]]
            if not gpu_ready(required):
                raise RuntimeError(f"insufficient GPU headroom before phase {phase}")
            for model, shards, shard in phase:
                if not gpu_ready(needs[model]):
                    raise RuntimeError(f"insufficient GPU headroom before {model}")
                cfg = dict(env, CUDA_VISIBLE_DEVICES="0", VRAM_GB={"vggt": "9", "cut3r": "4.5", "pi3": "8"}[model],
                           FF3D_SHARDS=str(shards), FF3D_SHARD=str(shard))
                args = [sys.executable, "geometry/recon_frames.py", model, *VARIANTS]
                fh = (RUN / "stages" / stage / f"recon_{model}.log").open("a")
                proc = subprocess.Popen(args, env=cfg, stdout=fh, stderr=subprocess.STDOUT)
                jobs.append((proc, fh, model))
                status(f"started {model} variants, shard {shard}/{shards}, PID {proc.pid}, stage {stage}; skip-existing")
            while any(proc.poll() is None for proc, _, _ in jobs):
                resident_mib = owned_gpu_mib({proc.pid for proc, _, _ in jobs if proc.poll() is None})
                if resident_mib is None:
                    if not unattributed_samples:
                        status("NVIDIA host PIDs cannot be attributed; resident-memory peak unavailable, torch hard caps retained")
                    unattributed_samples += 1
                else:
                    attributed_samples += 1
                    peak_mib = max(peak_mib, resident_mib)
                    if resident_mib * 2 ** 20 > 15e9:
                        raise RuntimeError(f"S12 GPU cap exceeded: {resident_mib} MiB; stopping owned workers")
                failed = [(model, proc.returncode) for proc, _, model in jobs
                          if proc.poll() is not None and proc.returncode]
                if failed:
                    raise RuntimeError(f"inference worker failed: {failed}")
                time.sleep(5)
            for proc, fh, model in jobs:
                result = proc.wait()
                fh.close()
                if result:
                    raise RuntimeError(f"{model} inference exit {result}")
            jobs = []
        success = True
    finally:
        for proc, fh, _ in jobs:
            if proc.poll() is None:
                proc.terminate()
                proc.wait()
            if not fh.closed:
                fh.close()
        release()
        reserved_seconds = time.monotonic() - reserved_start
        stamp = datetime.now().strftime("%Y%m%dT%H%M%S%f")
        write(RUN / "stages" / stage / f"gpu_attempt_{stamp}.json", json.dumps({
              "models": models, "phases": phases, "reserved_seconds": reserved_seconds, "success": success,
              "sampled_peak_owned_mib": peak_mib if peak_mib > 0 else None, "memory_sampling_seconds": 5,
              "attributed_samples": attributed_samples, "unattributed_samples": unattributed_samples,
              "torch_allocator_caps_decimal_GB": {"vggt": 9, "cut3r": 4.5, "pi3": 8},
              "note": "queue wait excluded; model loading and IO while GPU share reserved included"}, indent=2) + "\n")
    return reserved_seconds


def stage(gate, union, s5):
    from nuscenes_io import nusc
    from parallax_clips import on_disk, variants_of

    candidates = [c for c in union.values() if all((BASE / f"recon/{m}/{c['clip_id']}.npz").is_file()
                  for m in ["vggt", "cut3r", "dav2_metric"]) and
                  (BASE / f"masks/oracle_gt/{c['clip_id']}.npz").is_file()]
    models = ["vggt", "cut3r"]
    dataset = nusc()
    available_history = []
    for clip in candidates:
        variants = variants_of(dataset, clip)
        if variants and all(on_disk(dataset, rec) for rec in variants.values()):
            available_history.append(clip["clip_id"])
    if (ROOT / "geometry/recon_pi3.py").is_file() and available_history and all(
            (BASE / f"recon/pi3/{cid}.npz").is_file() for cid in available_history):
        models.append("pi3")
    unidepth = bool(available_history) and all((BASE / f"recon/unidepth_v2/{cid}.npz").is_file()
                                              for cid in available_history)
    # Fitted localization is now a separate, immutable per-model-generation supplement
    # (parallax_s2_selected.py); preserve the original unfitted A/B/C baseline here.
    center = None
    center_sha = None
    # A readiness-only transition must republish PARTIAL as full even if cached clip IDs did not change.
    readiness = [gate.get("partial", True), gate.get("expected_clips"), gate.get("expected_scenes", 150)]
    # An upstream source change needs a new immutable CPU report tag, even when inference is reusable.
    numerical_sources = ["geometry/lift.py", "geometry/center.py", "datasets/nuscenes_io.py", "eval/metrics.py",
                         "eval/localization.py", "analysis/parallax.py", "analysis/parallax_frames.py",
                         "analysis/parallax_report.py", "analysis/parallax_collect.py", "analysis/parallax_bootstrap.py",
                         "analysis/parallax_pipeline.py", "analysis/parallax_lift.py"]
    numerical_hashes = {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in numerical_sources}
    signature = hashlib.sha256(json.dumps([candidates, models, unidepth, available_history, center_sha, readiness,
                                          numerical_hashes],
                                          sort_keys=True).encode()).hexdigest()[:12]
    label = f"val_{signature}"
    record = RUN / "stages" / label
    if (record / "DONE").exists() or not candidates:
        return
    record.mkdir(parents=True, exist_ok=True)
    write(record / "gate_s1.json", json.dumps(gate, indent=2) + "\n")
    write(record / "gate_s5.json", json.dumps(s5, indent=2) + "\n")
    write(record / "base_clips.json", json.dumps(candidates, indent=1) + "\n")
    output_set = f"s12_{label}"
    out = P / "root/outputs" / output_set
    out.mkdir(exist_ok=True)
    lift_root = BASE / "s12" / (f"lifted_center_{center_sha[:12]}" if center_sha else "lifted")
    lift_root.mkdir(parents=True, exist_ok=True)
    for name, target in [("recon", BASE / "recon"), ("masks", BASE / "masks"), ("cache", BASE / "cache"),
                         ("lifted", lift_root)]:
        if not (out / name).exists():
            (out / name).symlink_to(target, target_is_directory=True)
    for model in models:
        alias = BASE / f"recon/{model}_n8"
        if not alias.exists():
            alias.symlink_to(BASE / f"recon/{model}", target_is_directory=True)
    env = dict(os.environ, FF3D_NUSC_VERSION="v1.0-trainval", FF3D_OUTPUT_SET=output_set,
               FF3D_DATAROOT="/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full",
               FF3D_SEED="543", PYTHONHASHSEED="543", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    env["FF3D_S12_GATE_SNAPSHOT"] = str(record / "gate_s1.json")
    for key in ["FF3D_SHARDS", "FF3D_SHARD", "FF3D_CLIPS", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"]:
        env.pop(key, None)
    command([sys.executable, "analysis/parallax_clips.py", str(record / "base_clips.json")], env)
    common = read(out / "s12/clips_common.json")
    if not common:
        status(f"{label}: no paired stride-four histories yet; data dependency")
        return
    status(f"{label}: {len(common)} paired clips, {len({c['scene'] for c in common})} scenes, models={models}")
    startup = {"timestamp": datetime.now().astimezone().isoformat(),
               "git_revision": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
               "git_status": subprocess.check_output(["git", "status", "--porcelain"], text=True),
               "python": sys.executable, "seed": 543, "bootstrap_seed": 0, "bootstrap_unit": "scene",
               "output_set": output_set, "models": models, "center_sha256": center_sha,
               "clip_sha256": hashlib.sha256((out / "s12/clips_common.json").read_bytes()).hexdigest(),
               "source_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in [
                   "geometry/recon_frames.py", "geometry/lift.py", "datasets/nuscenes_io.py", "eval/metrics.py",
                   "analysis/parallax.py", "analysis/parallax_frames.py", "analysis/parallax_report.py"]}}
    config_path = record / f"configuration_{datetime.now().strftime('%Y%m%dT%H%M%S%f')}.json"
    write(config_path, json.dumps(startup, indent=2) + "\n")
    env["FF3D_S12_STARTUP"] = str(config_path)
    t0 = time.time()
    pending = [model for model in models if any(not (BASE / f"recon/{model}_{v}/{c['clip_id']}.npz").is_file()
                                                for v in VARIANTS for c in common)]
    gpu_seconds = inference(pending, env, label) if pending else 0.0
    write(record / "inference_timing.json", json.dumps({"wall_seconds": time.time() - t0, "models": models,
          "gpu_reserved_seconds": gpu_seconds, "pending_models": pending,
          "note": "includes model loading, IO and all GPU workers; inference only, no training"}, indent=2))
    usage = gpu_usage()
    for model in models:
        command([sys.executable, "analysis/parallax_pipeline.py", model, f"{label}_{model}", "--jobs", "4"], env,
                record / f"pipeline_{model}.log")
    command([sys.executable, "analysis/parallax_finalize.py", "val", label, *models], env,
            record / "publish.log")
    # Results are reviewable before the integrator is notified. Only the NAS bare remote is written.
    command(["git", "add", "docs/results/s12"])
    changed = subprocess.run(["git", "diff", "--cached", "--quiet"], check=False).returncode
    if changed:
        command(["git", "-c", "user.name=juntian", "-c", "user.email=ff3d-research-client", "commit", "-m",
                 f"Report staged E8 validation on {len(common)} paired clips"])
        command(["git", "push", "origin", "HEAD"])
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    report = (ROOT / "docs/results/s12/val/README.md").read_text()
    number = len(list(RUN.glob("HANDBACK_*.md"))) + 1
    missing_history = "image missing on disk" in read(out / "s12/clips_summary.json")["dropped"].values()
    full = (not gate.get("partial", True) and len(candidates) == gate.get("expected_clips")
            and "pi3" in models and unidepth and not missing_history)
    text = f"# S12 hand-back {number}\n\nCommit {sha}, branch s/s12. Completed A/B/C for stage {label}. "
    text += f"Outputs {out}; run record {record}. GPU0 released. No training. Inference wall timing in inference_timing.json.\n\n"
    text += (f"GPU0 reservation this attempt: {gpu_seconds / 3600:.9f} shared GPU h; "
             f"cumulative recorded val use: {usage['shared_gpu_wall_hours']:.9f} shared GPU h. "
             "Previous implementer's mini forward-time lower bound is separate (mini_audit.json).\n\n")
    text += ((f"Coverage: complete upstream val inputs, {len(common)}/{len(candidates)} clips in the fixed paired subset. "
              if full else "Incomplete: full validation until S1 and histories are complete. ")
             + "S2 train-selected localization is handled separately by parallax_s2_selected.py."
             + (" Pi3/UniDepth included." if "pi3" in models and unidepth else " Conditional S5 coverage incomplete.") + "\n\n")
    write(RUN / f"HANDBACK_{number}.md", text + report)
    write(RUN / "README.md", text + report)
    write(RUN / "MERGE_REQUEST", f"{sha}\nS12 E8 A/B/C: {len(common)} paired official-val clips; tables, three figures, scene intervals.\n"
          "Cumulative staged report; mini remains smoke only; frozen definitions and source provenance included.\n")
    write(record / "DONE", sha + "\n")
    status(f"{label} completed, hand-back {number}, merge request {sha}; continuing staged gate checks")
    if full:
        write(RUN / "VAL_COMPLETE", sha + "\n")
        if center:
            write(RUN / "FITTED_COMPLETE", sha + "\n")


def main():
    import fcntl

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--watch", action="store_true")
    args = ap.parse_args()
    os.chdir(ROOT)
    RUN.mkdir(parents=True, exist_ok=True)
    lock = (RUN / "val_watch.lock").open("a+")
    os.set_inheritable(lock.fileno(), False)
    fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    os.environ["FF3D_ROOT"] = str(P / "root")
    os.environ["FF3D_NUSC_VERSION"] = "v1.0-trainval"
    os.environ["FF3D_DATAROOT"] = "/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full"
    union_path = RUN / "val_union.json"
    union = {c["clip_id"]: c for c in read(union_path)} if union_path.exists() else {}
    while True:
        try:
            gate_path = P / "gates/s1_val_recon_ready"
            if gate_path.exists():
                gate = read(gate_path)
                union.update({c["clip_id"]: c for c in read(gate["clip_list"])})
                write(union_path, json.dumps(list(union.values()), indent=1) + "\n")
                s5_path = P / "gates/s5_val_recon_ready"
                s5 = read(s5_path) if s5_path.exists() else None
                # Before every availability phase, incorporate integrator changes via the server bare repo.
                command(["git", "-c", "user.name=juntian", "-c", "user.email=ff3d-research-client",
                         "pull", "--no-rebase", str(P / "ff3d.git"), "final"])
                if (RUN / "VAL_COMPLETE").exists():
                    status("Full core E8 val reported; separate S2 train-selected localization supplement owns its completion")
                else:
                    stage(gate, union, s5)
                status(f"phase gate snapshot: {gate.get('clips')}/{gate.get('expected_clips')} S1 clips; "
                       f"partial={gate.get('partial')}; next upstream read >=10 min after this phase")
                if (RUN / "FITTED_COMPLETE").exists() or (RUN / "S2_SELECTED_COMPLETE").exists():
                    release()
                    status("All available requested full-val A/B/C phases completed; GPU0 released")
                    return
            else:
                status("S1 val gate absent; awaiting upstream data/reconstruction")
        except Exception as exc:
            release()
            status(f"stage failed: {type(exc).__name__}: {exc}; see stage logs; next retry >=10 min")
            write(RUN / "BLOCKED.md", f"{datetime.now().astimezone().isoformat()}: {type(exc).__name__}: {exc}\n"
                  "Autonomous watcher continues other available stages; no planner reply required.\n")
            if not args.watch:
                raise
        if not args.watch:
            return
        time.sleep(600)
        # Reload committed fixes and release the large metadata heap between availability phases.
        os.execv(sys.executable, [sys.executable, *sys.argv])


if __name__ == "__main__":
    main()
