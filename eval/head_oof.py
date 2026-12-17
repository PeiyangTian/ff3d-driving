"""Export S10's existing scene-grouped out-of-fold head predictions for S8 noise calibration.

Usage: python eval/head_oof.py --cv /.../heads/oracle_gt/vggt__lidar/cv.json
         --clips /.../traincal_clips.json --run vggt/lidar
Writes only the current S8 output set's lifted/oracle_gt/<run>+head files. No model is trained here.
The encoded predictions, anchor height and decoding match S10's lift_head_train/apply implementation.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "datasets"))


def decode(anchor, target):
    anchor, target = np.asarray(anchor, float), np.asarray(target, float)
    rho = np.hypot(anchor[:, 0], anchor[:, 2]) * np.exp(target[:, 0])
    bearing = np.arctan2(anchor[:, 0], anchor[:, 2]) + target[:, 1]
    return np.column_stack([rho * np.sin(bearing), anchor[:, 1], rho * np.cos(bearing)])


def audit(data, meta, permitted):
    scenes, fold = data["scene"].astype(str), data["fold"]
    assert meta["split"] in ("train", "mini_train") and set(scenes) <= set(permitted), "OOF split leakage"
    assert set(scenes) == set(meta["scenes"]) and len(scenes) == meta["n_objects"]
    assert len({(str(c), str(a)) for c, a in zip(data["clip"], data["ann_token"])}) == len(scenes)
    assert len(np.unique(fold)) == meta["folds"] >= 2
    order = np.random.default_rng(meta["seed"]).permutation(sorted(set(scenes)))
    expected = {scene: i % meta["folds"] for i, scene in enumerate(order)}
    assert np.array_equal(fold, [expected[s] for s in scenes]), "OOF folds are not grouped by scene"
    assert data["anchor"].shape == (len(scenes), 3) and data["center_head"].shape == (len(scenes), 2)
    assert np.isfinite(data["center_head"]).all() and np.isfinite(data["anchor"]).all()
    positive = decode(data["anchor"], data["target"])[:, [0, 2]]
    maximum = float(np.max(np.linalg.norm(positive - data["true_xz"], axis=1)))
    assert maximum < 1e-5, "S10 target decoding positive control failed"
    return maximum


def main():
    from nuscenes.utils.splits import create_splits_scenes
    from nuscenes_io import OUT, cam_to_ego, frame
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cv", type=Path, required=True)
    ap.add_argument("--clips", type=Path, required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    assert Path(OUT).name.startswith("s8_"), "OOF export must use an S8-owned output set"
    cv = json.loads(args.cv.read_text())
    meta = cv["meta"]
    split = "mini_train" if args.smoke else "train"
    assert meta["split"] == split and meta["run"] == args.run
    oof = args.cv.with_name("oof.npz")
    with np.load(oof) as archive:
        data = {k: archive[k] for k in archive.files}
    maximum = audit(data, meta, create_splits_scenes()[split])
    weights = args.cv.with_name("heads.pkl")
    assert hashlib.sha256(weights.read_bytes()).hexdigest() == meta["sha256"]
    decoded = decode(data["anchor"], data["center_head"])
    rows = {(str(c), str(a)): i for i, (c, a) in enumerate(zip(data["clip"], data["ann_token"]))}
    source = Path(meta["features_from"])
    output = Path(OUT) / "lifted/oracle_gt" / (args.run + "+head")
    output.mkdir(parents=True, exist_ok=True)
    clips = json.loads(args.clips.read_text())
    written = observations = 0
    for clip in clips:
        if clip["scene"] not in meta["scenes"]:
            continue
        cid = clip["clip_id"]
        original = source / "lifted/oracle_gt" / args.run / f"{cid}.json"
        if not original.exists():
            continue
        target = output / f"{cid}.json"
        if target.exists():
            continue
        lifted = json.loads(original.read_text())
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        for obj in lifted["objects"]:
            # Never retain a full-fit head from a reused input file as an OOF measurement.
            for key in list(obj):
                if key.startswith("center_head"):
                    obj.pop(key)
            index = rows.get((cid, obj.get("gt_ann_token")))
            if index is not None:
                assert str(data["scene"][index]) == clip["scene"] and str(data["label"][index]) == obj["label"]
                obj["center_head"] = cam_to_ego(f, decoded[index]).tolist()
                obj["head_oof_fold"] = int(data["fold"][index])
                observations += 1
        lifted.update(scale_method=lifted["scale_method"] + "+head", head_prediction_role="out_of_fold",
                      oof_source=str(oof), head_sha256=meta["sha256"])
        temporary = target.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(lifted))
        os.replace(temporary, target)
        written += 1
    (output / "_oof_provenance.json").write_text(json.dumps(dict(
        cv=str(args.cv), cv_sha256=hashlib.sha256(args.cv.read_bytes()).hexdigest(),
        oof=str(oof), oof_sha256=hashlib.sha256(oof.read_bytes()).hexdigest(), head_sha256=meta["sha256"],
        upstream_commit=meta["commit"], split=split, folds=meta["folds"], seed=meta["seed"],
        positive_control_max_camera_xz_error_m=maximum, written_clips=written, observations=observations,
        note="OOF for the CV-selected head settings; CV is not nested; no val data used"), indent=1) + "\n")


if __name__ == "__main__":
    main()
