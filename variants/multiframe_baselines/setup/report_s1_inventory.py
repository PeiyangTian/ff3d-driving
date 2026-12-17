"""Inventory completed S1 cohorts and report recorded throughput without running models.

Usage: python setup/report_s1_inventory.py --run-dir $P/runs/s1 --out $P/runs/s1/planner_sync
       Add --publish-gates to enrich existing full G1 JSON and publish separate pair-ready JSON.
Reads existing GT/reconstruction caches only. No dataset SDK, GPU allocation or downloads are needed.
"""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import sys

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "eval"))
from gt_filter import scored  # noqa: E402

MODELS = ("vggt", "dav2_metric", "cut3r", "mast3r", "monst3r")
TZ = timezone(timedelta(hours=8))


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, indent=2) + "\n")
    temp.replace(path)


def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def coverage(folder, ids, suffix):
    found = {f.stem for f in folder.glob("*" + suffix)}
    if found != ids:
        raise ValueError(f"Coverage differs in {folder}: missing={len(ids-found)}, extra={len(found-ids)}")
    return len(found)


def inventory(kind, clips, requirements, output):
    references = [c["sample_data_tokens"][c["ref_index"]] for c in clips]
    images = [t for c in clips for t in c["sample_data_tokens"]]
    if len(set(references)) != len(references) or any(len(c["sample_data_tokens"]) != 8 for c in clips):
        raise ValueError("Expected distinct reference images and eight images per clip")
    root_hash = hashlib.sha256(requirements["dataroot"].encode()).hexdigest()[:12]
    gt = output / f"cache/nusc_v1_{requirements['version']}_{root_hash}/gt"
    observed, targets, counts = Counter(), Counter(), Counter()
    ann_tokens, instances = set(), set()
    for token in references:
        boxes = json.loads((gt / (token + ".json")).read_text())
        observed.update(g["label"] or "unmapped" for g in boxes)
        targets.update(g["label"] for g in boxes if g["label"] in ("car", "pedestrian"))
        for g in scored(boxes):
            counts[g["label"]] += 1
            ann_tokens.add(g["ann_token"])
            instances.add(g["instance_token"])
    control = json.loads((output / "lifted/oracle_gt/gt_control/control.json").read_text())
    if sum(counts.values()) != control["objects"]:
        raise ValueError(f"{kind}: scored GT count differs from the independent coordinate control")
    return dict(scenes=len({c["scene"] for c in clips}), clips=len(clips),
                reference_images=len(references), input_image_occurrences=len(images),
                unique_input_images=len(set(images)), camera="CAM_FRONT",
                camera_visible_annotation_observations=sum(observed.values()),
                camera_visible_annotations_by_detection_class=dict(observed),
                camera_visible_car_pedestrian_observations=dict(targets),
                scored_object_observations=sum(counts.values()), scored_by_class=dict(counts),
                unique_scored_annotation_tokens=len(ann_tokens), unique_scored_instance_tokens=len(instances)), set(images)


def timings(kind, clips, output, run):
    result = {}
    for model in MODELS:
        jobs = []
        for f in sorted((run / "batches").glob(f"*/recon/{model}.json")):
            d = json.loads(f.read_text())
            if d["environment"]["FF3D_OUTPUT_SET"] == kind:
                if d.get("returncode") != 0 or "end_epoch" not in d:
                    raise ValueError(f"Incomplete/failed model job: {f}")
                jobs.append(dict(record=str(f), start=d["start_epoch"], end=d["end_epoch"], new_caches=0))
        seconds, memory, unmatched = [], [], 0
        for c in clips:
            path = output / f"recon/{model}/{c['clip_id']}.npz"
            with np.load(path) as data:
                seconds.append(float(data["seconds"]))
                memory.append(float(data["vram_mb"]))
            mtime = path.stat().st_mtime
            matches = [j for j in jobs if j["start"] <= mtime <= j["end"]]
            if len(matches) > 1:
                raise ValueError(f"Overlapping same-model job attribution: {path}")
            if matches:
                matches[0]["new_caches"] += 1
            else:
                unmatched += 1
        if not all(np.isfinite(s) and s > 0 for s in seconds):
            raise ValueError(f"Invalid recorded timings: {kind}/{model}")
        wall = sum(j["end"] - j["start"] for j in jobs)
        matched = sum(j["new_caches"] for j in jobs)
        result[model] = dict(clips=len(clips), mean_recorded_forward_seconds=statistics.mean(seconds),
                             median_recorded_forward_seconds=statistics.median(seconds),
                             max_allocated_vram_mib=max(memory), instrumented_job_seconds=wall,
                             cache_writes_attributed_to_job_windows=matched,
                             cache_writes_outside_instrumented_windows=unmatched,
                             observed_wall_seconds_per_new_clip=wall / matched if matched else None,
                             observed_new_clips_per_minute=60 * matched / wall if wall else None, jobs=jobs)
        print(now(), kind, model, json.dumps({k: v for k, v in result[model].items() if k != "jobs"}), flush=True)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--publish-gates", action="store_true")
    args = ap.parse_args()
    run, out = Path(args.run_dir).resolve(), Path(args.out).resolve()
    project = run.parent.parent
    out.mkdir(parents=True, exist_ok=True)
    if not (run / "all_stages_completed").is_file():
        ap.error("This inventory requires completed full S1 cohorts")
    revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
    record = dict(start=now(), git_revision=revision,
                  dirty=bool(subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True)),
                  command=[sys.executable, *sys.argv], random_sampling=False,
                  dependency_freeze_sha256=sha(project / "envs/ff3d.freeze.txt"),
                  weights_manifest_sha256=sha(run / "manifest.json"))
    write(out / "run.json", record)
    cohorts, readiness = {}, {}
    for kind in ("val", "traincal"):
        gate_path = project / f"gates/s1_{kind}_recon_ready"
        gate = json.loads(gate_path.read_text())
        clips = json.loads(Path(gate["clip_list"]).read_text())
        if gate["partial"] or clips != json.loads((CODE / f"datasets/lists/{kind}.json").read_text()):
            raise ValueError(f"{kind}: gate must cover the complete committed intended cohort")
        output, ids = project / f"root/outputs/{kind}", {c["clip_id"] for c in clips}
        sources = ("oracle_gt", "gdino_sam2") if kind == "val" else ("oracle_gt",)
        models = {m: coverage(output / f"recon/{m}", ids, ".npz") for m in MODELS}
        masks = {s: coverage(output / f"masks/{s}", ids, ".npz") for s in sources}
        lifts = {s: {"lidar_oracle/native": coverage(output / f"lifted/{s}/lidar_oracle/native", ids, ".json")}
                 for s in sources}
        pair_path = project / f"gates/s1_{kind}_recon_pairs_ready"
        pair = dict(set=kind, clips=len(ids), expected_clips=len(ids), scenes=gate["scenes"], partial=False,
                    missing_scenes=[], models=["mast3r", "monst3r"], masks=list(sources),
                    model_clip_counts={m: models[m] for m in ("mast3r", "monst3r")}, mask_clip_counts=masks,
                    lidar_oracle_lift_clip_counts=lifts, clip_list=gate["clip_list"],
                    clip_list_sha256=gate["clip_list_sha256"], stage_record=gate["stage_record"],
                    readiness_updated_at=now(), publication_note="Post-completion planner sync; no reconstruction rerun.")
        gate.update(model_clip_counts=dict(models, lidar_oracle=len(ids)), mask_clip_counts=masks,
                    lidar_oracle_lift_clip_counts=lifts, core_models_ready=True, pair_models_ready=True,
                    pairs_gate=str(pair_path), readiness_updated_at=pair["readiness_updated_at"])
        if args.publish_gates:
            backup = out / (gate_path.name + ".before.json")
            if not backup.exists():
                write(backup, json.loads(gate_path.read_text()))
            write(pair_path, pair)
            write(gate_path, gate)
        readiness[kind] = dict(primary_gate=str(gate_path), pairs_gate=str(pair_path), primary=gate, pairs=pair)
        cohorts[kind] = dict(clips=clips, output=output,
                             requirements=json.loads((run / f"lists/{kind}.inputs.json").read_text()))
    write(out / "readiness.json", readiness)
    split_counts, image_sets = {}, {}
    for kind, cohort in cohorts.items():
        split_counts[kind], image_sets[kind] = inventory(kind, **cohort)
    if image_sets["val"] & image_sets["traincal"]:
        raise ValueError("Input images overlap across val and traincal")
    write(out / "split_inventory.json", split_counts)
    throughput = {k: timings(k, c["clips"], c["output"], run) for k, c in cohorts.items()}
    write(out / "throughput.json", throughput)
    record.update(end=now(), completed=True, gpu_jobs_launched=0)
    write(out / "run.json", record)


if __name__ == "__main__":
    main()
