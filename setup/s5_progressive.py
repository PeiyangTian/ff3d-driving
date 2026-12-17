"""Run frozen S1 cohorts with up to two GPU jobs (30 GB aggregate) and one CPU pipeline.

Usage: nohup .venv/bin/python setup/s5_progressive.py --project /.../cs543 > progressive.log 2>&1 &
Launch from an immutable git-archive snapshot with REVISION. Never generates a new split,
downloads data, changes dependencies, or requires S1's reconstruction gate for own inference/scoring.
"""
import argparse
import hashlib
import json
import os
import signal
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

from s5_models import CORE, ORDER, spec

CODE = Path(__file__).resolve().parents[1]
TZ = timezone(timedelta(hours=8))


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def link(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists() and not target.is_symlink():
        target.symlink_to(source, target_is_directory=True)


def environment(project, kind):
    public = project / f"root/outputs/{kind}"
    private = project / f"runs/s5/{kind}_root"
    for name in ORDER + ("vggt", "cut3r"):
        if name in ORDER:
            (public / "recon" / name).mkdir(parents=True, exist_ok=True)
        link(public / "recon" / name, private / "outputs/recon" / name)
    link(public / "masks", private / "outputs/masks")
    link(project / "root/repos", private / "repos")
    link(project / "root/weights", private / "weights")
    dataroot = str(project.parent / "shared/data/nuscenes/full")
    key = f"nusc_v1_v1.0-trainval_{hashlib.sha256(dataroot.encode()).hexdigest()[:12]}"
    gt = public / "cache" / key / "gt"
    if gt.is_dir():
        link(gt, private / "outputs/cache" / key / "gt")
    env = dict(os.environ, FF3D_ROOT=str(private), FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=dataroot,
               CUDA_DEVICE_ORDER="PCI_BUS_ID", CUDA_VISIBLE_DEVICES="1", PYTHONHASHSEED="0", FF3D_SEED="0",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENCV_FOR_THREADS_NUM="1",
               WANDB_MODE="disabled",
               DO_NOT_TRACK="1", HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
               TORCH_HOME=str(project / "runs/s5/torch_cache"), PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True")
    for key in ("FF3D_OUTPUT_SET", "FF3D_CLIPS", "FF3D_SHARDS", "FF3D_SHARD", "FF3D_CENTER_PARAMS",
                "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        env.pop(key, None)
    return env


def available(requirements, mode="complete", checked=None):
    assert mode in ("complete", "images", "reference")
    root = Path(requirements["dataroot"])
    checked = {} if checked is None else checked

    def present(name):
        path = root / name
        key = str(path)
        if key not in checked:
            try:
                checked[key] = path.stat().st_size > 0
            except FileNotFoundError:
                checked[key] = False
        return checked[key]

    ready = []
    for entry in requirements["entries"]:
        inputs = entry["inputs"]
        if mode == "reference":
            inputs = [inputs[entry["clip"]["ref_index"]]]
        elif mode == "images":
            inputs = inputs[:len(entry["clip"]["sample_data_tokens"])]
        complete = all(present(f) for f in inputs)
        if complete:
            ready.append(entry["clip"])
    return ready


def cached(project, kind, model, clips):
    folder = project / f"root/outputs/{kind}/recon/{model}"
    names = {p.stem for p in folder.glob("*.npz") if not p.name.endswith(".tmp.npz")}
    return [c for c in clips if c["clip_id"] in names]


def pending(clips, done, active, kind, model):
    """Reserve each clip for one live writer; a cache's temporary filename is shared per clip."""
    reserved = {cid for job in active if job and job["set"] == kind and job["model"] == model
                for cid in job.get("reserved_clip_ids", [])}
    return [c for c in clips if c["clip_id"] not in done and c["clip_id"] not in reserved]


def gpu_priority(slot, counts):
    """Unblock train-scene consumers after both core val caches are full; preserve val model order."""
    val, train = ("val", ORDER), ("traincal", CORE)
    if slot == "gpu1" and all(counts.get(f"val/{m}") == 2887 for m in CORE) and any(
            counts.get(f"traincal/{m}") != 2898 for m in CORE):
        return train, val
    return val, train


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--poll", type=int, default=30)
    ap.add_argument("--batch-size", type=int, default=256)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--gpu-workers", type=int, choices=(1, 2), default=2)
    args = ap.parse_args()
    p, run = args.project, args.project / "runs/s5"
    revision = (CODE / "REVISION").read_text().strip()
    lock = run / "progressive.pid"
    if lock.exists():
        proc = Path("/proc") / lock.read_text().strip() / "cmdline"
        if proc.exists() and b"s5_progressive.py" in proc.read_bytes():
            raise RuntimeError("S5 progressive worker already running")
    lock.write_text(str(os.getpid()) + "\n")
    requirements = {}
    from nuscenes.utils.splits import train, val

    for kind, count in (("val", 2887), ("traincal", 2898)):
        source = p / f"runs/s1/lists/{kind}.inputs.json"
        req = json.loads(source.read_text())
        original = p / f"wt/s1/datasets/lists/{kind}.json"
        assert hashlib.sha256(original.read_bytes()).hexdigest() == req["clip_list_sha256"]
        committed = subprocess.check_output(["git", f"--git-dir={p / 'ff3d.git'}", "show",
                                            f"2bd648b:datasets/lists/{kind}.json"])
        assert hashlib.sha256(committed).hexdigest() == req["clip_list_sha256"]
        clips = json.loads(original.read_text())
        assert clips == [e["clip"] for e in req["entries"]] and len(clips) == count
        assert len({c["scene"] for c in clips}) == 150
        assert len({c["clip_id"] for c in clips}) == count
        assert {c["scene"] for c in clips} <= set(val if kind == "val" else train)
        assert all(c["camera"] == "CAM_FRONT" and c["ref_index"] == 7 and
                   len(c["sample_data_tokens"]) == 8 for c in clips)
        assert req["version"] == "v1.0-trainval" and req["metadata_audit"]["split_checked"] == kind
        requirements[kind] = req
        write(run / f"cohorts/{kind}.json", clips)
        write(run / f"cohorts/{kind}_source.json", {"source": str(original), "requirements": str(source),
              "source_commit": "2bd648b552adfcbc09496bae21a02adee8c68a72", "sha256": req["clip_list_sha256"]})
        environment(p, kind)
    state_path = run / "progressive_state.json"
    state = {"start": now(), "code_revision": revision, "availability": {}, "caches": {}, "active": {}, "evaluations": {}, "failures": []}
    # Completed batch reports remain reusable across a clean restart.
    if state_path.exists():
        old = json.loads(state_path.read_text())
        if any(Path(f"/proc/{j['pid']}").exists() for j in old.get("active", {}).values() if j):
            raise RuntimeError("An earlier owned subprocess may still run; inspect before restarting")
        state["evaluations"] = old.get("evaluations", {})
    gpu_slots = [f"gpu{i}" for i in range(args.gpu_workers)]
    slots = dict.fromkeys(gpu_slots + ["cpu"])
    state["configuration"] = {"gpu_workers": args.gpu_workers, "allocator_gb_each": 10,
                              "aggregate_context_headroom_gb": 10, "aggregate_share_gb": 30,
                              "opencv_threads_each": 1, "traincal_lane_after_core_val": "gpu1"}
    state["failures"] = old.get("failures", []) if state_path.exists() else []
    blocked = {(j["phase"], f"{j['set']}/{j['model']}", j["paired_baselines"]) for j in state["failures"]}
    previous_ready = {(kind, mode): set() for kind in requirements for mode in ("complete", "images", "reference")}
    pool = ThreadPoolExecutor(max_workers=args.gpu_workers + 1)

    def status(message):
        print(now(), message, flush=True)
        with (run / "STATUS.md").open("a") as f:
            f.write(f"\n- {now()}: {message}\n")

    def execute(argv, folder, env, slot):
        started = time.monotonic()
        with (folder / "driver.log").open("w") as log:
            process = subprocess.Popen(argv, cwd=CODE, env=env, stdin=subprocess.DEVNULL,
                                       stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
            state["active"][slot]["pid"] = process.pid
            try:
                code = process.wait(timeout=21600)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGTERM)
                try:
                    process.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()
                code = 124
        return {"returncode": code, "seconds": time.monotonic() - started}

    def launch(slot, kind, model, clips, baseline=False):
        gpu = slot.startswith("gpu")
        stamp = datetime.now(TZ).strftime("%Y%m%dT%H%M%S")
        tag = f"{kind}_{model}_{len(clips):04d}_{stamp}_{slot}" + ("_paired" if baseline else "")
        folder = run / "progressive_batches" / tag
        folder.mkdir(parents=True)
        write(folder / "clips.json", clips)
        env = environment(p, kind)
        env["FF3D_CLIPS"] = str(folder / "clips.json")
        meta = {"set": kind, "model": model, "phase": "gpu" if gpu else "cpu", "slot": slot,
                    "start": now(), "revision": revision,
                    "clips": len(clips), "scenes": len({c['scene'] for c in clips}),
                    "expected_clips": len(requirements[kind]["entries"]), "clip_list": str(folder / "clips.json"),
                    "clips_sha256": hashlib.sha256((folder / "clips.json").read_bytes()).hexdigest(),
                    "paired_baselines": baseline, "partial": len(clips) != len(requirements[kind]["entries"])}
        meta["required_inputs"] = ("reference_image" if model in ("unidepth_v2", "da3_metric") else "eight_images") \
            if gpu else "complete_sensors_and_oracle_masks"
        python = str(p / "wt/s5/.venv/bin/python")
        if gpu:
            meta["reserved_clip_ids"] = [c["clip_id"] for c in clips]
            s = spec(model, p)
            argv = [s["python"], str(CODE / "setup/s5_record.py"), "--record-dir", str(run / "records"),
                    "--tag", tag, "--clips", str(folder / "clips.json"), "--weights", s["weights"],
                    "--expected-weight-sha256", s["expected_sha256"], "--source-repo", s["source_repo"],
                    "--source-sha", s["source_sha"], "--", s["python"], str(CODE / s["script"]),
                    str(folder / "clips.json"), "--weights", s["weights"], "--repo", s["repo"],
                    "--memory-gb", "10", *s["extra"]]
            before = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.used,memory.free", "--format=csv"], text=True)
            (folder / "gpu_before.txt").write_text(before)
            (p / "gpu/s5.txt").write_text(f"GPU1; S5 <=2 inference jobs, 10 GB allocator each +10 GB total context headroom; <=30 GB aggregate; latest {kind}/{model}; {now()}\n")
        else:
            argv = [python, str(CODE / "setup/s5_eval.py"), model, "--clips", str(folder / "clips.json"),
                    "--out", str(folder), "--workers", str(args.workers)] + (["--baselines"] if baseline else [])
            own = state["evaluations"].get(f"{kind}/{model}/own")
            if baseline and own and own["clips_sha256"] == meta["clips_sha256"]:
                argv += ["--reuse-evaluation", str(Path(own["directory"]) / "evaluation")]
        meta["command"] = argv
        write(folder / "batch.json", meta)
        state["active"][slot] = dict(meta, pid=-1, directory=str(folder))
        slots[slot] = (pool.submit(execute, argv, folder, env, slot), meta, folder)
        status(f"Started {slot} {kind}/{model}: {len(clips)} clips, {folder.name}.")

    status(f"Progressive frozen-cohort driver started at {revision}; own recon/eval do not wait for G1.")
    while True:
        for slot, job in list(slots.items()):
            if not job or not job[0].done():
                continue
            future, meta, folder = job
            result = future.result()
            meta.update(result, end=now())
            write(folder / "batch.json", meta)
            slots[slot] = state["active"][slot] = None
            key = f"{meta['set']}/{meta['model']}"
            if result["returncode"]:
                blocked.add((meta["phase"], key, meta["paired_baselines"]))
                state["failures"].append(dict(meta, directory=str(folder)))
                status(f"FAILED {slot} {key}, exit {result['returncode']}; preserved {folder}.")
            else:
                if slot == "cpu":
                    state["evaluations"][key + ("/paired" if meta["paired_baselines"] else "/own")] = dict(meta, directory=str(folder))
                status(f"Completed {slot} {key}: {meta['clips']} clips.")
            if slot.startswith("gpu"):
                active_count = sum(bool(slots[g]) for g in gpu_slots)
                (p / "gpu/s5.txt").write_text(f"GPU1; S5 {active_count} active inference jobs; <=30 GB aggregate, 10 GB allocator each; {now()}\n")
        current, inference_ready = {}, {}
        checked_inputs = {}
        for kind, req in requirements.items():
            for mode in ("complete", "images", "reference"):
                ready = available(req, mode, checked_inputs)
                # Require two consecutive polls so the last extracted sensor file has closed.
                stable = [c for c in ready if c["clip_id"] in previous_ready[kind, mode]]
                previous_ready[kind, mode] = {c["clip_id"] for c in ready}
                if mode == "complete":
                    current[kind] = stable
                else:
                    inference_ready[kind, mode] = stable
        state["inference_availability"] = {f"{k}/{m}": len(v) for (k, m), v in inference_ready.items()}
        for kind, clips in current.items():
            if state["availability"].get(kind) != len(clips):
                status(f"Available {kind}: {len(clips)}/{len(requirements[kind]['entries'])} clips.")
            state["availability"][kind] = len(clips)
            all_clips = [e["clip"] for e in requirements[kind]["entries"]]
            models = ORDER if kind == "val" else CORE
            complete = {}
            for model in models:
                count = len(cached(p, kind, model, all_clips))
                state["caches"][f"{kind}/{model}"] = count
                if count == len(all_clips):
                    complete[model] = {"cache": f"outputs/{kind}/recon/{model}", "clips": count}
            if all(m in complete for m in CORE):
                write(p / f"gates/s5_{kind}_recon_ready", {"updated": now(), "set": kind, "partial": False,
                      "expected_clips": len(all_clips), "scenes": 150, "models": complete, "source_revision": revision,
                      "cohort": str(run / f"cohorts/{kind}.json")})
        for gpu_slot in gpu_slots:
            if slots[gpu_slot]:
                continue
            free = int(subprocess.check_output(["nvidia-smi", "--id=1", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], text=True).strip())
            # Count pending contexts conservatively even before they allocate on the device.
            required = 30000 if any(slots[g] for g in gpu_slots) else 16000
            if free >= required:
                selected = False
                for kind, models in gpu_priority(gpu_slot, state["caches"]):
                    for model in models:
                        if ("gpu", f"{kind}/{model}", False) in blocked:
                            continue
                        mode = "reference" if model in ("unidepth_v2", "da3_metric") else "images"
                        ready = inference_ready[kind, mode]
                        done = {c["clip_id"] for c in cached(p, kind, model, ready)}
                        active = [state["active"].get(g) for g in gpu_slots]
                        # Finish a new model/set's two-clip operational check before expanding it.
                        if any(j and j["set"] == kind and j["model"] == model and j["clips"] <= 2 for j in active):
                            continue
                        missing = pending(ready, done, active, kind, model)
                        if missing:
                            size = args.batch_size if state["caches"][f"{kind}/{model}"] else 2
                            launch(gpu_slot, kind, model, missing[:size])
                            selected = True
                            break
                    if selected:
                        break
        if not slots["cpu"]:
            for model in ORDER:
                all_clips = current["val"]
                masks = p / "root/outputs/val/masks/oracle_gt"
                candidates = [c for c in cached(p, "val", model, all_clips) if (masks / f"{c['clip_id']}.npz").is_file()]
                selected = False
                for baseline in (False, True):
                    if baseline and not (p / "gates/s1_val_recon_ready").exists():
                        continue
                    if ("cpu", f"val/{model}", baseline) in blocked:
                        continue
                    clips = candidates
                    if baseline:
                        for name in ("vggt", "cut3r"):
                            clips = cached(p, "val", name, clips)
                    old = state["evaluations"].get(f"val/{model}/" + ("paired" if baseline else "own"), {})
                    if clips and len(clips) > old.get("clips", 0) and (len(clips) - old.get("clips", 0) >= 64 or
                                                                     len(clips) == 2887):
                        launch("cpu", "val", model, clips, baseline)
                        selected = True
                        break
                if selected:
                    break
        state["updated"] = now()
        write(state_path, state)
        if all(state["caches"].get(f"val/{m}") == 2887 for m in ORDER) and all(
                state["caches"].get(f"traincal/{m}") == 2898 for m in CORE) and all(
                state["evaluations"].get(f"val/{m}/paired", {}).get("clips") == 2887 for m in ORDER):
            status("All requested reconstruction caches and complete paired val tables finished.")
            (run / "progressive_completed").write_text(now() + "\n")
            (p / "gpu/s5.txt").write_text(f"GPU1; S5 RELEASED; progressive work complete; {now()}\n")
            break
        time.sleep(args.poll)


if __name__ == "__main__":
    main()
