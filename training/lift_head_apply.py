"""Apply learned lifting heads (training/lift_head_train.py) to a set and write their centres as extra keys in
lifted-format files, so that eval/localization.py and eval/centers.py score them like any other centre key.
For every clip of this set that is not in a scene the heads were trained on: the source lifted JSON of <run>
(from --src, with every key it has) plus, for each object with features, one key per head in the reference ego
frame (`center_head`: GBT on all features, `center_head_mlp`, `center_head_<feature set>`, `center_head_shuffled`).
With --cross, the GBT heads of other runs (all features, without the scale group, without quantiles and ring) are
applied to this run's features: `center_head[_no_scale|_no_depth_shape]_x_<model>_<scale>` (a head trained on one
model's depth or scale used with another's). Clips of training scenes are not written.
Writes $OUT/lifted/<mask_source>/<model>/<scale_method>+head/<clip_id>.json (docs/interfaces.md)
--positive-control adds `control_truth`: the true centre through the same target decoding and frame change, which
must score near 0 m (schema-2 targets compensate camera pitch at the retained anchor height).
Usage: python training/lift_head_apply.py <model>/<scale_method> --src <set> --heads <set>
           [--cross <model>/<scale_method> ...] [--mask-source oracle_gt] [--positive-control]"""
import argparse
import hashlib
import json
import os
import pickle
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval", f"{CODE}/geometry", f"{CODE}/training"]
from lift_head import decode, tier_of
from lift_head_features import load, run_dir
from nuscenes_io import OUT, ROOT, cam_to_ego, frame, load_clips


def load_heads(heads_set, run, mask_source):
    path = f"{ROOT}/outputs/{heads_set}/heads/{mask_source}/{run_dir(run)}/heads.pkl"
    with open(path, "rb") as fh:
        raw = fh.read()
    bundle = pickle.loads(raw)
    bundle["meta"].update(path=path, sha256=hashlib.sha256(raw).hexdigest())
    return bundle


def predict(head, d, tier=None):
    """Camera BEV (n, 2) of the centres a head predicts for the feature rows d."""
    names = list(d["names"])
    cols = ["ego_speed_can" if tier == "lidar_free" and c == "ego_speed" else c for c in head.cols]
    X = d["X"].astype(float)[:, [names.index(c) for c in cols]]
    return decode(d["anchor"][:, [0, 2]], head.predict(X))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run")
    ap.add_argument("--src", required=True, help="output set whose lifted run is extended")
    ap.add_argument("--heads", required=True, help="output set holding the trained heads")
    ap.add_argument("--cross", nargs="*", default=[])
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--head-mask-source", help="training mask source, when transferring oracle heads to detector masks")
    ap.add_argument("--output-suffix", default="head", help="distinct frozen variant, e.g. head_oracle or head_detector")
    ap.add_argument("--positive-control", action="store_true", help="also write `control_truth` (ground truth)")
    ap.add_argument("--procedural-training-probe", action="store_true", help="explicit train-input smoke; restricted to s10_deployprobe_* sets, NaN targets and suffix probe")
    args = ap.parse_args()
    d = load(args.run, args.mask_source)
    if args.procedural_training_probe:
        assert os.path.basename(OUT).startswith("s10_deployprobe_") and args.output_suffix == "probe"
        assert not args.positive_control and np.isnan(d["target"]).all() and (d["ann_token"] == "").all()
    own = load_heads(args.heads, args.run, args.head_mask_source or args.mask_source)
    heads = dict(own["heads"])
    if os.path.exists(os.path.join(os.path.dirname(ROOT), "runs/s10/BUDGET_ACTIVE")) and args.mask_source == "gdino2_sam2":
        heads = {k: v for k, v in heads.items() if k == "center_head"}
    fields = ("run", "tier", "split", "n_objects", "n_scenes", "commit", "path", "sha256")
    info = {"own": {k: own["meta"].get(k) for k in fields}}
    trained_on = set(own["meta"]["scenes"])
    for other in args.cross:
        b = load_heads(args.heads, other, args.head_mask_source or args.mask_source)
        for key in ("center_head", "center_head_no_scale", "center_head_no_depth_shape"):
            heads[f"{key}_x_{run_dir(other).replace('__', '_')}"] = b["heads"][key]
        info[other] = {k: b["meta"].get(k) for k in fields}
        trained_on |= set(b["meta"]["scenes"])
    pred = {key: predict(h, d, tier_of(args.run)) for key, h in heads.items()}
    if args.positive_control:  # the true target through the same decoding and frame change: must score ~0 m
        pred["control_truth"] = decode(d["anchor"][:, [0, 2]], d["target"])
    row_of = {(c, int(t)): i for i, (c, t) in enumerate(zip(d["clip"], d["track_id"]))}

    tag = f"{args.mask_source}/{args.run}+{args.output_suffix}"
    os.makedirs(f"{OUT}/lifted/{tag}", exist_ok=True)
    written = skipped = 0
    for clip in load_clips():
        if clip["scene"] in trained_on and not args.procedural_training_probe:
            skipped += 1
            continue
        with open(f"{ROOT}/outputs/{args.src}/lifted/{args.mask_source}/{args.run}/{clip['clip_id']}.json") as fh:
            lifted = json.load(fh)
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        for o in lifted["objects"]:
            if o["label"] not in ("car", "pedestrian"):
                continue  # other masks supply occlusion context; these heads have no targets for their classes
            i = row_of.get((clip["clip_id"], int(o["track_id"])))
            if i is None:
                continue
            y = d["anchor"][i, 1]  # the head predicts BEV; the anchor's height is kept
            for key, xz in pred.items():
                if np.isfinite(xz[i]).all():
                    o[key] = cam_to_ego(f, np.array([xz[i, 0], y, xz[i, 1]])).tolist()
        lifted.update(scale_method=lifted["scale_method"] + "+" + args.output_suffix, head=info, head_src=args.src)
        if args.procedural_training_probe:
            lifted["procedural_training_probe"] = True
        with open(f"{OUT}/lifted/{tag}/{clip['clip_id']}.json", "w") as fh:
            json.dump(lifted, fh)
        written += 1
    print(f"{tag}: {written} clips written, {skipped} clips of training scenes left out; keys {sorted(pred)}")
