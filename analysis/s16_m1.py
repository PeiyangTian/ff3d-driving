"""Produce Metric3D v2 native depth for S10's exact 700-scene list, unchanged adapter.

Usage: python analysis/s16_m1.py
One unattended controller, up to two finite GPU workers, no polling or Git updates.
The readiness gate is written only after full cache-contract and 20-image exact parity checks.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

from s16_cache import exact_depth, inspect_cache

P = Path("/mnt/workspace/users/tianjun/research/cs543")
W = Path(__file__).resolve().parents[1]
ROOT = P / "root"
RUN = P / "runs/s16/m1_4"
OUT = ROOT / "outputs/s16_m1_train700"
PY = str(P / "envs/ff3d/bin/python")
SOURCE = P / "runs/s10/budget_8/train.json"
MODEL = "metric3d_v2"
WEIGHT_HASH = "22d64c4dec098fa56eb17b6f22b1fb7d16b4742c66a9c8ee73e7dae61c0d2a1b"
ADAPTER_REVISION = "43d2fd0540836d446192ed29f0b290f5920bfada"


def now():
    return time.strftime("%FT%T%z")


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(16*1024**2), b""):
            h.update(block)
    return h.hexdigest()


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(value, indent=1)+"\n")
    tmp.replace(path)


def environment():
    e = dict(os.environ, FF3D_ROOT=str(ROOT), FF3D_OUTPUT_SET=OUT.name,
             FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(P.parent / "shared/data/nuscenes/full"),
             FF3D_SEED="543", PYTHONHASHSEED="543", OMP_NUM_THREADS="4", MKL_NUM_THREADS="4",
             OPENBLAS_NUM_THREADS="4", WANDB_MODE="disabled", DO_NOT_TRACK="1",
             HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    for key in ("FF3D_SHARD", "FF3D_SHARDS", "FF3D_CLIPS"):
        e.pop(key, None)
    return e


def infer(tag, clips, output, gpu):
    e = environment()
    e["CUDA_VISIBLE_DEVICES"] = str(gpu)
    argv = [PY, "geometry/recon_s16.py", MODEL, "--clips", str(clips), "--out", str(output)]
    start = time.monotonic()
    with (RUN / f"{tag}.log").open("w") as log:
        result = subprocess.run(argv, cwd=W, env=e, stdout=log, stderr=log, check=False)
    record = dict(argv=argv, gpu=gpu, started_revision=revision(), returncode=result.returncode,
                  worker_wall_seconds=time.monotonic()-start, finished=now(),
                  environment={k: v for k, v in e.items() if k.startswith(("FF3D_", "CUDA_", "OMP_"))})
    put(RUN / f"{tag}.command.json", record)
    assert result.returncode == 0, f"{tag} failed, exit {result.returncode}; {RUN}/{tag}.log"
    return record


def revision():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip()


def ref_token(clip):
    return clip["sample_data_tokens"][clip["ref_index"]]


def check_set(folder, clips, checkpoint_revision):
    seconds = []
    for clip in clips:
        info = inspect_cache(folder / f"{clip['clip_id']}.npz", clip["ref_index"])
        assert info["metadata"]["model_revision"] == checkpoint_revision
        assert info["shape"] == [900, 1600], f"unexpected CAM_FRONT resolution: {folder}"
        seconds.append(info["seconds"])
    return dict(images=len(clips), shape=[900, 1600], dtype="float32", keys=sorted(("depth", "seconds", "vram_mb", "metadata_json")),
                units="metres, native metric camera z", inference_seconds_total=float(np.sum(seconds)),
                mean_seconds_per_image=float(np.mean(seconds)), median_seconds_per_image=float(np.median(seconds)),
                p95_seconds_per_image=float(np.percentile(seconds, 95)))


def publish_link(path, target):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() or path.exists():
        assert path.resolve() == target.resolve(), f"refusing to replace existing cache: {path}"
    else:
        path.symlink_to(target, target_is_directory=True)
    return dict(path=str(path), target=str(target))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--worker", type=int)
    ap.add_argument("--clips", type=Path)
    args = ap.parse_args()
    RUN.mkdir(parents=True, exist_ok=True)
    if args.worker is not None:
        infer(f"gpu{args.worker}", args.clips, OUT, args.worker)
        return
    manifest = dict(task="S16 M1/M2", seed=543, started=now(), revision=revision(),
                    dirty=subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True))
    workers = []
    failure = None
    try:
        # Freeze the planner's exact bytes before workers start; no training-list reconstruction.
        raw = SOURCE.read_bytes()
        (RUN / "train.json").write_bytes(raw)
        clips = json.loads(raw)
        ids = [c["clip_id"] for c in clips]
        assert len(ids) == len(set(ids)) and len({c["scene"] for c in clips}) == 700
        from nuscenes.utils.splits import train
        assert {c["scene"] for c in clips} <= set(train)
        adapter = W / "geometry/recon_s16.py"
        original = subprocess.check_output(["git", "show", f"{ADAPTER_REVISION}:geometry/recon_s16.py"], cwd=W)
        assert adapter.read_bytes() == original, "the attempt-3 adapter must remain unchanged"
        cfg = json.loads((P / "runs/s16/weights/metric3d_v2/selected.json").read_text())
        assert cfg["filename"] == "metric_depth_vit_giant2_800k.pth" and cfg["sha256"] == WEIGHT_HASH
        weights = P / "runs/s16/weights/metric3d_v2" / cfg["filename"]
        assert sha(weights) == WEIGHT_HASH
        old_sets = {k: json.loads((P / f"runs/s16/cohorts/{k}.json").read_text()) for k in ("traincal", "val")}
        assert len(old_sets["traincal"]) == 2898 and len(old_sets["val"]) == 2887
        old_by_id = {c["clip_id"]: c for c in old_sets["traincal"]}
        overlap = sorted(set(ids) & set(old_by_id))
        assert len(overlap) >= 20
        by_id = {c["clip_id"]: c for c in clips}
        for cid in overlap:
            assert ref_token(by_id[cid]) == ref_token(old_by_id[cid]), f"reference identity changed: {cid}"
        selected = np.random.default_rng(543).choice(overlap, 20, replace=False).tolist()
        put(RUN / "overlap20.json", [by_id[cid] for cid in selected])
        put(RUN / "smoke2.json", [by_id[cid] for cid in selected[:2]])
        manifest.update(list_file=str(SOURCE), list_sha256=hashlib.sha256(raw).hexdigest(), images=len(clips), scenes=700,
            cache_root=str(OUT / f"recon/{MODEL}"), run="metric3d_v2/native", tier="lidar_free",
            adapter_reference_revision=ADAPTER_REVISION, adapter_sha256=sha(adapter),
            checkpoint=dict(path=str(weights), sha256=WEIGHT_HASH, revision=cfg["revision"], filename=cfg["filename"],
                            source=cfg["source"]["repo"], source_revision=cfg["source"]["sha"]),
            overlap_selection=dict(seed=543, eligible=len(overlap), selected=selected),
            dependencies={name: importlib.metadata.version(name) for name in ("torch", "torchvision", "numpy", "Pillow", "nuscenes-devkit")})
        put(RUN / "manifest.json", manifest)
        raw_gpu = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free,name", "--format=csv,noheader,nounits"], text=True)
        resources = []
        for line in raw_gpu.strip().splitlines():
            index, free, name = line.split(",", 2)
            resources.append(dict(gpu=int(index), free_mib=int(free), name=name.strip()))
        gpu_ids = [r["gpu"] for r in resources if r["free_mib"] >= 30000][:2]
        assert gpu_ids, f"no 30 GB GPU share available: {resources}; no wait/retry"
        manifest["resources"] = resources
        (P / "gpu/s16.txt").write_text(f"M1: GPUs {gpu_ids}, 26 decimal GB allocation cap each; native Metric3D reference depth; release at completion; {now()}\n")
        smoke_out = ROOT / "outputs/s16_m1_smoke4"
        smoke = infer("smoke2", RUN / "smoke2.json", smoke_out, gpu_ids[0])
        for cid in selected[:2]:
            exact_depth(smoke_out / f"recon/{MODEL}/{cid}.npz", ROOT / f"outputs/s16_traincal/recon/{MODEL}/{cid}.npz")
        put(RUN / "smoke2.json.result", dict(images=2, exact_equal=True, scientific_result=False))
        # Disjoint inputs permit two writers without changing the native adapter or its batch size.
        for position, gpu in enumerate(gpu_ids):
            path = RUN / f"clips_gpu{gpu}.json"
            put(path, clips[position::len(gpu_ids)])
            process = subprocess.Popen([PY, "analysis/s16_m1.py", "--worker", str(gpu), "--clips", str(path)],
                cwd=W, env=environment())
            workers.append((gpu, process))
        codes = [(gpu, process.wait()) for gpu, process in workers]
        assert all(code == 0 for _, code in codes), f"GPU workers failed: {codes}"
        expected = set(ids)
        actual = {p.stem for p in (OUT / f"recon/{MODEL}").glob("*.npz")}
        assert actual == expected, f"cache membership mismatch: missing={len(expected-actual)}, extra={len(actual-expected)}"
        complete = check_set(OUT / f"recon/{MODEL}", clips, cfg["revision"])
        old_contracts = {k: check_set(ROOT / f"outputs/s16_{k}/recon/{MODEL}", v, cfg["revision"]) for k, v in old_sets.items()}
        parity = []
        for cid in selected:
            result = exact_depth(OUT / f"recon/{MODEL}/{cid}.npz", ROOT / f"outputs/s16_traincal/recon/{MODEL}/{cid}.npz")
            parity.append(dict(clip_id=cid, **result))
        assert sha(SOURCE) == manifest["list_sha256"], "S10 list changed during inference"
        # Publish only a new model-name entry in S10's existing reconstruction collection.
        command = json.loads((P / "runs/s10/budget_8/train_010_lift.command.json").read_text())
        view = command["parallel"][0]["environment"]["FF3D_OUTPUT_SET"]
        s10_recon = (ROOT / f"outputs/{view}/recon").resolve(strict=True)
        assert s10_recon.is_relative_to((ROOT / "outputs").resolve())
        links = [publish_link(s10_recon / MODEL, OUT / f"recon/{MODEL}"),
                 publish_link(ROOT / f"outputs/s10_train700/recon/{MODEL}", OUT / f"recon/{MODEL}")]
        for kind in ("traincal", "val"):
            links.append(publish_link(ROOT / f"outputs/{kind}/recon/{MODEL}", ROOT / f"outputs/s16_{kind}/recon/{MODEL}"))
        val_views = {ROOT / f"outputs/{view.removesuffix('_train')}_val/recon",
                     s10_recon.parent.with_name(s10_recon.parent.name.removesuffix("_train")+"_val") / "recon"}
        for val_recon in val_views:
            if (val_recon / "unidepth_v2").is_dir():
                links.append(publish_link(val_recon.resolve() / MODEL, ROOT / f"outputs/s16_val/recon/{MODEL}"))
        times = [json.loads((RUN / f"gpu{gpu}.command.json").read_text()) for gpu in gpu_ids]
        hours = (smoke["worker_wall_seconds"]+sum(t["worker_wall_seconds"] for t in times))/3600
        manifest.update(complete=True, completed=now(), cache_contract=complete, existing_cache_contracts=old_contracts,
                        overlap20_exact=parity, overlap_comparison_keys=["depth"],
                        published_links=links, workers=times, gpu_worker_hours=hours,
                        timing_definition="per-image synchronized inference includes adapter preprocessing; worker wall includes model load and cache IO")
        put(RUN / "manifest.json", manifest)
        summary = (f"# S16 M1/M2 complete\n\n{len(clips)} reference images / 700 official train scenes. "
            f"List SHA256 `{manifest['list_sha256']}`.\n\nCache: `{manifest['cache_root']}`; S10 view: `{s10_recon / MODEL}`. "
            f"Native metric camera z, float32, original resolution; required NPZ keys unchanged. "
            f"Existing 2898 traincal and 2887 val caches satisfy the same contract; no conversion.\n\n"
            f"20 seeded random overlapping clips are exactly equal to attempt 3 (maximum absolute difference 0 m). "
            f"Mean/median synchronized seconds per image: {complete['mean_seconds_per_image']:.6f} / {complete['median_seconds_per_image']:.6f}. "
            f"GPU worker-hours: {hours:.6f}. Checkpoint/source/code hashes, commands, parity IDs and aliases: `manifest.json`.\n")
        (RUN / "README.md").write_text(summary)
        shutil.copyfile(RUN / "manifest.json", W / "docs/results/s16/M1_manifest.json")
        (W / "docs/results/s16/M1.md").write_text(summary)
        hand = (f"S16 M1/M2 complete: {len(clips)} reference images, 700 official train scenes; "
            f"list {SOURCE}, SHA256 {manifest['list_sha256']}. Unchanged attempt-3 Metric3D v2 giant checkpoint "
            f"{cfg['revision']}, SHA256 {WEIGHT_HASH}. Cache {OUT}/recon/{MODEL}; S10-native alias {s10_recon / MODEL}. "
            f"Traincal 2898 and val 2887 caches use identical required keys/native metre z/float32 layout; no conversion. "
            f"20 random overlaps (seed 543) equal attempt-3 depth exactly, maximum difference 0 m. "
            f"Mean/median inference seconds/image {complete['mean_seconds_per_image']:.6f}/{complete['median_seconds_per_image']:.6f}; "
            f"GPU worker-hours {hours:.6f}; GPU released. Run record {RUN}; code {revision()}, branch s/s16. "
            "No fitting, model/preprocessing changes or test-time LiDAR. Gate published only after complete membership, schema and parity checks.")
        (P / "runs/s16/HANDBACK_4.md").write_text(hand[:1490]+"\n")
    except Exception as exc:
        failure = str(exc)
        manifest.update(complete=False, failure=failure, traceback=traceback.format_exc(), finished=now())
        put(RUN / "manifest.json", manifest)
        (P / "runs/s16/HANDBACK_4.md").write_text(f"S16 M1/M2 FAILED: {failure}. Record {RUN}; gate not published.\n"[:1490])
    finally:
        for _, process in workers:
            process.wait()
        (P / "gpu/s16.txt").write_text(f"Released; M1 driver ended {now()}; all S16 M1 workers exited\n")
        marker = P / "runs/s16/FAILED_4" if failure else P / "gates/s16_done_4"
        marker.write_text(now()+"\n"+(failure or "Complete caches, contract and exact overlap parity verified")+"\n")


if __name__ == "__main__":
    main()
