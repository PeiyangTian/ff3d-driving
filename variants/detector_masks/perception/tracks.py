"""P3 class-aware 3D association from metric-monocular lifted centres, evaluated against GT identities.

Usage:
  python perception/tracks.py --source gdino2_sam2 --lift-run dav2_metric/mono_depth_focal --tag gdino2_dav2
  python perception/tracks.py --source oracle_gt --oracle --tag oracle_gt
  python perception/tracks.py --source gdino2_sam2 --tag gdino2_dav2 --evaluate --out /run/p3_val

No GT is used by detector association. Centres are transformed reference-camera ego -> global at each
camera timestamp. Hungarian assignment uses class, a fixed displacement gate and max 1.5 s gap.
The simplest gate (no velocity fit) is selected on traincal only with --fit-config.
"""
import argparse
import json
import os
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np
from check_video_masks import interval
from common import atomic_json, provenance, sha256
from detector_experiment import match_2d
from scipy.optimize import linear_sum_assignment

CODE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "eval")]
from gt_filter import scored
from nuscenes_io import OUT, frame, ground_truth, load_clips

ground_truth = lru_cache(maxsize=8192)(ground_truth)


def to_global(centre, transform):
    return transform[:3, :3] @ np.asarray(centre) + transform[:3, 3]


@lru_cache(maxsize=8192)
def mask_metadata(path, ref, oracle=False):
    with np.load(path) as a:
        return {"track_ids": a["track_ids"].tolist(), "labels": a["labels"].tolist(), "boxes": a["boxes"],
                    "scores": a["scores"][ref], "instances": a["gt_instance_tokens"].tolist() if oracle else None}


@lru_cache(maxsize=8192)
def read_lift(path):
    return json.loads(Path(path).read_text())


def associate(previous, current, timestamp, gates, max_gap=1.5):
    """Return (previous index,current index) pairs, one-to-one, with forbidden pairs excluded."""
    if not previous or not current:
        return []
    cost = np.full((len(previous), len(current)), 1e6)
    for i, p in enumerate(previous):
        dt = (timestamp - p["timestamp"]) / 1e6
        if not 0 < dt <= max_gap:
            continue
        for j, c in enumerate(current):
            if c["label"] != p["label"]:
                continue
            d = np.linalg.norm(np.asarray(c["global_center"])[:2] - np.asarray(p["global_center"])[:2])
            gate = gates.get(c["label"], gates["car"])
            if d <= gate:
                cost[i, j] = d / gate
    rows, cols = linear_sum_assignment(cost)
    return [(int(i), int(j)) for i, j in zip(rows, cols) if cost[i, j] < 1e6]


def build_scene(clips, source, lift_run, config, oracle=False):
    mappings, previous, next_id, oracle_ids = [], [], 0, {}
    for clip in sorted(clips, key=lambda c: frame(c["sample_data_tokens"][c["ref_index"]])["timestamp"]):
        cid = clip["clip_id"]
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        a = mask_metadata(str(Path(OUT) / "masks" / source / f"{cid}.npz"), clip["ref_index"], oracle)
        ids, labels, instances = a["track_ids"], a["labels"], a["instances"]
        if oracle:
            for k, inst in enumerate(instances):
                if inst not in oracle_ids:
                    oracle_ids[inst] = len(oracle_ids)
                mappings.append({"clip_id": cid, "mask_index": k, "track_index": ids[k], "scene_track_id": oracle_ids[inst],
                                     "gt_instance_token": inst})
            continue
        lifted = read_lift(str(Path(OUT) / "lifted" / source / lift_run / f"{cid}.json"))
        objects = {int(o["track_id"]): o for o in lifted["objects"]}
        current, unmapped = [], []
        for k, tid in enumerate(ids):
            if tid not in objects:
                unmapped.append(k)
                continue
            o = objects[tid]
            c = np.asarray(o["center"])
            glob = to_global(c, f["T_global_ego"])
            if not np.isfinite(glob).all():
                unmapped.append(k)
                continue
            current.append({"mask_index": k, "track_index": tid, "label": labels[k], "global_center": glob.tolist(), "timestamp": f["timestamp"]})
        for i, j in associate(previous, current, f["timestamp"], config["gates"], config["max_gap"]):
            current[j]["scene_track_id"] = previous[i]["scene_track_id"]
        for c in current:
            if "scene_track_id" not in c:
                c["scene_track_id"] = next_id
                next_id += 1
            mappings.append(dict(clip_id=cid, **c))
        # Every mask still has an identity if no valid lifted centre exists, but cannot be associated.
        for k in unmapped:
            mappings.append({"clip_id": cid, "mask_index": k, "track_index": ids[k], "scene_track_id": next_id, "reason": "no_valid_metric_centre"})
            next_id += 1
        previous = current
    return mappings


def evaluate_scene(clips, source, mappings):
    track_ids = {(r["clip_id"], r["mask_index"]): r["scene_track_id"] for r in mappings}
    previous, previous_time = {}, None
    n_pairs = stable = switches = links = correct_links = 0
    per_label = {l: {"pairs": 0, "stable": 0, "switches": 0, "links": 0, "correct_links": 0} for l in ("car", "pedestrian")}
    for clip in sorted(clips, key=lambda c: frame(c["sample_data_tokens"][c["ref_index"]])["timestamp"]):
        cid = clip["clip_id"]
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        gt = ground_truth(f["token"])
        a = mask_metadata(str(Path(OUT) / "masks" / source / f"{cid}.npz"), clip["ref_index"])
        pred = {"boxes": a["boxes"], "labels": np.asarray(a["labels"]), "scores": a["scores"]}
        matched, _ = match_2d(pred, gt)
        current = {scored(gt)[gi]["instance_token"]: {"track": track_ids[cid, pi], "label": scored(gt)[gi]["label"]}
                   for gi, pi in matched.items()}
        if previous_time is not None and (f["timestamp"] - previous_time) / 1e6 <= 1.5:
            for inst in set(previous) & set(current):
                same = previous[inst]["track"] == current[inst]["track"]
                n_pairs += 1
                stable += int(same)
                switches += int(not same)
                r = per_label[current[inst]["label"]]
                r["pairs"] += 1
                r["stable"] += int(same)
                r["switches"] += int(not same)
            prev_track = {p["track"]: (inst, p["label"]) for inst, p in previous.items()}
            for inst, p in current.items():
                if p["track"] in prev_track:
                    correct = prev_track[p["track"]][0] == inst
                    links += 1
                    correct_links += int(correct)
                    r = per_label[p["label"]]
                    r["links"] += 1
                    r["correct_links"] += int(correct)
        previous, previous_time = current, f["timestamp"]
    return {"scene": clips[0]["scene"], "pairs": n_pairs, "stable": stable, "switches": switches, "links": links,
                "correct_links": correct_links, "per_label": per_label}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--clips")
    ap.add_argument("--source", default="gdino2_sam2")
    ap.add_argument("--lift-run", default="dav2_metric/mono_depth_focal")
    ap.add_argument("--tag", default="gdino2_dav2")
    ap.add_argument("--config")
    ap.add_argument("--fit-config")
    ap.add_argument("--oracle", action="store_true")
    ap.add_argument("--evaluate", action="store_true")
    ap.add_argument("--out")
    args = ap.parse_args()
    clips = load_clips(args.clips)
    scenes = defaultdict(list)
    for c in clips:
        scenes[c["scene"]].append(c)
    config = json.loads(Path(args.config).read_text()) if args.config else {"gates": {"car": 8., "pedestrian": 3.}, "max_gap": 1.5}
    meta = provenance(vars(args), args.clips or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json"))
    if args.fit_config:
        if (os.environ.get("FF3D_OUTPUT_SET"), os.environ.get("FF3D_NUSC_VERSION")) != ("traincal", "v1.0-trainval"):
            raise RuntimeError("Track gates may only be fitted on traincal")
        from nuscenes.utils.splits import create_splits_scenes
        if any(c["scene"] not in set(create_splits_scenes()["train"]) for c in clips):
            raise RuntimeError("Track calibration contains a non-train scene")
        trials = []
        for car in (3., 5., 8., 12.):
            for pedestrian in (1.5, 3., 5.):
                candidate = {"gates": {"car": car, "pedestrian": pedestrian}, "max_gap": 1.5}
                rows = [evaluate_scene(sc, args.source, build_scene(sc, args.source, args.lift_run, candidate)) for sc in scenes.values()]
                correct, pairs, links = (sum(r[k] for r in rows) for k in ("correct_links", "pairs", "links"))
                trials.append({"config": candidate, "f1": 2*correct/(pairs+links) if pairs+links else 0,
                                   "correct": correct, "pairs": pairs, "links": links})
        best = max(trials, key=lambda r: (r["f1"], -sum(r["config"]["gates"].values())))
        atomic_json(args.fit_config, dict(**best["config"], criterion="maximize correct-link F1 on matched GT identities in traincal",
                                         trials=trials, fit_clips=args.clips, fit_clips_sha256=sha256(args.clips), provenance=meta))
        return
    if os.environ.get("FF3D_OUTPUT_SET") == "val" and not args.oracle and not config.get("fit_clips_sha256"):
        raise RuntimeError("Val detector tracks require traincal-fitted gates")
    rows = []
    for scene, sc in scenes.items():
        path = Path(OUT) / "tracks" / args.tag / f"{scene}.json"
        if not path.exists():
            mappings = build_scene(sc, args.source, args.lift_run, config, args.oracle)
            atomic_json(path, {"scene": scene, "mask_source": args.source, "lift_run": args.lift_run if not args.oracle else None,
                                   "config": config, "provenance": meta, "mappings": mappings})
        if args.evaluate:
            mappings = json.loads(path.read_text())["mappings"]
            rows.append(evaluate_scene(sc, args.source, mappings))
    if args.evaluate:
        summary = {"source": args.source, "tag": args.tag, "clips": len(clips), "scenes": len(scenes),
                       "continuity": interval(rows, "stable", "pairs"), "association_precision": interval(rows, "correct_links", "links"),
                       "identity_switches": sum(r["switches"] for r in rows), "rows": rows, "provenance": meta}
        summary["by_class"] = {}
        for label in ("car", "pedestrian"):
            r = [dict(scene=x["scene"], **x["per_label"][label]) for x in rows]
            summary["by_class"][label] = {"continuity": interval(r, "stable", "pairs"),
                                             "association_precision": interval(r, "correct_links", "links"),
                                             "switches": sum(x["switches"] for x in r)}
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        atomic_json(out / "summary.json", summary)
        def cell(r):
            return "NA" if r["value"] is None else f"{100*r['value']:.2f} [{100*r['ci95'][0]:.2f}, {100*r['ci95'][1]:.2f}]"
        md = ["# Reference-frame identity continuity", "", f"Source: {args.source}; track tag: {args.tag}; {len(clips)} clips, {len(scenes)} scenes.",
              ("Oracle identity is copied from gt_instance_tokens." if args.oracle else
               "Metric-monocular centres (no LiDAR/GT input to detector association), camera-timestamp ego-to-global transforms; class-aware Hungarian association."),
              "Continuity counts consecutive references at most 1.5 s apart where the same scored GT instance is 2D-matched in both. Missed detections do not enter this denominator.",
              "95% intervals bootstrap scenes (1000 draws, seed 543).", "", "| class | N pairs | continuity % [95% CI] | switches | N links | correct-link precision % [95% CI] |", "|---|---:|---|---:|---:|---|"]
        for label, r in summary["by_class"].items():
            md.append(f"| {label} | {r['continuity']['n']} | {cell(r['continuity'])} | {r['switches']} | {r['association_precision']['n']} | {cell(r['association_precision'])} |")
        (out / "summary.md").write_text("\n".join(md) + "\n")
        print("\n".join(md))


if __name__ == "__main__":
    main()
