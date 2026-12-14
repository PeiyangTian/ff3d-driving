"""Private val replay of S3's frozen final detector recipe after S10 extension inference.

No fitting and no writes to S3 sets. Exact train-proposal, mask-path and official
train-mask parity gates precede use. Full official traincal masks remain required.
Usage: python training/lift_head_replay.py --project /.../cs543
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from lift_head_workflow import Workflow, now, sha, write

CONFIG_SHA = "992e773721769e6dc6602cf6f91ec5c1648ab9e262ae598055e09c37c39ff002"
REVISION = "ce0e3df034afa2af6353f87ec6dd877519c26cfc"
SOURCE = "gdino2_sam2"


def valid(path):
    try:
        with np.load(path) as a:
            k = len(a["labels"])
            return a["scores"].shape == (8, k) and a["boxes"].shape == (k, 4) and len(a["track_ids"]) == k
    except (OSError, EOFError, ValueError, KeyError):
        return False


def compare(a, b, fields):
    with np.load(a) as x, np.load(b) as y:
        return {k: bool(np.array_equal(x[k], y[k])) for k in fields}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True, type=Path)
    args = ap.parse_args()
    f = Workflow(args.project, "producer_replay")
    p, w, r = f.p, f.w, f.r
    code = r / "code_ce0e3df034af"
    cfg = r / "detector_config.json"
    assert sha(cfg) == CONFIG_SHA
    assert (code / "REVISION").read_text().strip() == REVISION
    original = p / "runs/s3/p23/code_ce0e3df034af"
    source_hashes = {str(x.relative_to(code)): sha(x) for folder in ("perception", "datasets", "eval")
                     for x in (code / folder).glob("*.py")}
    assert all(sha(original / name) == value for name, value in source_hashes.items())
    sam = r / "vendor/sam2"
    sam_hashes = {str(x.relative_to(sam)): sha(x) for x in sam.rglob("*")
                  if x.suffix in (".py", ".yaml", ".yml") and ".git" not in x.parts}
    assert all(sha(p / "root/repos/sam2" / name) == value for name, value in sam_hashes.items())
    while not (r / "environment_ready.done").exists() or not (p / "runs/s10/extended/inference_complete.json").exists():
        f.status("Frozen S3 val replay queued behind extended native depth; no GPU/CPU worker held")
        time.sleep(600)
    python = str(w / ".venv-detector/bin/python")
    dependencies = json.loads(subprocess.check_output([python, "-c",
        "import importlib.metadata as m,json;print(json.dumps({n:m.version(n) for n in ['numpy','torch','transformers','SAM-2','nuscenes-devkit','pillow']}))"], text=True))
    expected = json.loads(cfg.read_text())["provenance"]["dependencies"]
    assert dependencies == expected, (dependencies, expected)
    manifest = json.loads((p / "runs/s1/manifest.json").read_text())
    weights = [a for a in manifest["weights"] if a["repo"] in ("IDEA-Research/grounding-dino-base", "facebook/sam2.1-hiera-large")]
    for weight in weights:
        with Path(weight["path"]).open("rb") as stream:
            assert hashlib.file_digest(stream, "sha256").hexdigest() == weight["sha256"]
    cohorts = {s: json.loads((p / f"runs/s1/lists/{s}.json").read_text()) for s in ("traincal", "val")}

    def producer_complete():
        return all((p / f"root/outputs/{s}/masks/{SOURCE}/{c['clip_id']}.npz").exists()
                   for s, clips in cohorts.items() for c in clips)

    if producer_complete():
        (r / "complete.done").write_text("Replay unnecessary: complete official S3 cohorts already exist\n")
        return
    available = [c for c in cohorts["traincal"] if (p / f"root/outputs/traincal/perception/s3/proposals/names_zoom/{c['clip_id']}.npz").exists()]
    controls = [available[0], available[-1]]
    assert len({c["clip_id"] for c in controls}) == 2
    control_list = r / "parity_clips.json"
    if control_list.exists():
        controls = json.loads(control_list.read_text())
    else:
        write(control_list, controls)
    write(r / "provenance.json", {"source_revision": REVISION, "source_sha256": source_hashes,
          "sam_source_sha256": sam_hashes,
          "config_sha256": CONFIG_SHA, "private_environment_sha256": sha(r / "environment.freeze.txt"),
          "dependencies": dependencies, "weights": weights, "deviation": "D8: identical frozen S3 recipe replayed in S10's own val namespace; no fit/config change",
          "cohort_sha256": {s: sha(p / f"runs/s1/lists/{s}.json") for s in cohorts}})

    def group(tag, stage, clips, output_set, workers):
        job = r / "batches" / tag
        job.mkdir(parents=True, exist_ok=True)
        if (job / "complete.done").exists():
            return
        f.sync()
        write(job / "clips.json", clips)
        while True:
            raw = subprocess.check_output(["nvidia-smi", "--id=0", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], text=True)
            if int(raw.strip()) >= 17000:
                break
            f.status("S3 replay waits for 17000 MiB GPU0 free; no worker held")
            time.sleep(60)
        write(job / "gpu_markers.json", {x.name: x.read_text() for x in (p / "gpu").glob("*.txt")})
        group_start = time.monotonic()
        group_time = now()
        (p / "gpu/s10.txt").write_text(f"GPU0; S10 frozen S3 {stage}, {len(clips)} clips, {workers} workers, "
            f"5 GB allocator each; <=15 decimal GB total; ends at recorded batch boundary; {now()}\n")

        def worker(i):
            env = f.env(output_set, job / "clips.json")
            env.update(CUDA_VISIBLE_DEVICES="0", CUDA_DEVICE_ORDER="PCI_BUS_ID", FF3D_SHARDS=str(workers), FF3D_SHARD=str(i),
                OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", HF_HUB_OFFLINE="1",
                TRANSFORMERS_OFFLINE="1", HF_HOME=str(p / "root/weights/hf-cache"))
            stamp = time.time_ns()
            peak = job / f"gpu_record.worker{i}.{stamp}.json"
            argv = [python, str(w / "training/lift_head_replay_worker.py"), "--code", str(code), "--record", str(peak), "--",
                    stage, "--clips", str(job / "clips.json"), "--config", str(cfg), "--mode", "zoom", "--source", SOURCE, "--memory-gb", "5"]
            record = {"argv": argv, "worker": i, "start": now(), "revision": REVISION,
                      "integration_revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=w, text=True).strip(),
                      "dirty_start": subprocess.check_output(["git", "status", "--porcelain"], cwd=w, text=True),
                      "wrapper_sha256": sha(w / "training/lift_head_replay_worker.py"), "config_sha256": CONFIG_SHA,
                      "clip_sha256": sha(job / "clips.json"), "output_set": output_set}
            path = job / f"process.worker{i}.{stamp}.json"
            write(path, record)
            start = time.monotonic()
            with (job / f"worker_{i}.log").open("a") as log:
                result = subprocess.run(argv, cwd=code, env=env, stdout=log, stderr=log, check=False)
            record.update(returncode=result.returncode, seconds=time.monotonic()-start, end=now())
            record["gpu_process_wall_hours"] = record["seconds"] / 3600
            write(path, record)
            return result.returncode

        try:
            f.status(f"S3 frozen recipe replay: {tag}, {len(clips)} clips, GPU0 <=15 GB")
            with ThreadPoolExecutor(max_workers=workers) as pool:
                results = list(pool.map(worker, range(workers)))
            assert not any(results), (tag, results)
        finally:
            (p / "gpu/s10.txt").write_text(f"S10 RELEASED GPU share between replay batches; {now()}\n")
            stamp = time.time_ns()
            write(job / f"device_group.{stamp}.json", {"gpu": 0, "workers": workers, "start": group_time,
                  "end": now(), "gpu_device_wall_hours": (time.monotonic()-group_start)/3600,
                  "definition": "one shared GPU claim wall time including process startup and I/O; not sum of workers"})
        (job / "complete.done").write_text(now())

    # Run proposals independently, then compare masks using computed versus producer-cached proposals.
    group("parity_proposals", "cache", controls, "s10_s3_recipe_smoke", 1)
    group("parity_masks", "masks", controls, "s10_s3_recipe_smoke", 1)
    checks = []
    for c in controls:
        name = c["clip_id"] + ".npz"
        source = p / "root/outputs/traincal/perception/s3/proposals/names_zoom" / name
        replay = p / "root/outputs/s10_s3_recipe_smoke/perception/s3/proposals/names_zoom" / name
        parity = compare(source, replay, ("boxes", "box_scores", "text_scores"))
        assert all(parity.values()), (name, parity)
        dest = p / "root/outputs/s10_s3_recipe_reference/perception/s3/proposals/names_zoom" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            shutil.copy2(source, dest)
        checks.append({"clip": c["clip_id"], "proposals_exact": parity})
    group("parity_reference_masks", "masks", controls, "s10_s3_recipe_reference", 1)
    fields = ("masks", "scores", "boxes", "labels", "track_ids")
    for c, check in zip(controls, checks):
        name = c["clip_id"] + ".npz"
        check["mask_paths_exact"] = compare(p / f"root/outputs/s10_s3_recipe_smoke/masks/{SOURCE}" / name,
            p / f"root/outputs/s10_s3_recipe_reference/masks/{SOURCE}" / name, fields)
        assert all(check["mask_paths_exact"].values())
    write(r / "procedural_parity.json", checks)
    out = p / "root/outputs/s10_s3_recipe_val"
    write(out / "clips.json", cohorts["val"])
    for start in range(0, len(cohorts["val"]), 256):
        if producer_complete():
            (r / "complete.done").write_text("Stopped redundant replay at a batch boundary: complete official S3 cohorts exist\n")
            return
        batch = cohorts["val"][start:start+256]
        pending = [c for c in batch if not valid(out / f"masks/{SOURCE}/{c['clip_id']}.npz")]
        # Producer outputs, if already present, always take precedence over redundant inference.
        for c in list(pending):
            source = p / f"root/outputs/val/masks/{SOURCE}/{c['clip_id']}.npz"
            if valid(source):
                dest = out / f"masks/{SOURCE}/{c['clip_id']}.npz"
                dest.parent.mkdir(parents=True, exist_ok=True)
                if not dest.exists():
                    dest.symlink_to(source)
                pending.remove(c)
        if pending:
            # Freeze the batch list once, so interrupted runs can resume safely.
            frozen = r / f"val_{start:05d}.json"
            if frozen.exists():
                pending = json.loads(frozen.read_text())
            else:
                write(frozen, pending)
            group(f"val_{start:05d}_proposals", "cache", pending, out.name, 2)
            group(f"val_{start:05d}_masks", "masks", pending, out.name, 2)
        assert all(valid(out / f"masks/{SOURCE}/{c['clip_id']}.npz") for c in batch)
    write(r / "val_complete.json", {"time": now(), "clips": len(cohorts["val"]), "output_set": out.name})
    # Replay cannot enter E6 until it agrees with actual final S3 train masks.
    while any(not valid(p / f"root/outputs/traincal/masks/{SOURCE}/{c['clip_id']}.npz") for c in cohorts["traincal"]):
        f.status("S10 final-recipe val masks complete; waiting for complete official S3 traincal and exact parity; no GPU held")
        time.sleep(600)
    for c, check in zip(controls, checks):
        name = c["clip_id"] + ".npz"
        check["official_final_masks_exact"] = compare(p / f"root/outputs/traincal/masks/{SOURCE}" / name,
            p / f"root/outputs/s10_s3_recipe_smoke/masks/{SOURCE}" / name, fields)
        assert all(check["official_final_masks_exact"].values()), check
    write(r / "official_parity.json", checks)
    write(r / "ready.json", {"time": now(), "deviation": "D8", "config_sha256": CONFIG_SHA,
          "traincal": str(p / f"root/outputs/traincal/masks/{SOURCE}"), "val": str(out / f"masks/{SOURCE}"),
          "official_parity_sha256": sha(r / "official_parity.json"), "val_clips": 2887, "traincal_clips": 2898})
    f.status("Complete-cohort S3 frozen-recipe inputs ready in S10 namespace; exact official train-mask parity passed")
    (r / "complete.done").write_text(now())


if __name__ == "__main__":
    main()
