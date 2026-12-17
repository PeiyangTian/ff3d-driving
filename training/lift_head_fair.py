"""Cached-output, CPU-only F1/F2/E comparison. This driver never pulls Git."""

import argparse
import os
import json
import pickle
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from lift_head_workflow import Workflow, cpu_slot

P = Path(os.environ.get("FF3D_PROJECT_ROOT", "/mnt/workspace/users/tianjun/research/cs543"))
W = Path(os.environ.get("FF3D_CODE_ROOT", str(Path(__file__).resolve().parents[1])))
R = P / "runs/s10/budget_6"
O = P / "root/outputs"
D = W / "docs/results/s10/budget"
SCORER = Path(os.environ.get("FF3D_SCORER_ROOT", str(P / "runs/s4/scorer-2bd648b552adfcbc09496bae21a02adee8c68a72")))
sys.path[:0] = [str(SCORER / part) for part in ("eval", "datasets")] + [
    str(W / "geometry")
]
import localization as frozen_localization
import nuscenes_io as io
from metrics import THRESHOLDS, average_precision, match
from s2_stats import SceneBootstrap, cell, interval

io.CACHE = str(P / "runs/s10/s4_gt_cache_2bd648b552ad")
CLASSES = ("car", "pedestrian")
METHODS = ("pgd_R1", "pgd_R2", "fcos3d_R1", "fcos3d_R2", "head150", "head700", "offset")
DETECTORS = ("pgd", "fcos3d", "pipeline")
BINS = (
    ("all", 0, np.inf),
    ("0-10", 0, 10),
    ("10-20", 10, 20),
    ("20-30", 20, 30),
    ("30-40", 30, 40),
    ("40+", 40, np.inf),
)
STAGE = "setup"


class NoPullWorkflow(Workflow):
    def sync(self):
        return None

    def status(self, message):
        print(message, flush=True)


def clean(value):
    if isinstance(value, dict):
        return {str(k): clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, np.ndarray)):
        return [clean(v) for v in value]
    if isinstance(value, np.generic):
        return clean(value.item())
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(clean(value), separators=(",", ":")) + "\n")
    temp.replace(path)


def clips():
    return json.loads((P / "runs/s4/val-clips.json").read_text())


def base():
    parts = []
    folder = O / "s10_p1_unidepth_v2_val/features/oracle_gt/unidepth_v2__native"
    for path in sorted(folder.glob("shard*.npz")):
        with np.load(path) as a:
            parts.append(
                {
                    k: a[k]
                    for k in (
                        "clip",
                        "ann_token",
                        "scene",
                        "label",
                        "range",
                        "true_xy",
                        "track_id",
                    )
                }
            )
    data = {k: np.concatenate([a[k] for a in parts]) for k in parts[0]}
    assert len(data["clip"]) == 7910
    return data


def load_objects(path):
    return json.loads(path.read_text())["objects"]


def project_point(point, frame):
    t = np.asarray(frame["T_ego_sensor"])
    camera = (np.asarray(point) - t[:3, 3]) @ t[:3, :3]
    if camera[2] <= 0 or not np.isfinite(camera).all():
        return None
    pixel = np.asarray(frame["K"]) @ camera
    return pixel[:2] / pixel[2]


def projected_box(obj, frame):
    if "size" not in obj or "yaw" not in obj:
        return None
    width, length, height = np.asarray(obj["size"], float)
    signs = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)])
    corners = signs * np.array([length, width, height]) / 2
    angle = float(obj["yaw"])
    rotation = np.array(
        [
            [np.cos(angle), -np.sin(angle), 0],
            [np.sin(angle), np.cos(angle), 0],
            [0, 0, 1],
        ]
    )
    ego = corners @ rotation.T + np.asarray(obj["center"])
    t = np.asarray(frame["T_ego_sensor"])
    camera = (ego - t[:3, 3]) @ t[:3, :3]
    near = 0.1
    visible = [point for point in camera if point[2] >= near]
    for i in range(8):
        for bit in (1, 2, 4):
            j = i ^ bit
            if j <= i:
                continue
            a, b = camera[i], camera[j]
            if (a[2] >= near) != (b[2] >= near):
                visible.append(a + (b - a) * ((near - a[2]) / (b[2] - a[2])))
    if not visible:
        return None
    points = np.asarray(visible) @ np.asarray(frame["K"]).T
    points = points[:, :2] / points[:, 2:3]
    width, height = frame["size"]
    box = np.array(
        [points[:, 0].min(), points[:, 1].min(), points[:, 0].max(), points[:, 1].max()]
    )
    box[[0, 2]] = np.clip(box[[0, 2]], 0, width)
    box[[1, 3]] = np.clip(box[[1, 3]], 0, height)
    return box if box[2] > box[0] and box[3] > box[1] else None


def iou(a, b):
    if a is None or b is None:
        return 0.0
    lo, hi = np.maximum(a[:2], b[:2]), np.minimum(a[2:], b[2:])
    intersection = float(np.prod(np.maximum(hi - lo, 0)))
    union = float(np.prod(a[2:] - a[:2]) + np.prod(b[2:] - b[:2]) - intersection)
    return intersection / union if union > 0 else 0.0


def associate(shard):
    path = R / f"associated_{shard}.npz"
    if path.exists():
        return
    data = base()
    indices, errors = [], []
    for clip in clips()[shard::4]:
        selected = np.flatnonzero(data["clip"] == clip["clip_id"])
        if not len(selected):
            continue
        name = clip["clip_id"] + ".json"
        frame = io.frame(clip["sample_data_tokens"][clip["ref_index"]])
        raw = {
            m: load_objects(O / f"val/lifted/det3d/{m}/native" / name)
            for m in ("pgd", "fcos3d")
        }
        projected = {
            m: [
                (project_point(o["center"], frame), projected_box(o, frame))
                for o in objects
            ]
            for m, objects in raw.items()
        }
        old = load_objects(
            O / "s10_p1_unidepth_v2_val/lifted/oracle_gt/unidepth_v2/native+head" / name
        )
        large = load_objects(
            O
            / "s10_curve_unidepth_n700_val/lifted/oracle_gt/unidepth_v2/native+head"
            / name
        )
        old = {o.get("gt_ann_token"): o for o in old}
        large = {o.get("gt_ann_token"): o for o in large}
        with np.load(O / f"val/masks/oracle_gt/{clip['clip_id']}.npz") as archive:
            masks = archive["masks"][clip["ref_index"]]
            tracks = {int(v): j for j, v in enumerate(archive["track_ids"])}
            for index in selected:
                result = np.full(len(METHODS), np.inf)
                mask = masks[tracks[int(data["track_id"][index])]]
                vv, uu = np.nonzero(mask)
                bbox = (
                    np.array([uu.min(), vv.min(), uu.max() + 1, vv.max() + 1])
                    if len(uu)
                    else None
                )
                truth, label = data["true_xy"][index], data["label"][index]
                for mi, method in enumerate(("pgd", "fcos3d")):
                    best1, best2 = None, None
                    for j, obj in enumerate(raw[method]):
                        if obj["label"] != label:
                            continue
                        score = float(obj["score"])
                        pixel, box = projected[method][j]
                        if pixel is not None:
                            u, v = np.floor(pixel).astype(int)
                            if (
                                0 <= u < mask.shape[1]
                                and 0 <= v < mask.shape[0]
                                and mask[v, u]
                            ):
                                if best1 is None or score > best1[0]:
                                    best1 = (score, j)
                        overlap = iou(box, bbox)
                        if overlap >= 0.3:
                            candidate = (overlap, score, -j)
                            if best2 is None or candidate > best2:
                                best2 = candidate
                    for column, candidate in ((2 * mi, best1), (2 * mi + 1, best2)):
                        if candidate is not None:
                            j = candidate[1] if column % 2 == 0 else -candidate[2]
                            result[column] = np.linalg.norm(
                                np.asarray(raw[method][j]["center"])[:2] - truth
                            )
                token = data["ann_token"][index]
                for col, objects, key in (
                    (4, old, "center_head"),
                    (5, large, "center_head"),
                    (6, old, "center_prior"),
                ):
                    obj = objects.get(token)
                    if obj is not None and key in obj:
                        error = np.linalg.norm(np.asarray(obj[key])[:2] - truth)
                        if np.isfinite(error):
                            result[col] = error
                indices.append(index)
                errors.append(result)
    temp = path.with_suffix(".tmp.npz")
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(temp, indices=np.array(indices, int), errors=np.asarray(errors))
    temp.replace(path)


def cache_detections():
    path = R / "detections.pkl"
    if path.exists():
        return
    scene_order = sorted({c["scene"] for c in clips()})
    scene_index = {scene: i for i, scene in enumerate(scene_order)}
    gt = {label: np.zeros(len(scene_order), int) for label in CLASSES}
    datasets = {m: [] for m in DETECTORS}
    rankable = {m: True for m in DETECTORS}
    for clip in clips():
        context = frozen_localization.context(clip)
        targets = [
            dict(xy=g["center"][:2], label=g["label"]) for g in context["scored"]
        ]
        ignored = [
            dict(xy=g["center"][:2], label=g["label"]) for g in context["ignore"]
        ]
        si = scene_index[clip["scene"]]
        for label in CLASSES:
            gt[label][si] += sum(g["label"] == label for g in targets)
        name = clip["clip_id"] + ".json"
        objects = {
            m: load_objects(O / f"val/lifted/det3d/{m}/native" / name)
            for m in ("pgd", "fcos3d")
        }
        objects["pipeline"] = load_objects(
            O
            / "s10_s3_unidepth_v2_val/lifted/gdino2_sam2/unidepth_v2/native+head_detector"
            / name
        )
        prompt_scores = {}
        mask_path = (
            O / f"s10_s3_unidepth_v2_val/masks/gdino2_sam2/{clip['clip_id']}.npz"
        )
        if mask_path.exists():
            with np.load(mask_path) as archive:
                if "scores" in archive.files:
                    prompt_scores = {
                        int(t): float(s)
                        for t, s in zip(
                            archive["track_ids"], archive["scores"][clip["ref_index"]]
                        )
                    }
        for method, current in objects.items():
            predictions = []
            key = "center_head" if method == "pipeline" else "center_prior"
            for obj in current:
                label = obj["label"]
                if label not in frozen_localization.EVAL_RANGE or key not in obj:
                    continue
                point = np.asarray(obj[key])[:2]
                if (
                    not np.isfinite(point).all()
                    or np.hypot(*point) > frozen_localization.EVAL_RANGE[label]
                ):
                    continue
                score = (
                    prompt_scores.get(int(obj["track_id"]), obj.get("score"))
                    if method == "pipeline"
                    else obj.get("score")
                )
                if score is None or not np.isfinite(score):
                    rankable[method] = False
                    score = 1.0
                predictions.append(dict(xy=point, label=label, score=float(score)))
            datasets[method].append(
                dict(preds=predictions, gts=targets, ignore=ignored, scene=si)
            )
    assert gt["car"].sum() == 5767 and gt["pedestrian"].sum() == 2143
    packed = {"scenes": scene_order, "gt": gt, "rankable": rankable, "methods": {}}
    for method, data in datasets.items():
        if not rankable[method]:
            for clip in data:
                for prediction in clip["preds"]:
                    prediction["score"] = 1.0
        packed["methods"][method] = {}
        for tau in THRESHOLDS:
            matched = match(data, tau)
            for label in CLASSES:
                records = [
                    (p["score"], status == "tp", status == "ignored", clip["scene"])
                    for clip, result in zip(data, matched)
                    for p, status in zip(clip["preds"], result["status"])
                    if p["label"] == label
                ]
                array = np.asarray(records, float).reshape(-1, 4)
                packed["methods"][method][label, tau] = array
    temp = path.with_suffix(".tmp")
    temp.write_bytes(pickle.dumps(packed))
    temp.replace(path)


def ordered(array):
    return array[np.argsort(-array[:, 0], kind="stable")]


def ap(array, n_gt):
    kept = array[array[:, 2] == 0]
    return average_precision(kept[:, 0], kept[:, 1], int(n_gt))


def bootstrap_detection(method, label):
    destination = R / f"bootstrap_{method}_{label}.json"
    if destination.exists():
        return
    data = pickle.loads((R / "detections.pkl").read_bytes())
    array = data["methods"][method][label, 2.0]
    pipeline = data["methods"]["pipeline"][label, 2.0]
    groups = [np.flatnonzero(array[:, 3] == i) for i in range(len(data["scenes"]))]
    pipeline_counts = np.bincount(pipeline[:, 3].astype(int), minlength=len(groups))
    draws = np.random.default_rng(0).integers(0, len(groups), size=(1000, len(groups)))
    aps, recalls = [], []
    for draw in draws:
        denominator = int(data["gt"][label][draw].sum())
        indices = np.concatenate([groups[i] for i in draw])
        selected = ordered(array[indices])
        count = int(pipeline_counts[draw].sum())
        recalls.append(
            float(selected[:count, 1].sum() / denominator) if denominator else np.nan
        )
        if data["rankable"][method]:
            aps.append(ap(selected, denominator))
    point = ordered(array)
    count = len(pipeline)
    n_gt = int(data["gt"][label].sum())

    def ci(value, samples):
        a = np.asarray(samples)
        a = a[np.isfinite(a)]
        low, high = np.percentile(a, [2.5, 97.5]) if len(a) else (np.nan, np.nan)
        return dict(value=float(value), low=float(low), high=float(high))

    put(
        destination,
        {
            "AP2": ci(ap(point, n_gt), aps) if aps else None,
            "matched_recall": ci(point[:count, 1].sum() / n_gt, recalls),
            "budget": count,
            "retained": min(count, len(point)),
        },
    )


def md_table(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + [
        "| " + " | ".join(map(str, row)) + " |" for row in rows
    ]


def report():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    data = base()
    scenes = sorted({c["scene"] for c in clips()})
    boot = SceneBootstrap(scenes, 1000, seed=0)
    errors = np.full((len(data["clip"]), len(METHODS)), np.inf)
    for shard in range(4):
        with np.load(R / f"associated_{shard}.npz") as archive:
            errors[archive["indices"]] = archive["errors"]

    def mean_ci(values, scene, bootstrap=boot):
        return interval(
            *bootstrap.samples(np.asarray(values, float), list(scene), "mean")
        )

    def median_ci(values, scene):
        finite = np.isfinite(values)
        return (
            interval(*boot.samples(values[finite], scene[finite]))
            if finite.any()
            else None
        )

    def metric(e, scene):
        return {
            **{f"R@{tau:g}": mean_ci(e < tau, scene) for tau in THRESHOLDS},
            "median": median_ci(e, scene),
            "missing": mean_ci(~np.isfinite(e), scene),
        }

    f1_rows, pair_rows, summary, numerical = (
        [],
        [],
        [],
        {"F1": [], "paired": [], "F2": []},
    )
    for title, lo, hi in BINS:
        for label in CLASSES:
            select = (
                (data["label"] == label) & (data["range"] >= lo) & (data["range"] < hi)
            )
            if not select.any():
                continue
            ss = data["scene"][select]
            stats = {m: metric(errors[select, j], ss) for j, m in enumerate(METHODS)}
            for j, method in enumerate(METHODS[:6]):
                e = errors[select, j]
                values = stats[method]
                f1_rows.append(
                    [
                        title,
                        label,
                        method,
                        int(select.sum()),
                        *[cell(values[f"R@{tau:g}"], True) for tau in THRESHOLDS],
                        cell(values["median"]) if values["median"] else "--",
                        cell(values["missing"], True),
                    ]
                )
                numerical["F1"].append(
                    dict(
                        range=title,
                        label=label,
                        method=method,
                        n=int(select.sum()),
                        metrics=values,
                    )
                )
                if j >= 4:
                    continue
                if title == "all" and method.endswith("R1"):
                    summary.append(
                        [
                            method.split("_")[0],
                            label,
                            int(select.sum()),
                            cell(values["R@2"], True),
                            cell(stats["head150"]["R@2"], True),
                            cell(stats["head700"]["R@2"], True),
                            cell(values["missing"], True),
                        ]
                    )
                for head, index in (("head150", 4), ("head700", 5)):
                    other = errors[select, index]
                    recalls = [
                        mean_ci(100 * ((e < tau).astype(float) - (other < tau)), ss)
                        for tau in THRESHOLDS
                    ]
                    common = np.isfinite(e) & np.isfinite(other)
                    median = None
                    if common.any():
                        a = boot.samples(e[common], ss[common])
                        b = boot.samples(other[common], ss[common])
                        median = interval(a[0] - b[0], a[1] - b[1])
                    missing = mean_ci(
                        100 * ((~np.isfinite(e)).astype(float) - ~np.isfinite(other)),
                        ss,
                    )
                    a, b = e < 2, other < 2
                    counts = [
                        int((a & b).sum()),
                        int((a & ~b).sum()),
                        int((~a & b).sum()),
                        int((~a & ~b).sum()),
                    ]
                    pair_rows.append(
                        [
                            title,
                            label,
                            method,
                            head,
                            int(select.sum()),
                            *[cell(v, signed=True) for v in recalls],
                            int(common.sum()),
                            cell(median, signed=True) if median else "--",
                            cell(missing, signed=True),
                            *counts,
                        ]
                    )
                    numerical["paired"].append(
                        dict(
                            range=title,
                            label=label,
                            method=method,
                            head=head,
                            n=int(select.sum()),
                            recall_points=recalls,
                            median_m=median,
                            n_error_pairs=int(common.sum()),
                            counts=counts,
                        )
                    )

    packed = pickle.loads((R / "detections.pkl").read_bytes())
    curves, operating, detailed = {}, [], []
    colors = {"pgd": "#1f77b4", "fcos3d": "#ff7f0e", "pipeline": "#2ca02c"}
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.3), sharex=True, sharey=True)
    for axis, label in zip(axes, CLASSES):
        curves[label] = {}
        for method in DETECTORS:
            a = ordered(packed["methods"][method][label, 2.0])
            kept = a[a[:, 2] == 0]
            n_gt = int(packed["gt"][label].sum())
            tp = float(kept[:, 1].sum())
            precision = tp / len(kept) if len(kept) else 0.0
            recall = tp / n_gt
            ci = json.loads((R / f"bootstrap_{method}_{label}.json").read_text())
            aps = {
                str(t): ap(packed["methods"][method][label, t], n_gt)
                if packed["rankable"][method]
                else None
                for t in THRESHOLDS
            }
            if len(kept) and packed["rankable"][method]:
                total = np.cumsum(kept[:, 1])
                pp = total / np.arange(1, len(kept) + 1)
                rr = total / n_gt
                ends = np.r_[np.flatnonzero(np.diff(kept[:, 0]) != 0), len(kept) - 1]
                pp, rr, thresholds = pp[ends], rr[ends], kept[ends, 0]
                at_precision = [
                    float(rr[pp >= p].max()) if (pp >= p).any() else 0.0
                    for p in (0.3, 0.5, 0.7)
                ]
                axis.plot(
                    np.r_[0, rr], np.r_[1, pp], label=method, color=colors[method]
                )
            else:
                pp = rr = thresholds = np.array([])
                at_precision = [None] * 3
            axis.scatter(
                [recall],
                [precision],
                s=24,
                color=colors[method],
                label=method + " (no stored score)"
                if not packed["rankable"][method]
                else None,
            )
            curves[label][method] = dict(
                recall=rr,
                precision=pp,
                score_threshold=thresholds,
                default=dict(
                    precision=precision,
                    recall=recall,
                    n_candidates=len(a),
                    n_scored=len(kept),
                    ignored=int(a[:, 2].sum()),
                ),
                confidence_available=packed["rankable"][method],
                ap=aps,
                ap2_ci=ci["AP2"],
                matched_count=ci,
            )
            operating.append(
                [
                    method,
                    label,
                    n_gt,
                    cell(ci["AP2"], True) if ci["AP2"] else "unavailable",
                    ci["budget"],
                    cell(ci["matched_recall"], True),
                    ci["retained"],
                    f"{precision:.1%}",
                    f"{recall:.1%}",
                    len(kept),
                ]
            )
            detailed.append(
                [
                    method,
                    label,
                    *[
                        f"{aps[str(t)]:.1%}" if aps[str(t)] is not None else "--"
                        for t in THRESHOLDS
                    ],
                    *[f"{v:.1%}" if v is not None else "--" for v in at_precision],
                    len(a),
                    int(a[:, 2].sum()),
                ]
            )
            numerical["F2"].append(
                dict(
                    method=method,
                    label=label,
                    n_gt=n_gt,
                    ap=aps,
                    recall_at_precision=at_precision,
                    AP2_interval=ci["AP2"],
                    matched_count=ci,
                    default_precision=precision,
                    default_recall=recall,
                    n_candidates=len(a),
                    n_scored=len(kept),
                    ignored=int(a[:, 2].sum()),
                )
            )
        axis.set(title=label, xlabel="Recall @2m", xlim=(0, 1), ylim=(0, 1))
        axis.grid(alpha=0.2)
        axis.legend()
    axes[0].set_ylabel("Precision @2m")
    fig.suptitle(
        "Cached-score PR curves: S4 range and ignore rules; dots = defaults",
        fontsize=10,
    )
    fig.tight_layout()
    D.mkdir(parents=True, exist_ok=True)
    fig.savefig(D / "F_precision_recall.pdf")
    plt.close(fig)
    put(D / "F_precision_recall.json", curves)
    md = [
        "# Fair detector comparison: fixed identities and detection PR",
        "",
        (
            "Full val: 2,887 clips/150 scenes, car N=5,767/pedestrian N=2,143. Fixed rules, no val tuning. "
            "F1 uses oracle masks and fixed GT identities; errors are unbounded and missing estimates are misses. "
            "F2 uses frozen S4 greedy matching/range/ignore rules. Pipeline=native UniDepth with the traincal "
            "detector-mask-trained head on final S3 masks. 95% scene intervals: 1,000 draws, seed0."
        ),
        "",
        "## F1 R1 overall at2m",
        "",
    ]
    md += md_table(
        [
            "detector",
            "class",
            "N GT",
            "R1 R@2 [95%]",
            "head150 R@2 [95%]",
            "head700 R@2 [95%]",
            "no association [95%]",
        ],
        summary,
    )
    md += [
        "",
        "## F2 AP2 and prediction-budget-matched recall",
        "",
        "K is the pipeline's range-eligible candidate count per class, before GT-dependent ignoring. Each detector keeps its globally highest-scoring K outputs across val, not K per image. Bootstrap budgets are recomputed in each paired scene draw.",
        "",
    ]
    md += md_table(
        [
            "method",
            "class",
            "N GT",
            "AP2 [95%]",
            "K candidates",
            "matched-count recall [95%]",
            "N kept",
            "default P",
            "default R",
            "default N scored",
        ],
        operating,
    )
    md += [
        "",
        "[PR figure](F_precision_recall.pdf), [plot data](F_precision_recall.json).",
        "",
        (
            "AP is S4/nuScenes AP:101 recall samples, minimum recall/precision0.1. Curves are confidence-threshold "
            "prefixes of cached default outputs, truncated at those defaults; PGD/FCOS3D default thresholds remain "
            "0.01/0.05, with the cached200/image cap. R at precision is maximum recall at a stored-score threshold "
            "meeting the requested precision. Ignored predictions are omitted from precision/AP. Candidates and "
            "default scored counts are both reported. Pipeline scores are the stored S3 prompting-box confidence "
            "(the frozen producer writes box_scores to masks.scores), not SAM mask quality. If absent, pipeline AP/PR "
            "is unavailable and only its original-order single operating point is reported."
        ),
        "",
        "## F2 AP and recall at precision",
        "",
    ]
    md += md_table(
        [
            "method",
            "class",
            "AP0.5",
            "AP1",
            "AP2",
            "AP4",
            "R at P0.3",
            "R at P0.5",
            "R at P0.7",
            "N candidates",
            "ignored@2",
        ],
        detailed,
    )
    md += [
        "",
        "## F1 by class and range",
        "",
        (
            "R1 selects the highest-score same-class cached prediction whose calibrated 3D centre projects inside "
            "the oracle mask (floor pixel membership). R2 selects maximum projected-box/mask-bbox IoU>=0.3; ties "
            "use score then original cache order. Exported gravity-centred boxes use ego yaw and [width,length,height]; "
            "projection clips edges at camera z0.1m and the image boundary. Each GT selects independently; outputs "
            "are not globally consumed. No prediction range filter is applied in F1. Both heads and the fixed offset "
            "are read from their cached oracle-identity estimates. F1 medians include every finite estimate, including "
            "errors>4m. Association/matching never uses the true 3D localization error."
        ),
        "",
    ]
    md += md_table(
        [
            "range",
            "class",
            "method",
            "N GT",
            "R0.5 [95%]",
            "R1 [95%]",
            "R2 [95%]",
            "R4 [95%]",
            "finite median m [95%]",
            "no estimate [95%]",
        ],
        f1_rows,
    )
    md += [
        "",
        "## F1 paired detector minus head; two-by-two counts@2m",
        "",
        "Median differences use common finite observations. Recall/missing differences retain all GT; values are percentage points. Counts are exact population counts.",
        "",
    ]
    md += md_table(
        [
            "range",
            "class",
            "detector/rule",
            "head",
            "N GT",
            "dR0.5",
            "dR1",
            "dR2",
            "dR4",
            "N error pairs",
            "dmedian m",
            "dmissing pp",
            "both hit",
            "detector only",
            "head only",
            "neither",
        ],
        pair_rows,
    )
    (D / "F_fair_detector.md").write_text("\n".join(md) + "\n")
    put(D / "F_fair_detector.json", numerical)
    exclusion_rows, exclusion_json = [], []
    excluded = {"scene-0103", "scene-0553", "scene-0916"}
    for cohort in ("all val", "without development mini scenes"):
        eligible = (
            np.ones(len(errors), bool)
            if cohort == "all val"
            else ~np.isin(data["scene"], list(excluded))
        )
        order = (
            scenes if cohort == "all val" else [s for s in scenes if s not in excluded]
        )
        eb = SceneBootstrap(order, 1000, seed=0)
        for label in CLASSES:
            select = eligible & (data["label"] == label)
            for method, column in (
                ("fixed offset", 6),
                ("head150", 4),
                ("head700", 5),
                ("PGD R1", 0),
            ):
                ci = mean_ci(errors[select, column] < 2, data["scene"][select], eb)
                exclusion_rows.append(
                    [cohort, label, method, int(select.sum()), cell(ci, True)]
                )
                exclusion_json.append(
                    dict(
                        cohort=cohort,
                        label=label,
                        method=method,
                        n=int(select.sum()),
                        recall2=ci,
                    )
                )
    emd = [
        "# Development-mini scene exclusion",
        "",
        "Fixed identities, missing counts as a miss; no selection on val. Exclude only scene-0103/0553/0916 from val. 1,000 whole-scene draws,seed0, within each cohort;95% intervals.",
        "",
    ]
    emd += md_table(["cohort", "class", "method", "N GT", "R@2 [95%]"], exclusion_rows)
    (D / "E_mini_exclusion.md").write_text("\n".join(emd) + "\n")
    put(D / "E_mini_exclusion.json", exclusion_json)


def main():
    global STAGE
    flow = NoPullWorkflow(P, "budget_6")
    env = flow.env("s10_fair_cached", P / "runs/s4/val-clips.json")
    STAGE = "associate"
    jobs = [
        (
            [flow.python, "training/lift_head_fair.py", "--associate", str(i)],
            dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
        )
        for i in range(4)
    ]
    flow.command(STAGE, [], env, parallel=jobs)
    STAGE = "detections"
    flow.command(
        STAGE, [flow.python, "training/lift_head_fair.py", "--cache-detections"], env
    )
    work = [(method, label) for method in DETECTORS for label in CLASSES]
    for start in range(0, len(work), 4):
        STAGE = f"bootstrap_{start}"
        jobs = [
            (
                [
                    flow.python,
                    "training/lift_head_fair.py",
                    "--bootstrap",
                    method,
                    "--label",
                    label,
                ],
                dict(
                    env,
                    OMP_NUM_THREADS="1",
                    OPENBLAS_NUM_THREADS="1",
                    MKL_NUM_THREADS="1",
                ),
            )
            for method, label in work[start : start + 4]
        ]
        flow.command(STAGE, [], env, parallel=jobs)
    STAGE = "report"
    with cpu_slot(P):
        report()
    with (W / "docs/results/s10/README.md").open("a") as stream:
        stream.write(
            "\n[Fair fixed-identity/detection comparison](budget/F_fair_detector.md); [development-mini exclusion](budget/E_mini_exclusion.md).\n"
        )
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(
            f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished F1/F2/E cached CPU-only fair-detector comparison; F_fair_detector.md and E_mini_exclusion.md.\n"
        )
    previous = P / "runs/s10/FAILED_6"
    if previous.exists():
        previous.replace(P / "runs/s10/FAILED_6_RESOLVED")
    put(
        P / "gates/s10_done_6",
        {
            "table": str(D / "F_fair_detector.md"),
            "exclusion": str(D / "E_mini_exclusion.md"),
            "finished": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        },
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--associate", type=int)
    parser.add_argument("--cache-detections", action="store_true")
    parser.add_argument("--bootstrap", choices=DETECTORS)
    parser.add_argument("--label", choices=CLASSES)
    args = parser.parse_args()
    if args.associate is not None:
        associate(args.associate)
    elif args.cache_detections:
        cache_detections()
    elif args.bootstrap:
        bootstrap_detection(args.bootstrap, args.label)
    else:
        try:
            main()
        except Exception as error:
            path = P / "runs/s10/budget_6_attempts.json"
            attempts = json.loads(path.read_text()) if path.exists() else {}
            attempts[STAGE] = attempts.get(STAGE, 0) + 1
            put(path, attempts)
            put(
                P / "runs/s10/FAILED_6",
                {
                    "step": STAGE,
                    "attempt": attempts[STAGE],
                    "error": str(error),
                    "traceback": traceback.format_exc(),
                },
            )
            raise
