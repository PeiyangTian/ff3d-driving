"""Unattended cached CPU confidence ranking; no Git pulls inside this driver."""

import argparse
import os
import json
import pickle
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from lift_head_fair import (
    CLASSES,
    NoPullWorkflow,
    ap,
    frozen_localization,
    io,
    iou,
    match,
    ordered,
)
from lift_head_workflow import cpu_slot

P = Path(os.environ.get("FF3D_PROJECT_ROOT", "/mnt/workspace/users/tianjun/research/cs543"))
W = Path(os.environ.get("FF3D_CODE_ROOT", str(Path(__file__).resolve().parents[1])))
O = P / "root/outputs"
R = P / "runs/s10/budget_7"
D = W / "docs/results/s10/budget"
SOURCE = "gdino2_sam2"
RUN = "unidepth_v2/native"
VARIANTS = ("box", "probability", "product")
RADII = (0, 1, 2)
STAGE = "setup"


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


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_bytes(pickle.dumps(value))
    temp.replace(path)


def read(path):
    return pickle.loads(path.read_bytes())


def discover():
    path = R / "inputs.json"
    if path.exists():
        return json.loads(path.read_text())
    calibration = json.loads((P / "runs/s1/lists/traincal.json").read_text())
    mask_map = {}
    roots = [O / f"traincal/masks/{SOURCE}"]
    roots += [
        root
        for root in sorted(O.glob(f"*/masks/{SOURCE}"))
        if "train" in root.parts[-3]
        and not any(x in root.parts[-3] for x in ("probe", "smoke", "mini"))
    ]
    seen = set()
    for root in roots:
        actual = root.resolve()
        if actual in seen or not actual.is_dir():
            continue
        seen.add(actual)
        for file in actual.glob("*.npz"):
            mask_map.setdefault(file.stem, str(file))
    assert all(c["clip_id"] in mask_map for c in calibration)
    result = {
        "budgets": [150],
        "lists": {"150": calibration},
        "feature_sets": {"150": "s10_s3_unidepth_v2_traincal"},
        "mask_map": mask_map,
    }
    extended = P / "runs/s10/extended/train700_all.json"
    if extended.exists():
        full = json.loads(extended.read_text())
        if len({c["scene"] for c in full}) == 700 and all(
            c["clip_id"] in mask_map for c in full
        ):
            result["budgets"].append(700)
            result["lists"]["700"] = full
            result["feature_sets"]["700"] = "s10_conf_train700"
    result["largest"] = max(result["budgets"])
    put(path, result)
    return result


def prepare_700(flow, manifest):
    if 700 not in manifest["budgets"]:
        return
    clips = manifest["lists"]["700"]
    list_path = R / "train700.json"
    put(list_path, clips)
    output = O / "s10_conf_train700"
    roots = [O / "traincal/recon/unidepth_v2", O / "s10_extra_train/recon/unidepth_v2"]
    roots += sorted(O.glob("*/recon/unidepth_v2"))
    depths, seen = {}, set()
    for root in roots:
        actual = root.resolve()
        if actual in seen or not actual.is_dir():
            continue
        seen.add(actual)
        for file in actual.glob("*.npz"):
            depths.setdefault(file.stem, file)
    for clip in clips:
        name = clip["clip_id"]
        flow.link(
            Path(manifest["mask_map"][name]), output / f"masks/{SOURCE}/{name}.npz"
        )
        flow.link(depths[name], output / f"recon/unidepth_v2/{name}.npz")
    env = flow.env("s10_conf_train700", list_path)
    jobs = [
        (
            [flow.python, "geometry/lift.py", "unidepth_v2", "native", SOURCE],
            dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
        )
        for i in range(4)
    ]
    flow.command("train700_lift", [], env, parallel=jobs)
    jobs = [
        (
            [
                flow.python,
                "training/lift_head_features.py",
                RUN,
                "--src",
                "s10_conf_train700",
                "--mask-source",
                SOURCE,
                "--inference-only",
            ],
            dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
        )
        for i in range(4)
    ]
    flow.command("train700_features", [], env, parallel=jobs)


def model_head():

    return read(
        O / f"s10_s3_unidepth_v2_traincal/heads/{SOURCE}/unidepth_v2__native/heads.pkl"
    )["heads"]["center_head"]


def mask_bbox(row, names, K, width, height):
    def angle(name, focal, principal, adjustment):
        return int(
            np.rint(np.tan(row[names.index(name)]) * focal + principal + adjustment)
        )

    left = np.clip(angle("ang_left", K[0, 0], K[0, 2], 0.5), 0, width - 1)
    right = np.clip(angle("ang_right", K[0, 0], K[0, 2], -0.5), left, width - 1) + 1
    top = np.clip(angle("elev_top", K[1, 1], K[1, 2], 0.5), 0, height - 1)
    bottom = np.clip(angle("elev_bottom", K[1, 1], K[1, 2], -0.5), top, height - 1) + 1
    return np.array([left, top, right, bottom], float)


def prepare(which):
    from lift_head_apply import predict
    from lift_head_features import load

    destination = R / f"data_{which}.pkl"
    if destination.exists():
        return
    manifest = json.loads((R / "inputs.json").read_text())
    validation = which == "val"
    selected = (
        json.loads((P / "runs/s4/val-clips.json").read_text())
        if validation
        else manifest["lists"][which]
    )
    if not validation:
        from nuscenes.utils.splits import train

        assert {c["scene"] for c in selected} <= set(train)
    dataset = (
        "s10_s3_unidepth_v2_val" if validation else manifest["feature_sets"][which]
    )
    data = load(RUN, SOURCE, out=str(O / dataset))
    head = model_head()
    cols = ["ego_speed_can" if name == "ego_speed" else name for name in head.cols]
    names = list(data["names"])
    primary = [names.index(name) for name in cols]
    prediction = None
    if not validation:
        xz = predict(head, data, "lidar_free")
        prediction = np.einsum("nij,nj->ni", data["bev_basis"], xz) + data["bev_offset"]
    lookup = {
        (str(c), int(t)): i
        for i, (c, t) in enumerate(zip(data["clip"], data["track_id"]))
    }
    scene_order = sorted({c["scene"] for c in selected})
    scene_index = {s: i for i, s in enumerate(scene_order)}
    io.CACHE = (
        str(P / "runs/s10/s4_gt_cache_2bd648b552ad")
        if validation
        else str(R / "training_gt_cache")
    )
    Path(io.CACHE).mkdir(parents=True, exist_ok=True)
    gt = {label: np.zeros(len(scene_order), int) for label in CLASSES}
    features, points, labels, scores, row_scenes, records = [], [], [], [], [], []
    for clip in selected:
        frame = io.frame(clip["sample_data_tokens"][clip["ref_index"]])
        width, height = frame["size"]
        context = frozen_localization.context(clip)
        si = scene_index[clip["scene"]]
        targets = [
            dict(xy=g["center"][:2], label=g["label"]) for g in context["scored"]
        ]
        ignored = [
            dict(xy=g["center"][:2], label=g["label"]) for g in context["ignore"]
        ]
        for label in CLASSES:
            gt[label][si] += sum(g["label"] == label for g in targets)
        mask_path = (
            O / f"s10_s3_unidepth_v2_val/masks/{SOURCE}/{clip['clip_id']}.npz"
            if validation
            else Path(manifest["mask_map"][clip["clip_id"]])
        )
        with np.load(mask_path) as archive:
            tracks = archive["track_ids"]
            track_map = {int(t): j for j, t in enumerate(tracks)}
            raw_scores = archive["scores"]
            raw_scores = (
                raw_scores[clip["ref_index"]] if raw_scores.ndim == 2 else raw_scores
            )
            boxes = archive["boxes"] if "boxes" in archive.files else None
            if boxes is not None and boxes.ndim == 3:
                boxes = boxes[clip["ref_index"]]
            count = len(tracks)
        if validation:
            path = (
                O
                / f"s10_s3_unidepth_v2_val/lifted/{SOURCE}/unidepth_v2/native+head_detector/{clip['clip_id']}.json"
            )
            candidates = [
                (int(o["track_id"]), o["label"], np.asarray(o["center_head"])[:2])
                for o in json.loads(path.read_text())["objects"]
                if o["label"] in CLASSES and "center_head" in o
            ]
        else:
            candidates = [
                (int(data["track_id"][i]), str(data["label"][i]), prediction[i])
                for i in np.flatnonzero(data["clip"] == clip["clip_id"])
                if data["label"][i] in CLASSES
            ]
        rows = []
        for track, label, point in candidates:
            if (
                not np.isfinite(point).all()
                or np.hypot(*point) > frozen_localization.EVAL_RANGE[label]
            ):
                continue
            index = lookup[(clip["clip_id"], track)]
            score = float(raw_scores[track_map[track]])
            assert np.isfinite(score)
            row = data["X"][index]
            bbox = (
                boxes[track_map[track]]
                if boxes is not None
                else mask_bbox(row, names, frame["K"], width, height)
            )
            bounds = mask_bbox(row, names, frame["K"], width, height)
            anchor = (
                data["bev_basis"][index] @ data["anchor"][index, [0, 2]]
                + data["bev_offset"][index]
            )
            correction = point - anchor
            median = np.exp(float(row[names.index("log_depth_median")]))
            spread = median * (
                np.exp(float(row[names.index("q75")]))
                - np.exp(float(row[names.index("q25")]))
            )
            extra = [
                score,
                np.linalg.norm(point),
                np.arctan2(point[1], point[0]),
                np.linalg.norm(correction),
                correction[0],
                correction[1],
                np.exp(float(row[names.index("log_area")])),
                (bbox[2] - bbox[0]) / width,
                (bbox[3] - bbox[1]) / height,
                (bbox[0] + bbox[2]) / (2 * width),
                (bbox[1] + bbox[3]) / (2 * height),
                (bounds[2] - bounds[0]) / width,
                (bounds[3] - bounds[1]) / height,
                spread,
                count,
            ]
            rows.append(len(features))
            features.append(np.r_[row[primary], extra])
            points.append(point)
            labels.append(label)
            scores.append(score)
            row_scenes.append(si)
        records.append(
            dict(rows=np.array(rows, int), gts=targets, ignore=ignored, scene=si)
        )
    X = np.asarray(features, float)
    X[~np.isfinite(X)] = np.nan
    result = dict(
        X=X,
        xy=np.asarray(points),
        label=np.asarray(labels),
        box=np.asarray(scores),
        row_scene=np.asarray(row_scenes),
        scenes=scene_order,
        gt=gt,
        clips=records,
    )
    if not validation:
        result["y"] = evaluate(result, result["box"], 0, (2.0,), want_labels=True)[
            "labels"
        ]
    else:
        assert gt["car"].sum() == 5767 and gt["pedestrian"].sum() == 2143
    dump(destination, result)


def evaluate(data, scores, radius, thresholds=(0.5, 1.0, 2.0, 4.0), want_labels=False):
    instances, row_lists = [], []
    for clip in data["clips"]:
        rows = clip["rows"]
        if radius:
            kept = []
            for row in rows[np.argsort(-scores[rows], kind="stable")]:
                if any(
                    data["label"][j] == data["label"][row]
                    and np.linalg.norm(data["xy"][j] - data["xy"][row]) < radius
                    for j in kept
                ):
                    continue
                kept.append(row)
            rows = np.array(sorted(kept), int)
        predictions = [
            dict(xy=data["xy"][row], label=data["label"][row], score=float(scores[row]))
            for row in rows
        ]
        instances.append(
            dict(preds=predictions, gts=clip["gts"], ignore=clip["ignore"])
        )
        row_lists.append(rows)
    output = dict(arrays={}, radius=radius)
    if want_labels:
        output["labels"] = np.full(len(scores), -1, int)
    for tau in thresholds:
        matched = match(instances, tau)
        packed = {label: [] for label in CLASSES}
        for ci, (clip, result, rows) in enumerate(zip(instances, matched, row_lists)):
            for prediction, status, row in zip(clip["preds"], result["status"], rows):
                packed[prediction["label"]].append(
                    (
                        prediction["score"],
                        status == "tp",
                        status == "ignored",
                        data["clips"][ci]["scene"],
                    )
                )
                if want_labels:
                    output["labels"][row] = (
                        -1 if status == "ignored" else int(status == "tp")
                    )
        for label in CLASSES:
            output["arrays"][label, tau] = np.asarray(packed[label], float).reshape(
                -1, 4
            )
    return output


def fit_probability(X, y, params):
    from sklearn.ensemble import HistGradientBoostingClassifier

    keep = np.array([len(np.unique(col[np.isfinite(col)])) > 1 for col in X.T])
    if len(np.unique(y)) < 2 or not keep.any():
        return dict(keep=keep, model=None, constant=float(np.mean(y)))
    classifier = HistGradientBoostingClassifier(
        loss="log_loss", early_stopping=False, random_state=543, **params
    )
    classifier.fit(X[:, keep], y)
    return dict(keep=keep, model=classifier, constant=None)


def probability(model, X):
    if model["model"] is None:
        return np.full(len(X), model["constant"])
    return model["model"].predict_proba(X[:, model["keep"]])[:, 1]


def fit(which):
    data = read(R / f"data_{which}.pkl")
    params = model_head().params
    order = np.random.default_rng(543).permutation(len(data["scenes"]))
    scene_fold = np.empty(len(order), int)
    scene_fold[order] = np.arange(len(order)) % 5
    folds = scene_fold[data["row_scene"]]
    oof = np.full(len(data["X"]), np.nan)
    for fold in range(5):
        train = (folds != fold) & (data["y"] >= 0)
        test = folds == fold
        if test.any():
            model = fit_probability(data["X"][train], data["y"][train], params)
            oof[test] = probability(model, data["X"][test])
    assert np.isfinite(oof).all()
    score_sets = dict(box=data["box"], probability=oof, product=data["box"] * oof)
    choices = {}
    for variant in VARIANTS:
        best = None
        for radius in RADII:
            scored = evaluate(data, score_sets[variant], radius, (2.0,))
            values = {
                label: ap(scored["arrays"][label, 2.0], int(data["gt"][label].sum()))
                for label in CLASSES
            }
            macro = float(np.mean(list(values.values())))
            if best is None or macro > best["macro_ap2"]:
                best = dict(radius=radius, macro_ap2=macro, class_ap2=values)
        choices[variant] = best
    chosen = max(VARIANTS, key=lambda variant: choices[variant]["macro_ap2"])
    valid = data["y"] >= 0
    final = fit_probability(data["X"][valid], data["y"][valid], params)
    dump(R / f"model_{which}.pkl", final)
    put(
        R / f"choice_{which}.json",
        dict(
            choices=choices,
            chosen=chosen,
            params=params,
            selected_scenes=len(data["scenes"]),
            n_fit=int(valid.sum()),
            n_tp=int((data["y"] == 1).sum()),
            n_fp=int((data["y"] == 0).sum()),
            ignored=int((data["y"] < 0).sum()),
        ),
    )
    np.savez_compressed(R / f"oof_{which}.npz", probability=oof, fold=folds)


def apply(which):
    data = read(R / "data_val.pkl")
    choice = json.loads((R / f"choice_{which}.json").read_text())
    prediction = probability(read(R / f"model_{which}.pkl"), data["X"])
    scores = dict(
        box=data["box"], probability=prediction, product=prediction * data["box"]
    )
    results = {"present": evaluate(data, data["box"], 0)}
    for variant in VARIANTS:
        radius = choice["choices"][variant]["radius"]
        results[variant] = (
            results["present"]
            if variant == "box" and radius == 0
            else evaluate(data, scores[variant], radius)
        )
    dump(R / f"evaluated_{which}.pkl", results)


def coverage(shard):
    destination = R / f"coverage_{shard}.npz"
    if destination.exists():
        return
    from lift_head_fair import clips
    from lift_head_features import load

    data = load(RUN, out=str(O / "s10_p1_unidepth_v2_val"))
    names = list(data["names"])
    indices, prompt_hits, mask_hits = [], [], []
    io.CACHE = str(P / "runs/s10/s4_gt_cache_2bd648b552ad")
    for clip in clips()[shard::4]:
        selected = np.flatnonzero(data["clip"] == clip["clip_id"])
        if not len(selected):
            continue
        frame = io.frame(clip["sample_data_tokens"][clip["ref_index"]])
        width, height = frame["size"]
        with np.load(
            O / f"s10_s3_unidepth_v2_val/masks/{SOURCE}/{clip['clip_id']}.npz"
        ) as archive:
            masks = archive["masks"][clip["ref_index"]]
            labels = archive["labels"]
            boxes = archive["boxes"]
            if boxes.ndim == 3:
                boxes = boxes[clip["ref_index"]]
            candidates = []
            for label, mask, box in zip(labels, masks, boxes):
                if label not in CLASSES:
                    continue
                v, u = np.nonzero(mask)
                if len(u):
                    candidates.append(
                        (
                            label,
                            box,
                            np.array([u.min(), v.min(), u.max() + 1, v.max() + 1]),
                        )
                    )
            for index in selected:
                target = mask_bbox(data["X"][index], names, frame["K"], width, height)
                matches = [c for c in candidates if c[0] == data["label"][index]]
                indices.append(index)
                prompt_hits.append(any(iou(c[1], target) >= 0.3 for c in matches))
                mask_hits.append(any(iou(c[2], target) >= 0.3 for c in matches))
    temp = destination.with_suffix(".tmp.npz")
    np.savez_compressed(
        temp,
        indices=np.array(indices, int),
        prompt=np.array(prompt_hits),
        mask=np.array(mask_hits),
    )
    temp.replace(destination)


def curve(array, n_gt):
    kept = ordered(array[array[:, 2] == 0])
    if not len(kept):
        return dict(recall=[], precision=[], threshold=[], at_precision=[0.0, 0.0, 0.0])
    tp = np.cumsum(kept[:, 1])
    precision = tp / np.arange(1, len(kept) + 1)
    recall = tp / n_gt
    ends = np.r_[np.flatnonzero(np.diff(kept[:, 0]) != 0), len(kept) - 1]
    precision, recall = precision[ends], recall[ends]
    return dict(
        recall=recall,
        precision=precision,
        threshold=kept[ends, 0],
        at_precision=[
            float(recall[precision >= p].max()) if (precision >= p).any() else 0.0
            for p in (0.3, 0.5, 0.7)
        ],
    )


def report():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from lift_head_features import load
    from s2_stats import SceneBootstrap, cell, interval

    inputs = json.loads((R / "inputs.json").read_text())
    data = read(R / "data_val.pkl")
    previous = read(P / "runs/s10/budget_6/detections.pkl")
    all_results, choices = {}, {}
    for budget in inputs["budgets"]:
        choice = json.loads((R / f"choice_{budget}.json").read_text())
        choices[budget] = choice
        for variant, result in read(R / f"evaluated_{budget}.pkl").items():
            all_results[f"{budget}/{variant}"] = result
    for detector in ("pgd", "fcos3d"):
        arrays = {}
        remap = np.array([data["scenes"].index(scene) for scene in previous["scenes"]])
        for key, original in previous["methods"][detector].items():
            array = original.copy()
            array[:, 3] = remap[array[:, 3].astype(int)]
            arrays[key] = array
        all_results[detector] = dict(arrays=arrays, radius=0)
    draws = np.random.default_rng(0).integers(
        0, len(data["scenes"]), size=(1000, len(data["scenes"]))
    )
    metrics, boot_values = {}, {}
    for name, result in all_results.items():
        metrics[name] = {}
        for label in CLASSES:
            n_gt = int(data["gt"][label].sum())
            array = result["arrays"][label, 2.0]
            groups = [
                np.flatnonzero(array[:, 3] == i) for i in range(len(data["scenes"]))
            ]
            values = []
            for draw in draws:
                indices = np.concatenate([groups[i] for i in draw])
                values.append(ap(array[indices], int(data["gt"][label][draw].sum())))
            values = np.asarray(values)
            boot_values[name, label] = values
            point = ap(array, n_gt)
            aps = {
                str(t): ap(result["arrays"][label, t], n_gt)
                for t in (0.5, 1.0, 2.0, 4.0)
            }
            metrics[name][label] = dict(
                ap=aps,
                AP2=interval(point, values),
                curve=curve(array, n_gt),
                n_candidates=len(array),
                radius=result["radius"],
            )
    largest = inputs["largest"]
    chosen_name = f"{largest}/{choices[largest]['chosen']}"
    present = f"{largest}/present"
    summary = []
    for label in CLASSES:
        for display, name in (
            ("present", present),
            ("chosen: " + choices[largest]["chosen"], chosen_name),
            ("PGD", "pgd"),
            ("FCOS3D", "fcos3d"),
        ):
            a = metrics[name][label]
            summary.append(
                [
                    label,
                    display,
                    a["radius"],
                    cell(a["AP2"], True),
                    f"{a['curve']['at_precision'][1]:.1%}",
                    f"{a['curve']['at_precision'][2]:.1%}",
                ]
            )
    canonical = load(RUN, out=str(O / "s10_p1_unidepth_v2_val"))
    hit_prompt = np.zeros(len(canonical["clip"]), bool)
    hit_mask = hit_prompt.copy()
    for shard in range(4):
        with np.load(R / f"coverage_{shard}.npz") as archive:
            hit_prompt[archive["indices"]] = archive["prompt"]
            hit_mask[archive["indices"]] = archive["mask"]
    bootstrap = SceneBootstrap(data["scenes"], 1000, seed=0)
    coverage_rows, coverage_summary, coverage_json = [], [], []
    for title, lo, hi in (
        ("all", 0, np.inf),
        ("0-10", 0, 10),
        ("10-20", 10, 20),
        ("20-30", 20, 30),
        ("30-40", 30, 40),
        ("40+", 40, np.inf),
    ):
        for label in CLASSES:
            selected = (
                (canonical["label"] == label)
                & (canonical["range"] >= lo)
                & (canonical["range"] < hi)
            )
            if not selected.any():
                coverage_rows.append([title, label, 0, "--", "--"])
                continue
            a = interval(
                *bootstrap.samples(
                    hit_prompt[selected].astype(float),
                    canonical["scene"][selected],
                    "mean",
                )
            )
            b = interval(
                *bootstrap.samples(
                    hit_mask[selected].astype(float),
                    canonical["scene"][selected],
                    "mean",
                )
            )
            row = [title, label, int(selected.sum()), cell(a, True), cell(b, True)]
            coverage_rows.append(row)
            coverage_json.append(
                dict(
                    range=title,
                    label=label,
                    n=int(selected.sum()),
                    prompt_R2=a,
                    mask_bbox_R2=b,
                )
            )
            if title == "all":
                coverage_summary.append(row)

    def table(header, rows):
        return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + [
            "| " + " | ".join(map(str, r)) + " |" for r in rows
        ]

    md = [
        "# Confidence head and BEV duplicate suppression",
        "",
        (
            f"Largest complete detector-mask training list at launch: {largest} scenes; the 150-scene result is "
            "also reported (identical entry if150 is largest). Frozen F2 localisation head/centres; only confidence "
            "is fitted. Classifier: histogram gradient boosting, native lifting-head tree settings, no random "
            "early stopping; five scene-held-out folds, final train-only refit. Ignored training predictions are "
            "excluded. Val applied once per final model. No val selection. All val GT:5767cars/2143pedestrians, "
            "150scenes; S4 matching/range/ignore rules. AP2 intervals and paired differences use1,000scene draws,seed0."
        ),
        "",
        "## Largest-list present/chosen/reference summary",
        "",
    ]
    md += table(
        ["class", "score", "radius m", "AP2 [95%]", "R at P0.5", "R at P0.7"], summary
    )
    md += ["", "## G4 current 2D-stage R2 coverage", ""]
    md += table(
        [
            "range m",
            "class",
            "N GT",
            "prompt-box R2 share [95%]",
            "mask-bbox counterpart [95%]",
        ],
        coverage_summary,
    )
    md += [
        "",
        "[PR figure](G_precision_recall.pdf), [plot data](G_precision_recall.json).",
        "",
        (
            "For each score family, radius none/1/2m is selected by mean car/ped OOF AP2; then choose the family "
            "by the same training-only objective. Ties prefer box/probability/product, and no suppression/1/2m. "
            "Suppression is same-class, same-image greedy score order, strict distance<radius. The untouched "
            "present box score/no suppression is retained separately, so box-plus-suppression is not confused "
            "with the old baseline. Confidence CV conditions on the frozen150-scene localisation head and S3 "
            "calibration; it does not refit them in confidence folds. Training TP/FP labels are from present "
            "box-score F2 matching at2m. Matching/ignoring is recomputed after every score/radius change."
        ),
        "",
        (
            "Features: stored prompting-box confidence, class, predicted ego range/bearing, BEV correction norm "
            "and components, mask area/box dimensions, prompt-box dimensions/centre, depth IQR, border flags, "
            "all frozen lifting-head input features and image mask count. Only CAN ego speed is used. No GT "
            "association, targets, GT range, visibility or true centres enter classifier inputs."
        ),
        "",
        "## Training-only choices",
        "",
    ]
    choice_rows = []
    for budget, choice in choices.items():
        for variant, value in choice["choices"].items():
            choice_rows.append(
                [
                    budget,
                    variant,
                    value["radius"],
                    f"{value['macro_ap2']:.1%}",
                    variant == choice["chosen"],
                    choice["n_fit"],
                    choice["ignored"],
                ]
            )
    md += table(
        [
            "train scenes",
            "family",
            "chosen radius",
            "OOF mean AP2",
            "chosen family",
            "fit predictions",
            "ignored excluded",
        ],
        choice_rows,
    )
    md += ["", "## All predeclared score variants on val", ""]
    detail = []
    paired_json = []
    for name, result in all_results.items():
        if "/" not in name:
            continue
        budget, variant = name.split("/")
        base = budget + "/present"
        for label in CLASSES:
            a = metrics[name][label]
            differences = []
            for reference in (base, "pgd", "fcos3d"):
                delta = interval(
                    100
                    * (a["AP2"]["value"] - metrics[reference][label]["AP2"]["value"]),
                    100 * (boot_values[name, label] - boot_values[reference, label]),
                )
                differences.append(cell(delta, signed=True))
                paired_json.append(
                    dict(
                        method=name, label=label, reference=reference, AP2_points=delta
                    )
                )
            detail.append(
                [
                    budget,
                    variant,
                    label,
                    result["radius"],
                    f"{a['ap']['0.5']:.1%}",
                    f"{a['ap']['1.0']:.1%}",
                    cell(a["AP2"], True),
                    f"{a['ap']['4.0']:.1%}",
                    *[f"{v:.1%}" for v in a["curve"]["at_precision"]],
                    *differences,
                ]
            )
    md += table(
        [
            "train scenes",
            "score",
            "class",
            "radius",
            "AP0.5",
            "AP1",
            "AP2 [95%]",
            "AP4",
            "R/P0.3",
            "R/P0.5",
            "R/P0.7",
            "dAP2 present pp",
            "dAP2 PGD pp",
            "dAP2 FCOS3D pp",
        ],
        detail,
    )
    md += [
        "",
        "## G4 by range",
        "",
        (
            "R2's 2D-stage counterpart: a nonempty same-class detector mask with stored prompt-box/oracle-mask-bbox "
            "IoU>=0.3. The mask's own bbox counterpart is also shown. No reconstructed depth, predicted-range "
            "filter or head-success requirement is used. Association is independent per GT. Uncovered objects "
            "describe current2D support missing under this rule, not guaranteed gains from lowering a threshold."
        ),
        "",
    ]
    md += table(
        [
            "range m",
            "class",
            "N GT",
            "prompt-box R2 share [95%]",
            "mask-bbox counterpart [95%]",
        ],
        coverage_rows,
    )
    colors = {
        "present": "#777777",
        "chosen": "#2ca02c",
        "pgd": "#1f77b4",
        "fcos3d": "#ff7f0e",
    }
    plot = {}
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.3), sharex=True, sharey=True)
    for axis, label in zip(axes, CLASSES):
        plot[label] = {}
        for display, name in (
            ("present", present),
            ("chosen", chosen_name),
            ("pgd", "pgd"),
            ("fcos3d", "fcos3d"),
        ):
            a = metrics[name][label]
            c = a["curve"]
            plot[label][display] = dict(
                method=name, radius=all_results[name]["radius"], **c
            )
            axis.plot(
                np.r_[0, c["recall"]],
                np.r_[1, c["precision"]],
                label=display,
                color=colors[display],
            )
        axis.set(title=label, xlabel="Recall @2m", xlim=(0, 1), ylim=(0, 1))
        axis.grid(alpha=0.2)
        axis.legend()
    axes[0].set_ylabel("Precision @2m")
    fig.suptitle(
        f"Train-selected confidence family: {choices[largest]['chosen']}; {largest} scenes"
    )
    fig.tight_layout()
    D.mkdir(parents=True, exist_ok=True)
    fig.savefig(D / "G_precision_recall.pdf")
    plt.close(fig)
    put(D / "G_precision_recall.json", plot)
    (D / "G_confidence_head.md").write_text("\n".join(md) + "\n")
    put(
        D / "G_confidence_head.json",
        dict(
            largest=largest,
            choices=choices,
            metrics=metrics,
            paired_AP2=paired_json,
            coverage=coverage_json,
        ),
    )


def main():
    global STAGE
    flow = NoPullWorkflow(P, "budget_7")
    manifest = discover()
    STAGE = "train700_inputs"
    prepare_700(flow, manifest)
    env = flow.env("s10_confidence_cached", P / "runs/s1/lists/traincal.json")
    for budget in manifest["budgets"]:
        STAGE = f"prepare_{budget}"
        flow.command(
            STAGE,
            [flow.python, "training/lift_head_confidence.py", "--prepare", str(budget)],
            env,
        )
        STAGE = f"fit_{budget}"
        flow.command(
            STAGE,
            [flow.python, "training/lift_head_confidence.py", "--fit", str(budget)],
            env,
        )
    env = flow.env("s10_confidence_cached", P / "runs/s4/val-clips.json")
    STAGE = "prepare_val"
    flow.command(
        STAGE,
        [flow.python, "training/lift_head_confidence.py", "--prepare", "val"],
        env,
    )
    for budget in manifest["budgets"]:
        STAGE = f"apply_{budget}"
        flow.command(
            STAGE,
            [flow.python, "training/lift_head_confidence.py", "--apply", str(budget)],
            env,
        )
    STAGE = "coverage"
    jobs = [
        (
            [flow.python, "training/lift_head_confidence.py", "--coverage", str(i)],
            dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
        )
        for i in range(4)
    ]
    flow.command(STAGE, [], env, parallel=jobs)
    STAGE = "report"
    with cpu_slot(P):
        report()
    with (W / "docs/results/s10/README.md").open("a") as stream:
        stream.write(
            "\n[Train-only confidence ranking and duplicate suppression](budget/G_confidence_head.md).\n"
        )
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(
            f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished G confidence head, train-selected scoring/NMS and2Dcoverage; G_confidence_head.md. CPU-only.\n"
        )
    failure = P / "runs/s10/FAILED_7"
    if failure.exists():
        failure.replace(P / "runs/s10/FAILED_7_RESOLVED")
    put(
        P / "gates/s10_done_7",
        dict(
            table=str(D / "G_confidence_head.md"),
            finished=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare", choices=("150", "700", "val"))
    parser.add_argument("--fit", choices=("150", "700"))
    parser.add_argument("--apply", choices=("150", "700"))
    parser.add_argument("--coverage", type=int)
    args = parser.parse_args()
    sys.path[:0] = [str(W / part) for part in ("geometry", "datasets")]
    if args.prepare:
        prepare(args.prepare)
    elif args.fit:
        fit(args.fit)
    elif args.apply:
        apply(args.apply)
    elif args.coverage is not None:
        coverage(args.coverage)
    else:
        try:
            main()
        except Exception as error:
            path = P / "runs/s10/budget_7_attempts.json"
            attempts = json.loads(path.read_text()) if path.exists() else {}
            attempts[STAGE] = attempts.get(STAGE, 0) + 1
            put(path, attempts)
            put(
                P / "runs/s10/FAILED_7",
                dict(
                    step=STAGE,
                    attempt=attempts[STAGE],
                    error=str(error),
                    traceback=traceback.format_exc(),
                ),
            )
            raise
