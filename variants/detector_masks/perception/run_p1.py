"""Detached P1 coordinator: immutable code/list snapshots, available val first, then traincal, readiness gate.

Usage: ff3d_set val; python -u perception/run_p1.py --run-dir $P/runs/s3/p1
Runs three GPU workers capped at 7 decimal GB each (21 GB allocated plus CUDA contexts <25 GB).
"""
import argparse
import io
import os
import subprocess
import sys
import tarfile
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

from common import atomic_json, gpu_group, sha256

CODE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CODE / "datasets"))
from make_clips import available, make_clips, scene_rows, select_traincal
from nuscenes_io import ROOT, nusc


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()
    run = Path(args.run_dir)
    run.mkdir(parents=True, exist_ok=True)
    if args.workers > 3:
        ap.error("At most three 7 GB workers under the 25 GB total share")
    revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
    if subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True).strip():
        raise RuntimeError("Commit the code before starting the coordinator")
    snapshot = run / ("code_" + revision[:12])
    if not snapshot.exists():
        snapshot.mkdir()
        archive = subprocess.check_output(["git", "-C", str(CODE), "archive", "HEAD"])
        with tarfile.open(fileobj=io.BytesIO(archive)) as t:
            t.extractall(snapshot, filter="data")
        (snapshot / "REVISION").write_text(revision + "\n")
    print(now(), "metadata loading", flush=True)
    n = nusc()
    rows = scene_rows(n)
    selection = {"val": [r["scene"] for r in rows if r["split"] == "val"], "traincal": select_traincal(rows)}
    for split in ("val", "traincal"):
        clips = make_clips(n, selection[split], every=2)
        full = run / f"{split}_all.json"
        atomic_json(full, clips)
        completed = 0
        while True:
            targets = ["oracle_gt_video", "gdino_sam2_video", "movable_union_gdino_v1"]
            def complete(c, split=split, targets=targets):
                return all((Path(ROOT) / "outputs" / split / "masks" / s / f"{c['clip_id']}.npz").exists() for s in targets)
            pending = [c for c in clips if not complete(c)]
            done = len(clips) - len(pending)
            if not pending:
                break
            batch = [c for c in pending if available(n, c)]
            print(now(), split, "complete", done, "/", len(clips), "available pending", len(batch), flush=True)
            atomic_json(run / f"{split}_progress.json", {"time": now(), "complete": done,
                        "declared": len(clips), "available_pending": len(batch), "git_revision": revision})
            if not batch:
                time.sleep(60)
                continue
            folder = run / split / f"batch_{completed:04d}"
            while folder.exists():
                completed += 1
                folder = run / split / f"batch_{completed:04d}"
            folder.mkdir(parents=True)
            clip_path = folder / "clips.json"
            atomic_json(clip_path, batch)
            def worker(i, split=split, clip_path=clip_path, folder=folder):
                env = dict(os.environ, FF3D_OUTPUT_SET=split, FF3D_SHARDS=str(args.workers), FF3D_SHARD=str(i),
                           CUDA_VISIBLE_DEVICES="1", PYTHONHASHSEED="543", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
                           OPENBLAS_NUM_THREADS="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
                cmd = [sys.executable, str(snapshot / "perception/export_video_masks.py"), "--clips", str(clip_path),
                       "--memory-gb", "7"]
                record = {"command": cmd, "git_revision": revision, "dirty": False, "seed": 543,
                          "clip_list": str(clip_path), "clip_sha256": sha256(clip_path), "worker": i,
                          "gpu": 1, "start": now(), "start_epoch": time.time()}
                atomic_json(folder / f"worker_{i}.json", record)
                with open(folder / f"worker_{i}.log", "w") as log:
                    p = subprocess.run(cmd, check=False, cwd=snapshot, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
                record.update(end=now(), end_epoch=time.time(), returncode=p.returncode)
                atomic_json(folder / f"worker_{i}.json", record)
                return p.returncode
            with gpu_group(Path(ROOT).parent, priority=True), ThreadPoolExecutor(max_workers=args.workers) as pool:
                codes = list(pool.map(worker, range(args.workers)))
            if any(codes):
                raise RuntimeError(f"P1 batch failed: {codes}, see {folder}")
            completed += 1
        for source in ("oracle_gt_video", "gdino_sam2_video"):
            cmd = [sys.executable, str(snapshot / "perception/check_video_masks.py"), "--clips", str(full),
                   "--source", source, "--out", str(run / f"audit_{split}_{source}"), "--require-complete"]
            env = dict(os.environ, FF3D_OUTPUT_SET=split)
            env.pop("FF3D_SHARDS", None)
            env.pop("FF3D_SHARD", None)
            with open(run / f"audit_{split}_{source}.log", "w") as log:
                subprocess.run(cmd, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
        if split == "val":
            gate = Path(ROOT).parent / "gates/s3_video_masks_ready"
            atomic_json(gate, {"time": now(), "git_revision": revision, "clip_list": str(full),
                              "clip_sha256": sha256(full), "clips": len(clips), "scenes": len(selection[split]),
                              "sources": targets, "audit": str(run / "audit_val_oracle_gt_video/summary.json")})
            print(now(), "published", gate, flush=True)
    atomic_json(run / "complete.json", {"time": now(), "git_revision": revision, "sets": ["val", "traincal"]})
    print(now(), "P1 COMPLETE", flush=True)


if __name__ == "__main__":
    main()
