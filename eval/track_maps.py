"""Adapt S3 scene track files and freeze evaluation-only 2D history strata for E5.

Usage: python eval/track_maps.py --source-root outputs/val --tracks outputs/val/tracks/gdino2_dav2
         --clips /absolute/clips.json --out /absolute/s8/maps
Association for filtering comes exclusively from S3. GT boxes enter only the evaluation stratum map,
using fixed same-class IoU >=0.3 greedy matching by detector score, before looking at any 3D errors.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "eval")]


def s3_map(records, clips, timestamps=None):
    by_id = {c["clip_id"]: c for c in clips}
    result = {cid: {} for cid in by_id}
    sources = set()
    for record in records:
        sources.add(record["mask_source"])
        assert record["config"].get("fit_clips_sha256"), "S3 detector association must be fitted on traincal"
        for item in record["mappings"]:
            cid = item["clip_id"]
            if cid not in by_id:
                continue
            assert by_id[cid]["scene"] == record["scene"], "scene mismatch in track map"
            tid = str(item["track_index"])
            assert tid not in result[cid], "duplicate local track id"
            if timestamps is not None and "timestamp" in item:
                assert item["timestamp"] == timestamps[cid], "track timestamp is not the reference camera timestamp"
            result[cid][tid] = f"{record['scene']}:{item['scene_track_id']}"
    assert len(sources) == 1, "mixed mask sources"
    return result, sources.pop()


def iou(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    inter = np.prod(np.maximum(0, np.minimum(a[2:], b[2:]) - np.maximum(a[:2], b[:2])))
    def area(x):
        return np.prod(np.maximum(0, x[2:] - x[:2]))
    return float(inter / max(area(a) + area(b) - inter, 1e-12))


def evaluation_map(boxes, labels, scores, track_ids, ground_truth):
    result, used = {}, set()
    for pi in np.argsort(-np.asarray(scores), kind="stable"):
        candidates = [(iou(boxes[pi], g["box2d"]), gi) for gi, g in enumerate(ground_truth)
                      if gi not in used and g["label"] == labels[pi]]
        if not candidates:
            continue
        overlap, gi = max(candidates, key=lambda pair: (pair[0], -pair[1]))
        if overlap >= 0.3:
            used.add(gi)
            result[ground_truth[gi]["ann_token"]] = int(track_ids[pi])
    return result


def main():
    from nuscenes.utils.splits import create_splits_scenes
    from gt_filter import scored
    from nuscenes_io import frame, ground_truth
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-root", type=Path, required=True)
    ap.add_argument("--tracks", type=Path, required=True)
    ap.add_argument("--clips", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    clips = json.loads(args.clips.read_text())
    paths = [args.tracks / f"{scene}.json" for scene in sorted({c["scene"] for c in clips})]
    records = [json.loads(p.read_text()) for p in paths]
    verified = set()
    for record in records:
        config = record["config"]
        key = config["fit_clips_sha256"]
        if key not in verified:
            raw = Path(config["fit_clips"]).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == key, "S3 track calibration list hash mismatch"
            assert {c["scene"] for c in json.loads(raw)} <= set(create_splits_scenes()["train"])
            verified.add(key)
    assert len(verified) == 1, "S3 scene files mix calibration cohorts"
    times = {c["clip_id"]: frame(c["sample_data_tokens"][c["ref_index"]])["timestamp"] for c in clips}
    tracks, source = s3_map(records, clips, times)
    associations = {}
    for clip in clips:
        cid, ref = clip["clip_id"], clip["ref_index"]
        with np.load(args.source_root / "masks" / source / f"{cid}.npz") as masks:
            associations[cid] = evaluation_map(masks["boxes"], masks["labels"], masks["scores"][ref],
                                                masks["track_ids"],
                                                scored(ground_truth(clip["sample_data_tokens"][ref])))
            assert set(tracks[cid]) == {str(t) for t in masks["track_ids"]}, "S3 map/mask identity mismatch"
    args.out.mkdir(parents=True, exist_ok=True)
    for name, value in (("tracks.json", tracks), ("evaluation.json", associations)):
        (args.out / name).write_text(json.dumps(value) + "\n")
    (args.out / "provenance.json").write_text(json.dumps(dict(
        source=source, clips_sha256=hashlib.sha256(args.clips.read_bytes()).hexdigest(),
        tracks={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        evaluation_only=True, rule="same-class 2D IoU >=0.3; descending score; no 3D errors",
        associations=sum(map(len, associations.values()))), indent=1) + "\n")


if __name__ == "__main__":
    main()
