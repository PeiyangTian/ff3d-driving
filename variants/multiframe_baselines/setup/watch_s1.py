"""Resume fixed S1 stages as sensor archives arrive; never download data or install packages.

Usage: nohup python setup/watch_s1.py --run-dir $P/runs/s1 --workers 24 > watch.log 2>&1 &
Requires lists/{val,traincal}.inputs.json. Each batch uses immutable clips and unique report names.
GPU reconstruction and one CPU lifting/evaluation pipeline may overlap. Readiness files name the
exact cohort and preserve partial results until all intended clips become available.
"""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

CODE = Path(__file__).resolve().parents[1]
TZ = timezone(timedelta(hours=8))


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=1) + "\n")
    temp.replace(path)


def available(requirements):
    root = Path(requirements["dataroot"])
    clips = []
    for entry in requirements["entries"]:
        try:
            ready = all((root / name).is_file() and (root / name).stat().st_size > 0 for name in entry["inputs"])
        except FileNotFoundError:
            ready = False
        if ready:
            clips.append(entry["clip"])
    return clips


class RecoveredStage:
    """Observe an owned detached stage after a watcher-only restart."""

    def __init__(self, entry):
        self.entry = entry

    def poll(self):
        entry = self.entry
        try:
            command = Path(f"/proc/{entry['pid']}/cmdline").read_bytes().split(b"\0")
        except FileNotFoundError:
            command = []
        if any(arg.endswith(b"/s1_stage.py") for arg in command) and str(entry["batch"]["run_dir"]).encode() in command:
            return None
        record = Path(entry["batch"]["run_dir"]) / entry["phase"] / "run.json"
        return 0 if record.exists() and json.loads(record.read_text()).get("completed") else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--input-workers", type=int, default=4, help="cap metadata/LiDAR warming workers independently of lifting")
    ap.add_argument("--poll", type=int, default=30)
    ap.add_argument("--resume-owned", action="store_true", help="observe recorded detached stages after a watcher-only restart")
    args = ap.parse_args()
    run = Path(args.run_dir).resolve()
    root = Path(os.environ["FF3D_ROOT"])
    project = root.parent
    requirements = {kind: json.loads((run / f"lists/{kind}.inputs.json").read_text()) for kind in ("val", "traincal")}
    state_path = run / "watch_state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else dict(recon={}, cpu={}, blocked={}, availability={})
    lock = run / "watch.pid"
    if lock.exists():
        previous = int(lock.read_text())
        try:
            previous_cmd = Path(f"/proc/{previous}/cmdline").read_bytes()
        except FileNotFoundError:
            previous_cmd = b""
        if b"watch_s1.py" in previous_cmd:
            raise RuntimeError(f"Watcher already running: {previous}")
    previous_active = state.get("active", {})
    for entry in previous_active.values():
        if entry and Path(f"/proc/{entry['pid']}").exists() and not args.resume_owned:
            raise RuntimeError(f"An earlier owned stage may still be running: {entry}; inspect before restarting")
    lock.write_text(str(os.getpid()) + "\n")
    active = dict(gpu=None, cpu=None)
    state["active"] = dict(gpu=None, cpu=None)
    if args.resume_owned:
        for slot, entry in previous_active.items():
            if entry:
                active[slot] = (RecoveredStage(entry), entry)
                state["active"][slot] = entry

    def status(message):
        print(now(), message, flush=True)
        with (run / "STATUS.md").open("a") as f:
            f.write(f"\n- {now()} {message}\n")

    def cohort(kind, clips, directory):
        intended = [e["clip"] for e in requirements[kind]["entries"]]
        expected = Counter(c["scene"] for c in intended)
        present = Counter(c["scene"] for c in clips)
        return dict(set=kind, clips=len(clips), expected_clips=len(intended), scenes=len(present), expected_scenes=len(expected),
                    partial=len(clips) != len(intended), missing_scenes=sorted(s for s, n in expected.items() if present[s] < n),
                    unavailable_scenes=sorted(set(expected) - set(present)), clip_list=str(directory / "clips.json"),
                    clip_list_sha256=hashlib.sha256((directory / "clips.json").read_bytes()).hexdigest(),
                    run_dir=str(directory), updated=now())

    def launch(slot, kind, batch, phase):
        directory = Path(batch["run_dir"])
        env = dict(os.environ, FF3D_OUTPUT_SET=kind, FF3D_NUSC_VERSION=requirements[kind]["version"],
                   FF3D_DATAROOT=requirements[kind]["dataroot"])
        workers = min(args.workers, args.input_workers) if phase == "recon" else args.workers if phase == "lift" else 4
        command = [sys.executable, str(CODE / "setup/s1_stage.py"), phase, "--run-dir", str(directory),
                   "--clips", batch["clip_list"], "--workers", str(workers), "--gpu-workers", "4"]
        if slot == "gpu":
            with (directory / "gpu_before.txt").open("w") as log:
                subprocess.run(["nvidia-smi", "--id=0", "--query-gpu=timestamp,index,memory.used,memory.total", "--format=csv"],
                               stdout=log, stderr=subprocess.STDOUT, check=True)
            (project / "gpu/s1.txt").write_text(f"GPU0; expected <=40 GiB; {kind} {phase}, {batch['clips']} clips; started {now()}\n")
        log = (directory / f"{phase}_driver.log").open("w")
        process = subprocess.Popen(command, cwd=CODE, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
        log.close()
        entry = dict(pid=process.pid, kind=kind, phase=phase, batch=batch, command=command)
        active[slot] = (process, entry)
        state["active"][slot] = entry
        write(state_path, state)
        status(f"Started {kind} {phase}: {batch['clips']}/{batch['expected_clips']} clips, PID {process.pid}, {directory.name}.")

    status("Availability watcher started; input cohorts and report files remain immutable per batch.")
    while True:
        for slot in ("gpu", "cpu"):
            if not active[slot]:
                continue
            process, entry = active[slot]
            code = process.poll()
            if code is None:
                continue
            kind, phase, batch = entry["kind"], entry["phase"], entry["batch"]
            active[slot] = None
            state["active"][slot] = None
            if code:
                state["blocked"][f"{kind}/{phase}"] = dict(returncode=code, **entry, time=now())
                status(f"BLOCKED {kind}/{phase}: return code {code}; preserved outputs and command in {batch['run_dir']}.")
                continue
            status(f"Completed {kind} {phase}: {batch['clips']} clips.")
            if phase == "recon":
                state["recon"][kind] = batch
                clips = json.loads(Path(batch["clip_list"]).read_text())
                write(root / f"outputs/{kind}/clips.json", clips)
                gate = dict(batch, models=["vggt", "cut3r", "mast3r", "monst3r", "dav2_metric", "lidar_oracle"],
                            masks=["oracle_gt", "gdino_sam2"] if kind == "val" else ["oracle_gt"],
                            sparse_lidar_cache="cache/nusc_v1_*/lidar", stage_record=str(Path(batch["run_dir"]) / "recon/run.json"))
                write(project / f"gates/s1_{kind}_recon_ready", gate)
            elif phase == "lift" and kind == "val":
                latest = state["recon"].get(kind, batch)
                if latest["clips"] > batch["clips"]:
                    # Per-clip lifts are reusable; prioritize the larger cohort's final reports.
                    status(f"Advanced val lifting from {batch['clips']} to {latest['clips']} clips; "
                           "intermediate partial tables were not run.")
                    launch("cpu", kind, latest, "lift")
                else:
                    launch("cpu", kind, batch, "tables")
            else:
                state["cpu"][kind] = batch
                if kind == "val":
                    record = json.loads((Path(batch["run_dir"]) / "tables/run.json").read_text())
                    write(project / "gates/s1_val_tables_ready", dict(batch, reports=record["reports"],
                          stage_record=str(Path(batch["run_dir"]) / "tables/run.json")))
        current = {kind: available(req) for kind, req in requirements.items()}
        for kind, clips in current.items():
            if state["availability"].get(kind) != len(clips):
                state["availability"][kind] = len(clips)
                status(f"Available {kind}: {len(clips)}/{len(requirements[kind]['entries'])} clips, {len({c['scene'] for c in clips})}/150 scenes.")
        if not active["gpu"]:
            for kind in ("val", "traincal"):
                if len(current[kind]) <= state["recon"].get(kind, {}).get("clips", 0) or f"{kind}/recon" in state["blocked"]:
                    continue
                tag = f"{kind}_{len(current[kind]):04d}_{datetime.now(TZ).strftime('%Y%m%dT%H%M%S')}"
                directory = run / "batches" / tag
                directory.mkdir(parents=True)
                write(directory / "clips.json", current[kind])
                batch = cohort(kind, current[kind], directory)
                write(directory / "cohort.json", batch)
                launch("gpu", kind, batch, "recon")
                break
        if not active["cpu"]:
            for kind in ("val", "traincal"):
                batch = state["recon"].get(kind)
                if not batch or batch["clips"] <= state["cpu"].get(kind, {}).get("clips", 0):
                    continue
                if f"{kind}/lift" in state["blocked"] or f"{kind}/tables" in state["blocked"]:
                    continue
                launch("cpu", kind, batch, "lift")
                break
        write(state_path, state)
        if all(state["cpu"].get(kind, {}).get("clips") == len(req["entries"]) for kind, req in requirements.items()):
            status("All intended val and traincal clips completed; full validation tables are ready.")
            (run / "all_stages_completed").write_text(now() + "\n")
            break
        time.sleep(args.poll)


if __name__ == "__main__":
    main()
