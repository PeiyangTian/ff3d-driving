"""Detached S3 P2/P3 pipeline with P1-priority GPU sharing, immutable code, and complete-list reporting.

Usage: ff3d_set val; python -u perception/run_perception.py --run-dir $P/runs/s3/p23
Prerequisite: the P1 coordinator is running. Sensor arrivals are polled; P1 gets GPU priority.
Fits only on complete traincal; val settings are frozen before val inference/reporting.
"""
import argparse
import io
import json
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


class Pipeline:
    def __init__(self, run):
        self.run = run
        self.run.mkdir(parents=True, exist_ok=True)
        self.project = Path(ROOT).parent
        self.revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
        if subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True).strip():
            raise RuntimeError("Commit code before starting")
        self.code = run / ("code_" + self.revision[:12])
        if not self.code.exists():
            self.code.mkdir()
            archive = subprocess.check_output(["git", "-C", str(CODE), "archive", "HEAD"])
            with tarfile.open(fileobj=io.BytesIO(archive)) as t:
                t.extractall(self.code, filter="data")
            (self.code / "REVISION").write_text(self.revision + "\n")
        self.n = nusc()
        rows = scene_rows(self.n)
        self.clips = {"val": make_clips(self.n, [r["scene"] for r in rows if r["split"] == "val"], every=2),
                      "traincal": make_clips(self.n, select_traincal(rows), every=2)}
        for split, clips in self.clips.items():
            atomic_json(run / f"{split}_all.json", clips)
        self.calibration_clips = []
        for scene in sorted({c["scene"] for c in self.clips["traincal"]}):
            sc = sorted([c for c in self.clips["traincal"] if c["scene"] == scene], key=lambda c: c["clip_id"])
            # Four evenly spaced references per scene are fixed before looking at any predictions.
            indices = sorted({round(i * (len(sc) - 1) / 3) for i in range(4)})
            self.calibration_clips.extend(sc[i] for i in indices)
        atomic_json(run / "traincal_calibration.json", self.calibration_clips)

    def command(self, name, argv, split, clips, workers=1, gpu=False):
        folder = self.run / name
        attempt = 1
        while folder.exists():
            folder = self.run / f"{name}_attempt_{attempt}"
            attempt += 1
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / "clips.json"
        atomic_json(path, clips)
        def worker(i):
            env = dict(os.environ, FF3D_OUTPUT_SET=split, FF3D_CLIPS=str(path), FF3D_SHARDS=str(workers), FF3D_SHARD=str(i),
                       CUDA_VISIBLE_DEVICES="1" if gpu else "", FF3D_SEED="543", PYTHONHASHSEED="543", OMP_NUM_THREADS="1",
                       OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
            env["OPENCV_FOR_THREADS_NUM"] = "1"
            cmd = [sys.executable, str(self.code / argv[0]), *argv[1:]]
            record = {"command": cmd, "environment": {k: v for k, v in env.items() if k.startswith("FF3D_") or k in
                         ("CUDA_VISIBLE_DEVICES", "PYTHONHASHSEED", "OMP_NUM_THREADS")}, "git_revision": self.revision,
                          "dirty": False, "seed": 543, "clip_list": str(path), "clip_sha256": sha256(path), "start": now(),
                          "start_epoch": time.time(), "gpu": 1 if gpu else None, "worker": i}
            atomic_json(folder / f"worker_{i}.json", record)
            with open(folder / f"worker_{i}.log", "w") as log:
                proc = subprocess.run(cmd, cwd=self.code, env=env, stdin=subprocess.DEVNULL,
                                      stdout=log, stderr=subprocess.STDOUT, check=False)
            record.update(end=now(), end_epoch=time.time(), returncode=proc.returncode)
            atomic_json(folder / f"worker_{i}.json", record)
            return proc.returncode
        print(now(), "START", name, len(clips), "clips", flush=True)
        if gpu:
            with gpu_group(self.project), ThreadPoolExecutor(max_workers=workers) as pool:
                codes = list(pool.map(worker, range(workers)))
        else:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                codes = list(pool.map(worker, range(workers)))
        if any(codes):
            raise RuntimeError(f"Stage {name} failed: {codes}; see {folder}")
        print(now(), "END", name, flush=True)

    def incremental(self, name, argv, split, complete, prerequisite=None, gpu=True, batch_size=60, workers=3, target_clips=None):
        serial = 0
        while True:
            pending = [c for c in (self.clips[split] if target_clips is None else target_clips) if not complete(c)]
            if not pending:
                return
            limit = max(batch_size, 300) if gpu and (self.project / "runs/s3/p1/complete.json").exists() else batch_size
            batch = [c for c in pending if available(self.n, c) and (prerequisite is None or prerequisite(c))][:limit]
            print(now(), name, "remaining", len(pending), "ready batch", len(batch), flush=True)
            if not batch:
                time.sleep(60)
                continue
            while (self.run / f"{name}_{serial:04d}").exists():
                serial += 1
            self.command(f"{name}_{serial:04d}", argv, split, batch, workers, gpu)
            serial += 1

    def mask_path(self, split, source, c):
        return Path(ROOT) / "outputs" / split / "masks" / source / f"{c['clip_id']}.npz"

    def proposal_path(self, split, prompt, mode, c):
        return Path(ROOT) / "outputs" / split / "perception/s3/proposals" / f"{prompt}_{mode}" / f"{c['clip_id']}.npz"

    def lift_path(self, split, source, model, method, c):
        return Path(ROOT) / "outputs" / split / "lifted" / source / model / method / f"{c['clip_id']}.json"

    def run_all(self):
        prompts = ["names", "articles", "synonyms"]
        self.incremental("calibration_proposals", ["perception/detector_experiment.py", "cache"], "traincal",
                         lambda c: all(self.proposal_path("traincal", p, "full", c).exists() for p in prompts),
                         target_clips=self.calibration_clips)
        config = self.run / "detector_config.json"
        if not config.exists():
            self.command("fit_detector", ["perception/detector_experiment.py", "fit", "--clips", str(self.run / "traincal_calibration.json"),
                                         "--config", str(config)], "traincal", self.calibration_clips)
        chosen = json.loads(config.read_text())["prompt"]
        ranking_config = self.run / "detector_config_low.json"
        if not ranking_config.exists():
            low = json.loads(config.read_text())
            low["f2_thresholds"] = {label: list(t) for label, t in low["thresholds"].items()}
            for label in ("car", "pedestrian"):
                low["thresholds"][label] = [0.10, 0.10]
            low.update(operating_point="predeclared low-score floor for ranked recall/AP; F2 thresholds recorded separately",
                       parent_config_sha256=sha256(config))
            atomic_json(ranking_config, low)
        print(now(), "FROZEN DETECTOR CONFIG", config, sha256(config), flush=True)
        for split in ("traincal", "val"):
            self.incremental(f"{split}_zoom_proposals", ["perception/detector_experiment.py", "cache", "--config", str(config), "--mode", "zoom"],
                             split, lambda c, split=split: self.proposal_path(split, chosen, "zoom", c).exists())
            specs = [("gdino2_sam2", "zoom", config)]
            if split == "val":
                specs += [("gdino2_sam2_full", "full", config), ("gdino2_sam2_low", "zoom", ranking_config),
                          ("gdino_nov30_s3", "baseline", None)]
            for source, mode, source_config in specs:
                argv = ["perception/detector_experiment.py", "masks", "--source", source]
                argv += ["--baseline"] if mode == "baseline" else ["--config", str(source_config), "--mode", mode]
                self.incremental(f"{split}_{source}_masks", argv, split,
                                 lambda c, split=split, source=source: self.mask_path(split, source, c).exists())
        self.command("val_detector_report", ["perception/detector_experiment.py", "report", "--out", str(self.run / "p2_val")],
                     "val", self.clips["val"])
        for split in ("traincal", "val"):
            sources = ["gdino2_sam2"] if split == "traincal" else ["gdino_nov30_s3", "gdino2_sam2_full", "gdino2_sam2", "gdino2_sam2_low"]
            for source in sources:
                self.incremental(f"{split}_{source}_lidar_ceiling", ["geometry/lift.py", "lidar_oracle", "native", source], split,
                                 lambda c, split=split, source=source: self.lift_path(split, source, "lidar_oracle", "native", c).exists(),
                                 gpu=False, workers=6, batch_size=300)
            source = "gdino2_sam2"
            self.incremental(f"{split}_metric_centres", ["geometry/lift.py", "dav2_metric", "mono_depth_focal", source], split,
                             lambda c, split=split: self.lift_path(split, "gdino2_sam2", "dav2_metric", "mono_depth_focal", c).exists(),
                             prerequisite=lambda c, split=split: (Path(ROOT) / "outputs" / split / "recon/dav2_metric" / f"{c['clip_id']}.npz").exists(),
                             gpu=False, workers=6, batch_size=300)
        for source in ("gdino_nov30_s3", "gdino2_sam2_full", "gdino2_sam2", "gdino2_sam2_low"):
            self.command(f"ceiling_{source}", ["eval/localization.py", source, "lidar_oracle/native", "--unit", "scene", "--name", "s3_ceiling"],
                         "val", self.clips["val"])
        self.command("paired_ceiling", ["perception/report_ceiling.py", "--out", str(self.run / "ceiling_val")], "val", self.clips["val"])
        for split in ("val", "traincal"):
            self.incremental(f"{split}_final_video", ["perception/export_video_masks.py", "--sources", "gdino2_sam2", "--memory-gb", "7"], split,
                             lambda c, split=split: self.mask_path(split, "gdino2_sam2_video", c).exists(),
                             prerequisite=lambda c, split=split: self.mask_path(split, "movable_union_gdino_v1", c).exists())
            self.command(f"{split}_final_video_audit", ["perception/check_video_masks.py", "--source", "gdino2_sam2_video", "--require-complete",
                                                       "--out", str(self.run / f"p1_final_{split}")], split, self.clips[split])
        track_config = self.run / "track_config.json"
        if not track_config.exists():
            self.command("fit_tracks", ["perception/tracks.py", "--source", "gdino2_sam2", "--fit-config", str(track_config),
                                        "--clips", str(self.run / "traincal_all.json")], "traincal", self.clips["traincal"])
        self.command("traincal_tracks", ["perception/tracks.py", "--source", "gdino2_sam2", "--config", str(track_config)],
                     "traincal", self.clips["traincal"])
        self.command("traincal_oracle_tracks", ["perception/tracks.py", "--source", "oracle_gt_video", "--oracle", "--tag", "oracle_gt"],
                     "traincal", self.clips["traincal"])
        self.command("val_tracks", ["perception/tracks.py", "--source", "gdino2_sam2", "--config", str(track_config), "--evaluate",
                                    "--out", str(self.run / "p3_val")], "val", self.clips["val"])
        self.command("val_oracle_tracks", ["perception/tracks.py", "--source", "oracle_gt_video", "--oracle", "--tag", "oracle_gt", "--evaluate",
                                           "--out", str(self.run / "p3_val_oracle")], "val", self.clips["val"])
        atomic_json(self.run / "complete.json", {"time": now(), "git_revision": self.revision, "detector_config_sha256": sha256(config),
                                                     "track_config_sha256": sha256(track_config)})
        print(now(), "S3 P2/P3 COMPLETE", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    args = ap.parse_args()
    Pipeline(Path(args.run_dir)).run_all()


if __name__ == "__main__":
    main()
