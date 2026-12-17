"""Select median-error demonstration scenes and audit every keyframe before any GPU work.

python viz/scene_plan.py mini_tracks --rows /path/vggt_lidar__center_prior.csv --allow-partial \
  --method 'vggt/lidar:center_prior=VGGT' --scale-tier LiDAR --smoke --out /own/scene_plan
Or supply --scenes for metadata-only input preflight. Writes selection/preflight JSON and canonical
dense/missing-stage clip lists; never fits a model, writes a source cache, copies data or starts inference.
"""
import argparse
import json
import os
import re
import shutil
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np
from common import (
    activate,
    identity,
    json_write,
    load_predictions,
    method_spec,
    provenance,
    read_gt,
)
from gallery import read_rows
from video import scene_clips

CONDITIONS = ("day_clear", "night", "rain")


def median_scenes(rows):
    """Lower-median scene by its median object error; misses stay infinite; ties by scene name."""
    grouped = defaultdict(list)
    for r in rows:
        if np.isnan(r["err"]) or r["err"] < 0:
            raise ValueError("Scene ranking requires nonnegative errors or +inf for misses")
        grouped[r["scene"]].append(r)
    pools = defaultdict(list)
    for scene, selected in sorted(grouped.items()):
        conditions = {r["condition"] for r in selected}
        if len(conditions) != 1 or next(iter(conditions)) not in CONDITIONS:
            raise ValueError(f"Inconsistent/unknown condition for {scene}: {conditions}")
        error = float(np.median([r["err"] for r in selected]))
        pools[next(iter(conditions))].append({"scene": scene, "error": error, "objects": len(selected),
                                                  "clips": len({r["clip"] for r in selected}),
                                                  "misses": int(sum(np.isinf(r["err"]) for r in selected))})
    chosen, unavailable, ranking = [], [], {}
    for condition in CONDITIONS:
        pool = sorted(pools[condition], key=lambda r: (r["error"], r["scene"]))
        safe = [{"scene": r["scene"], "median_error_m": r["error"] if np.isfinite(r["error"]) else None,
                     "median_status": "finite" if np.isfinite(r["error"]) else "miss", "objects": r["objects"],
                     "clips": r["clips"], "misses": r["misses"]} for r in pool]
        ranking[condition] = safe
        if pool:
            rank = (len(pool) - 1) // 2
            chosen.append(dict(safe[rank], condition=condition, rank_zero_based=rank, eligible_scenes=len(pool)))
        else:
            unavailable.append({"condition": condition, "reason": "no scored scene in this exclusive condition"})
    return {"selected": chosen, "unavailable": unavailable, "ranked_scenes": ranking,
                "rule": "Rank scenes by median object BEV error including +inf misses, then scene name; "
                     "choose rank floor((n-1)/2) in each exclusive metadata condition. No val tuning."}


def mask_header(path, expected):
    if not path.exists():
        return {"status": "missing_file", "path": str(path)}
    try:
        with zipfile.ZipFile(path) as archive, archive.open("masks.npy") as f:
            ver = np.lib.format.read_magic(f)
            reader = np.lib.format.read_array_header_1_0 if ver == (1, 0) else np.lib.format.read_array_header_2_0
            shape, _, dtype = reader(f)
        correct = len(shape) == 4 and shape[0] == expected[0] and tuple(shape[2:]) == expected[1:]
        return {"status": "ok" if correct and dtype == np.dtype(bool) else "invalid_shape_or_dtype",
                    "path": str(path), "shape": list(shape), "dtype": str(dtype)}
    except (ValueError, KeyError, OSError, EOFError, zipfile.BadZipFile) as e:
        return {"status": "invalid_archive", "path": str(path), "error": str(e)}


def audit_scene(data, scene, methods, source):
    frames, lists = [], defaultdict(list)
    for clip, has_context, declared in scene_clips(data, scene):
        f = data.frame(clip["sample_data_tokens"][clip["ref_index"]])
        input_paths = [Path(data.frame(t)["path"]) for t in clip["sample_data_tokens"]]
        lidar_token = data.nusc().get("sample", f["sample_token"])["data"]["LIDAR_TOP"]
        lidar = Path(data.frame(lidar_token)["path"])
        missing_images = [str(p) for p in input_paths if not p.is_file()]
        mp = Path(data.OUT) / "masks" / source / f"{clip['clip_id']}.npz"
        header = mask_header(mp, (len(clip["sample_data_tokens"]), f["size"][1], f["size"][0])) if has_context else None
        statuses = []
        if has_context:
            lists["clips_dense"].append(clip)
            if missing_images or not lidar.is_file():
                lists["clips_missing_sensor_inputs"].append(clip)
            if header["status"] != "ok":
                lists["clips_need_masks"].append(clip)
            for method in methods:
                _, status = load_predictions(method, source, clip["clip_id"])
                model = method.run.split("/")[0]
                rp = method.root() / "recon" / model / f"{clip['clip_id']}.npz"
                status["reconstruction_exists"] = model == "lidar_oracle" or rp.is_file()
                status["reconstruction_path"] = str(rp)
                statuses.append(status)
                if not status["reconstruction_exists"]:
                    lists["clips_need_recon_" + model].append(clip)
                if status["status"] != "ok" or status["missing_key"]:
                    tag = re.sub(r"[^A-Za-z0-9_.-]", "_", method.run + "__" + method.key)
                    lists["clips_need_lift_" + tag].append(clip)
        complete = has_context and not missing_images and lidar.is_file() and header["status"] == "ok" and all(
            s["status"] == "ok" and not s["missing_key"] and s["reconstruction_exists"] for s in statuses)
        frames.append({"clip_id": clip["clip_id"], "camera_token": f["token"], "has_causal_context": has_context,
                           "in_declared_list": declared, "complete": complete, "missing_images": missing_images,
                           "lidar_path": str(lidar), "lidar_exists": lidar.is_file(), "mask": header, "methods": statuses})
    summary = {"scene": scene, "keyframes": len(frames), "context_eligible": sum(x["has_causal_context"] for x in frames),
                   "complete_context_frames": sum(x["complete"] for x in frames),
                   "keyframes_with_missing_sensor_inputs": sum(bool(x["missing_images"]) or not x["lidar_exists"] for x in frames)}
    return {"summary": summary, "frames": frames}, lists


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("set")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--rows", type=Path)
    group.add_argument("--scenes", nargs="+")
    ap.add_argument("--method", action="append", required=True, help="[set@]model/scale:key[=label]")
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--scale-tier", required=True, choices=("LiDAR", "odometry upper bound", "LiDAR-free"))
    ap.add_argument("--expected-clips", type=Path, help="override the intended ranking list for coverage checks")
    ap.add_argument("--scored-clips", type=Path, help="exact evaluation clip list, including clips with zero scored objects")
    ap.add_argument("--allow-partial", action="store_true", help="explicitly allow a provisional selection from partial rows")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()
    if (args.out / "video_plan.json").exists() and not args.overwrite:
        print("skip", args.out)
        return
    data = activate(args.set)
    methods = [method_spec(m, args.set) for m in args.method]
    declared = data.load_clips()
    source_path = Path(os.environ.get("FF3D_CLIPS", Path(data.OUT) / "clips.json"))
    args.out.mkdir(parents=True, exist_ok=True)
    snapshot = args.out / "source_clips_snapshot.json"
    json_write(snapshot, declared)
    os.environ["FF3D_CLIPS"] = str(snapshot.resolve())
    inputs = [snapshot]
    selection = {"selected": [{"scene": s} for s in args.scenes or []], "rule": "explicit CLI scenes; metadata-only preflight"}
    coverage = {"source_clips": len(declared), "source_scenes": len({c["scene"] for c in declared}),
                    "rows_clips": None, "rows_scenes": None, "rows_objects": None}
    from make_clips import make_clips
    expected = None
    if args.expected_clips:
        expected = json.loads(args.expected_clips.read_text())
        inputs.append(args.expected_clips)
    elif args.set == "val":
        from nuscenes.utils.splits import create_splits_scenes
        expected = make_clips(data.nusc(), set(create_splits_scenes()["val"]), every=2)
    elif data.VERSION == "v1.0-mini":
        expected = make_clips(data.nusc(), {s["name"] for s in data.nusc().scene},
                              every=1 if args.set == "mini_tracks" else 4)
    if expected is not None:
        coverage.update(expected_clips=len(expected), expected_scenes=len({c["scene"] for c in expected}),
                        source_partial=not {c["clip_id"] for c in expected}.issubset({c["clip_id"] for c in declared}))
        coverage["partial"] = coverage["source_partial"]
    if args.rows:
        from nuscenes_io import scene_conditions
        row_snapshot = args.out / "ranking_rows_snapshot.csv"
        shutil.copyfile(args.rows, row_snapshot)
        rows = read_rows(row_snapshot)
        inputs.append(row_snapshot)
        scenes = {s["name"]: s for s in data.nusc().scene}
        for r in rows:
            condition = scene_conditions(scenes[r["scene"]]["description"])["condition"]
            if r.get("condition") and r["condition"] != condition:
                raise ValueError(f"CSV/metadata condition differs for {r['scene']}")
            r["condition"] = condition
        if expected is None:
            raise ValueError("Provide --expected-clips for a fitted subset such as traincal")
        intended = {c["clip_id"] for c in expected}
        actual = {r["clip"] for r in rows}
        if actual - intended:
            raise ValueError("Ranking rows contain clips outside the intended list")
        evaluated = actual
        if args.scored_clips:
            from gt_filter import scored
            scored_list = json.loads(args.scored_clips.read_text())
            by_id = {c["clip_id"]: c for c in scored_list}
            evaluated = set(by_id)
            if actual - evaluated or evaluated - intended:
                raise ValueError("Scored/row/expected clip lists disagree")
            for clip_id in evaluated - actual:
                clip = by_id[clip_id]
                token = clip["sample_data_tokens"][clip["ref_index"]]
                if scored(read_gt(data, token)):
                    raise ValueError(f"Declared evaluated clip has scored GT but no CSV rows: {clip_id}")
            scored_snapshot = args.out / "scored_clips_snapshot.json"
            json_write(scored_snapshot, scored_list)
            inputs.append(scored_snapshot)
        coverage.update(rows_clips=len(actual), rows_scenes=len({r["scene"] for r in rows}), rows_objects=len(rows),
                        evaluated_clips=len(evaluated), rowless_evaluated_clips=len(evaluated - actual),
                        coverage_basis="explicit scored clip list" if args.scored_clips else "row-bearing clips only; zero-object clips cannot be inferred",
                        expected_clips=len(expected), expected_scenes=len({c["scene"] for c in expected}),
                        partial=evaluated != intended)
        if coverage["partial"] and not args.allow_partial:
            raise ValueError(f"Partial ranking rows ({coverage}); use --allow-partial only for labelled provisional selection")
        selection = median_scenes(rows)
    output, lists = [], defaultdict(dict)
    for selected in selection["selected"]:
        result, needed = audit_scene(data, selected["scene"], methods, args.mask_source)
        output.append(result)
        for name, clips in needed.items():
            for clip in clips:
                lists[name][clip["clip_id"]] = clip
    args.out.mkdir(parents=True, exist_ok=True)
    for name, clips in lists.items():
        json_write(args.out / f"{name}.json", list(clips.values()))
    plan = {"set": args.set, "scale_tier": args.scale_tier, "purpose": "scene selection and input availability only; no performance claim",
                "original_clip_list": str(source_path), "clip_snapshot": identity(snapshot),
                "coverage": coverage, "selection": selection, "scenes": output, "provenance": provenance(args, inputs),
                "note": "Missing-stage lists are canonical clips for standard scripts run into a new S13-owned output set. "
                     "This tool never writes source caches or starts GPU jobs. Initial contextless frames remain explicit."}
    json_write(args.out / "video_plan.json", plan)
    print(json.dumps({"set": args.set, "scale_tier": args.scale_tier, "coverage": coverage,
                          "scenes": [s["summary"] for s in output]}, indent=2))


if __name__ == "__main__":
    main()
