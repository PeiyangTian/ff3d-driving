"""Continue E4 over growing, explicitly partial paired validation cohorts, without planner polling.

Usage: nohup python setup/s9_watch.py --project /P > /P/runs/s9/watch.log 2>&1 &
Polls upstream gates every 600 s; explicit S3 partial certification permits only its declared clips.
First nonempty paired cohort runs immediately; later cohorts
run after >=10 new clips, >=1 hour, or completion of the intended list. Each phase pulls final,
freezes source/list/gate metadata, reuses existing S9 outputs, publishes numbered hand-backs and
requests integration. Cohort changes depend only on file readiness, never measured accuracy.
"""
import argparse
import json
import os
import subprocess
import sys
import tarfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from s9_reporting import TIER_NOTE, coverage_info, coverage_text
from s9_utils import json_write, sha256


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


def read_json(path, default=None):
    return json.loads(Path(path).read_text()) if Path(path).exists() else default


def partial_s3_clip_map(path):
    """A partial readiness marker certifies its immutable list, never all currently present files."""
    gate = read_json(path)
    if gate.get("partial") is not True or "movable_union_gdino_v1" not in gate.get("sources", []):
        raise ValueError("S3 partial gate must explicitly certify the movable union")
    source = Path(gate["clip_list"])
    if not gate.get("clip_list_sha256") or sha256(source) != gate["clip_list_sha256"]:
        raise RuntimeError("S3 partial clip-list hash does not match")
    clips = json.loads(source.read_text())
    unique = {c["clip_id"]: c for c in clips}
    if len(unique) != len(clips) or len(clips) != gate["clips"] or len({c["scene"] for c in clips}) != gate["scenes"]:
        raise ValueError("S3 partial gate count/uniqueness mismatch")
    return gate, unique


def numbered_handback(root, text):
    indices = [int(p.stem.split("_")[-1]) for p in root.glob("HANDBACK_*.md")
               if p.stem.split("_")[-1].isdigit()]
    number = max(indices, default=0)+1
    while True:
        target = root / f"HANDBACK_{number}.md"
        try:
            with target.open("x") as f:
                f.write(text)
        except FileExistsError:
            number += 1
            continue
        return target


def request_merge(root, revision, description):
    target = root / "MERGE_REQUEST"
    try:
        old = target.read_text()
    except FileNotFoundError:
        old = ""
    if old and old.splitlines()[0] != revision:
        archive = root / "merge_requests"
        archive.mkdir(exist_ok=True)
        (archive / (old.splitlines()[0] + ".txt")).write_text(old)
    temp = root / "MERGE_REQUEST.tmp"
    temp.write_text(revision + "\n" + "\n".join(description) + "\n")
    temp.replace(target)


def resource_ledger(root):
    records = []
    for pattern in ("phase_*/vggt_s9_*.json", "phase_*/cut3r_s9_*.json"):
        for path in (root / "val").glob(pattern):
            value = read_json(path)
            if value.get("gpu") is not None:
                records.append((path, value))
    seconds = 0.
    for gpu in {v["gpu"] for _, v in records}:
        intervals = sorted((datetime.fromisoformat(v["start"]).timestamp(), datetime.fromisoformat(v["end"]).timestamp())
                           for _, v in records if v["gpu"] == gpu and "end" in v)
        end = -float("inf")
        for start, stop in intervals:
            seconds += max(0., stop-max(start, end))
            end = max(end, stop)
    mini = read_json(root.parent.parent / "wt/s9/docs/results/s9/mini/measurements.json", {})
    return {"val_device_wall_hours": seconds/3600,
            "val_process_hours": sum(v.get("seconds", 0) for _, v in records)/3600,
            "known_total_stream_device_hours": mini.get("gpu_device_wall_hours", 0) + seconds/3600,
            "records": [str(path) for path, _ in records],
            "incomplete_records": [str(path) for path, v in records if "end" not in v]}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True)
    ap.add_argument("--poll-seconds", type=int, default=600)
    ap.add_argument("--audit-only", action="store_true", help="check gate/list bookkeeping without running experiments")
    args = ap.parse_args()
    project = Path(args.project)
    worktree, root, out = project / "wt/s9", project / "runs/s9", project / "root/outputs/val"
    folder = root / "watch"
    folder.mkdir(parents=True, exist_ok=True)
    state_path = folder / "state.json"
    state = read_json(state_path, {"known_clips": [], "published_clips": [], "phases": [], "last_published_epoch": 0})

    def status(message):
        line = f"- {now()}: {message}\n"
        with (root / "STATUS.md").open("a") as f:
            f.write(line)
        print(line.strip(), flush=True)

    def git(*argv):
        return subprocess.check_output(["git", "-C", str(worktree), *argv], text=True).strip()

    def target_guard():
        if git("branch", "--show-current") != "s/s9" or git("remote", "get-url", "origin") != str(project / "ff3d.git"):
            raise RuntimeError("Unexpected branch/remote; refusing publication")

    def command(name, argv, cwd, env=None):
        path = folder / (name + ".log")
        with path.open("a") as log:
            result = subprocess.run(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                    stdout=log, stderr=subprocess.STDOUT, check=False)
        with (root / "COMMANDS.md").open("a") as f:
            f.write(f"\n{now()} `{name}`: {json.dumps(argv)}; cwd={cwd}; exit={result.returncode}; log={path}.\n")
        if result.returncode:
            raise RuntimeError(f"{name} exit {result.returncode}, evidence {path}")

    def snapshot_source(phase):
        target_guard()
        if git("status", "--porcelain"):
            raise RuntimeError("S9 checkout is dirty; resolve before a new phase")
        command(phase + "_pull_final", ["git", "-c", "user.name=juntian", "-c", "user.email=ff3d-research-client",
                                        "pull", "--no-rebase", "--no-edit", "origin", "final"], worktree)
        revision = git("rev-parse", "HEAD")
        snapshot = root / ("code_" + revision)
        if not snapshot.exists():
            snapshot.mkdir()
            archive = folder / (revision + ".tar")
            with archive.open("wb") as f:
                subprocess.run(["git", "archive", "HEAD", "datasets", "geometry", "eval", "perception", "setup", "tests",
                                "README.md", "docs/interfaces.md"], cwd=worktree, stdout=f, check=True)
            with tarfile.open(archive) as tar:
                tar.extractall(snapshot, filter="data")
            (snapshot / "REVISION").write_text(revision + "\n")
            archive.unlink()
        return snapshot, revision

    def s3_readiness():
        full, partial = project / "gates/s3_video_masks_ready", project / "gates/s3_video_masks_partial_ready"
        if full.exists():
            return full, None
        if not partial.exists():
            return None, None
        meta, clips = partial_s3_clip_map(partial)
        certified = state.setdefault("s3_certified_lists", {})
        for source, expected_hash in certified.items():
            if sha256(source) != expected_hash:
                raise RuntimeError("Previously certified S3 partial list changed: " + source)
        known = {c["clip_id"]: c for c in state.get("s3_certified_clips", [])}
        for cid, clip in clips.items():
            if cid in known and known[cid] != clip:
                raise RuntimeError("S3 clip definition changed: " + cid)
            known[cid] = clip
        certified[meta["clip_list"]] = meta["clip_list_sha256"]
        state["s3_certified_clips"] = list(known.values())
        return partial, known

    def paired_cohort(gate, s3_clips=None):
        declared = json.loads(Path(gate["clip_list"]).read_text())
        if gate.get("clip_list_sha256") and sha256(gate["clip_list"]) != gate["clip_list_sha256"]:
            raise RuntimeError("S1 gate clip-list hash does not match")
        known = {c["clip_id"]: c for c in state["known_clips"]}
        certified = {gate["clip_list"]: gate.get("clip_list_sha256")}
        # Gates can describe only the latest incremental batch; retain all audited completed S1 batches.
        for path in Path(gate["run_dir"]).parent.glob("val_*/recon/run.json"):
            record = read_json(path)
            if record.get("completed") and record.get("clip_list"):
                source = Path(record["clip_list"])
                if record.get("clip_list_sha256") and sha256(source) != record["clip_list_sha256"]:
                    raise RuntimeError("Completed S1 batch list changed: " + str(source))
                certified[str(source)] = record.get("clip_list_sha256")
                declared.extend(json.loads(source.read_text()))
        for clip in declared:
            previous = known.get(clip["clip_id"])
            if previous is not None and previous != clip:
                raise RuntimeError("Clip definition changed under an existing id: " + clip["clip_id"])
            known[clip["clip_id"]] = clip
        state["known_clips"] = list(known.values())
        state["s1_certified_lists"] = certified
        if s3_clips is not None:
            for cid in known.keys() & s3_clips.keys():
                if known[cid] != s3_clips[cid]:
                    raise RuntimeError("S1/S3 disagree on clip definition: " + cid)
        required = (out / "recon/vggt", out / "recon/cut3r", out / "masks/oracle_gt", out / "masks/movable_union_gdino_v1")
        ready = {cid for cid in known if (s3_clips is None or cid in s3_clips) and
                 all((p / (cid + ".npz")).is_file() for p in required)}
        previous = state["published_clips"]
        if any(c["clip_id"] not in ready for c in previous):
            raise RuntimeError("Previously published paired inputs disappeared")
        seen = {c["clip_id"] for c in previous}
        # Preserve first-declared scene references for blur as availability grows.
        return previous + [c for cid, c in known.items() if cid in ready and cid not in seen]

    if args.audit_only:
        gate = read_json(project / "gates/s1_val_recon_ready")
        s3, s3_clips = s3_readiness()
        clips = paired_cohort(gate, s3_clips)
        result = {"coverage": coverage_info(clips, {"set": "val", "expected_clips": gate.get("expected_clips"),
                                                   "expected_scenes": gate.get("expected_scenes")}),
                  "paired_clips": clips, "certified_s1_lists": state.get("s1_certified_lists"),
                  "s3_gate": str(s3) if s3 else None, "experiments_launched": False}
        json_write(folder / "audit.json", result)
        print(json.dumps({"coverage": result["coverage"], "certified_lists": len(result["certified_s1_lists"]), "experiments_launched": False}))
        return

    last_wait = None
    while not (root / "STOP_ALL").exists():
        try:
            pending = state.get("pending_merge")
            if pending and not (root / "MERGE_REQUEST").exists():
                handled = list(root.glob("MERGED_" + pending["revision"][:7] + "*")) + \
                          list(root.glob("REJECTED_" + pending["revision"][:7] + "*"))
                if not handled:
                    request_merge(root, pending["revision"], pending["description"])
            s1 = project / "gates/s1_val_recon_ready"
            s3, s3_clips = s3_readiness()
            if not s1.exists() or s3 is None:
                wait = f"Waiting for certified paired val gates; S1={s1.exists()}, S3={s3 is not None}; no GPU reserved"
                if wait != last_wait:
                    status(wait)
                    last_wait = wait
                time.sleep(args.poll_seconds)
                continue
            gate = read_json(s1)
            clips = paired_cohort(gate, s3_clips)
            json_write(state_path, state)
            n_new = len(clips) - len(state["published_clips"])
            expected = {"set": "val", "expected_clips": gate.get("expected_clips"),
                        "expected_scenes": gate.get("expected_scenes")}
            coverage = coverage_info(clips, expected)
            if not n_new:
                if not state["phases"]:
                    wait = "Both gates exist; zero paired certified inputs ready; no GPU reserved"
                    if wait != last_wait:
                        status(wait)
                        last_wait = wait
                time.sleep(args.poll_seconds)
                continue
            if state["phases"] and n_new < 10 and coverage["partial"] and time.time()-state["last_published_epoch"] < 3600:
                time.sleep(args.poll_seconds)
                continue
            phase = f"phase_{len(state['phases'])+1:04d}_{datetime.now().strftime('%Y%m%dT%H%M%S')}"
            snapshot, revision = snapshot_source(phase)
            batch = root / "val" / phase
            batch.mkdir(parents=True)
            json_write(batch / "input_clips.json", clips)
            json_write(batch / "input_coverage.json", coverage)
            json_write(batch / "s1_gate.json", gate)
            json_write(batch / "certified_s1_lists.json", state.get("s1_certified_lists", {}))
            json_write(batch / "certified_s3_lists.json", state.get("s3_certified_lists", {}))
            json_write(batch / "readiness.json", {"s1_gate": str(s1), "s3_gate": str(s3),
                                                  "s3_full": s3.name == "s3_video_masks_ready"})
            (batch / "s3_gate.txt").write_text(s3.read_text())
            env = dict(os.environ, FF3D_OUTPUT_SET="val", FF3D_NUSC_VERSION="v1.0-trainval",
                       FF3D_DATAROOT="/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full",
                       FF3D_S9_COHORT_META=str(batch / "input_coverage.json"), FF3D_SEED="543", PYTHONHASHSEED="543")
            for key in ("FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS", "FF3D_SHARDS", "FF3D_SHARD"):
                env.pop(key, None)
            for test in ("test_eval.py", "test_lift.py", "test_mask_dynamic.py", "test_s9_watch.py"):
                command(phase + "_" + test, [sys.executable, str(snapshot / "tests" / test)], snapshot, env)
            status("Launching " + phase + ": " + coverage_text(coverage) +
                   f"; S3 certification={s3.name}; new paired clips={n_new}; source={revision}")
            command(phase + "_run", [sys.executable, str(snapshot / "setup/s9_run.py"), "--set", "val", "--run-dir", str(batch),
                                     "--clips", str(batch / "input_clips.json"), "--mean-json", str(root / "mean_train_mini.json")], snapshot, env)
            command(phase + "_zero_audit", [sys.executable, str(snapshot / "setup/s9_zero_control.py"), "--run-dir", str(batch)], snapshot, env)
            command(phase + "_review_boards", [sys.executable, str(snapshot / "setup/s9_review_boards.py"), "--run-dir", str(batch)], snapshot, env)
            destination = worktree / "docs/results/s9/val" / phase
            command(phase + "_package", [sys.executable, str(snapshot / "setup/s9_summary.py"), "--run-dir", str(batch),
                                         "--out", str(destination)], snapshot, env)
            measured = read_json(destination / "measurements.json")
            resources = resource_ledger(root)
            json_write(folder / "resources.json", resources)
            readiness_note = ("Partial S3 certification audits headers/small arrays/provenance; the full retention/IoU audit was pending at launch. "
                              if s3_clips is not None else "S3 full readiness gate was present at launch. ")
            body = (f"# S9 E4 hand-back: {phase}\n\n" + coverage_text(coverage) + "\n\n" + TIER_NOTE +
                    "\n\nDone: all prespecified primary variants on every declared paired clip; blur sensitivity on the stable first-declared clip per scene. "
                    "Not done: the remainder of the full intended list when partial; qualitative review of the largest-change galleries. "
                    "No thresholds, fills or variants selected using validation outcomes.\n\n"
                    f"Readiness source: {s3.name}. D1-D7 remain as documented in docs/results/s9/README.md. "
                    + readiness_note +
                    "Reused model/scale caches retain their original provenance; "
                    "this cumulative cohort is frozen in input_clips.json. A one-scene bootstrap cannot establish scene-level uncertainty.\n\n"
                    f"Source {revision}, branch s/s9; clips hash {sha256(batch / 'clips.json')}; seed 543, bootstrap/RANSAC 0. "
                    f"GPU device hours for new work in this phase: {measured['gpu_device_wall_hours']}; process hours {measured['gpu_process_wall_hours']}. "
                    f"Cumulative known val device hours {resources['val_device_wall_hours']}; known total stream hours {resources['known_total_stream_device_hours']}; "
                    f"incomplete GPU records={len(resources['incomplete_records'])}. "
                    "Share released before packaging.\n\n"
                    f"Outputs: {destination}; run record {batch}; shared S9 recon/lift/mask namespaces under {out}. "
                    "Needs from others: continuing S1/S3 file availability; no planner-only decision.\n\n" + (destination / "README.md").read_text())
            handback = numbered_handback(root, body)
            summary_path = worktree / "docs/results/s9/README.md"
            text = summary_path.read_text()
            text = text.replace("Validation is blocked until\n`s1_val_recon_ready` and `s3_video_masks_ready`; no validation measurements have been inspected.",
                                "Validation advances over certified S1/S3 paired cohorts; current coverage and pending review are recorded below.")
            text = text.replace("Current completed set: **mini smoke", "Initial completed set: **mini smoke")
            start, end = "<!-- S9_CURRENT_START -->", "<!-- S9_CURRENT_END -->"
            if start in text:
                text = text[:text.index(start)] + text[text.index(end)+len(end):]
            pending_text = ("Full-list completion and qualitative review remain pending." if coverage["partial"] else
                            "Full intended sampled-list tables are complete; qualitative review remains pending.")
            current = (start + "\n" + coverage_text(coverage) + " Latest measured packet: [" + phase + "](val/" + phase +
                       f"/README.md). Hand-back `{handback.name}`. " + pending_text + " "
                       "No accuracy-driven tuning. Scale tiers are explicit in every table.\n" + end + "\n\n")
            text = text.replace("# E4: mask moving objects before reconstruction\n\n", "# E4: mask moving objects before reconstruction\n\n" + current, 1)
            summary_path.write_text(text)
            target_guard()
            command(phase + "_commit", ["git", "-c", "user.name=juntian", "-c", "user.email=ff3d-research-client", "add",
                                        "--", str(destination.relative_to(worktree)), "docs/results/s9/README.md"], worktree)
            command(phase + "_commit_message", ["git", "-c", "user.name=juntian", "-c", "user.email=ff3d-research-client", "commit",
                                                "-m", "Record paired E4 validation cohort " + phase], worktree)
            published = git("rev-parse", "HEAD")
            command(phase + "_push", ["git", "push", "origin", "HEAD:s/s9"], worktree)
            description = ["E4 " + coverage_text(coverage) + " Fixed primary variants plus blur sensitivity; explicit scale tiers and scene intervals.",
                           f"Packet docs/results/s9/val/{phase}; {handback.name}; full intended list/qualitative review pending when partial."]
            with handback.open("a") as f:
                f.write(f"\nPublished commit {published}; integration requested in MERGE_REQUEST.\n")
            state["published_clips"], state["last_published_epoch"] = clips, time.time()
            state["pending_merge"] = {"revision": published, "description": description}
            state["phases"].append({"phase": phase, "coverage": coverage, "source": revision, "published_commit": published,
                                    "handback": handback.name, "run_dir": str(batch), "gpu_device_hours": measured["gpu_device_wall_hours"]})
            json_write(state_path, state)
            request_merge(root, published, description)
            status(f"Published {handback.name}, commit {published}: " + coverage_text(coverage) + "; no GPU held; continuing readiness watch")
            if not coverage["partial"]:
                status("Full intended val tables complete; all extreme galleries generated. Qualitative review and final scientific hand-back still pending.")
                break
        except (OSError, ValueError, RuntimeError, KeyError, subprocess.SubprocessError, tarfile.TarError) as error:
            status(f"BLOCKER in automatic S9 phase: {type(error).__name__}: {error}. Evidence in {folder}; prior results preserved; no planner decision inferred.")
            json_write(folder / "last_error.json", {"time": now(), "type": type(error).__name__, "error": str(error)})
            time.sleep(args.poll_seconds)


if __name__ == "__main__":
    main()
