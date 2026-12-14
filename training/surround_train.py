"""P2 grouped fitting and global exports; all radius/column choices use traincal."""

import argparse
import json
import pickle
import sys
from pathlib import Path

import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / p) for p in ("training", "geometry", "datasets", "analysis")]
import surround_worker as sw
import surround_eval as se
from lift_head import GBTHead

P, R, O = sw.P, sw.R, sw.O


def progress(stage, n):
    sw.put(R / f"progress/{stage}.json", dict(done=n))


def combine():
    destination = R / "P2_training_template.pkl"
    if destination.exists():
        return sw.confidence.read(destination)
    parts = []
    offset = 0
    records = []
    clips = sw.clips("traincal")
    for j, clip in enumerate(clips):
        d = sw.confidence.read(R / f"templates/traincal/{clip['clip_id']}.pkl")
        for record in d["clips"]:
            records.append(dict(record, rows=record["rows"] + offset))
        offset += len(d["label"])
        parts.append(d)
        progress("combine", j + 1)
    arrays = (
        "primary",
        "static",
        "anchor",
        "basis",
        "offset",
        "target",
        "label",
        "box",
        "row_scene",
        "image",
        "camera",
        "sample",
    )
    result = {key: np.concatenate([p[key] for p in parts]) for key in arrays}
    result.update(
        cols=parts[0]["cols"],
        scenes=parts[0]["scenes"],
        clips=records,
        gt={
            label: sum((p["gt"][label] for p in parts), np.zeros(150, int))
            for label in sw.fair.CLASSES
        },
    )
    eligible = []
    dropped = {}
    for i, name in enumerate(result["cols"]):
        absent = [
            camera
            for camera in sorted(set(result["camera"]))
            if not np.isfinite(result["primary"][result["camera"] == camera, i]).any()
        ]
        if absent:
            dropped[name] = absent
        else:
            eligible.append(i)
    result["primary"] = result["primary"][:, eligible]
    result["cols"] = [result["cols"][i] for i in eligible]
    sw.put(
        R / "P2_training_columns.json",
        dict(
            dropped=dropped,
            kept=result["cols"],
            rule="Drop for every camera any candidate primary feature undefined throughout at least one training camera; train-only.",
        ),
    )
    sw.confidence.dump(destination, result)
    return result


def global_points(data, xy):
    xz = np.linalg.solve(data["basis"], (xy - data["offset"])[..., None])[..., 0]
    result = np.full((len(xy), 3), np.nan)
    for image in dict.fromkeys(data["image"]):
        selected = np.flatnonzero(data["image"] == image)
        frame = sw.fair.io.frame(image)
        camera = np.column_stack(
            [xz[selected, 0], data["anchor"][selected, 1], xz[selected, 1]]
        )
        ego = (
            camera @ np.asarray(frame["T_ego_sensor"])[:3, :3].T
            + np.asarray(frame["T_ego_sensor"])[:3, 3]
        )
        result[selected] = (
            ego @ np.asarray(frame["T_global_ego"])[:3, :3].T
            + np.asarray(frame["T_global_ego"])[:3, 3]
        )
    return result


def box(token, xyz, label, score, camera):
    return dict(
        sample_token=str(token),
        translation=list(map(float, xyz)),
        size=[1.8, 4.0, 1.5] if label == "car" else [0.6, 0.6, 1.7],
        rotation=[1.0, 0.0, 0.0, 0.0],
        velocity=[0.0, 0.0],
        detection_name=str(label),
        detection_score=float(score),
        attribute_name="vehicle.parked" if label == "car" else "pedestrian.standing",
        source_camera=str(camera),
    )


def suppress(results, radius):
    output = {}
    for token, objects in results.items():
        kept = []
        for obj in sorted(objects, key=lambda o: o["detection_score"], reverse=True):
            if radius and any(
                k["detection_name"] == obj["detection_name"]
                and k.get("source_camera") != obj.get("source_camera")
                and np.linalg.norm(
                    np.asarray(k["translation"][:2]) - obj["translation"][:2]
                )
                < radius
                for k in kept
            ):
                continue
            kept.append(obj)
        output[token] = [
            {k: v for k, v in obj.items() if k != "source_camera"} for obj in kept[:500]
        ]
    return output


def fit():
    data = combine()
    path = R / "P2_model.pkl"
    if path.exists() and (R / "P2_CHOICE_BEFORE_VAL.json").exists():
        return
    from nuscenes.utils.splits import train, val

    assert set(data["scenes"]) <= set(train) and not set(data["scenes"]) & set(val)
    permutation = np.random.default_rng(543).permutation(150)
    scene_fold = np.empty(150, int)
    scene_fold[permutation] = np.arange(150) % 5
    folds = scene_fold[data["row_scene"]]
    xy = np.full((len(folds), 2), np.nan)
    prob = np.full(len(folds), np.nan)
    for fold in range(5):
        saved = R / f"P2_oof_fold{fold}.npz"
        test = folds == fold
        if saved.exists():
            with np.load(saved) as a:
                xy[test] = a["xy"]
                prob[test] = a["probability"]
        else:
            local = sw.scaled.local_fit(data, ~test)
            points = sw.scaled.placed(data, local)
            training = dict(
                points,
                clips=[c for c in points["clips"] if scene_fold[c["scene"]] != fold],
            )
            y = sw.confidence.evaluate(
                training, points["box"], 0, (2.0,), want_labels=True
            )["labels"]
            valid = (~test) & (y >= 0)
            classifier = sw.confidence.fit_probability(
                points["X"][valid], y[valid], sw.confidence.model_head().params
            )
            xy[test] = points["xy"][test]
            prob[test] = sw.confidence.probability(classifier, points["X"][test])
            sw.atomic_npz(saved, xy=xy[test], probability=prob[test])
        progress("fit", fold + 1)
    assert np.isfinite(xy).all() and np.isfinite(prob).all()
    xyz = global_points(data, xy)
    tokens = list(dict.fromkeys(item["sample_token"] for item in sw.items("traincal")))
    raw = {token: [] for token in tokens}
    for token, point, label, score, camera in zip(
        data["sample"], xyz, data["label"], prob, data["camera"]
    ):
        raw[token].append(box(token, point, label, score, camera))
    nusc = sw.fair.io.nusc()
    gt = None
    candidates = []
    for i, radius in enumerate((0.0, 0.5, 1.0, 2.0)):
        values, gt = se.training_ap(nusc, suppress(raw, radius), tokens, gt)
        candidates.append(
            dict(radius=radius, AP2=values, macro=float(np.mean(list(values.values()))))
        )
        progress("fit", 6 + i)
    chosen = max(candidates, key=lambda c: c["macro"])
    sw.put(
        R / "P2_CHOICE_BEFORE_VAL.json",
        dict(
            radius=chosen["radius"],
            candidates=candidates,
            box_threshold=0.15,
            seed=543,
            train_scenes=data["scenes"],
            training_images=len(sw.clips("traincal")),
            dropped_columns=json.loads((R / "P2_training_columns.json").read_text()),
            rule="Five scene-held-out folds for both heads; cross-camera-only suppression; official traincal macro AP@2; no val selection.",
        ),
    )
    sw.scaled.full_fit(data, path)
    progress("fit", 10)


def backbone_metadata():
    def find(value):
        if isinstance(value, dict):
            if "metric3d_v2" in value:
                return value["metric3d_v2"]
            if any(isinstance(v, str) and v == "metric3d_v2" for v in value.values()):
                return value
            for child in value.values():
                found = find(child)
                if found is not None:
                    return found
        elif isinstance(value, list):
            for child in value:
                found = find(child)
                if found is not None:
                    return found
        return None

    for path in (O / "s16_surround/meta.json", W / "docs/results/s16/checkpoints.json"):
        if path.exists():
            value = find(json.loads(path.read_text()))
            if value is not None:
                return value
    return {
        "model": "Metric3D v2",
        "backbone_size": "not supplied; see S16 checkpoint metadata",
    }


def export(which):
    images = sw.items("val")
    keys = ("P1_150", "P1_700") if which == "P1" else ("P2",)
    results = {key: {row["sample_token"]: [] for row in images} for key in keys}
    front = {key: {row["sample_token"]: [] for row in images} for key in keys}
    for j, item in enumerate(images):
        for key in keys:
            with np.load(R / f"predictions/{key}/{item['token']}.npz") as a:
                objects = [
                    box(item["sample_token"], point, label, score, item["camera"])
                    for point, label, score in zip(a["xyz"], a["label"], a["score"])
                ]
            results[key][item["sample_token"]].extend(objects)
            if item["camera"] == "CAM_FRONT":
                front[key][item["sample_token"]].extend(objects)
        progress("export_" + which, j + 1)
    for key in keys:
        radius = (
            0.0
            if which == "P1"
            else json.loads((R / "P2_CHOICE_BEFORE_VAL.json").read_text())["radius"]
        )
        root = O / "surround" / ("s10_" + key.lower())
        root.mkdir(parents=True, exist_ok=True)
        meta = dict(
            use_camera=True,
            use_lidar=False,
            use_radar=False,
            use_map=False,
            use_external=True,
        )
        se.write(
            root / "results_nusc.json",
            dict(meta=meta, results=suppress(results[key], radius)),
        )
        se.write(
            root / "front_only_results_nusc.json",
            dict(meta=meta, results=suppress(front[key], radius)),
        )
        se.write(
            root / "meta.json",
            dict(
                method=key,
                cameras=6,
                RGB_frames_per_camera=1,
                head_training_scenes=150 if key in ("P1_150", "P2") else 700,
                head_training_cameras=6 if key == "P2" else 1,
                training="nuScenes 3D boxes: yes, head only; frozen depth/Grounding DINO/SAM2",
                backbone="Frozen Metric3D v2: " + json.dumps(backbone_metadata()),
                dummy_box_size_rotation_velocity_attributes=True,
                coordinate_frame="Global using each source camera's ego pose; dataset localization for aggregation (odometry upper bound)",
                cross_camera_radius=radius,
                box_threshold=0.15,
                maximum_boxes_per_sample=500,
                images=len(images),
            ),
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("combine", "fit", "export_P1", "export_P2"))
    args = parser.parse_args()
    if args.stage == "combine":
        combine()
    elif args.stage == "fit":
        fit()
    else:
        export(args.stage.split("_")[1])


if __name__ == "__main__":
    main()
