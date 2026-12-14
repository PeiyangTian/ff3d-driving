"""P2 traincal-only wording/threshold fit, zoom proposals, reference masks, and paired 2D reporting.

Usage (after selecting mini|traincal|val):
  python perception/detector_experiment.py cache --prompts names articles synonyms --clips list.json
  python perception/detector_experiment.py fit --clips traincal.json --config /run/detector.json
  python perception/detector_experiment.py cache --config /run/detector.json --mode zoom
  python perception/detector_experiment.py masks --config /run/detector.json --source gdino2_sam2
  python perception/detector_experiment.py masks --baseline --source gdino_nov30_s3
  python perception/detector_experiment.py report --sources gdino_nov30_s3 gdino2_sam2_full gdino2_sam2 --out /run/p2_val
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import torch
from check_video_masks import interval
from common import atomic_json, atomic_npz, box_iou, nms, provenance, seed_all, sha256
from detector import Detector
from export_video_masks import SAM_CONFIG, segment
from PIL import Image
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor

CODE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "eval")]
from gt_filter import EVAL_RANGE, scored
from nuscenes_io import OUT, ROOT, clip_info, frame, ground_truth, load_clips

CLASSES = ["car", "truck", "bus", "trailer", "construction_vehicle", "pedestrian", "motorcycle", "bicycle", "traffic_cone", "barrier"]
PROMPTS = {
    "names": ["car", "truck", "bus", "trailer", "construction vehicle", "pedestrian", "motorcycle", "bicycle", "traffic cone", "barrier"],
    "articles": ["a car", "a truck", "a bus", "a trailer", "a construction vehicle", "a person", "a motorcycle", "a bicycle", "a traffic cone", "a barrier"],
    "synonyms": ["car", "truck", "bus", "trailer", "construction vehicle", "person", "motorbike", "bicycle", "traffic cone", "road barrier"],
}
ALL_RANGES = dict(zip(CLASSES, [50, 50, 50, 50, 50, 40, 40, 40, 30, 30]))
BOX_GRID = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]
TEXT_GRID = [0.10, 0.15, 0.20, 0.25]


def proposal_path(prompt, mode, clip):
    return Path(OUT) / "perception/s3/proposals" / f"{prompt}_{mode}" / f"{clip['clip_id']}.npz"


def select_proposals(data, config, only_class=None):
    # A query votes for one class, avoiding free-text concatenations like 'car truck'.
    winners = data["text_scores"].argmax(1)
    indices = np.arange(len(winners))
    bs, ts = data["box_scores"][indices, winners], data["text_scores"][indices, winners]
    labels = np.asarray(CLASSES)[winners]
    thresholds = np.asarray([config["thresholds"][label] for label in CLASSES])
    keep = (bs >= thresholds[winners, 0]) & (ts >= thresholds[winners, 1])
    if only_class:
        keep &= labels == only_class
    boxes, labels, scores = data["boxes"][keep], labels[keep], bs[keep]
    selected = nms(boxes, labels, scores, config.get("nms", 0.5))
    return {"boxes": boxes[selected], "labels": labels[selected], "scores": scores[selected]}


def class_gt(gt, label):
    return [g for g in gt if g["label"] == label and g["range"] <= ALL_RANGES[label]
            and g["num_pts"] > 0 and g["center_in_image"]]


def match_2d(pred, gt, targets=None):
    """Score-ordered one-to-one class-aware IoU>=0.3; only same-class unscored GT excuses a box.

    A truck labelled as car is a false positive. No vehicle superclass substitution is allowed.
    """
    targets = scored(gt) if targets is None else targets
    target_tokens = {g["ann_token"] for g in targets}
    ignore = [g for g in gt if g["ann_token"] not in target_tokens]
    tp, ignored = set(), set()
    matched = {}
    statuses = ["fp"] * len(pred["boxes"])
    tiou = box_iou(pred["boxes"], [g["box2d"] for g in targets])
    iiou = box_iou(pred["boxes"], [g["box2d"] for g in ignore])
    for pi in np.argsort(-pred["scores"], kind="stable"):
        eligible = [i for i, g in enumerate(targets) if g["label"] == pred["labels"][pi] and i not in tp and tiou[pi, i] >= 0.3]
        if eligible:
            gi = max(eligible, key=lambda i: tiou[pi, i])
            tp.add(gi)
            matched[gi] = int(pi)
            statuses[pi] = "tp"
        else:
            eligible = [i for i, g in enumerate(ignore) if g["label"] == pred["labels"][pi] and i not in ignored and iiou[pi, i] >= 0.3]
            if eligible:
                ignored.add(max(eligible, key=lambda i: iiou[pi, i]))
                statuses[pi] = "ignored"
    return matched, statuses


def cache(args, clips, config):
    detector = Detector()
    prompts = [config["prompt"]] if config else args.prompts
    meta = provenance(vars(args), args.clips or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json"))
    for clip in clips:
        token = clip["sample_data_tokens"][clip["ref_index"]]
        image = None
        for prompt in prompts:
            path = proposal_path(prompt, args.mode, clip)
            if path.exists():
                continue
            if image is None:
                image = Image.open(frame(token)["path"]).convert("RGB")
            started = time.monotonic()
            if args.mode == "full":
                data = detector.propose(image, PROMPTS[prompt])
            else:
                base_path = proposal_path(prompt, "full", clip)
                if not base_path.exists():
                    base = detector.propose(image, PROMPTS[prompt])
                    atomic_npz(base_path, **base, metadata=np.asarray(json.dumps(meta)))
                with np.load(base_path) as base:
                    parts = [{k: base[k] for k in ("boxes", "box_scores", "text_scores")}]
                # Two overlapping 60%-width horizon tiles. A full-width band alone would not zoom:
                # DINO's longest-edge cap would leave its horizontal pixel scale unchanged.
                width, height = image.size
                for left in (0, int(0.4 * width)):
                    top, right, bottom = int(0.25 * height), left + int(0.6 * width), int(0.75 * height)
                    part = detector.propose(image.crop((left, top, right, bottom)), PROMPTS[prompt])
                    part["boxes"] += np.array([left, top, left, top], np.float32)
                    parts.append(part)
                data = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
            atomic_npz(path, **data, metadata=np.asarray(json.dumps(meta)), seconds=np.asarray(time.monotonic() - started))
            print(clip["clip_id"], prompt, args.mode, f"{time.monotonic() - started:.3f}s", flush=True)


def fit(args, clips):
    if (os.environ.get("FF3D_OUTPUT_SET"), os.environ.get("FF3D_NUSC_VERSION")) != ("traincal", "v1.0-trainval"):
        raise RuntimeError("Fitting requires ff3d_set traincal; never fit on mini or val")
    from nuscenes.utils.splits import create_splits_scenes
    train = set(create_splits_scenes()["train"])
    if not clips or any(c["scene"] not in train for c in clips):
        raise RuntimeError("Calibration list must be nonempty and consist only of official train scenes")
    gts = {c["clip_id"]: ground_truth(c["sample_data_tokens"][c["ref_index"]]) for c in clips}
    tables, candidates = [], []
    for prompt in args.prompts:
        arrays = []
        for clip in clips:
            with np.load(proposal_path(prompt, "full", clip)) as a:
                arrays.append({k: a[k] for k in ("boxes", "box_scores", "text_scores")})
        thresholds, f2s = {}, {}
        for label in CLASSES:
            target = [class_gt(gts[c["clip_id"]], label) for c in clips]
            n_gt = sum(map(len, target))
            trials = []
            for box in BOX_GRID:
                for text in TEXT_GRID:
                    config = {"thresholds": {l: [box, text] for l in CLASSES}, "nms": 0.5}
                    ntp = npred = 0
                    for clip, data, gt in zip(clips, arrays, target):
                        p = select_proposals(data, config, label)
                        matched, statuses = match_2d(p, gts[clip["clip_id"]], gt)
                        ntp += len(matched)
                        npred += sum(s != "ignored" for s in statuses)
                    f2 = 5 * ntp / (4 * n_gt + npred) if n_gt else 0.0
                    trials.append({"prompt": prompt, "label": label, "box": box, "text": text,
                                   "n_gt": n_gt, "n_pred": npred, "tp": ntp, "f2": f2,
                                   "recall": ntp / n_gt if n_gt else None,
                                   "precision": ntp / npred if npred else None})
            # F2 emphasises recall. Deterministic ties favour recall and then lower thresholds.
            best = max(trials, key=lambda r: (r["f2"], r["tp"], -r["box"], -r["text"]))
            thresholds[label] = [best["box"], best["text"]] if n_gt else [0.2, 0.15]
            f2s[label] = best["f2"]
            tables.extend(trials)
        candidates.append({"prompt": prompt, "thresholds": thresholds, "nms": 0.5,
                           "macro_f2_car_pedestrian": float(np.mean([f2s[l] for l in EVAL_RANGE]))})
        print(prompt, candidates[-1], flush=True)
    config = max(candidates, key=lambda r: r["macro_f2_car_pedestrian"])
    config.update(fit_clip_list=args.clips, fit_clip_sha256=sha256(args.clips), fit_scenes=sorted({c["scene"] for c in clips}),
                  fit_clips=len(clips), criterion="classwise F2; wording by mean car/pedestrian F2; no val consulted",
                  phrase_assignment="highest mean lexical token score; box=max token; text=mean token",
                  zoom_tiles=[[0, .25, .6, .75], [.4, .25, 1, .75]],
                  provenance=provenance(vars(args), args.clips))
    atomic_json(args.config, config)
    atomic_json(str(args.config) + ".trials.json", {"candidates": candidates, "threshold_trials": tables})


def masks(args, clips, config):
    if not args.baseline and config is None:
        raise RuntimeError("Masks require a traincal-fitted config or --baseline")
    detector = Detector() if args.baseline else None
    sam = SAM2ImagePredictor(build_sam2(SAM_CONFIG, f"{ROOT}/weights/sam2.1_hiera_large.pt", device="cuda").eval())
    meta = provenance(vars(args), args.clips or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json"))
    meta["detector_configuration"] = config if config else {"prompt": "car. pedestrian.", "box": 0.35, "text": 0.25}
    for clip in clips:
        path = Path(OUT) / "masks" / args.source / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        ref = clip["ref_index"]
        image = Image.open(frame(clip["sample_data_tokens"][ref])["path"]).convert("RGB")
        if args.baseline:
            baseline = Path(OUT) / "masks/gdino_sam2" / path.name
            if baseline.exists():
                with np.load(baseline) as a:
                    data = {k: a[k] for k in ("masks", "scores", "boxes", "labels", "track_ids")}
                atomic_npz(path, **data, metadata=np.asarray(json.dumps(dict(meta, baseline_origin=str(baseline)))))
                continue
            d = detector.detect(image)
        else:
            with np.load(proposal_path(config["prompt"], args.mode, clip)) as a:
                d = select_proposals(a, config)
        t, k = len(clip["sample_data_tokens"]), len(d["labels"])
        m = np.zeros((t, k, image.height, image.width), bool)
        m[ref] = segment(sam, image, d["boxes"])
        scores = np.zeros((t, k), np.float32)
        scores[ref] = d["scores"]
        atomic_npz(path, masks=m, scores=scores, boxes=d["boxes"], labels=d["labels"], track_ids=np.arange(k),
                   metadata=np.asarray(json.dumps(meta)))
        print(clip["clip_id"], args.source, k, flush=True)


def report(args, clips):
    results, rows_by_source = {}, {}
    ctx = {c["clip_id"]: (ground_truth(c["sample_data_tokens"][c["ref_index"]]), clip_info(c)) for c in clips}
    for source in args.sources:
        rows, detections = [], []
        for clip in clips:
            cid, scene = clip["clip_id"], clip["scene"]
            gt, info = ctx[cid]
            with np.load(Path(OUT) / "masks" / source / f"{cid}.npz") as a:
                p = {"boxes": a["boxes"], "labels": a["labels"], "scores": a["scores"][clip["ref_index"]]}
            matched, statuses = match_2d(p, gt)
            overlaps = box_iou(p["boxes"], [g["box2d"] for g in gt])
            for gi, g in enumerate(scored(gt)):
                rows.append(dict(clip_id=cid, scene=scene, ann_token=g["ann_token"], label=g["label"],
                                 range=g["range"], visibility=g["visibility"], hit=int(gi in matched), **info))
            for label in EVAL_RANGE:
                valid = [i for i, l in enumerate(p["labels"]) if l == label and statuses[i] != "ignored"]
                confusions = {}
                if gt:
                    for i in valid:
                        gi = int(overlaps[i].argmax())
                        actual = gt[gi]["label"]
                        if actual is None:
                            category = gt[gi].get("category", "")
                            actual = "other_vehicle" if category.startswith("vehicle.") else "other_human" if category.startswith("human.") else "other"
                        if statuses[i] == "fp" and overlaps[i, gi] >= .3 and actual != label:
                            confusions[actual] = confusions.get(actual, 0) + 1
                detections.append({"clip_id": cid, "scene": scene, "label": label, "n_pred": len(valid),
                                       "tp": sum(statuses[i] == "tp" for i in valid), "wrong_class": sum(confusions.values()),
                                       "confusions": confusions})
        rows_by_source[source] = rows
        by_clip = {c["clip_id"]: [] for c in clips}
        for row in rows:
            by_clip[row["clip_id"]].append(row)
        groups = [("overall", lambda r: True)]
        groups += [(f"range_{lo}_{hi}", lambda r, lo=lo, hi=hi: lo <= r["range"] < hi) for lo, hi in ((0, 10), (10, 20), (20, 30), (30, 50))]
        groups += [(f"visibility_{v}", lambda r, v=v: r["visibility"] == v) for v in range(1, 5)]
        groups += [("day", lambda r: not r["night"]), ("night", lambda r: r["night"]), ("rain", lambda r: r["rain"]), ("no_rain", lambda r: not r["rain"])]
        summaries = []
        for label in EVAL_RANGE:
            for name, keep in groups:
                # Include every declared scene even where a class/bin has zero targets.
                agg = [{"scene": c["scene"], "n": sum(r["label"] == label and keep(r) for r in by_clip[c["clip_id"]]),
                            "hit": sum(r["hit"] for r in by_clip[c["clip_id"]] if r["label"] == label and keep(r))} for c in clips]
                summaries.append({"label": label, "group": name, "recall": interval(agg, "hit", "n")})
        precision = {label: interval([r for r in detections if r["label"] == label], "tp", "n_pred") for label in EVAL_RANGE}
        wrong_class = {label: interval([r for r in detections if r["label"] == label], "wrong_class", "n_pred") for label in EVAL_RANGE}
        confusion_counts = {label: {} for label in EVAL_RANGE}
        for d in detections:
            for actual, count in d["confusions"].items():
                confusion_counts[d["label"]][actual] = confusion_counts[d["label"]].get(actual, 0) + count
        results[source] = {"recall": summaries, "precision": precision, "rows": rows, "detections": detections,
                           "wrong_class_share": wrong_class, "confusion_counts": confusion_counts}
    paired = []
    for source in args.sources[1:]:
        for label in EVAL_RANGE:
            a, b = ([r for r in rows_by_source[s] if r["label"] == label] for s in (source, args.sources[0]))
            assert [r["ann_token"] for r in a] == [r["ann_token"] for r in b]
            agg_map = {c["clip_id"]: {"scene": c["scene"], "n": 0, "delta": 0} for c in clips}
            for r, q in zip(a, b):
                agg_map[r["clip_id"]]["n"] += 1
                agg_map[r["clip_id"]]["delta"] += r["hit"] - q["hit"]
            agg = list(agg_map.values())
            paired.append({"source": source, "baseline": args.sources[0], "label": label, "delta_recall": interval(agg, "delta", "n")})
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    atomic_json(out / "results.json", {"results": results, "paired": paired, "provenance": provenance(vars(args), args.clips or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json"))})
    def cell(r):
        return "NA" if r["value"] is None else f"{100*r['value']:.2f} [{100*r['ci95'][0]:.2f}, {100*r['ci95'][1]:.2f}]"
    md = ["# Detector recall at same-class 2D IoU >= 0.3", "", f"{len(clips)} clips, {len({c['scene'] for c in clips})} scenes. Score-ordered one-to-one matching. Scene bootstrap: 1000 draws, seed 543; 95% intervals.",
          "", "Precision ignores only same-class unscored annotations; trucks labelled car count as false positives.", "", "| source | class | group | N GT | recall % [95% CI] |", "|---|---|---|---:|---|" ]
    for source, data in results.items():
        for r in data["recall"]:
            md.append(f"| {source} | {r['label']} | {r['group']} | {r['recall']['n']} | {cell(r['recall'])} |")
    md += ["", "| source | class | N detections | precision % [95% CI] |", "|---|---|---:|---|"]
    for source, data in results.items():
        for label, r in data["precision"].items():
            md.append(f"| {source} | {label} | {r['n']} | {cell(r)} |")
    md += ["", "False-positive boxes with IoU >=0.3 to an annotation of another class (best-overlap annotation).", "",
           "| source | predicted class | N class predictions | wrong-class share % [95% CI] | counts by actual class |", "|---|---|---:|---|---|"]
    for source, data in results.items():
        for label, r in data["wrong_class_share"].items():
            md.append(f"| {source} | {label} | {r['n']} | {cell(r)} | {json.dumps(data['confusion_counts'][label], sort_keys=True)} |")
    md += ["", "| source minus baseline | class | N GT | paired recall difference (points) [95% CI] |", "|---|---|---:|---|"]
    for r in paired:
        md.append(f"| {r['source']} - {r['baseline']} | {r['label']} | {r['delta_recall']['n']} | {cell(r['delta_recall'])} |")
    (out / "results.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("stage", choices=["cache", "fit", "masks", "report"])
    ap.add_argument("--clips")
    ap.add_argument("--prompts", nargs="+", choices=list(PROMPTS), default=list(PROMPTS))
    ap.add_argument("--mode", choices=["full", "zoom"], default="full")
    ap.add_argument("--config")
    ap.add_argument("--source", default="gdino2_sam2")
    ap.add_argument("--sources", nargs="+", default=["gdino_nov30_s3", "gdino2_sam2_full", "gdino2_sam2", "gdino2_sam2_low"])
    ap.add_argument("--baseline", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--memory-gb", type=float, default=7)
    args = ap.parse_args()
    seed_all(543)
    if args.stage in ("cache", "masks"):
        torch.cuda.set_per_process_memory_fraction(args.memory_gb * 1e9 / torch.cuda.get_device_properties(0).total_memory)
    clips = load_clips(args.clips)
    if args.limit:
        clips = clips[:args.limit]
    config = json.loads(Path(args.config).read_text()) if args.config and Path(args.config).exists() and args.stage != "fit" else None
    if os.environ.get("FF3D_OUTPUT_SET") in ("val", "traincal") and config and not config.get("fit_clip_sha256"):
        raise RuntimeError("Full-set inference requires a frozen traincal-fitted configuration")
    if os.environ.get("FF3D_OUTPUT_SET") == "val" and args.stage == "cache" and config is None:
        raise RuntimeError("Val proposal inference requires frozen traincal wording; do not compare prompts on val")
    if args.stage == "cache":
        cache(args, clips, config)
    elif args.stage == "fit":
        fit(args, clips)
    elif args.stage == "masks":
        masks(args, clips, config)
    else:
        report(args, clips)


if __name__ == "__main__":
    main()
