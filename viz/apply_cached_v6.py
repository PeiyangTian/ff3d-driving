"""Apply frozen S10 heads only to the authorised fixed frames, then check cached controls.

python viz/apply_cached_v6.py --out /own/final_v6/predictions.json
No fitting, feature extraction, depth inference, thresholds, or scene choices occur here.
Producer functions are executed verbatim from S10 commit 8614201.
"""

import argparse
import ast
import json
import os
import pickle
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from common import CODE, identity, json_write
from compact_v6 import CLIPS

PIN = "86142017284ff65364a6055f6ffd09f286a7bce4"
CLASSES = ("car", "pedestrian")


def pinned_source(project, file):
    return subprocess.check_output(["git", "--git-dir", str(project / "ff3d.git"), "show", f"{PIN}:{file}"]).decode()


def producer_function(project, file, name, namespace):
    tree = ast.parse(pinned_source(project, file))
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    exec(compile(ast.Module(body=[node], type_ignores=[]), f"{PIN}:{file}", "exec"), namespace)
    return namespace[name]


def read(path):
    with path.open("rb") as f:
        return pickle.load(f)


def shards(folder, keys, inputs):
    paths = sorted(folder.glob("shard*.npz"))
    assert paths and len(paths) == int(paths[0].stem.split("of")[-1])
    parts = []
    for path in paths:
        with np.load(path) as data:
            parts.append({k: data[k] for k in keys})
        inputs.append(path)
    return {k: np.concatenate([d[k] for d in parts]) for k in keys}


def cached_span(current, cached, tolerance=1e-6):
    """Locate a complete ordered frame vector in the producer's class/scene stream.

    The producer discards frame IDs when packing. Retain all matching spans rather
    than inventing a frame index if repeated scores/statuses make the match ambiguous.
    """
    n = len(current)
    if not n:
        return dict(predictions=0, matching_spans=[], max_abs_difference=0.)
    starts = []
    for i in range(len(cached) - n + 1):
        if np.all(np.abs(cached[i:i+n] - current) <= tolerance):
            starts.append(i)
    if not starts:
        raise AssertionError(f"Cached-score control failed for {n} predictions")
    difference = min(float(np.max(np.abs(cached[i:i+n] - current))) for i in starts)
    return dict(predictions=n, matching_spans=[[i, i+n] for i in starts], max_abs_difference=difference)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        old = json.loads(args.out.read_text())
        if old.get("control", {}).get("passed"):
            print("Skip existing controlled predictions", args.out)
            return
    project = Path(os.environ["FF3D_ROOT"]).parent
    outputs = project / "root/outputs"
    # The pickle class and geometry must be identical to the pinned producer.
    head_file = CODE / "geometry/lift_head.py"
    assert head_file.read_bytes() == pinned_source(project, "geometry/lift_head.py").encode()
    sys.path[:0] = [str(CODE / p) for p in ("geometry", "eval", "training", "datasets")]
    from lift_head import decode
    from gt_filter import EVAL_RANGE

    ns = dict(np=np, CLASSES=CLASSES, frozen_localization=SimpleNamespace(EVAL_RANGE=EVAL_RANGE))
    placed = producer_function(project, "training/lift_head_scaled.py", "placed", ns)
    probability = producer_function(project, "training/lift_head_confidence.py", "probability", dict(np=np))
    metric_ns = dict(np=np)
    match = producer_function(project, "eval/metrics.py", "match", metric_ns)
    evaluate = producer_function(project, "training/lift_head_confidence.py", "evaluate", dict(np=np, CLASSES=CLASSES, match=match))
    predict = producer_function(project, "training/lift_head_apply.py", "predict", dict(np=np, decode=decode))
    run = project / "runs/s10/budget_10"
    model_path = run / "model_150_015.pkl"
    template_path = run / "template_val_015_700.pkl"
    cached_path = run / "val_150_015.pkl"
    clips_path = project / "runs/s4/val-clips.json"
    inputs = [head_file, model_path, template_path, cached_path, clips_path]
    bundle, template, cached = map(read, (model_path, template_path, cached_path))
    assert bundle["training"]["selected_scenes"] == 150 and cached["radius"] == 0
    clips = json.loads(clips_path.read_text())
    assert len(clips) == len(template["clips"])
    features = shards(outputs / "s10_m16_015_val/features/gdino2_sam2/metric3d_v2__native",
                      ("X", "clip", "scene", "label", "track_id", "anchor", "bev_basis", "bev_offset"), inputs)
    keep = np.isin(features["scene"], template["scenes"]) & np.isin(features["label"], CLASSES)
    features = {k: v[keep] for k, v in features.items()}
    assert np.array_equal(features["label"], template["label"])
    selected = np.flatnonzero(np.isin(features["clip"], CLIPS))
    reverse = {int(row): i for i, row in enumerate(selected)}
    data = {k: template[k][selected] for k in ("primary", "static", "anchor", "basis", "offset", "label", "box", "row_scene")}
    with np.load(next((outputs / "s10_m16_015_val/features/gdino2_sam2/metric3d_v2__native").glob("shard*.npz"))) as f:
        names = f["names"].tolist()
    raw_primary = features["X"][selected][:, [names.index(c) for c in template["cols"]]].astype(float)
    np.testing.assert_allclose(data["primary"], raw_primary, rtol=0, atol=0, equal_nan=True)
    data["clips"] = []
    chosen_clips = []
    for clip, record in zip(clips, template["clips"]):
        if clip["clip_id"] in CLIPS:
            assert np.array_equal(record["rows"], np.flatnonzero(features["clip"] == clip["clip_id"]))
            data["clips"].append(dict(record, rows=np.array([reverse[int(i)] for i in record["rows"]], int)))
            chosen_clips.append(clip)
    for a, b in (("anchor", "anchor"), ("basis", "bev_basis"), ("offset", "bev_offset")):
        np.testing.assert_allclose(data[a], features[b][selected], rtol=0, atol=0, equal_nan=True)
    points = placed(data, bundle["local"])
    scores = probability(bundle["classifier"], points["X"])
    result, control = {}, {}
    taus = (.5, 1., 2., 4.)
    for clip, record in zip(chosen_clips, points["clips"]):
        cid = clip["clip_id"]
        packed = evaluate(dict(points, clips=[record]), scores, 0, thresholds=taus)
        control[cid] = {}
        for label in CLASSES:
            current = np.concatenate([packed["arrays"][label, t] for t in taus], axis=1)
            expected = np.concatenate([cached["arrays"][label, t] for t in taus], axis=1)
            expected = expected[expected[:, 3] == record["scene"]]
            control[cid][label] = cached_span(current, expected)
        valid = set(record["rows"].tolist())
        result[cid] = [dict(track_id=int(features["track_id"][selected[i]]), label=str(data["label"][i]),
                            center=[*map(float, points["xy"][i]), 0.], score=float(scores[i]),
                            eligible=i in valid, feature_row=int(selected[i]))
                       for i in np.flatnonzero(features["clip"][selected] == cid)]

    # N's Metric3D head150 primary rows reuse M/A, which applies the S16 frozen oracle head.
    oracle_path = project / "runs/s16/heads/metric3d_v2.pkl"
    oracle_bundle = read(oracle_path)
    inputs.append(oracle_path)
    source = outputs / "s16_val/features/oracle_gt/metric3d_v2__native"
    paths = sorted(source.glob("shard*.npz"))
    with np.load(paths[0]) as f:
        names = f["names"].tolist()
    oracle = shards(source, ("X", "clip", "ann_token", "label", "track_id", "anchor", "bev_basis", "bev_offset", "true_xy"), inputs)
    choose = oracle["clip"] == CLIPS[0]
    oracle = {k: v[choose] for k, v in oracle.items()}
    oracle["names"] = names
    xz = predict(oracle_bundle["head"], oracle, "lidar_free")
    xy = np.einsum("nij,nj->ni", oracle["bev_basis"], xz) + oracle["bev_offset"]
    anchors = np.einsum("nij,nj->ni", oracle["bev_basis"], oracle["anchor"][:, [0, 2]]) + oracle["bev_offset"]
    base = shards(outputs / "s10_p1_unidepth_v2_val/features/oracle_gt/unidepth_v2__native",
                  ("clip", "ann_token"), inputs)
    error_path = project / "runs/s10/budget_9/A.pkl"
    inputs.append(error_path)
    cached_errors = read(error_path)["errors"]["Metric3D_primary150"]
    lookup = {(c, a): i for i, (c, a) in enumerate(zip(base["clip"], base["ann_token"]))}
    expected = np.array([cached_errors[lookup[c, a]] for c, a in zip(oracle["clip"], oracle["ann_token"])])
    errors = np.linalg.norm(xy - oracle["true_xy"], axis=1)
    np.testing.assert_allclose(errors, expected, rtol=0, atol=1e-6)
    oracle_objects = [dict(track_id=int(t), label=str(label), ann_token=str(token),
                           center=[*map(float, p), 0.], anchor=[*map(float, a), 0.], eligible=True,
                           error_m=float(e), cached_error_m=float(v))
                      for t, label, token, p, a, e, v in zip(oracle["track_id"], oracle["label"], oracle["ann_token"], xy, anchors, errors, expected)]
    value = dict(schema=2, box_threshold=.15, training_scenes=150, predictions=result,
                 oracle=dict(output_set="s16_val", source="oracle_gt", predictions=oracle_objects),
                 control=dict(passed=True, tolerance=1e-6, detector=control,
                              detector_cache_format="Class/scene streams without frame IDs. Full ordered per-frame vectors (scores, TP/ignore at all four radii) matched as contiguous spans; all matching spans retained.",
                              oracle=dict(n=len(errors), max_abs_error_difference_m=float(np.max(np.abs(errors-expected))),
                                          source="N_conditions.py -> budget_9/A.pkl Metric3D_primary150")),
                 provenance=dict(producer_commit=PIN, detector_training=bundle["training"],
                                 oracle_training=oracle_bundle["meta"], inputs=[identity(p) for p in dict.fromkeys(inputs)],
                                 application="Only three detector frames and day-frame oracle objects; frozen models applied, no refits; CAN speed retained"))
    json_write(args.out, value)
    print(json.dumps(value["control"], indent=2))


if __name__ == "__main__":
    main()
