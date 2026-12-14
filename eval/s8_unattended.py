"""Finish S8 without chat polling; stop at a done/failure marker for integrator review.

Usage: .venv/bin/python -u eval/s8_unattended.py --project /.../cs543 --job 20261211
Order: S2 selected centres for all three models, S10 fixed heads and residual audits, gated S3 tracks.
Waits are internal, >=600 s; completed batches/phases skip existing. No new merge request is filed.
--smoke exercises one synthetic filter case and the marker/hand-back lifecycle in an isolated directory.
"""
import argparse
import json
import os
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from s8_batches import CODE, deliver, env, execute, now, publish, safe_process, save, sync_final
from s8_priority_followup import MODELS, detector_configs, head_configs, intended, s2_configs

HEAD_RUNS = {"unidepth_v2/native+head", "pi3/lidar+head", "pi3/mono_depth.unidepth_v2+head",
             "vggt/lidar+head", "vggt/mono_depth.unidepth_v2+head"}
PHASES = ("s2", "s10", "s3")


def ready(phase, configs, canonical):
    if phase == "s2":
        return ({c["run"].split("/")[0] for c in configs} == set(MODELS) and len(configs) >= 6 and
                all(len(c["val"]) == len(canonical["val"]) for c in configs))
    if phase == "s10":
        return {c["run"] for c in configs} == HEAD_RUNS and all(
            len(c["val"]) == len(canonical["val"]) for c in configs)
    return len(configs) == 5


def completed(project, cfg):
    result = safe_process(project, cfg)
    if result is None:
        raise RuntimeError(f"Ready input failed: {cfg['source']} {cfg['run']}; "
                           "see runs/s8/preflight and batches/*/FAILED.json")
    return result


def terminal(project, job, folder, state, smoke=False):
    record = folder if smoke else project / "runs/s8"
    number = max([int(f.stem.split("_")[1]) for f in record.glob("HANDBACK_*.md")] + [0]) + 1
    summary = (folder / "table.md").read_text() if smoke else (CODE / "docs/results/s8/README.md").read_text()
    body = (f"# S8 hand-back {number}: {'synthetic smoke only' if smoke else 'unattended phases complete'}, "
            f"{now()}\n\n" + summary + "\n\nCompleted phase records:\n```json\n" +
            json.dumps(state, indent=1) + "\n```\n\n"
            "Judgement boundary: interpret new measured comparisons and decide any further protocol changes "
            "only after the integrator wakes S8. No val-driven tuning or new variants are authorized here. "
            "D5: S2 frozen availability cohorts can be partial; D6: all dataset-pose fusion is at least "
            "an odometry upper bound; D9: head OOF is conditional on upstream calibration, not nested CV; "
            "D10: variance components are descriptive; D11: GT-conditioned controls are LiDAR oracle diagnostics. "
            "Exact counts/scene intervals/weights/inputs/commands are in the linked cohort reports and "
            "batch.json records. GPU-hours 0. No new MERGE_REQUEST; integrator review is next.\n")
    handback = record / f"HANDBACK_{number}.md"
    handback.write_text(body)
    if not smoke:
        report = CODE / "docs/results/s8/UNATTENDED.md"
        report.write_text(body)
        deliver(project, request_merge=False)
    marker = folder / f"smoke_done_{job}" if smoke else project / "gates" / f"s8_done_{job}"
    save(marker, dict(completed=now(), handback=str(handback), state=state, smoke=smoke))
    return marker


def failed(project, job, folder, error, smoke=False):
    log = project / "runs/s8/unattended.log"
    tail = "\n".join(log.read_text(errors="replace").splitlines()[-80:]) if log.exists() else "no driver log"
    marker = (folder if smoke else project / "runs/s8") / f"FAILED_{job}"
    marker.write_text(f"{now()}\n{error}\n\nDriver log tail:\n{tail}\n")
    if not smoke:
        record = project / "runs/s8"
        number = max([int(f.stem.split("_")[1]) for f in record.glob("HANDBACK_*.md")] + [0]) + 1
        (record / f"HANDBACK_{number}.md").write_text(
            f"# S8 hand-back {number}: unattended failure, {now()}\n\n{error}\n\n"
            f"Evidence and log tail: {marker}. Stop before judgement/repair; integrator wake required. "
            "Completed measurements and earlier hand-backs are preserved. No val tuning; GPU-hours 0.\n")
    return marker


def smoke(project, folder, job):
    import numpy as np
    from s8_diagnostic_math import replay
    folder.mkdir(parents=True, exist_ok=True)
    t = np.arange(20.)
    true = np.array([30., 0.])
    z = true + np.random.default_rng(543).normal(size=(20, 2)) * [2., .2]
    p = dict(radial={"*": [2., 0.]}, lateral=[.2, 0.], q=0., gate=float("inf"), v0=0.)
    estimates = replay(t, z, np.zeros_like(z), p, [None] * len(z), smooth=False)
    errors = {"single": float(np.linalg.norm(z - true, axis=1).mean()),
              "kf": float(np.linalg.norm(estimates["kf"] - true, axis=1).mean())}
    assert errors["kf"] < errors["single"]
    (folder / "table.md").write_text("# Synthetic smoke only\n\n| method | n | mean error m |\n"
                                    "|---|---:|---:|\n" + "\n".join(
                                        f"| {k} | 20 | {v:.12g} |" for k, v in errors.items()) + "\n")
    state = dict(s2="synthetic static case", s10="lifecycle only", s3="lifecycle only", seed=543)
    marker = terminal(project, job, folder, state, smoke=True)
    assert marker.exists() and json.loads(marker.read_text())["smoke"]
    fault = failed(project, job, folder, "synthetic failure-path exercise", smoke=True)
    assert "synthetic failure-path exercise" in fault.read_text()
    print("PASS one synthetic case, hand-back, success/failure markers; not scientific results", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--job", default="20261211")
    ap.add_argument("--poll", type=int, default=600)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    assert args.job.isdigit() and args.poll >= 600
    project = args.project
    run = project / "runs/s8"
    folder = run / "unattended" / ("smoke_" + args.job if args.smoke else args.job)
    folder.mkdir(parents=True, exist_ok=True)
    if args.smoke:
        smoke(project, folder, args.job)
        return
    assert Path(sys.prefix).resolve() == (project / "wt/s8/.venv").resolve()
    if (project / "gates" / f"s8_done_{args.job}").exists():
        return
    import fcntl
    lock = (run / "batch_driver.lock").open("w")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    (run / "unattended.pid").write_text(str(os.getpid()) + "\n")
    state_path = folder / "state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    try:
        assert (run / "DIAGNOSIS_DELIVERED").exists()
        for phase in PHASES:
            if phase in state:
                continue
            while True:
                if not sync_final(project, "unattended_" + phase):
                    raise RuntimeError(f"Judgement required: final merge/check failed before {phase}")
                canonical = {k: intended(project, k) for k in ("traincal", "val")}
                if phase == "s2":
                    configs, _ = s2_configs(project, canonical)
                elif phase == "s10":
                    configs = [c for c in head_configs(project, canonical, {}) if c["run"] in HEAD_RUNS]
                else:
                    error_file = run / "preflight/s3_preparation.json"
                    before = error_file.stat().st_mtime_ns if error_file.exists() else 0
                    configs = detector_configs(project)
                    if error_file.exists() and error_file.stat().st_mtime_ns != before:
                        raise RuntimeError(error_file.read_text())
                if ready(phase, configs, canonical):
                    break
                with (run / "STATUS.md").open("a") as fh:
                    fh.write(f"\n- {now()} Unattended {args.job}: waiting for {phase} inputs; "
                             f"ready runs {[c['run'] for c in configs]}; next internal check >=600 s.\n")
                print(now(), "waiting", phase, flush=True)
                time.sleep(args.poll)
            with ThreadPoolExecutor(max_workers=2) as pool:
                batches = list(pool.map(lambda c: completed(project, c), configs))
            publish(project, batches)
            deliver(project, request_merge=False)
            if phase == "s10":
                for b in batches:
                    if (run / "diagnosis/heads" / b["tag"] / "DONE.json").exists():
                        continue
                    log = run / f"head_residuals_{b['tag']}.log"
                    execute([sys.executable, "eval/s8_head_residuals.py", "--project", str(project),
                             "--batch-tag", b["tag"]], env(project, "s8_cache_trainval",
                             run / "batches" / b["tag"] / "val_clips.json"), log, [])
                deliver(project, request_merge=False)
            state[phase] = dict(completed=now(), batches=[b["tag"] for b in batches])
            save(state_path, state)
        terminal(project, args.job, folder, state)
    except Exception:
        error = traceback.format_exc()
        failed(project, args.job, folder, error)
        with (run / "STATUS.md").open("a") as fh:
            fh.write(f"\n- {now()} Unattended {args.job} FAILED; integrator wake required.\n")
        raise


if __name__ == "__main__":
    main()
