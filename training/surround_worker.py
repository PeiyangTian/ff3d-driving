"""Sharded P image stages. One RGB image per inference; CAN history is metadata only."""

import argparse
import importlib
import json
import os
import pickle
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

W = Path(__file__).resolve().parents[1]
fallback = (
    W
    / f".venv/lib/python{sys.version_info.major}.{sys.version_info.minor}/site-packages"
)
if fallback.exists():
    sys.path.append(
        str(fallback)
    )  # read-only CPU dependencies, private GPU packages remain first
sys.path[:0] = [str(W / p) for p in ("training", "geometry", "datasets", "analysis")]
import lift_head_fair as fair
import lift_head_confidence as confidence
import lift_head_scaled as scaled
from lift_head import decode
from lift_head_mask_filter import filter_mask_arrays
from lift_head_workflow import Workflow
from surround_progress import best_effort, cached_exists

P = fair.P
R = P / "runs/s10/surround"
O = P / "root/outputs"
CODE = P / "runs/s10/producer_replay/code_ce0e3df034af"
SOURCE = "gdino2_sam2"
MODEL = "metric3d_v2"
RUN = MODEL + "/native"
BASE_COLS = None


def output(split):
    return O / f"s10_p_surround_{split}"


def put(path, value):
    confidence.put(Path(path), value)


def progress(args, count):
    if count % 10:
        return
    best_effort(
        put,
        R / f"progress/{args.split}_{args.stage}_{args.shard}.json",
        dict(done=count, time=time.time()),
    )


def clips(split):
    return json.loads((R / f"{split}_clips.json").read_text())


def items(split):
    return json.loads((R / f"{split}_images.json").read_text())


def atomic_npz(path, **arrays):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, **arrays)
    tmp.replace(path)


def reuse(args, selected, index):
    root = output(args.split)
    for j, clip in enumerate(selected):
        item = index[clip["clip_id"]]
        target = root / f"masks/{SOURCE}/{clip['clip_id']}.npz"
        if not target.exists() and item.get("reuse_mask"):
            with np.load(item["reuse_mask"]) as a:
                values = {k: a[k] for k in a.files}
            ref = item["old_ref"]
            values["masks"] = values["masks"][ref : ref + 1]
            values["scores"] = values["scores"][ref : ref + 1]
            atomic_npz(target, **values)
        for mode in ("zoom", "full"):
            source = item.get("reuse_proposals_" + mode)
            target = (
                root / f"perception/s3/proposals/names_{mode}/{clip['clip_id']}.npz"
            )
            if source and not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                target.symlink_to(source)
        progress(args, j + 1)


def gpu(args, selected, index):
    import torch
    from PIL import Image

    sys.path.insert(0, str(CODE / "perception"))
    producer = importlib.import_module("detector_experiment")
    producer.seed_all(543)
    torch.cuda.set_per_process_memory_fraction(
        5e9 / torch.cuda.get_device_properties(0).total_memory
    )
    low = json.loads((R / "mask_low.json").read_text())
    present = json.loads(
        (P / "runs/s10/producer_replay/detector_config.json").read_text()
    )
    if args.stage == "proposals":
        folder = output(args.split) / "perception/s3/proposals/names_zoom"
        allowed = {clip["clip_id"] for clip in selected}
        completed = {
            token for token in allowed if cached_exists(folder / (token + ".npz"))
        }
        original_write = producer.atomic_npz

        def counted_write(path, **arrays):
            result = original_write(path, **arrays)
            path = Path(path)
            if path.parent == folder and path.stem in allowed:
                completed.add(path.stem)
                progress(args, len(completed))
            return result

        producer.atomic_npz = counted_write
        best_effort(
            put,
            R / f"progress/{args.split}_{args.stage}_{args.shard}.json",
            dict(done=len(completed), time=time.time()),
        )
        options = argparse.Namespace(
            clips=str(R / f"{args.split}_clips.json"),
            prompts=["names"],
            mode="zoom",
            config=str(R / "mask_low.json"),
            memory_gb=5,
            baseline=False,
            source=SOURCE,
        )
        producer.cache(options, selected, low)
        progress(args, len(selected))
        return
    sampler = producer.SAM2ImagePredictor(
        producer.build_sam2(
            producer.SAM_CONFIG,
            f"{producer.ROOT}/weights/sam2.1_hiera_large.pt",
            device="cuda",
        ).eval()
    )
    from gt_filter import scored

    for j, clip in enumerate(selected):
        source = SOURCE if args.stage == "masks" else "oracle_gt"
        target = output(args.split) / f"masks/{source}/{clip['clip_id']}.npz"
        if target.exists():
            progress(args, j + 1)
            continue
        frame = producer.frame(clip["sample_data_tokens"][0])
        image = Image.open(frame["path"]).convert("RGB")
        if source == SOURCE:
            with np.load(
                producer.proposal_path(low["prompt"], "zoom", clip)
            ) as archive:
                candidates = producer.select_proposals(archive, low)
                original = producer.select_proposals(archive, present)
            slots = []
            used = set()
            for label, box, score in zip(
                original["labels"], original["boxes"], original["scores"]
            ):
                found = next(
                    i
                    for i, (a, b, c) in enumerate(
                        zip(
                            candidates["labels"],
                            candidates["boxes"],
                            candidates["scores"],
                        )
                    )
                    if i not in used
                    and a == label
                    and c == score
                    and np.array_equal(b, box)
                )
                slots.append(found)
                used.add(found)
            extra = [i for i in range(len(candidates["labels"])) if i not in used]
            masks = np.zeros(
                (len(candidates["labels"]), image.height, image.width), bool
            )
            if slots:
                masks[slots] = producer.segment(sampler, image, original["boxes"])
            if extra:
                masks[extra] = producer.segment(
                    sampler, image, candidates["boxes"][extra]
                )
            values = dict(
                masks=masks[None],
                scores=candidates["scores"][None],
                boxes=candidates["boxes"],
                labels=candidates["labels"],
                track_ids=np.arange(len(masks)),
            )
            values = filter_mask_arrays(values, 0, lambda _: 0.15)
        else:
            truth = [
                g
                for g in scored(producer.ground_truth(frame["token"]))
                if g["label"] in fair.CLASSES
            ]
            boxes = np.asarray([g["box2d"] for g in truth], float).reshape(-1, 4)
            masks = None
            item = index[clip["clip_id"]]
            for key in (
                clip["clip_id"],
                item.get("source_id", ""),
                item.get("g1_id", ""),
            ):
                if not key:
                    continue
                for folder in (
                    O / "g1_K_3/masks",
                    O / "g1_K_3/cache/images",
                    O / "g1_K_3/images/train",
                ):
                    cached = folder / (key + ".npz")
                    if not cached.exists():
                        continue
                    with np.load(cached) as a:
                        if "masks_packbits" in a and "ann" in a and "mask_hw" in a:
                            ids = list(a["ann"])
                            wanted = [g["ann_token"] for g in truth]
                            if set(ids) == set(wanted) and list(a["mask_hw"]) == [
                                image.height,
                                image.width,
                            ]:
                                unpacked = (
                                    np.unpackbits(a["masks_packbits"], axis=1)[
                                        :, : image.height * image.width
                                    ]
                                    .reshape(-1, image.height, image.width)
                                    .astype(bool)
                                )
                                masks = unpacked[[ids.index(t) for t in wanted]]
                    if masks is not None:
                        break
                if masks is not None:
                    break
            if masks is None:
                masks = producer.segment(sampler, image, boxes)
            values = dict(
                masks=masks[None],
                scores=np.ones((1, len(truth)), np.float32),
                boxes=boxes,
                labels=np.asarray([g["label"] for g in truth], str),
                track_ids=np.arange(len(truth)),
                gt_ann_tokens=np.asarray([g["ann_token"] for g in truth], str),
            )
        values["metadata"] = np.asarray(
            json.dumps(
                dict(
                    checkpoints="frozen S3 Grounding DINO/SAM2",
                    box_threshold=0.15,
                    seed=543,
                    source=source,
                    single_image=True,
                )
            )
        )
        atomic_npz(target, **values)
        progress(args, j + 1)


def lift(args, selected):
    folder = output(args.split) / f"lifted/{SOURCE}/{RUN}"
    allowed = {clip["clip_id"] for clip in selected}
    completed = {
        token for token in allowed if cached_exists(folder / (token + ".json"))
    }
    best_effort(
        put,
        R / f"progress/{args.split}_{args.stage}_{args.shard}.json",
        dict(done=len(completed), time=time.time()),
    )
    environment = dict(
        os.environ, FF3D_SHARDS=str(args.shards), FF3D_SHARD=str(args.shard)
    )
    child = subprocess.Popen(
        [sys.executable, "-u", str(W / "geometry/lift.py"), MODEL, "native", SOURCE],
        cwd=W,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    for line in child.stdout:
        print(line, end="", flush=True)
        first = line.split(maxsplit=1)
        if first and first[0] in allowed:
            completed.add(first[0])
            progress(args, len(completed))
    if child.wait():
        raise RuntimeError("Geometry lift worker failed; see streamed log")


def features(args, selected, index):
    import lift_head_features as ff

    original = ff.can_speed

    def can(clip):
        context = index[clip["clip_id"]]["can_context"]
        return original(context) if len(context["sample_data_tokens"]) > 1 else np.nan

    ff.can_speed = can
    parts = []
    for j, clip in enumerate(selected):
        path = output(args.split) / f"image_features/{clip['clip_id']}.npz"
        if not path.exists():
            rows = ff.clip_rows(
                clip,
                [RUN],
                f"s10_p_surround_{args.split}",
                SOURCE,
                match_detector=args.split == "traincal",
                inference_only=args.split == "val",
            )[RUN]
            ff.save(rows, str(path))
        with np.load(path) as archive:
            parts.append(dict(archive))
        progress(args, j + 1)
    destination = (
        output(args.split)
        / f"features/{SOURCE}/metric3d_v2__native/shard{args.shard:03d}of{args.shards:03d}.npz"
    )
    if parts:
        arrays = {
            k: parts[0][k]
            if k in ("names", "s2_keys")
            else np.concatenate([p[k] for p in parts])
            for k in parts[0]
        }
        atomic_npz(destination, **arrays)


def image_template(args, clip, item):
    global BASE_COLS
    with np.load(output(args.split) / f"image_features/{clip['clip_id']}.npz") as a:
        data = dict(a)
    keep = np.isin(data["label"], fair.CLASSES)
    data = {k: v if k in ("names", "s2_keys") else v[keep] for k, v in data.items()}
    if BASE_COLS is None:
        BASE_COLS = list(
            confidence.read(P / "runs/s10/budget_10/model_150_015.pkl")["local"].cols
        )
    cols = BASE_COLS
    names = list(data["names"])
    X = data["X"][:, [names.index(c) for c in cols]].astype(float)
    frame = fair.io.frame(clip["sample_data_tokens"][0])
    width, height = frame["size"]
    static = np.full((len(X), 15), np.nan)
    boxes = np.empty(len(X))
    with np.load(output(args.split) / f"masks/{SOURCE}/{clip['clip_id']}.npz") as a:
        tracks = {int(v): i for i, v in enumerate(a["track_ids"])}
        count = len(tracks)
        prompt = a["boxes"]
        scores = a["scores"][0]
    for row, values in enumerate(data["X"]):
        k = tracks[int(data["track_id"][row])]
        b = prompt[k]
        own = confidence.mask_bbox(values, names, frame["K"], width, height)
        median = np.exp(float(values[names.index("log_depth_median")]))
        spread = median * (
            np.exp(float(values[names.index("q75")]))
            - np.exp(float(values[names.index("q25")]))
        )
        boxes[row] = scores[k]
        static[row] = [
            scores[k],
            0,
            0,
            0,
            0,
            0,
            np.exp(float(values[names.index("log_area")])),
            (b[2] - b[0]) / width,
            (b[3] - b[1]) / height,
            (b[0] + b[2]) / (2 * width),
            (b[1] + b[3]) / (2 * height),
            (own[2] - own[0]) / width,
            (own[3] - own[1]) / height,
            spread,
            count,
        ]
    context = (
        fair.frozen_localization.context(clip)
        if args.split == "traincal"
        else dict(scored=[], ignore=[])
    )
    gts = [dict(xy=g["center"][:2], label=g["label"]) for g in context["scored"]]
    ignored = [dict(xy=g["center"][:2], label=g["label"]) for g in context["ignore"]]
    scene = item["scene_index"]
    return dict(
        primary=X,
        cols=cols,
        static=static,
        anchor=data["anchor"],
        basis=data["bev_basis"],
        offset=data["bev_offset"],
        target=data["target"],
        label=data["label"],
        box=boxes,
        row_scene=np.full(len(X), scene, int),
        scenes=json.loads((R / f"{args.split}_scenes.json").read_text()),
        gt={
            label: np.bincount(
                np.full(sum(g["label"] == label for g in gts), scene, dtype=int),
                minlength=150,
            )
            for label in fair.CLASSES
        },
        clips=[dict(rows=np.arange(len(X)), gts=gts, ignore=ignored, scene=scene)],
        image=np.full(len(X), clip["clip_id"]),
        camera=np.full(len(X), item["camera"]),
        sample=np.full(len(X), item["sample_token"]),
    )


def pack(args, selected, index):
    for j, clip in enumerate(selected):
        path = R / f"templates/{args.split}/{clip['clip_id']}.pkl"
        if not path.exists():
            confidence.dump(path, image_template(args, clip, index[clip["clip_id"]]))
        progress(args, j + 1)


def place(data, model):
    indices = [data["cols"].index(c) for c in model["local"].cols]
    data = dict(
        data, primary=data["primary"][:, indices], cols=list(model["local"].cols)
    )
    if not len(data["primary"]):
        return (
            dict(data, xy=np.empty((0, 2)), X=np.empty((0, len(indices) + 15))),
            np.empty((0, 2)),
            np.empty(0),
        )
    xz = decode(data["anchor"][:, [0, 2]], model["local"].predict(data["primary"]))
    xy = np.einsum("nij,nj->ni", data["basis"], xz) + data["offset"]
    placed = scaled.placed(data, xy=xy)
    return placed, xz, confidence.probability(model["classifier"], placed["X"])


def apply(args, selected, index):
    models = {
        "P1_150": P / "runs/s10/budget_10/model_150_015.pkl",
        "P1_700": P / "runs/s10/budget_10/model_700_015.pkl",
        "P2": R / "P2_model.pkl",
    }
    keys = ("P1_150", "P1_700") if args.stage == "apply_P1" else ("P2",)
    models = {key: confidence.read(models[key]) for key in keys}
    for j, clip in enumerate(selected):
        data = confidence.read(R / f"templates/{args.split}/{clip['clip_id']}.pkl")
        frame = fair.io.frame(clip["sample_data_tokens"][0])
        for key, model in models.items():
            path = R / f"predictions/{key}/{clip['clip_id']}.npz"
            if path.exists():
                continue
            placed, xz, scores = place(data, model)
            cam = np.column_stack([xz[:, 0], data["anchor"][:, 1], xz[:, 1]])
            ego = (
                cam @ np.asarray(frame["T_ego_sensor"])[:3, :3].T
                + np.asarray(frame["T_ego_sensor"])[:3, 3]
            )
            xyz = (
                ego @ np.asarray(frame["T_global_ego"])[:3, :3].T
                + np.asarray(frame["T_global_ego"])[:3, 3]
            )
            valid = np.isfinite(xyz).all(1) & np.isfinite(scores)
            atomic_npz(
                path,
                xyz=xyz[valid],
                label=data["label"][valid],
                score=scores[valid],
                sample_token=np.asarray(index[clip["clip_id"]]["sample_token"]),
                camera=np.asarray(index[clip["clip_id"]]["camera"]),
            )
        progress(args, j + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stage",
        required=True,
        choices=(
            "reuse",
            "proposals",
            "masks",
            "oracle",
            "lift",
            "features",
            "pack",
            "apply_P1",
            "apply_P2",
        ),
    )
    parser.add_argument("--split", required=True, choices=("val", "traincal"))
    parser.add_argument("--shard", type=int, required=True)
    parser.add_argument("--shards", type=int, required=True)
    args = parser.parse_args()
    selected = clips(args.split)[args.shard :: args.shards]
    index = {r["token"]: r for r in items(args.split)}
    if args.stage == "reuse":
        reuse(args, selected, index)
    elif args.stage in ("proposals", "masks", "oracle"):
        gpu(args, selected, index)
    elif args.stage == "lift":
        lift(args, selected)
    elif args.stage == "features":
        features(args, selected, index)
    elif args.stage == "pack":
        pack(args, selected, index)
    else:
        apply(args, selected, index)
    best_effort(
        put,
        R / f"progress/{args.split}_{args.stage}_{args.shard}.json",
        dict(done=len(selected), time=time.time()),
    )


if __name__ == "__main__":
    main()
