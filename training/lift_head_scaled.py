"""Unattended H pipeline; frozen S3 inference, train-only choices, no Git pulls."""

import argparse
import os
import copy
import json
import subprocess
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import lift_head_confidence as confidence
import numpy as np
from lift_head_fair import (
    CLASSES,
    NoPullWorkflow,
    ap,
    frozen_localization,
    io,
    iou,
    ordered,
)
from lift_head_workflow import cpu_slot
from lift_head_mask_filter import filter_mask_arrays

P = Path(os.environ.get("FF3D_PROJECT_ROOT", "/mnt/workspace/users/tianjun/research/cs543"))
W = Path(os.environ.get("FF3D_CODE_ROOT", str(Path(__file__).resolve().parents[1])))
O = P / "root/outputs"
R = P / "runs/s10/budget_8"
D = W / "docs/results/s10/budget"
CODE = P / "runs/s10/producer_replay/code_ce0e3df034af"
SOURCE = "gdino2_sam2"
RUN = "unidepth_v2/native"
TS = ("present", "020", "015", "010")
STAGE = "setup"
FAILURE = P / "runs/s10/FAILED_8d"
put, dump, read = confidence.put, confidence.dump, confidence.read


def original_config():
    return json.loads((P / "runs/s10/producer_replay/detector_config.json").read_text())


def lists():
    return {
        "train": json.loads((P / "runs/s10/extended/train700_all.json").read_text()),
        "val": json.loads((P / "runs/s4/val-clips.json").read_text()),
    }


def scenes(budget):
    value = json.loads((P / f"runs/s10/extended/scenes_{budget:03d}.json").read_text())
    return set(value if isinstance(value, list) else value["scenes"])


def threshold(label, tag):
    return (
        original_config()["thresholds"][str(label)][0]
        if tag == "present"
        else int(tag) / 100
    )


def index_files(pattern, preferred=()):
    result, seen = {}, set()
    for folder in [*preferred, *sorted(O.glob(pattern))]:
        actual = folder.resolve()
        if actual in seen or not actual.is_dir():
            continue
        seen.add(actual)
        for file in actual.glob("*.npz"):
            result.setdefault(file.stem, file)
    return result


def link(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink():
        assert target.resolve() == Path(source).resolve()
    elif not target.exists():
        target.symlink_to(source)
    else:
        raise RuntimeError(f"Refuse to replace {target}")


def setup():
    R.mkdir(parents=True, exist_ok=True)
    all_lists = lists()
    from nuscenes.utils.splits import train

    assert len({c["scene"] for c in all_lists["train"]}) == 700
    assert {c["scene"] for c in all_lists["train"]} <= set(train)
    for budget in (150, 300, 700):
        assert len(scenes(budget)) == budget and scenes(budget) <= set(train)
    config = original_config()
    low = copy.deepcopy(config)
    for value in low["thresholds"].values():
        assert value[0] >= 0.1
        value[0] = 0.1
    put(R / "low_config.json", low)
    for split, clips in all_lists.items():
        put(R / f"{split}.json", clips)
    control = sorted(
        np.random.default_rng(543).choice(len(all_lists["val"]), 50, replace=False)
    )
    put(R / "control50.json", [all_lists["val"][i] for i in control])
    raw = index_files(
        "*/perception/s3/proposals/names_zoom",
        [
            O / "traincal/perception/s3/proposals/names_zoom",
            O / "val/perception/s3/proposals/names_zoom",
        ],
    )
    depth = index_files(
        "*/recon/unidepth_v2",
        [
            O / "traincal/recon/unidepth_v2",
            O / "s10_extra_train/recon/unidepth_v2",
            O / "val/recon/unidepth_v2",
        ],
    )
    for split, clips in all_lists.items():
        root = O / f"s10_h_v2_low_{split}"
        for clip in clips:
            name = clip["clip_id"]
            assert name in depth, (
                f"Cached native UniDepth missing: {name}; no GPU depth inference is queued"
            )
            link(depth[name], root / f"recon/unidepth_v2/{name}.npz")
            if name in raw:
                target = root / f"perception/s3/proposals/names_zoom/{name}.npz"
                if not target.exists():
                    link(raw[name], target)


def gpu_group(split, stage, clips, tag):
    job = R / "gpu" / ("split_v2_" + tag)
    if (job / "done").exists():
        return
    job.mkdir(parents=True, exist_ok=True)
    put(job / "clips.json", clips)
    while True:
        lines = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=index,memory.free",
                "--format=csv,noheader,nounits",
            ],
            text=True,
        ).splitlines()
        available = [
            (int(line.split(",")[1]), int(line.split(",")[0])) for line in lines
        ]
        free, gpu = max(available)
        if free >= 17000:
            break
        time.sleep(600)
    put(
        job / "markers.json", {x.name: x.read_text() for x in (P / "gpu").glob("*.txt")}
    )
    (P / "gpu/s10.txt").write_text(
        f"GPU{gpu}; S10 H frozen S3 {stage};2workers,5GB allocator each,total share<=15GB; batch {tag}; releases between batches.\n"
    )
    start = time.monotonic()
    flow = NoPullWorkflow(P, "budget_8")

    def worker(shard):
        env = flow.env(f"s10_h_v2_low_{split}", job / "clips.json")
        env.update(
            CUDA_VISIBLE_DEVICES=str(gpu),
            CUDA_DEVICE_ORDER="PCI_BUS_ID",
            FF3D_SHARDS="2",
            FF3D_SHARD=str(shard),
            OMP_NUM_THREADS="1",
            OPENBLAS_NUM_THREADS="1",
            MKL_NUM_THREADS="1",
            HF_HUB_OFFLINE="1",
            TRANSFORMERS_OFFLINE="1",
            HF_HOME=str(P / "root/weights/hf-cache"),
        )
        argv = [
            str(W / ".venv-detector/bin/python"),
            str(W / "training/lift_head_replay_worker.py"),
            "--code",
            str(CODE),
            "--record",
            str(job / f"memory_{shard}.json"),
            "--",
            stage,
            "--clips",
            str(job / "clips.json"),
            "--config",
            str(R / "low_config.json"),
            "--mode",
            "zoom",
            "--source",
            SOURCE,
            "--memory-gb",
            "5",
        ]
        if stage == "masks":
            argv = [
                str(W / ".venv-detector/bin/python"),
                str(W / "training/lift_head_scaled_masks.py"),
                "--code",
                str(CODE),
                "--record",
                str(job / f"memory_{shard}.json"),
                "--clips",
                str(job / "clips.json"),
                "--config",
                str(R / "low_config.json"),
                "--present-config",
                str(P / "runs/s10/producer_replay/detector_config.json"),
                "--source",
                SOURCE,
                "--memory-gb",
                "5",
            ]
            if tag.startswith("control_"):
                argv.append("--fresh-present")
        with (job / f"worker_{shard}.log").open("a") as log:
            return subprocess.run(
                argv,
                cwd=CODE,
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=log,
            ).returncode

    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(worker, range(2)))
        assert not any(results), (tag, results)
    finally:
        put(
            job / f"process_{time.time_ns()}.json",
            dict(seconds=time.monotonic() - start, gpu=gpu, share_gb=15),
        )
        (P / "gpu/s10.txt").write_text(
            "S10 RELEASED GPU share between H inference batches; CPU heads or next gated batch.\n"
        )
    (job / "done").write_text("done\n")


def infer(split, selected=None, prefix=""):
    clips = selected if selected is not None else lists()[split]
    root = O / f"s10_h_v2_low_{split}"
    for begin in range(0, len(clips), 256):
        batch = clips[begin : begin + 256]
        missing = [
            c
            for c in batch
            if not (
                root / f"perception/s3/proposals/names_zoom/{c['clip_id']}.npz"
            ).exists()
        ]
        if missing:
            gpu_group(split, "cache", missing, f"{prefix}{split}_{begin:05d}_boxes")
        missing = [
            c
            for c in batch
            if not (root / f"masks/{SOURCE}/{c['clip_id']}.npz").exists()
        ]
        if missing:
            gpu_group(split, "masks", missing, f"{prefix}{split}_{begin:05d}_masks")


def control50():
    path = R / "control50_pass.json"
    if path.exists():
        return
    selected = json.loads((R / "control50.json").read_text())
    infer("val", selected, "control_")
    results = []
    for clip in selected:
        name = clip["clip_id"] + ".npz"
        with (
            np.load(O / f"s10_h_v2_low_val/masks/{SOURCE}" / name) as low,
            np.load(O / f"val/masks/{SOURCE}" / name) as old,
        ):
            scores = low["scores"][clip["ref_index"]]
            keep = [
                i
                for i, (label, score) in enumerate(zip(low["labels"], scores))
                if score >= threshold(label, "present")
            ]
            assert len(keep) == len(old["labels"]), (
                clip["clip_id"],
                "count",
                len(keep),
                len(old["labels"]),
            )
            low_masks, old_masks = (
                low["masks"][clip["ref_index"]],
                old["masks"][clip["ref_index"]],
            )
            used, overlaps = set(), []
            for j, label in enumerate(old["labels"]):
                candidates = [
                    i
                    for i in keep
                    if i not in used
                    and low["labels"][i] == label
                    and np.array_equal(low["boxes"][i], old["boxes"][j])
                ]
                assert candidates, (clip["clip_id"], "box association", j)
                i = candidates[0]
                used.add(i)
                union = (low_masks[i] | old_masks[j]).sum()
                overlap = (
                    float((low_masks[i] & old_masks[j]).sum() / union) if union else 1.0
                )
                overlaps.append(overlap)
                assert overlap == 1.0, (clip["clip_id"], "mask IoU", j, overlap)
            results.append(
                dict(
                    clip=clip["clip_id"],
                    count=len(keep),
                    min_mask_iou=min(overlaps, default=1.0),
                )
            )
    put(
        path,
        dict(n_clips=50, controls=results, criterion="exact count; every mask IoU=1"),
    )


def feature_set(split, tag):
    return f"s10_h_{tag}_{split}"


def features(split, tag):
    flow = NoPullWorkflow(P, "budget_8")
    root = O / feature_set(split, tag)
    master = O / f"s10_h_v2_low_{split}"
    flow.link(master / "recon", root / "recon")
    if tag == "010":
        flow.link(master / "masks", root / "masks")
    else:
        for clip in lists()[split]:
            target = root / f"masks/{SOURCE}/{clip['clip_id']}.npz"
            if target.exists():
                continue
            with np.load(master / f"masks/{SOURCE}/{clip['clip_id']}.npz") as archive:
                arrays = {k: archive[k] for k in archive.files}
            arrays = filter_mask_arrays(
                arrays, clip["ref_index"], lambda label: threshold(label, tag)
            )
            target.parent.mkdir(parents=True, exist_ok=True)
            temp = target.with_suffix(".tmp.npz")
            np.savez_compressed(temp, **arrays)
            temp.replace(target)
    env = flow.env(feature_set(split, tag), R / f"{split}.json")
    jobs = [
        (
            [flow.python, "geometry/lift.py", "unidepth_v2", "native", SOURCE],
            dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
        )
        for i in range(4)
    ]
    flow.command(f"{split}_{tag}_lift", [], env, parallel=jobs)
    args = [
        flow.python,
        "training/lift_head_features.py",
        RUN,
        "--src",
        feature_set(split, tag),
        "--mask-source",
        SOURCE,
        "--match-detector" if split == "train" else "--inference-only",
    ]
    jobs = [(args, dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
    flow.command(f"{split}_{tag}_features", [], env, parallel=jobs)


def template(split, tag, budget=700):
    destination = R / f"template_{split}_{tag}_{budget}.pkl"
    if destination.exists():
        return read(destination)
    from lift_head_features import load

    base_head = confidence.model_head()
    data = load(RUN, SOURCE, out=str(O / feature_set(split, tag)))
    names = list(data["names"])
    cols = ["ego_speed_can" if c == "ego_speed" else c for c in base_head.cols]
    selected_scenes = (
        scenes(budget) if split == "train" else {c["scene"] for c in lists()[split]}
    )
    selected = [c for c in lists()[split] if c["scene"] in selected_scenes]
    scene_order = sorted(selected_scenes)
    scene_index = {s: i for i, s in enumerate(scene_order)}
    keep = np.isin(data["scene"], scene_order) & np.isin(data["label"], CLASSES)
    indices = np.flatnonzero(keep)
    filtered = {
        key: value[indices]
        for key, value in data.items()
        if key not in ("names", "s2_keys")
    }
    X = data["X"][indices][:, [names.index(c) for c in cols]].astype(float)
    static = np.full((len(indices), 15), np.nan)
    boxes = np.empty(len(indices), float)
    row_scene = np.array([scene_index[s] for s in filtered["scene"]], dtype=int)
    records = []
    gt = {label: np.zeros(len(scene_order), int) for label in CLASSES}
    io.CACHE = (
        str(P / "runs/s10/s4_gt_cache_2bd648b552ad")
        if split == "val"
        else str(R / "gt_cache_train")
    )
    Path(io.CACHE).mkdir(parents=True, exist_ok=True)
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
        rows = np.flatnonzero(filtered["clip"] == clip["clip_id"])
        with np.load(
            O / feature_set(split, tag) / f"masks/{SOURCE}/{clip['clip_id']}.npz"
        ) as archive:
            tracks = {int(t): i for i, t in enumerate(archive["track_ids"])}
            count = len(tracks)
            prompt = archive["boxes"]
            score = archive["scores"][clip["ref_index"]]
        for row in rows:
            source = indices[row]
            values = data["X"][source]
            index = tracks[int(filtered["track_id"][row])]
            bbox = prompt[index]
            own = confidence.mask_bbox(values, names, frame["K"], width, height)
            median = np.exp(float(values[names.index("log_depth_median")]))
            spread = median * (
                np.exp(float(values[names.index("q75")]))
                - np.exp(float(values[names.index("q25")]))
            )
            boxes[row] = score[index]
            static[row] = [
                score[index],
                0,
                0,
                0,
                0,
                0,
                np.exp(float(values[names.index("log_area")])),
                (bbox[2] - bbox[0]) / width,
                (bbox[3] - bbox[1]) / height,
                (bbox[0] + bbox[2]) / (2 * width),
                (bbox[1] + bbox[3]) / (2 * height),
                (own[2] - own[0]) / width,
                (own[3] - own[1]) / height,
                spread,
                count,
            ]
        records.append(dict(rows=rows, gts=targets, ignore=ignored, scene=si))
    result = dict(
        primary=X,
        cols=cols,
        static=static,
        anchor=filtered["anchor"],
        basis=filtered["bev_basis"],
        offset=filtered["bev_offset"],
        target=filtered["target"],
        label=filtered["label"],
        box=boxes,
        row_scene=row_scene,
        scenes=scene_order,
        gt=gt,
        clips=records,
    )
    if split == "val":
        assert (
            len(scene_order) == 150
            and gt["car"].sum() == 5767
            and gt["pedestrian"].sum() == 2143
        )
    dump(destination, result)
    return result


def placed(data, head=None, xy=None):
    from lift_head import decode

    if xy is None:
        xz = decode(data["anchor"][:, [0, 2]], head.predict(data["primary"]))
        xy = np.einsum("nij,nj->ni", data["basis"], xz) + data["offset"]
    anchor = (
        np.einsum("nij,nj->ni", data["basis"], data["anchor"][:, [0, 2]])
        + data["offset"]
    )
    correction = xy - anchor
    extra = data["static"].copy()
    extra[:, 1] = np.linalg.norm(xy, axis=1)
    extra[:, 2] = np.arctan2(xy[:, 1], xy[:, 0])
    extra[:, 3] = np.linalg.norm(correction, axis=1)
    extra[:, 4:6] = correction
    X = np.concatenate([data["primary"], extra], axis=1)
    X[~np.isfinite(X)] = np.nan
    result = dict(data, xy=xy, X=X, clips=[])
    valid = np.isfinite(xy).all(1)
    for label in CLASSES:
        valid &= (data["label"] != label) | (
            np.linalg.norm(xy, axis=1) <= frozen_localization.EVAL_RANGE[label]
        )
    for record in data["clips"]:
        result["clips"].append(dict(record, rows=record["rows"][valid[record["rows"]]]))
    return result


def local_fit(data, selected):
    from lift_head import GBTHead

    keep = selected & np.isfinite(data["target"]).all(1)
    assert keep.any()
    return GBTHead(data["cols"], seed=543, **confidence.model_head().params).fit(
        data["primary"][keep], data["target"][keep]
    )


def full_fit(data, destination):
    local = local_fit(data, np.ones(len(data["label"]), bool))
    points = placed(data, local)
    y = confidence.evaluate(points, points["box"], 0, (2.0,), want_labels=True)[
        "labels"
    ]
    valid = y >= 0
    classifier = confidence.fit_probability(
        points["X"][valid], y[valid], confidence.model_head().params
    )
    dump(
        destination,
        dict(
            local=local,
            classifier=classifier,
            training=dict(
                selected_scenes=len(data["scenes"]),
                localisation_targets=int(np.isfinite(data["target"]).all(1).sum()),
                confidence_targets=int(valid.sum()),
                ignored_or_outside_range=int((~valid).sum()),
            ),
        ),
    )


def cv700(tag):
    destination = R / f"cv_{tag}.json"
    if destination.exists():
        return
    data = template("train", tag)
    permutation = np.random.default_rng(543).permutation(len(data["scenes"]))
    scene_fold = np.empty(len(permutation), int)
    scene_fold[permutation] = np.arange(len(permutation)) % 5
    folds = scene_fold[data["row_scene"]]
    xy = np.full((len(folds), 2), np.nan)
    probability = np.full(len(folds), np.nan)
    for fold in range(5):
        train = folds != fold
        test = folds == fold
        local = local_fit(data, train)
        points = placed(data, local)
        train_points = dict(
            points, clips=[c for c in points["clips"] if scene_fold[c["scene"]] != fold]
        )
        y = confidence.evaluate(
            train_points, points["box"], 0, (2.0,), want_labels=True
        )["labels"]
        valid = (y >= 0) & train
        classifier = confidence.fit_probability(
            points["X"][valid], y[valid], confidence.model_head().params
        )
        xy[test] = points["xy"][test]
        probability[test] = confidence.probability(classifier, points["X"][test])
    assert np.isfinite(xy).all() and np.isfinite(probability).all()
    oof = placed(data, xy=xy)
    candidates = []
    for radius in (0, 1, 2):
        result = confidence.evaluate(oof, probability, radius, (2.0,))
        values = {
            label: ap(result["arrays"][label, 2.0], int(data["gt"][label].sum()))
            for label in CLASSES
        }
        candidates.append(
            dict(
                radius=radius,
                class_ap2=values,
                macro_ap2=float(np.mean(list(values.values()))),
            )
        )
    best = max(candidates, key=lambda x: x["macro_ap2"])
    full_fit(data, R / f"model_700_{tag}.pkl")
    put(
        destination,
        dict(
            threshold=tag,
            candidates=candidates,
            best=best,
            method="five scene-held-out folds for both heads",
        ),
    )


def choose():
    destination = R / "CHOICE_BEFORE_VAL.json"
    if destination.exists():
        return
    values = [json.loads((R / f"cv_{tag}.json").read_text()) for tag in TS]
    best = max(values, key=lambda x: x["best"]["macro_ap2"])
    put(
        destination,
        dict(
            threshold=best["threshold"],
            radius=best["best"]["radius"],
            grid=values,
            fixed_at=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            val_policy="No val features, GT or metrics read before this file; only required50-image mask parity control.",
        ),
    )


def fit_small(budget):
    tag = json.loads((R / "CHOICE_BEFORE_VAL.json").read_text())["threshold"]
    full_fit(template("train", tag, budget), R / f"model_{budget}_{tag}.pkl")


def evaluate_val(budget, tag):
    model = read(R / f"model_{budget}_{tag}.pkl")
    data = placed(template("val", tag), model["local"])
    probability = confidence.probability(model["classifier"], data["X"])
    radius = json.loads((R / f"cv_{tag}.json").read_text())["best"]["radius"]
    dump(R / f"val_{budget}_{tag}.pkl", confidence.evaluate(data, probability, radius))


def coverage(shard):
    destination = R / f"coverage_{shard}.npz"
    if destination.exists():
        return
    from lift_head_features import load

    base = load(RUN, out=str(O / "s10_p1_unidepth_v2_val"))
    names = list(base["names"])
    indices, hits = [], []
    io.CACHE = str(P / "runs/s10/s4_gt_cache_2bd648b552ad")
    for clip in lists()["val"][shard::4]:
        selected = np.flatnonzero(base["clip"] == clip["clip_id"])
        if not len(selected):
            continue
        frame = io.frame(clip["sample_data_tokens"][clip["ref_index"]])
        width, height = frame["size"]
        with np.load(
            O / f"s10_h_v2_low_val/masks/{SOURCE}/{clip['clip_id']}.npz"
        ) as archive:
            mask = archive["masks"][clip["ref_index"]]
            labels = archive["labels"]
            boxes = archive["boxes"]
            scores = archive["scores"][clip["ref_index"]]
            nonempty = np.any(mask, axis=(1, 2))
            for index in selected:
                target = confidence.mask_bbox(
                    base["X"][index], names, frame["K"], width, height
                )
                row = []
                for tag in TS:
                    row.append(
                        any(
                            nonempty[i]
                            and label == base["label"][index]
                            and scores[i] >= threshold(label, tag)
                            and iou(boxes[i], target) >= 0.3
                            for i, label in enumerate(labels)
                        )
                    )
                indices.append(index)
                hits.append(row)
    temp = destination.with_suffix(".tmp.npz")
    np.savez_compressed(temp, indices=np.array(indices, int), hits=np.asarray(hits))
    temp.replace(destination)


def report():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from lift_head_features import load
    from s2_stats import SceneBootstrap, cell, interval

    choice = json.loads((R / "CHOICE_BEFORE_VAL.json").read_text())
    selected = choice["threshold"]
    data = template("val", selected)
    f = read(P / "runs/s10/budget_6/detections.pkl")
    ginputs = json.loads((P / "runs/s10/budget_7/inputs.json").read_text())
    gsize = ginputs["largest"]
    gchoice = json.loads((P / f"runs/s10/budget_7/choice_{gsize}.json").read_text())[
        "chosen"
    ]
    gresult = read(P / f"runs/s10/budget_7/evaluated_{gsize}.pkl")[gchoice]
    gscenes = read(P / "runs/s10/budget_7/data_val.pkl")["scenes"]
    all_results = {
        f"{budget}/{selected}": read(R / f"val_{budget}_{selected}.pkl")
        for budget in (150, 300, 700)
    }
    for tag in TS:
        all_results[f"700/{tag}"] = read(R / f"val_700_{tag}.pkl")

    def remap(result, original):
        mapping = np.array([data["scenes"].index(s) for s in original], dtype=int)
        arrays = {}
        for key, raw in result["arrays"].items():
            a = raw.copy()
            a[:, 3] = mapping[a[:, 3].astype(int)]
            arrays[key] = a
        return dict(result, arrays=arrays)

    all_results["G"] = remap(gresult, gscenes)
    for detector in ("pgd", "fcos3d"):
        all_results[detector] = remap(
            dict(arrays=f["methods"][detector], radius=0), f["scenes"]
        )
    draws = np.random.default_rng(0).integers(0, 150, size=(1000, 150))
    metrics, samples = {}, {}
    for name, result in all_results.items():
        metrics[name] = {}
        for label in CLASSES:
            ngt = int(data["gt"][label].sum())
            a = result["arrays"][label, 2.0]
            groups = [np.flatnonzero(a[:, 3] == i) for i in range(150)]
            pipeline = f["methods"]["pipeline"][label, 2.0]
            fmap = np.array([data["scenes"].index(s) for s in f["scenes"]], dtype=int)
            budgets = np.bincount(fmap[pipeline[:, 3].astype(int)], minlength=150)
            aps, recalls = [], []
            for draw in draws:
                array = ordered(a[np.concatenate([groups[i] for i in draw])])
                denominator = int(data["gt"][label][draw].sum())
                count = int(budgets[draw].sum())
                aps.append(ap(array, denominator))
                recalls.append(float(array[:count, 1].sum() / denominator))
            samples[name, label] = np.asarray(aps)
            point = ap(a, ngt)
            cut = ordered(a)[: len(pipeline)]
            metrics[name][label] = dict(
                AP={
                    str(t): ap(result["arrays"][label, t], ngt)
                    for t in (0.5, 1.0, 2.0, 4.0)
                },
                AP2=interval(point, np.asarray(aps)),
                curve=confidence.curve(a, ngt),
                matched_recall=interval(
                    float(cut[:, 1].sum() / ngt), np.asarray(recalls)
                ),
                n_budget=len(pipeline),
            )
    primary = []
    details = []
    paired = []
    for label in CLASSES:
        for name in [f"{budget}/{selected}" for budget in (150, 300, 700)] + [
            "G",
            "pgd",
            "fcos3d",
        ]:
            a = metrics[name][label]
            primary.append(
                [
                    label,
                    name,
                    cell(a["AP2"], True),
                    f"{a['curve']['at_precision'][1]:.1%}",
                    f"{a['curve']['at_precision'][2]:.1%}",
                    cell(a["matched_recall"], True),
                ]
            )
    for name, result in all_results.items():
        if "/" not in name:
            continue
        budget, tag = name.split("/")
        for label in CLASSES:
            a = metrics[name][label]
            differences = []
            for reference in ("G", "pgd", "fcos3d"):
                value = interval(
                    100
                    * (a["AP2"]["value"] - metrics[reference][label]["AP2"]["value"]),
                    100 * (samples[name, label] - samples[reference, label]),
                )
                differences.append(cell(value, signed=True))
                paired.append(
                    dict(method=name, label=label, reference=reference, delta_AP2=value)
                )
            details.append(
                [
                    budget,
                    tag,
                    "training-selected" if tag == selected else "not selected",
                    label,
                    result["radius"],
                    f"{a['AP']['0.5']:.1%}",
                    f"{a['AP']['1.0']:.1%}",
                    cell(a["AP2"], True),
                    f"{a['AP']['4.0']:.1%}",
                    f"{a['curve']['at_precision'][1]:.1%}",
                    f"{a['curve']['at_precision'][2]:.1%}",
                    cell(a["matched_recall"], True),
                    *differences,
                ]
            )
    base = load(RUN, out=str(O / "s10_p1_unidepth_v2_val"))
    hit = np.zeros((len(base["clip"]), 4), bool)
    for shard in range(4):
        with np.load(R / f"coverage_{shard}.npz") as a:
            hit[a["indices"]] = a["hits"]
    bootstrap = SceneBootstrap(data["scenes"], 1000, seed=0)
    cov = []
    for j, tag in enumerate(TS):
        for label in CLASSES:
            keep = base["label"] == label
            value = interval(
                *bootstrap.samples(
                    hit[keep, j].astype(float), base["scene"][keep], "mean"
                )
            )
            cov.append([tag, label, int(keep.sum()), cell(value, True)])

    def table(header, rows):
        return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + [
            "| " + " | ".join(map(str, r)) + " |" for r in rows
        ]

    md = [
        "# Scaled end-to-end localisation and confidence heads",
        "",
        f"Training-only 700-scene OOF choice: t={selected}, duplicate radius={choice['radius']}m. Present means per-class frozen S3 thresholds (car0.30,pedestrian0.10); scalar thresholds replace box cuts for all classes, with text cuts/prompts/NMS/checkpoints unchanged. Learned probability ranks outputs. Oracle masks are not pipeline inputs.",
        "",
        "Full val:2887clips/150scenes,carN5767/pedN2143,allGT denominators; frozen S4 matching/range/ignore and nuScenesAP. AP2 and paired intervals:1000scene draws,seed0. F-budget recall uses per-class global-val top8781car/3148ped predictions, before ignoring; bootstrap budgets resample itemF counts. No val selection.",
        "",
        "## Chosen threshold: scene budgets and references",
        "",
    ]
    md += table(
        [
            "class",
            "train scenes / t",
            "AP2 [95%]",
            "R/P0.5",
            "R/P0.7",
            "F-budget recall [95%]",
        ],
        primary,
    )
    md += [
        "",
        "## Full predeclared val results",
        "",
        "Only the700 training-OOF choice is selected. Other700 thresholds are reported without val selection;150/300 use the same selected t/r. Both heads are cross-fitted together in five scene folds for700 selection. Frozen head tree settings; supervised lifting fits only matched train targets, confidence fits train TP/FP and excludes ignored predictions. Final heads refit on the entire declared training budget. Fixed S3/S2 train calibration is not nested.",
        "",
    ]
    md += table(
        [
            "train scenes",
            "t",
            "status",
            "class",
            "r m",
            "AP0.5",
            "AP1",
            "AP2 [95%]",
            "AP4",
            "R/P0.5",
            "R/P0.7",
            "F-budget R",
            "dAP2 G pp",
            "dAP2 PGD pp",
            "dAP2 FCOS pp",
        ],
        details,
    )
    md += [
        "",
        "## R2 2D-stage coverage",
        "",
        "Same-class nonempty detector masks, prompt-box/oracle-mask-bbox IoU>=0.3, no depth success or predicted range gating.",
        "",
    ]
    md += table(["t", "class", "N GT", "R2 share [95%]"], cov)
    controls = json.loads((R / "control50_pass.json").read_text())
    seconds = sum(
        json.loads(p.read_text())["seconds"]
        for p in (R / "gpu").glob("*/process*.json")
    )
    kitti_pack = list(
        O.glob("kitti*/features/gdino2_sam2/unidepth_v2__native/shard*.npz")
    )
    kitti_note = (
        (
            "KITTI H5 skipped: no cached S3 detector-mask/G1 feature pack was found in the KITTI output sets. "
            "The stored KITTI adapter provides camera/Velodyne transforms and semantic instances, not this "
            "end-to-end ego-BEV feature/matching pack. A new mask/feature adapter is outside the cheap cached-adapter "
            "path; no KITTI result or measured GPU-hour claim is made."
        )
        if not kitti_pack
        else (
            "KITTI H5 skipped: detector-feature files exist, but this chain has no ready KITTI GT/range/ignore "
            "adapter for both nuScenes-trained heads. The optional cheap-transfer condition was not established; "
            "no KITTI result or GPU-hour claim is made."
        )
    )
    put(
        R / "KITTI_DECISION.json",
        dict(
            status="skipped",
            cached_detector_feature_files=len(kitti_pack),
            reason=kitti_note,
        ),
    )
    md += [
        "",
        f"H1 control passed on{controls['n_clips']}fixed val clips: above-present subset count unchanged, every corresponding mask IoU=1. This was a mask compatibility control, not val performance selection. Choice fixed in runs/s10/budget_8/CHOICE_BEFORE_VAL.json before any val features/GT/metrics.",
        "",
        f"New mask inference used{seconds / 3600:.6f}shared-GPU device-wall hours including startup/I/O; at most15GB, two5GB allocator workers, checking GPU free memory and markers before each group. Cached native UniDepth reused; heads CPU-only.",
        "",
        kitti_note,
        "",
        "[PR figure](H_precision_recall.pdf), [plot data](H_precision_recall.json).",
        "",
    ]
    import matplotlib

    matplotlib.use("Agg")

    plot = {}
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.3), sharex=True, sharey=True)
    for axis, label in zip(axes, CLASSES):
        plot[label] = {}
        for name in (f"700/{selected}", "G", "pgd", "fcos3d"):
            c = metrics[name][label]["curve"]
            plot[label][name] = c
            axis.plot(np.r_[0, c["recall"]], np.r_[1, c["precision"]], label=name)
        axis.set(title=label, xlabel="Recall @2m", xlim=(0, 1), ylim=(0, 1))
        axis.grid(alpha=0.2)
        axis.legend()
    axes[0].set_ylabel("Precision @2m")
    fig.tight_layout()
    D.mkdir(parents=True, exist_ok=True)
    fig.savefig(D / "H_precision_recall.pdf")
    plt.close(fig)
    (D / "H_end_to_end_scaled.md").write_text("\n".join(md))
    put(
        D / "H_end_to_end_scaled.json",
        dict(
            choice=choice,
            metrics=metrics,
            paired_AP2=paired,
            coverage=cov,
            kitti="skipped: no cheap compatible cached detector-mask adapter",
        ),
    )
    put(D / "H_precision_recall.json", plot)


def main(resume_features=False):
    global STAGE
    flow = NoPullWorkflow(P, "budget_8")
    env = flow.env("s10_h_cached", P / "runs/s1/lists/traincal.json")
    if resume_features:
        assert (R / "control50_pass.json").exists(), (
            "Resume requires completed H1 control"
        )
    else:
        STAGE = "setup"
        setup()
        STAGE = "control50"
        control50()
        STAGE = "train_masks"
        infer("train")
    STAGE = "train_features"
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda tag: features("train", tag), TS))
    for tag in TS:
        STAGE = f"cv700_{tag}"
        flow.command(
            STAGE, [flow.python, "training/lift_head_scaled.py", "--cv", tag], env
        )
    STAGE = "choice"
    choose()
    for budget in (150, 300):
        STAGE = f"fit_{budget}"
        flow.command(
            STAGE,
            [flow.python, "training/lift_head_scaled.py", "--fit", str(budget)],
            env,
        )
    # The earlier stages finished training masks, not the complete val cache.
    # infer() launches only missing proposals/masks; existing files are retained.
    STAGE = "val_masks"
    infer("val")
    STAGE = "val_features"
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda tag: features("val", tag), TS))
    selected = json.loads((R / "CHOICE_BEFORE_VAL.json").read_text())["threshold"]
    env = flow.env("s10_h_cached", R / "val.json")
    for budget, tag in [(150, selected), (300, selected)] + [(700, t) for t in TS]:
        STAGE = f"val_{budget}_{tag}"
        flow.command(
            STAGE,
            [
                flow.python,
                "training/lift_head_scaled.py",
                "--val",
                str(budget),
                "--tag",
                tag,
            ],
            env,
        )
    STAGE = "coverage"
    jobs = [
        (
            [flow.python, "training/lift_head_scaled.py", "--coverage", str(i)],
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
            "\n[Scaled detector-mask heads and train-selected threshold](budget/H_end_to_end_scaled.md).\n"
        )
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(
            f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished H scaled end-to-end heads/threshold selection and val report; KITTI skipped.\n"
        )
    (P / "gpu/s10.txt").write_text(
        "S10 RELEASED; H inference and CPU heads complete.\n"
    )
    put(
        P / "gates/s10_done_8",
        dict(
            table=str(D / "H_end_to_end_scaled.md"),
            finished=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cv", choices=TS)
    parser.add_argument("--fit", type=int)
    parser.add_argument("--val", type=int)
    parser.add_argument("--tag", choices=TS)
    parser.add_argument("--coverage", type=int)
    parser.add_argument("--resume-features", action="store_true")
    args = parser.parse_args()
    sys.path[:0] = [str(W / p) for p in ("geometry", "datasets")]
    if args.cv:
        cv700(args.cv)
    elif args.fit:
        fit_small(args.fit)
    elif args.val:
        evaluate_val(args.val, args.tag)
    elif args.coverage is not None:
        coverage(args.coverage)
    else:
        try:
            main(resume_features=args.resume_features)
        except Exception as error:
            path = P / "runs/s10/budget_8_attempts.json"
            attempts = json.loads(path.read_text()) if path.exists() else {}
            attempts[STAGE] = attempts.get(STAGE, 0) + 1
            put(path, attempts)
            put(
                FAILURE,
                dict(
                    step=STAGE,
                    attempt=attempts[STAGE],
                    error=str(error),
                    traceback=traceback.format_exc(),
                ),
            )
            (P / "gpu/s10.txt").write_text(
                f"S10 RELEASED after H failure; see {FAILURE.name}.\n"
            )
            raise
