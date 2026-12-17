"""Prepare S10's complementary 550 train scenes with bounded, resumable GPU inference batches.

Usage: .venv/bin/python -u training/lift_head_extended.py --project /.../cs543 [--smoke]
Full inference waits for priority-1 source reports; --smoke verifies two training clips only.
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


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def valid(path, stage):
    if not path.exists():
        return False
    import zipfile
    try:
        with zipfile.ZipFile(path) as z:
            required = {"depth.npy", "metadata_json.npy"} if stage == "depth" else {"masks.npy", "track_ids.npy", "labels.npy"}
            return required <= set(z.namelist())
    except (OSError, zipfile.BadZipFile):
        return False


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--parity", action="store_true", help="two traincal overlap controls")
    ap.add_argument("--batch-size", type=int, default=1024)
    ap.add_argument("--gpu", type=int, choices=(0, 1), help="pin a GPU after reviewing shared reservations")
    ap.add_argument("--after-native", action="store_true", help="overlap GPU-only data preparation with the remaining CPU P1 fits")
    args = ap.parse_args()
    p, w = args.project, args.project / "wt/s10"
    r = p / "runs/s10/extended"
    clips = json.loads((r / "extra550_clips.json").read_text())
    if args.parity:
        import numpy as np
        candidates = json.loads((p / "runs/s1/lists/traincal.json").read_text())
        clips = []
        for i in np.linspace(0, len(candidates) - 1, 12, dtype=int):
            c = candidates[i]
            with np.load(p / f"root/outputs/traincal/masks/oracle_gt/{c['clip_id']}.npz") as masks:
                if len(masks["labels"]):
                    clips.append(c)
            if len(clips) == 2:
                break
        assert len(clips) == 2
        args.smoke = True
    elif args.smoke:
        clips = [clips[0], clips[len(clips) // 2]]
    output_set = "s10_environment_parity" if args.parity else "s10_extended_smoke" if args.smoke else "s10_extra_train"
    output = p / "root/outputs" / output_set
    output.mkdir(parents=True, exist_ok=True)
    if args.smoke:
        (output / "clips.json").write_text(json.dumps(clips, indent=1) + "\n")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=w, text=True).strip()
    code = r / f"code_{revision[:12]}"
    if not code.exists():
        code.mkdir()
        archive = r / f"code_{revision[:12]}.tar"
        with archive.open("wb") as f:
            subprocess.run(["git", "archive", "HEAD"], cwd=w, stdout=f, check=True)
        subprocess.run(["tar", "-xf", str(archive), "-C", str(code)], check=True)
        (code / "REVISION").write_text(revision)
    if (p / "runs/s5/torch_cache").exists() and not (r / "torch_cache").exists():
        shutil.copytree(p / "runs/s5/torch_cache", r / "torch_cache")
    batch_root = r / ("parity_batches" if args.parity else "smoke_batches" if args.smoke else "batches")
    batch_root.mkdir(exist_ok=True)
    gpu_seconds = 0.

    def status(message):
        print(now(), message, flush=True)
        with (p / "runs/s10/STATUS.md").open("a") as f:
            f.write(f"\n- {now()} {message}\n")

    if not args.smoke:
        parity = json.loads((r / "parity_complete.json").read_text())
        assert len(parity["overlap_controls"]) == 2
        assert all(c["sam2_exact"] and c["depth_max_abs_m"] == 0 for c in parity["overlap_controls"])
        required_reports = ("unidepth_v2",) if args.after_native else ("unidepth_v2", "pi3", "vggt", "lidar_oracle")
        while not all((p / f"runs/s10/priority/{m}/published.done").exists() for m in required_reports):
            status(f"Extended 550-scene inference queued behind {required_reports} reports; no GPU held")
            time.sleep(600)
    for stage, folder in (("masks", "masks/oracle_gt"), ("depth", "recon/unidepth_v2")):
        from lift_head_workflow import Workflow
        Workflow(p, "extended").sync()
        integration = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=w, text=True).strip()
        (r / f"{stage}_integration_{time.time_ns()}.json").write_text(json.dumps({
            "integration_revision": integration, "inference_frozen_revision": revision,
            "after_native": args.after_native, "gpu_pin": args.gpu}, indent=1))
        missing = [c for c in clips if not valid(output / folder / f"{c['clip_id']}.npz", stage)]
        # Standard exporters skip existing paths. Preserve interrupted S10 files for diagnosis,
        # then let the exporter recreate them; never alter another stream's artifacts.
        assert output.parent == p / "root/outputs" and output.name.startswith("s10_")
        for c in missing:
            path = output / folder / f"{c['clip_id']}.npz"
            if path.exists():
                path.rename(path.with_suffix(f".invalid.{time.time_ns()}.npz"))
        for start in range(0, len(missing), args.batch_size):
            selected = missing[start:start + args.batch_size]
            tag = f"{stage}_{start:05d}_{hashlib.sha256(json.dumps(selected,sort_keys=True).encode()).hexdigest()[:10]}"
            job = batch_root / tag
            job.mkdir(exist_ok=True)
            (job / "clips.json").write_text(json.dumps(selected, indent=1) + "\n")
            if (job / "success.done").exists() and all(valid(output / folder / f"{c['clip_id']}.npz", stage) for c in selected):
                continue
            while True:
                text = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"], text=True)
                candidates = [tuple(map(int, line.split(","))) for line in text.strip().splitlines()]
                if args.gpu is not None:
                    candidates = [c for c in candidates if c[0] == args.gpu]
                gpu, free = max(candidates, key=lambda x: x[1])
                if free >= 17000:
                    break
                (p / "gpu/s10.txt").write_text(f"S10 RELEASED, waiting for 17000 MiB free before a <=15 GB batch; {now()}\n")
                time.sleep(60)
            markers = {f.name: f.read_text() for f in (p / "gpu").glob("*.txt")}
            (job / "gpu_markers.json").write_text(json.dumps(markers, indent=1))
            (p / "gpu/s10.txt").write_text(f"GPU{gpu}; S10 {stage}, {len(selected)} train clips; <=15 decimal GB total, "
                                             f"12 GB allocator; bounded batch, ends on completion; {now()}\n")
            environment = ".venv-sam2" if stage == "masks" else ".venv-unidepth"
            argv = [str(w / environment / "bin/python"), str(code / "training/lift_head_gpu.py"), stage,
                    "--project", str(p), "--clips", str(job / "clips.json"), "--gpu", str(gpu), "--set", output_set,
                    "--record", str(job / "gpu_record.json")]
            status(f"Extended {'SMOKE ' if args.smoke else ''}{stage}: {len(selected)} clips on GPU{gpu}, <=15 GB")
            # Retain failed/repeated attempt costs rather than overwriting their records.
            stamp = time.time_ns()
            for name in ("process.json", "gpu_record.json"):
                previous = job / name
                if previous.exists():
                    previous.rename(job / f"{previous.stem}.{stamp}.json")
            begin = time.monotonic()
            with (job / "run.log").open("a") as f:
                process = subprocess.Popen(argv, cwd=code, stdin=subprocess.DEVNULL, stdout=f, stderr=f,
                                           start_new_session=True, env=dict(os.environ, WANDB_MODE="disabled"))
                (job / "pid").write_text(str(process.pid))
                result = process.wait()
            seconds = time.monotonic() - begin
            gpu_seconds += seconds
            (job / "process.json").write_text(json.dumps({"argv":argv,"returncode":result,"seconds":seconds,
                "gpu_process_wall_hours":seconds/3600,"revision":revision},indent=1))
            (p / "gpu/s10.txt").write_text(f"S10 RELEASED GPU share between batches; completed {stage}; {now()}\n")
            if result:
                raise RuntimeError(f"GPU batch failed; share released; inspect {job}/run.log")
            assert all(valid(output / folder / f"{c['clip_id']}.npz", stage) for c in selected)
            (job / "success.done").write_text(now())
        status(f"Extended {'SMOKE ' if args.smoke else ''}{stage} complete: {len(clips)} clips")
    summary = {"time":now(),"label":"smoke only" if args.smoke else "training inputs, not validation results",
               "clips":len(clips),"scenes":len({c['scene'] for c in clips}),"set":output_set,
               "gpu_process_wall_hours_this_run":gpu_seconds/3600,"code":revision}
    summary.update(gpu_pin=args.gpu, after_native=args.after_native)
    if args.parity:
        comparisons = []
        for c in clips:
            cid = c["clip_id"]
            with np.load(output / f"masks/oracle_gt/{cid}.npz") as a, np.load(p / f"root/outputs/traincal/masks/oracle_gt/{cid}.npz") as b:
                same = np.array_equal(a["masks"], b["masks"])
                assert same, f"SAM2 overlap differs: {cid}"
            with np.load(output / f"recon/unidepth_v2/{cid}.npz") as a, np.load(p / f"root/outputs/traincal/recon/unidepth_v2/{cid}.npz") as b:
                delta = np.abs(a["depth"] - b["depth"])
                relative = delta / np.maximum(np.abs(b["depth"]), 1e-6)
                assert np.allclose(a["depth"], b["depth"], rtol=1e-4, atol=1e-4), f"UniDepth overlap differs: {cid}"
            comparisons.append({"clip":cid,"sam2_exact":same,"depth_max_abs_m":float(delta.max()),
                                "depth_max_relative":float(relative.max())})
        summary["overlap_controls"] = comparisons
    (r / ("parity_complete.json" if args.parity else "smoke_complete.json" if args.smoke else "inference_complete.json")).write_text(json.dumps(summary,indent=1))
    status(f"Extended inputs complete: {summary}")


if __name__ == "__main__":
    main()
