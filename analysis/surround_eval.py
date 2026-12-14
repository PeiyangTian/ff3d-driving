"""Shared official nuScenes AP and frozen S10 front-camera evaluation.

Example: .venv/bin/python analysis/surround_eval.py --results pgd=results.json
    --out /mnt/workspace/users/tianjun/research/cs543/runs/s10/surround/eval
    --positive-control --front
Only car/pedestrian centre-distance AP is reported; dummy boxes do not support NDS.
"""

import argparse
import json
import os
import pickle
import sys
from pathlib import Path

import numpy as np
from nuscenes import NuScenes
from nuscenes.eval.common.config import config_factory
from nuscenes.eval.common.data_classes import EvalBoxes
from nuscenes.eval.common.loaders import add_center_dist, filter_eval_boxes, load_gt
from nuscenes.eval.detection.data_classes import DetectionBox
from nuscenes.eval.detection.evaluate import DetectionEval
from pyquaternion import Quaternion

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / p) for p in ("training", "geometry", "datasets")]
from s2_stats import SceneBootstrap, cell, interval

CLASSES = ("car", "pedestrian")
THRESHOLDS = (0.5, 1.0, 2.0, 4.0)
PROJECT = Path("/mnt/workspace/users/tianjun/research/cs543")


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    def clean(v):
        if isinstance(v, dict):
            return {str(k): clean(x) for k, x in v.items()}
        if isinstance(v, (list, tuple, np.ndarray)):
            return [clean(x) for x in v]
        if isinstance(v, np.generic):
            return clean(v.item())
        if isinstance(v, float) and not np.isfinite(v):
            return None
        return v

    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(clean(value), separators=(",", ":")) + "\n")
    temp.replace(path)


def ap_rows(rows, n_gt, min_recall=0.1, min_precision=0.1):
    """Independent copy of the AP definition; rows are already confidence ordered."""
    if n_gt <= 0:
        return np.nan
    if not len(rows) or not rows[:, 1].any():
        return 0.0
    tp = np.cumsum(rows[:, 1])
    precision = tp / np.arange(1, len(rows) + 1)
    recall = tp / n_gt
    interpolated = np.interp(np.linspace(0, 1, 101), recall, precision, right=0)
    values = interpolated[round(100 * min_recall) + 1 :] - min_precision
    return float(np.maximum(values, 0).mean() / (1 - min_precision))


def own_match(gt, predictions, label, threshold, sample_scene, scene_order):
    """Greedy global score order, strict distance, and devkit's reverse-index ties."""
    code = {scene: i for i, scene in enumerate(scene_order)}
    counts = np.zeros(len(scene_order), dtype=int)
    for token in gt.sample_tokens:
        counts[code[sample_scene[token]]] += sum(
            b.detection_name == label for b in gt[token]
        )
    boxes = [b for b in predictions.all if b.detection_name == label]
    order = sorted(
        range(len(boxes)), key=lambda i: (boxes[i].detection_score, i), reverse=True
    )
    taken, packed = set(), []
    for index in order:
        pred = boxes[index]
        closest, distance = None, np.inf
        for j, truth in enumerate(gt[pred.sample_token]):
            if truth.detection_name != label or (pred.sample_token, j) in taken:
                continue
            d = float(
                np.linalg.norm(np.asarray(truth.translation[:2]) - pred.translation[:2])
            )
            if d < distance:
                closest, distance = j, d
        hit = distance < threshold
        if hit:
            taken.add((pred.sample_token, closest))
        packed.append(
            (pred.detection_score, int(hit), code[sample_scene[pred.sample_token]])
        )
    return np.asarray(packed, dtype=float).reshape(-1, 3), counts


def bootstrap_ap(rows, counts, draws, cfg, progress=None):
    point = ap_rows(rows, int(counts.sum()), cfg.min_recall, cfg.min_precision)
    codes = rows[:, 2].astype(int)
    samples = []
    indices = np.arange(len(rows))
    for i, draw in enumerate(draws):
        weights = np.bincount(draw, minlength=len(counts))
        duplicated = np.repeat(indices, weights[codes])
        samples.append(
            ap_rows(
                rows[duplicated],
                int(counts[draw].sum()),
                cfg.min_recall,
                cfg.min_precision,
            )
        )
        if progress and i % 20 == 0:
            progress(20)
    return interval(point, samples), np.asarray(samples)


def filtered_gt(nusc, split="val", tokens=None):
    cfg = config_factory("detection_cvpr_2019")
    gt = load_gt(nusc, split, DetectionBox, verbose=False)
    if tokens is not None:
        subset = EvalBoxes()
        for token in tokens:
            subset.add_boxes(token, gt[token])
        gt = subset
    gt = add_center_dist(nusc, gt)
    return filter_eval_boxes(nusc, gt, cfg.class_range, verbose=False)


def positive_control(nusc, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    path = out / "gt_positive_results.json"
    gt = filtered_gt(nusc)
    assert len(gt.sample_tokens) == 6019, len(gt.sample_tokens)
    results = {}
    for token in gt.sample_tokens:
        results[token] = [
            dict(
                sample_token=token,
                translation=b.translation,
                size=b.size,
                rotation=b.rotation,
                velocity=[0.0, 0.0],
                detection_name=b.detection_name,
                detection_score=1.0,
                attribute_name=b.attribute_name,
            )
            for b in gt[token]
            if b.detection_name in CLASSES
        ]
    write(
        path,
        dict(
            meta=dict(
                use_camera=False,
                use_lidar=True,
                use_radar=False,
                use_map=False,
                use_external=False,
            ),
            results=results,
        ),
    )
    write(out / "positive_stage.json", dict(done=1))
    result = evaluate_one(nusc, "GT_positive", path, out, boot=0)
    for label in CLASSES:
        for threshold in THRESHOLDS:
            assert abs(result["point"][label][str(threshold)] - 1.0) < 1e-12, result[
                "point"
            ]
    write(
        out / "positive_control.json",
        dict(pass_control=True, AP=1.0, samples=6019, classes=CLASSES),
    )
    write(out / "positive_stage.json", dict(done=2))
    return result


def evaluate_one(nusc, name, path, out, boot=1000, progress=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    cache = out / f"{name}.pkl"
    if cache.exists():
        result = pickle.loads(cache.read_bytes())
        if (
            result.get("result_mtime") == Path(path).stat().st_mtime_ns
            and result.get("boot") == boot
        ):
            return result
    cfg = config_factory("detection_cvpr_2019")
    evaluator = DetectionEval(
        nusc, cfg, str(path), "val", str(out / name), verbose=False
    )
    metrics, _ = evaluator.evaluate()
    official = metrics.serialize()
    write(out / f"{name}_devkit.json", official)
    scene_names = {s["token"]: s["name"] for s in nusc.scene}
    sample_scene = {
        token: scene_names[nusc.get("sample", token)["scene_token"]]
        for token in evaluator.gt_boxes.sample_tokens
    }
    scenes = sorted(set(sample_scene.values()))
    assert len(evaluator.gt_boxes.sample_tokens) == 6019 and len(scenes) == 150
    draws = np.random.default_rng(0).integers(0, len(scenes), (boot, len(scenes)))
    result = dict(
        name=name,
        path=str(path),
        result_mtime=Path(path).stat().st_mtime_ns,
        boot=boot,
        scenes=scenes,
        samples=6019,
        AP={},
        point={},
        draws={},
        packed={},
    )
    for label in CLASSES:
        result["AP"][label], result["point"][label], result["draws"][label] = {}, {}, {}
        for threshold in THRESHOLDS:
            rows, counts = own_match(
                evaluator.gt_boxes,
                evaluator.pred_boxes,
                label,
                threshold,
                sample_scene,
                scenes,
            )
            point = ap_rows(rows, int(counts.sum()), cfg.min_recall, cfg.min_precision)
            aps = official["label_aps"][label]
            reference = aps.get(str(threshold), aps.get(threshold))
            assert reference is not None, (label, threshold, aps)
            assert abs(point - reference) <= 0.001, (
                name,
                label,
                threshold,
                point,
                reference,
            )
            stats, samples = (
                bootstrap_ap(rows, counts, draws, cfg, progress)
                if boot
                else (dict(value=point, low=point, high=point), np.empty(0))
            )
            key = str(threshold)
            (
                result["AP"][label][key],
                result["point"][label][key],
                result["draws"][label][key],
            ) = stats, point, samples
            result["packed"][label, threshold] = rows, counts
        points = list(result["point"][label].values())
        samples = np.mean(list(result["draws"][label].values()), axis=0)
        result["point"][label]["mean"] = float(np.mean(points))
        result["AP"][label]["mean"] = (
            interval(float(np.mean(points)), samples)
            if boot
            else dict(
                value=float(np.mean(points)),
                low=float(np.mean(points)),
                high=float(np.mean(points)),
            )
        )
        result["draws"][label]["mean"] = samples
    temp = cache.with_suffix(".tmp")
    temp.write_bytes(pickle.dumps(result))
    temp.replace(cache)
    write(
        out / f"{name}.json",
        {k: v for k, v in result.items() if k not in ("packed", "draws")},
    )
    return result


def training_ap(nusc, results, tokens, gt=None):
    """Same official matching/filtering for a predeclared subset of official train."""
    cfg = config_factory("detection_cvpr_2019")
    gt = filtered_gt(nusc, "train", tokens) if gt is None else gt
    boxes = EvalBoxes.deserialize(results, DetectionBox)
    boxes = filter_eval_boxes(
        nusc, add_center_dist(nusc, boxes), cfg.class_range, verbose=False
    )
    scenes = {s["token"]: s["name"] for s in nusc.scene}
    mapping = {t: scenes[nusc.get("sample", t)["scene_token"]] for t in tokens}
    order = sorted(set(mapping.values()))
    values = {}
    for label in CLASSES:
        rows, counts = own_match(gt, boxes, label, 2.0, mapping, order)
        values[label] = ap_rows(
            rows, int(counts.sum()), cfg.min_recall, cfg.min_precision
        )
    return values, gt


def front_protocol(nusc, paths, out, visible_only=True):
    """F R1 and G/F2 scoring after global-to-CAM_FRONT conversion; no new choices."""
    os.environ.setdefault("FF3D_ROOT", str(PROJECT / "root"))
    os.environ.setdefault("FF3D_DATAROOT", str(nusc.dataroot))
    os.environ.setdefault("FF3D_NUSC_VERSION", "v1.0-trainval")
    import lift_head_fair as f
    import lift_head_confidence as c

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    base = f.base()
    clips = f.clips()
    scenes = sorted({x["scene"] for x in clips})
    code = {s: i for i, s in enumerate(scenes)}
    raw = {
        name: json.loads(Path(path).read_text())["results"]
        for name, path in paths.items()
    }
    converted = {name: {} for name in paths}
    errors = {name: np.full(len(base["clip"]), np.inf) for name in paths}
    data = {
        name: dict(
            xy=[],
            label=[],
            clips=[],
            scenes=scenes,
            gt={label: np.zeros(len(scenes), int) for label in CLASSES},
        )
        for name in paths
    }
    scores = {name: [] for name in paths}
    for clip in clips:
        frame = f.io.frame(clip["sample_data_tokens"][clip["ref_index"]])
        sd = nusc.get("sample_data", frame["token"])
        pose = nusc.get("ego_pose", sd["ego_pose_token"])
        rotation = Quaternion(pose["rotation"]).rotation_matrix
        context = f.frozen_localization.context(clip)
        target = [dict(xy=g["center"][:2], label=g["label"]) for g in context["scored"]]
        ignored = [
            dict(xy=g["center"][:2], label=g["label"]) for g in context["ignore"]
        ]
        selected = np.flatnonzero(base["clip"] == clip["clip_id"])
        with np.load(
            PROJECT / f"root/outputs/val/masks/oracle_gt/{clip['clip_id']}.npz"
        ) as archive:
            masks = archive["masks"][clip["ref_index"]]
            tracks = {int(t): i for i, t in enumerate(archive["track_ids"])}
            for name, results in raw.items():
                objects = []
                for item in results.get(sd["sample_token"], []):
                    label = item["detection_name"]
                    if label not in CLASSES:
                        continue
                    centre = (
                        np.asarray(item["translation"]) - pose["translation"]
                    ) @ rotation
                    pixel = f.project_point(centre, frame)
                    visible = (
                        pixel is not None
                        and 0 <= pixel[0] < frame["size"][0]
                        and 0 <= pixel[1] < frame["size"][1]
                    )
                    if visible_only and not visible:
                        continue
                    orientation = Quaternion(pose["rotation"]).inverse * Quaternion(
                        item["rotation"]
                    )
                    objects.append(
                        dict(
                            center=centre.tolist(),
                            label=label,
                            score=item["detection_score"],
                            size=item["size"],
                            yaw=orientation.yaw_pitch_roll[0],
                            pixel=pixel,
                        )
                    )
                converted[name][clip["clip_id"]] = dict(
                    objects=[
                        {k: v for k, v in o.items() if k != "pixel"} for o in objects
                    ]
                )
                for index in selected:
                    mask = masks[tracks[int(base["track_id"][index])]]
                    candidates = []
                    for j, obj in enumerate(objects):
                        if obj["pixel"] is None:
                            continue
                        u, v = np.floor(obj["pixel"]).astype(int)
                        if (
                            0 <= u < mask.shape[1]
                            and 0 <= v < mask.shape[0]
                            and obj["label"] == base["label"][index]
                            and mask[v, u]
                        ):
                            candidates.append((obj["score"], -j))
                    if candidates:
                        obj = objects[-max(candidates)[1]]
                        errors[name][index] = np.linalg.norm(
                            np.asarray(obj["center"])[:2] - base["true_xy"][index]
                        )
                d = data[name]
                rows = []
                for obj in objects:
                    if (
                        np.linalg.norm(np.asarray(obj["center"])[:2])
                        > f.frozen_localization.EVAL_RANGE[obj["label"]]
                    ):
                        continue
                    rows.append(len(d["xy"]))
                    d["xy"].append(obj["center"][:2])
                    d["label"].append(obj["label"])
                    scores[name].append(obj["score"])
                d["clips"].append(
                    dict(
                        rows=np.asarray(rows, int),
                        gts=target,
                        ignore=ignored,
                        scene=code[clip["scene"]],
                    )
                )
                for label in CLASSES:
                    d["gt"][label][code[clip["scene"]]] += sum(
                        g["label"] == label for g in target
                    )
    bootstrap = SceneBootstrap(scenes, 1000, seed=0)
    heads = pickle.loads((PROJECT / "runs/s10/budget_9/A.pkl").read_bytes())["errors"]
    large = pickle.loads((PROJECT / "runs/s10/budget_9/B1.pkl").read_bytes())["errors"][
        "Metric3D_curve700_CAN"
    ]
    native = pickle.loads((PROJECT / "runs/s10/budget_6/detections.pkl").read_bytes())
    mr = PROJECT / "runs/s10/budget_10"
    tag = json.loads((mr / "CHOICE_BEFORE_VAL.json").read_text())["threshold"]
    mono = {
        str(n): pickle.loads((mr / f"val_{n}_{tag}.pkl").read_bytes())["arrays"]
        for n in (150, 700)
    }
    draws = np.random.default_rng(0).integers(0, len(scenes), (1000, len(scenes)))

    def ap_samples(array, label):
        groups = [np.flatnonzero(array[:, 3] == i) for i in range(len(scenes))]
        counts = np.asarray(
            [
                int(((base["scene"] == s) & (base["label"] == label)).sum())
                for s in scenes
            ],
            int,
        )
        return np.asarray(
            [
                f.ap(
                    array[np.concatenate([groups[i] for i in draw])],
                    int(counts[draw].sum()),
                )
                for draw in draws
            ]
        )

    mono_samples = {
        (n, label): ap_samples(arrays[label, 2.0], label)
        for n, arrays in mono.items()
        for label in CLASSES
    }
    output = {}
    for name, d in data.items():
        d["xy"] = np.asarray(d["xy"]).reshape(-1, 2)
        d["label"] = np.asarray(d["label"])
        evaluated = c.evaluate(d, np.asarray(scores[name]), 0, (2.0,))
        output[name] = {}
        for label in CLASSES:
            selected = base["label"] == label
            n = int(selected.sum())
            scene = base["scene"][selected]
            r1 = interval(
                *bootstrap.samples(
                    (errors[name][selected] < 2).astype(float), scene, "mean"
                )
            )
            a = evaluated["arrays"][label, 2.0]
            samples = ap_samples(a, label)
            values = dict(
                n=n,
                R1_R2=r1,
                AP2=f.ap(a, n),
                AP2_interval=interval(f.ap(a, n), samples),
                R_P07=c.curve(a, n)["at_precision"][2],
                paired_R1={},
                paired_AP2={},
            )
            for title, e in (
                ("Metric3D150", heads["Metric3D_primary150"]),
                ("Metric3D700", large),
            ):
                difference = (e[selected] < 2).astype(float) - (
                    errors[name][selected] < 2
                )
                values["paired_R1"][title] = interval(
                    *bootstrap.samples(difference, scene, "mean")
                )
            for nhead in ("150", "700"):
                point = f.ap(mono[nhead][label, 2.0], n) - values["AP2"]
                values["paired_AP2"]["Metric3D" + nhead] = interval(
                    point, mono_samples[nhead, label] - samples
                )
            lower = name.lower()
            detector = (
                "pgd" if "pgd" in lower else "fcos3d" if "fcos" in lower else None
            )
            if detector:
                reference = native["methods"][detector][label, 2.0]
                values["conversion_control"] = dict(
                    delta_AP2=values["AP2"] - f.ap(reference, n),
                    delta_R_P07=values["R_P07"]
                    - c.curve(reference, n)["at_precision"][2],
                    delta_R1_R2=r1["value"]
                    - float((heads[detector + "_R1"][selected] < 2).mean()),
                )
            output[name][label] = values
        write(out / f"{name}_converted_objects.json", converted[name])
    write(out / "front_protocol.json", output)
    return output


def report(methods, out, front=None):
    paired = []
    if "P2" in methods:
        for name, other in methods.items():
            if name == "P2":
                continue
            for label in CLASSES:
                for threshold in (*[str(x) for x in THRESHOLDS], "mean"):
                    a, b = methods["P2"], other
                    s = interval(
                        a["point"][label][threshold] - b["point"][label][threshold],
                        a["draws"][label][threshold] - b["draws"][label][threshold],
                    )
                    paired.append([name, label, threshold, cell(s, True)])
    lines = [
        "# Official six-camera nuScenes centre-distance AP",
        "",
        "Full official val:6019 samples; detection_cvpr_2019 class ranges, GT filtering and 500-box cap unchanged. "
        "Only car/pedestrian AP is reported. Every point agrees with the devkit within 0.1 percentage point. "
        "95% scene bootstrap:1000 draws,seed0; paired draws shared across methods. "
        "Point-only submissions use dummy size/rotation/velocity/attributes, so no NDS or box-quality claim is made.",
        "",
        "| method | class | AP.5 | AP1 | AP2 | AP4 | mean |",
        "|---|---|---|---|---|---|---|",
    ]
    for name, result in methods.items():
        for label in CLASSES:
            lines.append(
                "| "
                + " | ".join(
                    [
                        name,
                        label,
                        *[
                            cell(result["AP"][label][k], True)
                            for k in (*[str(x) for x in THRESHOLDS], "mean")
                        ],
                    ]
                )
                + " |"
            )
    lines += [
        "",
        "## P2 minus other methods",
        "",
        "| reference | class | threshold | paired AP difference pp |",
        "|---|---|---|---|",
    ]
    lines += ["| " + " | ".join(row) + " |" for row in paired]
    if front:
        lines += [
            "",
            "## CAM_FRONT conversion: unchanged F R1 and G/F2",
            "",
            "| method | class | N GT | R1 R@2 | AP@2 | recall/P.7 | conversion deltas AP/R1 (pp) |",
            "|---|---|---|---|---|---|---|",
        ]
        for name, labels in front.items():
            for label, r in labels.items():
                control = r.get("conversion_control", {})
                text = (
                    " / ".join(
                        f"{100 * control[k]:+.3f}" for k in ("delta_AP2", "delta_R1_R2")
                    )
                    if control
                    else "NA"
                )
                lines.append(
                    f"| {name} | {label} | {r['n']} | {cell(r['R1_R2'], True)} | {100 * r['AP2']:.3f}% | {100 * r['R_P07']:.3f}% | {text} |"
                )
        cached = (
            PROJECT
            / "wt/s10/docs/results/s10/budget/M_H_threshold_precision_recall.json"
        )
        if cached.exists():
            import lift_head_fair as f

            base = f.base()
            a = pickle.loads((PROJECT / "runs/s10/budget_9/A.pkl").read_bytes())
            b = pickle.loads((PROJECT / "runs/s10/budget_9/B1.pkl").read_bytes())
            published = json.loads(cached.read_text())["metrics"]
            bootstrap = SceneBootstrap(
                sorted({c["scene"] for c in f.clips()}), 1000, seed=0
            )
            for budget, errors in (
                (150, a["errors"]["Metric3D_primary150"]),
                (700, b["errors"]["Metric3D_curve700_CAN"]),
            ):
                for label in CLASSES:
                    selected = base["label"] == label
                    r = published[f"Metric3D_{budget}"][label]
                    r1 = interval(
                        *bootstrap.samples(
                            (errors[selected] < 2).astype(float),
                            base["scene"][selected],
                            "mean",
                        )
                    )
                    lines.append(
                        f"| Metric3D{budget} (cached F1/F2 rows) | {label} | {int(selected.sum())} | {cell(r1, True)} | {100 * r['AP2']['value']:.3f}% | {100 * r['curve']['at_precision'][2]:.3f}% | NA |"
                    )
        lines += [
            "",
            "PGD/FCOS3D conversion deltas compare six-camera-file front projections with cached native CAM_FRONT rows. Cross-camera suppression may change these values. Paired head-minus-reference R1 results are in front_protocol.json.",
        ]
    Path(out).mkdir(parents=True, exist_ok=True)
    (Path(out) / "summary.md").write_text("\n".join(lines) + "\n")
    write(
        Path(out) / "summary.json",
        dict(
            methods={
                n: {k: v for k, v in r.items() if k not in ("packed", "draws")}
                for n, r in methods.items()
            },
            paired=paired,
            front=front,
        ),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--results", nargs="*", default=[], help="NAME=/path/results_nusc.json"
    )
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--dataroot", default=str(PROJECT.parent / "shared/data/nuscenes/full")
    )
    parser.add_argument("--positive-control", action="store_true")
    parser.add_argument("--front", action="store_true")
    parser.add_argument("--boot", type=int, default=1000)
    args = parser.parse_args()
    paths = dict(item.split("=", 1) for item in args.results)
    nusc = NuScenes(version="v1.0-trainval", dataroot=args.dataroot, verbose=False)
    if args.positive_control:
        positive_control(nusc, args.out)
    methods = {
        name: evaluate_one(nusc, name, path, args.out, args.boot)
        for name, path in paths.items()
    }
    front = front_protocol(nusc, paths, args.out) if args.front and paths else None
    report(methods, args.out, front)


if __name__ == "__main__":
    main()
