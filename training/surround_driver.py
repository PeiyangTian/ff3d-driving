"""Unattended P0/P1/P2/P3. No Git operations; 16 CPU workers, >=3 GPU shards.

Every stage has a 10-minute throughput projection and six-hour limit. All jobs
stop by 2026-12-16 06:00 Asia/Shanghai; stage markers preserve resumable outputs.
"""

import argparse
import copy
import json
import os
import re
import signal
import subprocess
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from concurrent.futures import ThreadPoolExecutor

import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / p) for p in ("training", "geometry", "datasets", "analysis")]
import surround_worker as sw
import surround_train as st
import surround_eval as se
from lift_head_workflow import Workflow
from surround_progress import ShardCounts, best_effort, cached_exists

P, R, O = sw.P, sw.R, sw.O
D = W / "docs/results/s10/budget"
ZONE = ZoneInfo("Asia/Shanghai")
HARD = datetime(2026, 12, 16, 6, tzinfo=ZONE).timestamp()
REF_END = datetime(2026, 12, 15, 13, tzinfo=ZONE).timestamp()
CAMERAS = (
    "CAM_FRONT",
    "CAM_FRONT_LEFT",
    "CAM_FRONT_RIGHT",
    "CAM_BACK",
    "CAM_BACK_LEFT",
    "CAM_BACK_RIGHT",
)
PY = str(W / ".venv/bin/python")
GPU_PY = str(W / ".venv-detector/bin/python")
STAGE = "P0"
COUNTS = ShardCounts()
CHILDREN = []
P0_STATE = None


def put(path, value):
    sw.put(path, value)


def check_hard():
    if time.time() >= HARD:
        raise TimeoutError("Whole-item hard stop: 2026-12-16 06:00 Asia/Shanghai")
    if P0_STATE is not None:
        child, started = P0_STATE
        if child.poll() not in (None, 0):
            raise RuntimeError("P0 positive control failed; see P0_control.log")
        if child.poll() is None:
            elapsed = time.monotonic() - started
            path = R / "P0_control/positive_stage.json"
            count = json.loads(path.read_text())["done"] if path.exists() else 0
            projected = elapsed * 2 / count if count else float("inf")
            if elapsed > 21600 or (elapsed >= 600 and projected > 21600):
                raise TimeoutError("P0 control exceeds projected six-hour stage cap")


def wait(path):
    started = time.monotonic()
    while not path.exists():
        check_hard()
        if time.monotonic() - started > 21600:
            raise TimeoutError(f"Six-hour input wait: {path}")
        time.sleep(60)


def terminate(children):
    for child in children:
        if child.poll() is None:
            try:
                os.killpg(child.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass


def env(split):
    value = Workflow(P, "surround").env(
        f"s10_p_surround_{split}", R / f"{split}_clips.json"
    )
    value.update(
        OMP_NUM_THREADS="1",
        OPENBLAS_NUM_THREADS="1",
        MKL_NUM_THREADS="1",
        OPENCV_FOR_THREADS_NUM="1",
    )
    return value


def launch(argv, environment, log):
    log.parent.mkdir(parents=True, exist_ok=True)
    handle = log.open("a")
    child = subprocess.Popen(
        argv,
        cwd=W,
        env=environment,
        stdin=subprocess.DEVNULL,
        stdout=handle,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    handle.close()
    CHILDREN.append(child)
    return child


class Clock:
    def __init__(self, name, total, baseline=0):
        self.name, self.total, self.baseline = name, total, baseline
        self.started = time.monotonic()

    def check(self, done):
        check_hard()
        elapsed = time.monotonic() - self.started
        rate = max(0, done - self.baseline) / max(elapsed, 1)
        projected = elapsed + (self.total - done) / rate if rate else float("inf")
        best_effort(
            put,
            R / f"timing/{self.name}.json",
            dict(
                done=done,
                total=self.total,
                cached_at_start=self.baseline,
                elapsed_seconds=elapsed,
                projected_total_seconds=projected,
            ),
        )
        if elapsed > 21600 or (elapsed >= 600 and projected > 21600):
            raise TimeoutError(
                f"{self.name}: projected {projected / 3600:.2f} h (elapsed {elapsed / 3600:.2f} h); six-hour stage cap"
            )


def initial_count(folder, suffix, clips, split, stage, shards):
    # Cache reuse is checked once by known filenames, never by NAS readdir.
    with ThreadPoolExecutor(max_workers=16) as pool:
        exists = list(
            pool.map(
                cached_exists, [folder / (clip["clip_id"] + suffix) for clip in clips]
            )
        )
    # Include cached work in shards that have not been launched yet.
    for shard in range(shards):
        path = R / f"progress/{split}_{stage}_{shard}.json"
        count = sum(exists[shard::shards])
        COUNTS.last[str(path)] = count
        best_effort(put, path, dict(done=count))
    return sum(exists)


def progress_files(split, stage, shards=16):
    return COUNTS.total(
        [R / f"progress/{split}_{stage}_{i}.json" for i in range(shards)]
    )


def monitored(name, argv, total, progress, environment=None):
    marker = R / f"{name}.done"
    if marker.exists():
        return
    child = launch(argv, environment or env("val"), R / f"logs/{name}.log")
    clock = Clock(name, total, 0)
    try:
        while child.poll() is None:
            clock.check(progress())
            time.sleep(15)
        if child.returncode:
            raise RuntimeError(f"{name} failed: {R}/logs/{name}.log")
        marker.write_text(datetime.now(ZONE).isoformat() + "\n")
    finally:
        terminate([child])


def cpu(split, stage):
    marker = R / f"{split}_{stage}.done"
    if marker.exists():
        return
    clips = sw.clips(split)
    n = len(clips)
    root = sw.output(split)
    if stage == "lift":
        folder = root / f"lifted/{sw.SOURCE}/{sw.RUN}"
        suffix = ".json"
    elif stage == "features":
        folder = root / "image_features"
        suffix = ".npz"
    elif stage == "pack":
        folder = R / f"templates/{split}"
        suffix = ".pkl"
    elif stage == "apply_P1":
        folder = R / "predictions/P1_700"
        suffix = ".npz"
    elif stage == "apply_P2":
        folder = R / "predictions/P2"
        suffix = ".npz"
    else:
        folder = R / "unused"
        suffix = ".none"
    baseline = (
        initial_count(folder, suffix, clips, split, stage, 16)
        if stage != "reuse"
        else 0
    )
    children = []
    clock = Clock(f"{split}_{stage}", n, baseline)
    for shard in range(16):
        e = env(split)
        argv = [
            PY,
            "training/surround_worker.py",
            "--stage",
            stage,
            "--split",
            split,
            "--shards",
            "16",
            "--shard",
            str(shard),
        ]
        children.append(launch(argv, e, R / f"logs/{split}_{stage}_{shard}.log"))
    try:
        while any(c.poll() is None for c in children):
            if any(c.poll() not in (None, 0) for c in children):
                raise RuntimeError(f"{split}/{stage} worker failed; see logs")
            done = progress_files(split, stage)
            clock.check(done)
            time.sleep(15)
        if any(c.returncode for c in children):
            raise RuntimeError(f"{split}/{stage} failed")
        marker.write_text(datetime.now(ZONE).isoformat() + "\n")
    finally:
        terminate(children)


def gpu_devices():
    text = subprocess.check_output(
        [
            "nvidia-smi",
            "--query-gpu=index,memory.free",
            "--format=csv,noheader,nounits",
        ],
        text=True,
    )
    free = {
        int(a.strip()): int(b.strip())
        for a, b in (line.split(",") for line in text.strip().splitlines())
    }
    allowed = [1]
    if (P / "gates/s16_done_6").exists():
        allowed.append(0)
    markers = {
        f.name: f.read_text()[:1500] for f in (P / "gpu").glob("*") if f.is_file()
    }
    put(R / "gpu_snapshot.json", dict(free_mib=free, markers=markers, time=time.time()))
    return [g for g in allowed if free.get(g, 0) > 18000]


def gpu(split, stage):
    marker = R / f"{split}_{stage}.done"
    if marker.exists():
        return
    root = sw.output(split)
    clips = sw.clips(split)
    n = len(clips)
    folder = (
        root / "perception/s3/proposals/names_zoom"
        if stage == "proposals"
        else root / f"masks/{sw.SOURCE if stage == 'masks' else 'oracle_gt'}"
    )
    pending = list(range(48))
    active = []
    clock = Clock(
        f"{split}_{stage}", n, initial_count(folder, ".npz", clips, split, stage, 48)
    )
    put(
        P / "gpu/s10.txt",
        dict(
            stream="S10 P",
            stage=f"{split}/{stage}",
            per_process_gb=5,
            max_processes_per_card=3,
            device0="only after s16_done_6",
        ),
    )
    try:
        while pending or active:
            active = [(c, g) for c, g in active if c.poll() is None or c.returncode]
            if any(c.poll() not in (None, 0) for c, g in active):
                raise RuntimeError(f"GPU {split}/{stage} shard failed; see logs")
            for device in gpu_devices():
                while pending and sum(g == device for c, g in active) < 3:
                    if device not in gpu_devices():
                        break
                    shard = pending.pop(0)
                    e = env(split)
                    e.update(
                        CUDA_VISIBLE_DEVICES=str(device), CUDA_DEVICE_ORDER="PCI_BUS_ID"
                    )
                    argv = [
                        GPU_PY,
                        "training/surround_worker.py",
                        "--stage",
                        stage,
                        "--split",
                        split,
                        "--shards",
                        "48",
                        "--shard",
                        str(shard),
                    ]
                    active.append(
                        (
                            launch(argv, e, R / f"logs/{split}_{stage}_{shard}.log"),
                            device,
                        )
                    )
            clock.check(progress_files(split, stage, 48))
            time.sleep(15)
        # Successful shard exits are authoritative; telemetry may lag on NAS.
        marker.write_text(datetime.now(ZONE).isoformat() + "\n")
    finally:
        terminate([c for c, g in active])
        (P / "gpu/s10.txt").write_text("S10 RELEASED after surround GPU stage.\n")


def normalise(split):
    marker = R / f"{split}_prepared.done"
    if marker.exists():
        return
    manifest = O / f"s16_surround/manifest_{split}.jsonl"
    wait(manifest)
    nusc = sw.fair.io.nusc()
    expected = (
        36114
        if split == "val"
        else 6
        * sum(
            s["nbr_samples"]
            for s in nusc.scene
            if s["name"]
            in {
                c["scene"]
                for c in json.loads((P / "runs/s1/lists/traincal.json").read_text())
            }
        )
    )
    started = time.monotonic()
    while True:
        try:
            rows = [
                json.loads(line)
                for line in manifest.read_text().splitlines()
                if line.strip()
            ]
        except ValueError:
            rows = []
        if len(rows) == expected:
            break
        check_hard()
        if time.monotonic() - started > 21600:
            raise TimeoutError(
                f"Incomplete S16 manifest {len(rows)}/{expected}: {manifest}"
            )
        time.sleep(60)
    old_file = P / (
        "runs/s4/val-clips.json"
        if split == "val"
        else "runs/s10/extended/train700_all.json"
    )
    old = json.loads(old_file.read_text())
    by_token = {c["sample_data_tokens"][c["ref_index"]]: c for c in old}
    front_sample = {
        nusc.get("sample_data", t)["sample_token"]: c
        for t, c in by_token.items()
        if c["camera"] == "CAM_FRONT"
    }
    scene_names = {s["token"]: s["name"] for s in nusc.scene}
    result = []
    clips = []
    for row in rows:
        token = next(
            (
                row[k]
                for k in (
                    "sample_data_token",
                    "image_token",
                    "camera_token",
                    "sd_token",
                    "token",
                    "image_id",
                )
                if isinstance(row.get(k), str)
            ),
            None,
        )
        sd = None
        if token:
            try:
                sd = nusc.get("sample_data", token)
            except KeyError:
                sd = None
        if sd is None and row.get("sample_token"):
            channel = row.get("camera", row.get("channel", row.get("camera_name")))
            token = nusc.get("sample", row["sample_token"])["data"][channel]
            sd = nusc.get("sample_data", token)
        if sd is None:
            raise ValueError(f"Unknown S16 manifest image schema: {str(row)[:700]}")
        calibration = nusc.get("calibrated_sensor", sd["calibrated_sensor_token"])
        camera = nusc.get("sensor", calibration["sensor_token"])["channel"]
        assert camera in CAMERAS and sd["is_key_frame"]
        sample = nusc.get("sample", sd["sample_token"])
        scene = scene_names[sample["scene_token"]]
        context = by_token.get(token)
        if context is None:
            tokens = [token]
            for _ in range(7):
                previous = nusc.get("sample_data", tokens[0])["prev"]
                if not previous:
                    break
                tokens.insert(0, previous)
            context = dict(
                clip_id=token,
                scene=scene,
                camera=camera,
                dataset="nuscenes",
                sample_data_tokens=tokens,
                ref_index=len(tokens) - 1,
            )
        item = dict(
            token=token,
            sample_token=sample["token"],
            camera=camera,
            scene=scene,
            source_id=str(
                row.get("id", row.get("image_id", row.get("clip_id", token)))
            ),
            manifest=row,
            can_context=context,
        )
        old_clip = by_token.get(token)
        if old_clip:
            old_split = "val" if split == "val" else "train"
            mask = (
                O / f"s10_h_015_{old_split}/masks/{sw.SOURCE}/{old_clip['clip_id']}.npz"
            )
            if mask.exists():
                item.update(reuse_mask=str(mask), old_ref=old_clip["ref_index"])
            for mode in ("zoom", "full"):
                path = (
                    O
                    / f"s10_h_v2_low_{old_split}/perception/s3/proposals/names_{mode}/{old_clip['clip_id']}.npz"
                )
                if path.exists():
                    item["reuse_proposals_" + mode] = str(path)
            depth = (
                O
                / f"s10_m_oracle_{old_split}/recon/{sw.MODEL}/{old_clip['clip_id']}.npz"
            )
            if depth.exists():
                item["reuse_depth"] = str(depth)
        if sample["token"] in front_sample:
            item["g1_id"] = front_sample[sample["token"]]["clip_id"] + "__" + camera
        result.append(item)
        clips.append(
            dict(
                clip_id=token,
                dataset="nuscenes",
                scene=scene,
                camera=camera,
                sample_data_tokens=[token],
                ref_index=0,
            )
        )
    scenes = sorted({r["scene"] for r in result})
    assert len(scenes) == 150
    if split == "val":
        assert len(result) == 36114 and len({r["sample_token"] for r in result}) == 6019
    from nuscenes.utils.splits import train, val

    assert set(scenes) <= set(val if split == "val" else train)
    for item in result:
        item["scene_index"] = scenes.index(item["scene"])
    put(R / f"{split}_images.json", result)
    put(R / f"{split}_clips.json", clips)
    put(R / f"{split}_scenes.json", scenes)
    original = json.loads(
        (P / "runs/s10/producer_replay/detector_config.json").read_text()
    )
    low = copy.deepcopy(original)
    for values in low["thresholds"].values():
        values[0] = 0.10
    put(R / "mask_low.json", low)
    marker.write_text(datetime.now(ZONE).isoformat() + "\n")


def depth_links(split):
    gate = P / f"gates/s16_done_{5 if split == 'val' else 6}"
    wait(gate)
    lookup = {p.stem: p for p in (O / "s16_surround").rglob("*.npz")}
    for row in sw.items(split):
        target = sw.output(split) / f"recon/{sw.MODEL}/{row['token']}.npz"
        if target.exists():
            continue
        source = Path(row["reuse_depth"]) if row.get("reuse_depth") else None
        if source is None:
            candidates = [row["token"], row["source_id"], Path(row["source_id"]).stem]
            source = next((lookup[key] for key in candidates if key in lookup), None)
        if source is None:
            for key in (
                "depth_path",
                "cache_path",
                "output_path",
                "reconstruction_path",
            ):
                value = row["manifest"].get(key)
                if isinstance(value, str) and Path(value).is_file():
                    source = Path(value)
                    break
        if source is None:
            raise FileNotFoundError(
                f"S16 ready but no native depth for {row['token']} ({row['source_id']})"
            )
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(source)


def references():
    def norm(s):
        return re.sub("[^a-z0-9]", "", s.lower())

    gates = {
        norm(p.name[len("s4_surround_") : -len("_ready")])
        for p in (P / "gates").glob("s4_surround_*_ready")
        if p.stat().st_mtime <= REF_END
    }
    return {
        p.parent.name: p
        for p in (O / "surround").glob("*/results_nusc.json")
        if norm(p.parent.name) in gates and not p.parent.name.startswith("s10_")
    }


def evaluate_task():
    nusc = sw.fair.io.nusc()
    paths = references()
    for name in ("P1_150", "P1_700", "P2"):
        path = O / "surround" / ("s10_" + name.lower()) / "results_nusc.json"
        if path.exists():
            paths[name] = path
    count = [0]

    def progress(n):
        count[0] += n
        put(R / "progress/evaluate.json", dict(done=count[0]))

    methods = {
        name: se.evaluate_one(nusc, name, path, R / "eval", 1000, progress)
        for name, path in paths.items()
    }
    front = {}
    for name, path in references().items():
        cache = R / f"front/{name}/front_protocol.json"
        if cache.exists():
            front.update(json.loads(cache.read_text()))
        else:
            front.update(se.front_protocol(nusc, {name: path}, cache.parent))
    se.report(methods, R / "eval", front)
    body = (R / "eval/summary.md").read_text()
    body += "\n## Training, cameras, frames and backbone\n\n| method | nuScenes 3D-box training | cameras / RGB frames | backbone / supplied metadata |\n|---|---|---|---|\n"
    for name, path in paths.items():
        meta_path = path.parent / "meta.json"
        meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
        training = meta.get(
            "training", meta.get("trained_with", "not supplied by reference stream")
        )
        camera = meta.get("cameras", meta.get("num_cameras", "not supplied"))
        frames = meta.get(
            "RGB_frames_per_camera",
            meta.get("num_frames", meta.get("frames", "not supplied")),
        )
        backbone = meta.get("backbone", meta.get("model", "not supplied"))
        body += f"| {name} | {str(training).replace('|', '/')} | {camera} / {frames} | {str(backbone).replace('|', '/')} |\n"
    control = R / "P0_control/positive_control.json"
    body += (
        "\nGT positive control: "
        + (control.read_text() if control.exists() else "pending")
        + "\n"
    )
    regression = R / "regression.json"
    body += (
        "\nCAM_FRONT 2887-clip regression: "
        + (regression.read_text() if regression.exists() else "pending")
        + "\n"
    )
    columns = R / "P2_training_columns.json"
    if columns.exists():
        body += (
            "\nTraining-only globally dropped columns: "
            + json.dumps(json.loads(columns.read_text())["dropped"])
            + "\n"
        )
    body += (
        "\nP1 applies the frozen CAM_FRONT detector-mask-trained 150/700-scene Metric3D heads unchanged to every camera; no duplicate suppression. "
        "P2 uses six-camera traincal detector masks, five grouped folds, and a training-only cross-camera radius in {0,.5,1,2} m. "
        "Both use native Metric3D depth and CAN speed; global aggregation uses each camera's dataset ego pose (odometry upper-bound alignment). "
        "Sizes are fixed dummy car1.8x4x1.5/ped.6x.6x1.7m; rotation identity, velocity0 and fixed attributes. Only centre-distance AP is meaningful. "
        "The standard top500 cap per sample remains. Six-camera oracle-val R@2 is omitted: no complete reusable oracle-mask set; generating36114 additional masks is outside the fast optional path. "
        "Traincal oracle masks are reused from G1 where packed masks exist, otherwise generated with frozen SAM2 GT-box prompts. "
        "Reference arrivals after 2026-12-15 13:00 Asia/Shanghai are excluded from this fixed deadline snapshot.\n"
    )
    checkpoint = W / "docs/results/s16/checkpoints.json"
    if checkpoint.exists():
        data = json.loads(checkpoint.read_text())
        entry = data.get("metric3d_v2") if isinstance(data, dict) else None
        body += (
            "\nS16 frozen Metric3D checkpoint/architecture metadata: "
            + json.dumps(entry if entry is not None else data)[:5000]
            + "\n"
        )
    D.mkdir(parents=True, exist_ok=True)
    (D / "P_surround.md").write_text(body)
    se.write(D / "P_surround.json", json.loads((R / "eval/summary.json").read_text()))


def regression_task():
    paths = {
        name: O / "surround" / ("s10_" + name.lower()) / "front_only_results_nusc.json"
        for name in ("P1_150", "P1_700")
    }
    result = se.front_protocol(
        sw.fair.io.nusc(), paths, R / "regression", visible_only=False
    )
    expected = json.loads((D / "M_H_threshold_precision_recall.json").read_text())[
        "metrics"
    ]
    controls = {}
    for name, labels in result.items():
        budget = name.rsplit("_", 1)[1]
        controls[name] = {}
        for label, row in labels.items():
            reference = expected["Metric3D_" + budget][label]
            da = row["AP2"] - reference["AP2"]["value"]
            dr = row["R_P07"] - reference["curve"]["at_precision"][2]
            controls[name][label] = dict(delta_AP2=da, delta_R_P07=dr)
            assert abs(da) <= 0.001 and abs(dr) <= 0.001, (name, label, da, dr)
    put(
        R / "regression.json",
        dict(pass_control=True, controls=controls, tolerance_percentage_points=0.1),
    )


def scalar_progress(name):
    path = R / f"progress/{name}.json"
    return json.loads(path.read_text()).get("done", 0) if path.exists() else 0


def done(number, detail):
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(f"\n- {datetime.now(ZONE).isoformat()} Finished {detail}.\n")
    put(
        P / f"gates/s10_done_{number}",
        dict(
            table=str(D / "P_surround.md"),
            detail=detail,
            finished=datetime.now(ZONE).isoformat(),
        ),
    )


def main():
    global STAGE, P0_STATE
    R.mkdir(parents=True, exist_ok=True)
    (R / "progress").mkdir(exist_ok=True)
    control_env = env("val")
    control = None
    if not (R / "P0_control/positive_control.json").exists():
        control = launch(
            [
                PY,
                "analysis/surround_eval.py",
                "--out",
                str(R / "P0_control"),
                "--positive-control",
            ],
            control_env,
            R / "logs/P0_control.log",
        )
        P0_STATE = (control, time.monotonic())
    if not (P / "gates/s10_done_13").exists():
        STAGE = "P1_manifest"
        normalise("val")
        STAGE = "P1_reuse"
        cpu("val", "reuse")
        STAGE = "P1_proposals"
        gpu("val", "proposals")
        STAGE = "P1_masks"
        gpu("val", "masks")
        STAGE = "P1_depth"
        depth_links("val")
        for phase in ("lift", "features", "pack", "apply_P1"):
            STAGE = "P1_" + phase
            cpu("val", phase)
        STAGE = "P1_export"
        monitored(
            "export_P1",
            [PY, "training/surround_train.py", "export_P1"],
            36114,
            lambda: scalar_progress("export_P1"),
        )
        if control:
            while control.poll() is None:
                check_hard()
                time.sleep(15)
            if control.returncode:
                raise RuntimeError("P0 GT control failed; see log")
        STAGE = "P1_regression"
        monitored(
            "regression",
            [PY, "training/surround_driver.py", "--task", "regression"],
            1,
            lambda: int((R / "regression.json").exists()),
        )
        STAGE = "P1_evaluate"
        monitored(
            "eval_P1",
            [PY, "training/surround_driver.py", "--task", "evaluate"],
            8000 * (2 + len(references())),
            lambda: scalar_progress("evaluate"),
        )
        done(13, "P1 frozen front-trained heads on all six val cameras and P0 controls")
    if not (P / "gates/s10_done_14").exists():
        STAGE = "P2_manifest"
        normalise("traincal")
        STAGE = "P2_reuse"
        cpu("traincal", "reuse")
        STAGE = "P2_proposals"
        gpu("traincal", "proposals")
        STAGE = "P2_masks"
        gpu("traincal", "masks")
        STAGE = "P2_oracle_train"
        gpu("traincal", "oracle")
        STAGE = "P2_depth"
        depth_links("traincal")
        for phase in ("lift", "features", "pack"):
            STAGE = "P2_" + phase
            cpu("traincal", phase)
        STAGE = "P2_combine"
        monitored(
            "combine",
            [PY, "training/surround_train.py", "combine"],
            len(sw.clips("traincal")),
            lambda: scalar_progress("combine"),
            env("traincal"),
        )
        STAGE = "P2_fit"
        fit_env = env("traincal")
        fit_env.update(
            OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="4"
        )
        monitored(
            "fit",
            [PY, "training/surround_train.py", "fit"],
            10,
            lambda: scalar_progress("fit"),
            fit_env,
        )
        STAGE = "P2_apply"
        cpu("val", "apply_P2")
        STAGE = "P2_export"
        monitored(
            "export_P2",
            [PY, "training/surround_train.py", "export_P2"],
            36114,
            lambda: scalar_progress("export_P2"),
        )
        STAGE = "P2_evaluate"
        monitored(
            "eval_P2",
            [PY, "training/surround_driver.py", "--task", "evaluate"],
            8000 * (3 + len(references())),
            lambda: scalar_progress("evaluate"),
        )
        done(14, "P2 six-camera traincal heads with training-only cross-camera radius")
    STAGE = "P3_references"
    while time.time() < REF_END:
        check_hard()
        time.sleep(max(0.1, min(300, REF_END - time.time())))
    STAGE = "P3_evaluate"
    monitored(
        "eval_final",
        [PY, "training/surround_driver.py", "--task", "evaluate"],
        8000 * (3 + len(references())),
        lambda: scalar_progress("evaluate"),
    )
    label = "[Six-camera official comparison](budget/P_surround.md)"
    with (W / "docs/results/s10/README.md").open("a") as stream:
        stream.write("\n" + label + ".\n")
    done(15, "P3 official six-camera table and front-camera reference conversions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=("evaluate", "regression"))
    args = parser.parse_args()
    if args.task == "evaluate":
        evaluate_task()
    elif args.task == "regression":
        regression_task()
    else:
        try:
            main()
        except BaseException as exc:
            terminate(CHILDREN)
            put(
                P / "runs/s10" / os.environ.get("S10_P_FAILURE", "FAILED_13a"),
                dict(
                    step=STAGE,
                    error=str(exc),
                    traceback=traceback.format_exc(),
                    time=datetime.now(ZONE).isoformat(),
                    table=str(D / "P_surround.md"),
                ),
            )
            if not (D / "P_surround.md").exists():
                D.mkdir(parents=True, exist_ok=True)
                (D / "P_surround.md").write_text(
                    f"# Surround-view run: incomplete\n\nStopped at {STAGE}: {exc}. Cached stage outputs are preserved; no unavailable result is claimed.\n"
                )
            raise
