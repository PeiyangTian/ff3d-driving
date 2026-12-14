"""S16 S-a then S-b: all six keyframe cameras, frozen Metric3D, GPU 0 only.

Usage: python analysis/s16_surround.py
Manifests are atomically published before inference. One timer per part takes the
explicitly requested ten-minute progress snapshot; there are no polling loops.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
import runpy
import signal
import subprocess
import sys
import threading
import time
import traceback
from pathlib import Path

import numpy as np

from s16_cache import exact_depth, inspect_cache
from s16_surround_utils import CAMERAS, inference_item, projection, shards, worker_count, write_manifest

P = Path("/mnt/workspace/users/tianjun/research/cs543")
W = Path(__file__).resolve().parents[1]
ROOT = P/"root"
OUT = ROOT/"outputs/s16_surround"
RUN = P/"runs/s16/surround_5"
PY = str(P/"envs/ff3d/bin/python")
MODEL = "metric3d_v2"
REFERENCE = "43d2fd0540836d446192ed29f0b290f5920bfada"
WEIGHT_SHA = "22d64c4dec098fa56eb17b6f22b1fb7d16b4742c66a9c8ee73e7dae61c0d2a1b"


def now():
    return time.strftime("%FT%T%z")


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(value, indent=1)+"\n")
    tmp.replace(path)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(16*1024**2), b""):
            h.update(b)
    return h.hexdigest()


def env():
    e = dict(os.environ, CUDA_VISIBLE_DEVICES="0", FF3D_ROOT=str(ROOT), FF3D_OUTPUT_SET="s16_surround",
        FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(P.parent/"shared/data/nuscenes/full"),
        FF3D_SEED="543", PYTHONHASHSEED="543", OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="4",
        WANDB_MODE="disabled", DO_NOT_TRACK="1", HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    for k in ("FF3D_CLIPS", "FF3D_SHARD", "FF3D_SHARDS"):
        e.pop(k, None)
    return e


def worker(args):
    os.environ.update(env())
    start = time.monotonic()
    record = dict(started=now(), gpu=0, items=str(args.items), out=str(args.out), adapter_reference=REFERENCE)
    code = 0
    try:
        sys.argv = [str(W/"geometry/recon_s16.py"), MODEL, "--items", str(args.items), "--out", str(args.out)]
        runpy.run_path(str(W/"geometry/recon_s16.py"), run_name="__main__")
        import torch
        free, _ = torch.cuda.mem_get_info()
        reserved = torch.cuda.memory_reserved()/2**20
        record.update(peak_reserved_mib=torch.cuda.max_memory_reserved()/2**20,
                      peak_allocated_mib=torch.cuda.max_memory_allocated()/2**20,
                      current_free_mib=free/2**20,
                      non_torch_mib=max(0., args.initial_free_mib-free/2**20-reserved),
                      torch=torch.__version__, cuda=torch.version.cuda)
    except Exception:
        code = 1
        record["traceback"] = traceback.format_exc()
    finally:
        record.update(returncode=code, wall_seconds=time.monotonic()-start, finished=now())
        put(args.record, record)
    raise SystemExit(code)


def prepare():
    from nuscenes.nuscenes import NuScenes
    from nuscenes.utils.splits import train, val
    n = NuScenes("v1.0-trainval", dataroot=str(P.parent/"shared/data/nuscenes/full"), verbose=False)
    by_name = {s["name"]: s for s in n.scene}
    traincal = json.loads((P/"runs/s16/cohorts/traincal.json").read_text())
    sets = dict(val=sorted(val), traincal=sorted({c["scene"] for c in traincal}))
    assert len(sets["val"]) == len(sets["traincal"]) == 150
    assert set(sets["traincal"]) <= set(train) and not set(sets["val"]) & set(sets["traincal"])
    legacy = {}
    for split in ("val", "traincal"):
        for c in json.loads((P/f"runs/s16/cohorts/{split}.json").read_text()):
            sd = c["sample_data_tokens"][c["ref_index"]]
            legacy[sd] = (str(ROOT/f"outputs/s16_{split}/recon/{MODEL}/{c['clip_id']}.npz"), c["ref_index"])
    # M1 identical front references may supplement, but never replace attempt-3 provenance.
    for c in json.loads((P/"runs/s16/m1_4/train.json").read_text()):
        sd = c["sample_data_tokens"][c["ref_index"]]
        legacy.setdefault(sd, (str(ROOT/f"outputs/s16_m1_train700/recon/{MODEL}/{c['clip_id']}.npz"), c["ref_index"]))
    result = {}
    for split, names in sets.items():
        split_root = OUT/split
        (split_root/f"recon/{MODEL}").mkdir(parents=True, exist_ok=True)
        alias = ROOT/f"outputs/s16_surround_{split}"
        if alias.exists() or alias.is_symlink():
            assert alias.resolve() == split_root.resolve(), f"existing output alias conflict: {alias}"
        else:
            alias.symlink_to(split_root, target_is_directory=True)
        rows, samples = [], 0
        for name in names:
            scene = by_name[name]
            token = scene["first_sample_token"]
            while token:
                sample = n.get("sample", token)
                assert sample["scene_token"] == scene["token"]
                samples += 1
                for camera in CAMERAS:
                    sd = n.get("sample_data", sample["data"][camera])
                    cs = n.get("calibrated_sensor", sd["calibrated_sensor_token"])
                    sensor = n.get("sensor", cs["sensor_token"])
                    assert sd["is_key_frame"] and sd["sample_token"] == token and sensor["channel"] == camera
                    assert sd["filename"].startswith(f"samples/{camera}/")
                    key = sd["token"]
                    row = dict(sample_token=token, camera_channel=camera, camera=camera, sample_data_token=key,
                        image_path=str(Path(n.dataroot)/sd["filename"]),
                        cache_path=str(OUT/f"{split}/recon/{MODEL}/{key}.npz"),
                        calibrated_sensor_token=sd["calibrated_sensor_token"], K=cs["camera_intrinsic"],
                        image_width=sd["width"], image_height=sd["height"], image_timestamp_us=sd["timestamp"],
                        sample_timestamp_us=sample["timestamp"], scene=name, scene_name=name, scene_token=scene["token"],
                        clip_id=key, dataset="nuscenes", sample_data_tokens=[key], ref_index=0,
                        model=MODEL, scale_method="native")
                    if camera == "CAM_FRONT" and key in legacy:
                        row["reuse_cache_path"], row["reuse_input_ref_index"] = legacy[key]
                    rows.append(row)
                token = sample["next"]
        assert len(rows) == samples*6 and len({r["sample_data_token"] for r in rows}) == len(rows)
        if split == "val":
            assert samples == 6019 and len(rows) == 36114
        metadata = dict(schema=1, split=split, scene_names=names, scene_tokens=[by_name[x]["token"] for x in names],
            samples=samples, images=len(rows), cameras=list(CAMERAS), dataset="nuScenes v1.0-trainval",
            cache_readiness_gate=str(P/f"gates/s16_done_{5 if split == 'val' else 6}"),
            scene_source="official val split" if split == "val" else str(P/"runs/s16/cohorts/traincal.json"),
            adapter_reference_revision=REFERENCE, checkpoint_sha256=WEIGHT_SHA, seed=543)
        write_manifest(OUT/f"manifest_{split}.jsonl", rows, metadata)
        result[split] = (rows, metadata)
    return result


def validate(row):
    info = inspect_cache(Path(row["cache_path"]))
    meta = info["metadata"]
    assert info["shape"] == [row["image_height"], row["image_width"]]
    assert meta["model_revision"] == "80d2d1410afb4b23cd9d18c6be9144483d4b70b6"
    assert np.array_equal(np.asarray(meta["calibrated_K"]), np.asarray(row["K"])), "image calibration mismatch"
    assert meta["input_order"] == [row.get("reuse_input_ref_index", 0)]
    return info


def link_legacy(rows):
    for row in rows:
        dest = Path(row["cache_path"])
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            continue
        if row.get("reuse_cache_path"):
            source = Path(row["reuse_cache_path"])
            inspect_cache(source, row["reuse_input_ref_index"])
            if dest.is_symlink():
                assert dest.resolve() == source.resolve()
            else:
                dest.symlink_to(source)


def start_worker(tag, items, output, initial_free):
    item_file, record = RUN/f"{tag}.items.json", RUN/f"{tag}.command.json"
    put(item_file, items)
    log = (RUN/f"{tag}.log").open("w")
    argv = [PY, "analysis/s16_surround.py", "--worker", "--items", str(item_file), "--out", str(output),
            "--record", str(record), "--initial-free-mib", str(initial_free)]
    process = subprocess.Popen(argv, cwd=W, env=env(), stdout=log, stderr=log, start_new_session=True)
    log.close()
    return process, record


def terminate(processes):
    for process in processes:
        if process.returncode is not None:
            continue
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass


def run_part(split, rows, metadata, initial_free):
    started, started_epoch = time.monotonic(), time.time()
    processes, records, abort = [], [], threading.Event()
    initial_ids, expected = set(), {r["sample_data_token"] for r in rows}
    cache_dir = OUT/f"{split}/recon/{MODEL}"
    stop_cause = []

    def ten_minutes():
        ready = {p.stem for p in cache_dir.glob("*.npz")} & expected
        fresh = len(ready-initial_ids)
        report = projection(time.monotonic()-started, len(expected-initial_ids), fresh)
        estimate = report["projected_total_seconds"]
        report.update(at=now(), projected_end_server_time=(time.strftime("%FT%T%z", time.localtime(started_epoch+estimate))
                      if estimate is not None else None), initial_cached=len(initial_ids), target_hours=3, hard_projection_limit_hours=6)
        put(RUN/f"{split}_projection_10min.json", report)
        if report["exceeds_six_hours"]:
            stop_cause.append(f"{split}: ten-minute projection exceeds 6 h; {fresh} new images in {report['elapsed_seconds']:.2f} s")
            abort.set()
            terminate(processes)

    timer = threading.Timer(600, ten_minutes)
    timer.daemon = True
    try:
        link_legacy(rows)
        initial_ids.update(r["sample_data_token"] for r in rows if Path(r["cache_path"]).exists())
        timer.interval = max(0, 600-(time.monotonic()-started))
        timer.start()
        assert not abort.is_set(), "; ".join(stop_cause)
        controls = sorted((r for r in rows if r.get("reuse_cache_path")), key=lambda r: r["sample_data_token"])
        assert len(controls) >= 20
        pick = np.random.default_rng(543).choice(len(controls), 20, replace=False)
        overlaps = [controls[i] for i in pick]
        back = next(r for r in rows if r["camera_channel"] == "CAM_BACK")
        front = next(r for r in rows if r["sample_token"] == back["sample_token"] and r["camera_channel"] == "CAM_FRONT")
        assert not np.array_equal(back["K"], front["K"]), "CAM_BACK must not inherit CAM_FRONT calibration"
        probe_rows = list({r["sample_data_token"]: r for r in [*overlaps, back, front]}.values())
        probe_out = OUT/f"controls/{split}"
        probe, probe_record = start_worker(f"{split}_probe", [inference_item(r) for r in probe_rows], probe_out, initial_free)
        processes.append(probe)
        if abort.is_set():
            terminate(processes)
        assert probe.wait() == 0, f"{split} probe failed: {probe_record}"
        probe_info = json.loads(probe_record.read_text())
        parity = []
        for row in overlaps:
            fresh = probe_out/f"recon/{MODEL}/{row['sample_data_token']}.npz"
            parity.append(dict(sample_data_token=row["sample_data_token"],
                **exact_depth(fresh, Path(row["reuse_cache_path"]))))
        back_info = inspect_cache(probe_out/f"recon/{MODEL}/{back['sample_data_token']}.npz", 0)
        assert np.array_equal(back_info["metadata"]["calibrated_K"], back["K"])
        back_control = dict(sample_data_token=back["sample_data_token"], calibrated_sensor_token=back["calibrated_sensor_token"],
            passed_K=back_info["metadata"]["calibrated_K"], front_K=front["K"],
            horizontal_fov_degrees=float(np.degrees(2*np.arctan(back["image_width"]/(2*back["K"][0][0])))),
            front_horizontal_fov_degrees=float(np.degrees(2*np.arctan(front["image_width"]/(2*front["K"][0][0])))))
        count = worker_count(initial_free, probe_info["peak_reserved_mib"], probe_info["non_torch_mib"])
        assert count >= 2, f"insufficient GPU 0 memory for parallel shards: {probe_info}"
        put(RUN/f"{split}_controls.json", dict(overlap20=parity, cam_back=back_control, worker_count=count,
                                             memory_probe=probe_info))
        missing = [r for r in rows if r["sample_data_token"] not in initial_ids]
        (P/"gpu/s16.txt").write_text(f"Surround {split}: GPU 0 only, {count} shards, 26 GB allocator cap each; "
            f"measured peak reserved {probe_info['peak_reserved_mib']:.0f} MiB/shard; ends at part completion; {now()}\n")
        assert not abort.is_set(), "; ".join(stop_cause)
        bulk_started = time.monotonic()
        for i, group in enumerate(shards(missing, count)):
            if group:
                p, record = start_worker(f"{split}_shard{i}", [inference_item(r) for r in group], OUT/split, initial_free)
                processes.append(p)
                records.append(record)
                if abort.is_set():
                    terminate(processes)
                    raise RuntimeError("; ".join(stop_cause))
        for p in processes[1:]:
            code = p.wait()
            if code:
                terminate(processes[1:])
                raise RuntimeError("; ".join(stop_cause) or f"{split} worker {p.pid} failed with exit {code}")
        bulk_wall = time.monotonic()-bulk_started
        timer.cancel()
        timer.join()
        assert not abort.is_set(), "; ".join(stop_cause)
        assert {p.stem for p in cache_dir.glob("*.npz")} == expected, "incomplete cache membership"
        seconds = []
        for row in rows:
            seconds.append(validate(row)["seconds"])
        work = [json.loads(p.read_text()) for p in records]
        result = dict(split=split, samples=metadata["samples"], images=len(rows), scenes=150,
            reused_or_existing=len(initial_ids), newly_inferred=len(missing), shards=count,
            wall_seconds=time.monotonic()-started, bulk_wall_seconds=bulk_wall,
            new_images_per_second=len(missing)/bulk_wall if bulk_wall else 0,
            all_images_per_second=len(rows)/(time.monotonic()-started),
            gpu_device_hours=(probe_info["wall_seconds"]+bulk_wall)/3600,
            gpu_worker_hours=(probe_info["wall_seconds"]+sum(w["wall_seconds"] for w in work))/3600,
            inference_seconds_mean=float(np.mean(seconds)), overlap20_exact=True,
            cam_back_own_calibration=True, target_three_hours_met=time.monotonic()-started <= 3*3600,
            completed=now(), workers=work)
        put(RUN/f"{split}_complete.json", result)
        return result
    except BaseException:
        terminate(processes)
        raise
    finally:
        timer.cancel()
        if timer.ident is not None:
            timer.join()
        if abort.is_set():
            terminate(processes)
        for process in processes:
            process.wait()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--worker", action="store_true")
    ap.add_argument("--items", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--record", type=Path)
    ap.add_argument("--initial-free-mib", type=float, default=0)
    args = ap.parse_args()
    RUN.mkdir(parents=True, exist_ok=True)
    if args.worker:
        worker(args)
    results, failure = {}, None
    try:
        original = subprocess.check_output(["git", "show", f"{REFERENCE}:geometry/recon_s16.py"], cwd=W)
        assert (W/"geometry/recon_s16.py").read_bytes() == original, "frozen adapter changed"
        cfg = json.loads((P/f"runs/s16/weights/{MODEL}/selected.json").read_text())
        assert cfg["sha256"] == WEIGHT_SHA and cfg["filename"] == "metric_depth_vit_giant2_800k.pth"
        cohorts = prepare()
        # Both manifests now exist; S10 can consume their image rows before any inference.
        weights = P/f"runs/s16/weights/{MODEL}"/cfg["filename"]
        assert sha(weights) == WEIGHT_SHA
        raw = subprocess.check_output(["nvidia-smi", "--id=0", "--query-gpu=memory.free,name", "--format=csv,noheader,nounits"], text=True)
        free, gpu_name = raw.strip().split(",", 1)
        initial_free = int(free)
        assert initial_free >= 30000, f"GPU 0 lacks the required free memory: {raw}"
        (P/"gpu/s16.txt").write_text(f"Reserved GPU 0 for surround val then traincal; memory-measured parallel shards; {now()}\n")
        record = dict(started=now(), revision=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
            dirty=subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True), gpu=0, gpu_name=gpu_name.strip(),
            initial_free_mib=initial_free, seed=543, checkpoint_sha256=WEIGHT_SHA, adapter_reference=REFERENCE,
            manifest_sha256={k: sha(OUT/f"manifest_{k}.jsonl") for k in cohorts},
            dependencies={n: importlib.metadata.version(n) for n in ("torch", "torchvision", "numpy", "Pillow", "nuscenes-devkit")})
        put(RUN/"run.json", record)
        for split in ("val", "traincal"):
            rows, metadata = cohorts[split]
            results[split] = run_part(split, rows, metadata, initial_free)
            if split == "val":
                (P/"gates/s16_done_5").write_text(now()+"\n"+str(RUN/"val_complete.json")+"\n")
        record.update(completed=now(), parts=results)
        put(RUN/"run.json", record)
        put(W/"docs/results/s16/surround.json", record)
        summary = "# Frozen Metric3D surround caches\n\n"+"\n\n".join(
            f"{k}: {r['images']} images/{r['samples']} samples/150 scenes; {r['newly_inferred']} new, "
            f"{r['reused_or_existing']} reused; {r['new_images_per_second']:.4f} new images/s, "
            f"{r['wall_seconds']/3600:.4f} h wall, {r['gpu_device_hours']:.4f} GPU0 device-hours. "
            "20 exact overlaps and per-image/CAM_BACK calibrated intrinsics passed."
            for k, r in results.items())+f"\n\nManifests: `{OUT}/manifest_{{val,traincal}}.jsonl`; record `{RUN}`.\n"
        (RUN/"README.md").write_text(summary)
        (W/"docs/results/s16/surround.md").write_text(summary)
    except Exception as exc:
        failure = str(exc)
        put(RUN/"failure.json", dict(cause=failure, traceback=traceback.format_exc(), completed_parts=results, at=now()))
    finally:
        (P/"gpu/s16.txt").write_text(f"Released GPU 0; surround driver ended {now()}\n")
        if failure:
            hand = f"S16 surround FAILED: {failure}; completed parts {list(results)}. See {RUN}/failure.json."
        else:
            a, b = results["val"], results["traincal"]
            hand = (f"S16 surround complete: val {a['images']} images/{a['samples']} samples; traincal {b['images']} images/{b['samples']} samples, "
                f"150 scenes each. New/reused: {a['newly_inferred']}/{a['reused_or_existing']} and {b['newly_inferred']}/{b['reused_or_existing']}. "
                f"Throughput {a['new_images_per_second']:.3f}/{b['new_images_per_second']:.3f} new images/s; "
                f"GPU0 device-hours {a['gpu_device_hours']+b['gpu_device_hours']:.4f} "
                f"(worker-hours {a['gpu_worker_hours']+b['gpu_worker_hours']:.4f}). "
                f"20 overlaps per part exact (0 m max difference); CAM_BACK uses its own calibrated K/FoV. "
                f"Unchanged Metric3D giant. Manifests {OUT}/manifest_val.jsonl and manifest_traincal.jsonl. "
                "Gates s16_done_5/6 published; GPU0 released.")
        (P/"runs/s16/HANDBACK_5.md").write_text(hand[:790]+"\n")
        if failure:
            (P/"runs/s16/FAILED_5a").write_text(now()+"\n"+failure+"\n")
        else:
            (P/"gates/s16_done_6").write_text(now()+"\n"+str(RUN/"traincal_complete.json")+"\n")


if __name__ == "__main__":
    main()
