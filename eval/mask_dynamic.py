"""E4 paired diagnostics on an immutable declared list; all intervals resample scenes jointly.

Usage: python eval/mask_dynamic.py vggt vggt_s9_oracle_ctx_mean --out /run/table [--boot 1000]
Requires standard oracle_gt lifting for lidar, ego_motion and ground_plane for both models.
Pose/depth are macro clip diagnostics using the same primitives as eval/pose.py and eval/depth.py.
Depth uses a common static-background pixel set excluding ALL annotated movable boxes, the scored
oracle masks and (when present) S3 movable union. No masked variant can alter its evaluation support.
Dynamic share is the mean oracle-moving projected-box share over all 8 frames; ref share is also
recorded. Ego stationary means speed <0.5 m/s. Scale within10 follows 1/1.1 < ratio < 1.1.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry"), str(CODE / "eval")]
import s9_utils as helpers
from localization import context
from localization import evaluate as localization
from metrics import auc, depth_errors
from nuscenes_io import OUT, clip_info, frame, lidar_in_camera, load_clips
from pose import evaluate as pose
from s9_reporting import (
    TIER_NOTE,
    annotate_rows,
    coverage_info,
    coverage_text,
    render_tables,
    signed_extremes,
)


def read_scale(model, method, clip_id):
    path = Path(OUT) / f"lifted/oracle_gt/{model}/{method}/{clip_id}.json"
    value = json.loads(path.read_text())["scale"]
    return float(value) if value is not None and np.isfinite(value) and value > 0 else np.nan


def diagnostics(model, clips, poses, support):
    result = {}
    for clip in clips:
        cid = clip["clip_id"]
        p = poses[cid]
        row = {"rotation_deg": float(np.median(p["rot"])),
                   "direction_deg": float(np.median(p["direction"])) if len(p["direction"]) else np.nan,
                   "ate_m": p["ate"]}
        for threshold in (5, 15, 30):
            row[f"auc{threshold}"] = auc(p["both"], threshold)
        lidar = read_scale(model, "lidar", cid)
        for method in ("ego_motion", "ground_plane"):
            scale = read_scale(model, method, cid)
            ratio = scale / lidar
            row[f"{method}_available"] = float(np.isfinite(ratio))
            row[f"{method}_ratio"] = ratio
            row[f"{method}_abs_log_ratio"] = abs(np.log(ratio))
            row[f"{method}_within10"] = float(abs(np.log(ratio)) < np.log(1.1)) if np.isfinite(ratio) else np.nan
        size, u, v, z, static = support[cid]
        with np.load(Path(OUT) / "recon" / model / (cid + ".npz")) as cache:
            depth = cv2.resize(cache["depth"], size, interpolation=cv2.INTER_NEAREST)[v, u] * lidar
        valid = static & np.isfinite(depth) & (depth > 0) & (z > 0)
        for lo, hi in ((0, 80), (0, 10), (10, 20), (20, 30), (30, 50)):
            selected = valid & (z >= lo) & (z < hi)
            errors = depth_errors(depth[selected], z[selected])
            row[f"depth_n_{lo}_{hi}"] = errors["n"]
            for name in ("abs_rel", "delta1", "median_ratio"):
                row[f"depth_{name}_{lo}_{hi}"] = errors[name]
        result[cid] = row
    return result


def groups(rows):
    yield "all", rows
    for label in ("none", "0-2%", "2-10%", ">10%"):
        yield "dynamic/" + label, [r for r in rows if r["dynamic_bin"] == label]
    for label in ("stationary", "moving"):
        yield "ego/" + label, [r for r in rows if r["ego_motion"] == label]
    for dynamic in ("none", "0-2%", "2-10%", ">10%"):
        for ego in ("stationary", "moving"):
            yield f"dynamic/{dynamic}/ego/{ego}", [r for r in rows if r["dynamic_bin"] == dynamic and r["ego_motion"] == ego]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("baseline")
    ap.add_argument("masked")
    ap.add_argument("--out", required=True)
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--unit", choices=("scene",), default="scene")
    args = ap.parse_args()
    if any(k in __import__("os").environ for k in ("FF3D_SHARDS", "FF3D_SHARD")):
        ap.error("Unset sharding for aggregate evaluation")
    clips = load_clips()
    scene_order = list(dict.fromkeys(c["scene"] for c in clips))
    coverage = coverage_info(clips)
    ctx, support, attributes = {}, {}, {}
    for clip in clips:
        cid, ref = clip["clip_id"], clip["ref_index"]
        f = frame(clip["sample_data_tokens"][ref])
        with np.load(Path(OUT) / "masks/s9_oracle_moving_v1" / (cid + ".npz")) as masks:
            moving, annotated = masks["movable_union"], masks["annotated_union"][ref]
        covered = annotated.copy()
        with np.load(Path(OUT) / "masks/oracle_gt" / (cid + ".npz")) as masks:
            covered |= masks["masks"][ref].any(0)
        det = Path(OUT) / "masks/movable_union_gdino_v1" / (cid + ".npz")
        if not det.exists():
            raise FileNotFoundError(f"Common static support requires S3 union: {det}")
        with np.load(det) as masks:
            covered |= masks["movable_union"][ref]
        background = ~helpers.dilated(covered)
        uv, xyz = lidar_in_camera(f["token"])
        u, v = np.round(uv).astype(int).T
        support[cid] = f["size"], u, v, xyz[:, 2], background[v, u]
        info = clip_info(clip)
        share = float(moving.mean())
        attributes[cid] = {"clip": cid, "scene": clip["scene"], "dynamic_share": share,
                               "ref_dynamic_share": float(moving[ref].mean()), "dynamic_bin": helpers.dynamic_bin(share),
                               "ego_speed": info["ego_speed"], "ego_motion": "stationary" if info["ego_speed"] < .5 else "moving"}
        ctx[cid] = context(clip)
    models = (args.baseline, args.masked)
    rows_by_model = {}
    for model in models:
        poses = {r["clip"]: r for r in pose(model, clips)}
        rows_by_model[model] = diagnostics(model, clips, poses, support)
    rows = []
    for cid, attr in attributes.items():
        row = dict(attr)
        for index, model in enumerate(models):
            row.update({f"{key}_{index}": value for key, value in rows_by_model[model][cid].items()})
        row["scale_tiers"] = "pose/ego: odometry upper bound; depth: LiDAR; ground: LiDAR-free; scale ratios: LiDAR reference"
        row["evaluation_set"], row["partial_cohort"] = coverage["set"], coverage["partial"]
        rows.append(row)
    path = Path(args.out)
    path.mkdir(parents=True, exist_ok=True)
    with (path / "clips.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = []
    metrics = [k for k in rows_by_model[models[0]][clips[0]["clip_id"]] if not k.startswith("depth_n_")]
    for split, selected in groups(rows):
        for metric in metrics:
            summary.append(dict(split=split, metric=metric, unit="clip", **helpers.scene_paired(
                [[r[f"{metric}_0"], r[f"{metric}_1"]] for r in selected], [r["scene"] for r in selected],
                boot=args.boot, scene_order=scene_order)))
    if "_ctx_" in args.masked:
        for scale in ("lidar", "ego_motion", "ground_plane"):
            paired_objects = []
            a, b = (localization(f"{m}/{scale}", "center_prior", "oracle_gt", clips, ctx)[0] for m in models)
            for left, right in zip(a, b):
                assert (left["clip"], left["ann_token"]) == (right["clip"], right["ann_token"])
                speed = left["speed"]
                row = dict(attributes[left["clip"]], label=left["label"],
                           motion="unknown" if speed is None else "moving" if speed > .5 else "static")
                for index, source in enumerate((left, right)):
                    row[f"err_{index}"] = source["err"]
                    for tau in (.5, 1, 2, 4):
                        row[f"recall{tau}_{index}"] = float(source[f"hit@{tau:g}"])
                paired_objects.append(row)
            for split, selected in groups(paired_objects):
                for label in ("car", "pedestrian"):
                    for motion in ("all", "static", "moving", "unknown"):
                        sel = [r for r in selected if r["label"] == label and (motion == "all" or r["motion"] == motion)]
                        for metric in ("err", "recall0.5", "recall1", "recall2", "recall4"):
                            summary.append(dict(split=f"{split}/{label}/{motion}/{scale}", metric=metric, unit="object",
                                                **helpers.scene_paired([[r[f"{metric}_0"], r[f"{metric}_1"]] for r in sel],
                                                                      [r["scene"] for r in sel],
                                                                      stat=np.median if metric == "err" else np.mean,
                                                                      boot=args.boot, scene_order=scene_order)))
    annotate_rows(summary)
    helpers.json_write(path / "summary.json", summary)
    manifest = helpers.metadata(dict(vars(args), clips=clips, coverage=coverage, scale_tier_note=TIER_NOTE, bootstrap_seed=0,
                       aggregation="macro clip for diagnostics; pooled objects for localization",
                       depth_support="annotated movable boxes + oracle scored masks + S3 union, dilated 5px"))
    helpers.json_write(path / "manifest.json", manifest)
    render_tables(path, summary, manifest)
    # Full split cells, including explicit n=0, stay machine-readable.
    with (path / "splits.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    fig.suptitle(coverage_text(coverage) + "\nPose/ego-scale: odometry upper bound; ego ratio has LiDAR reference", fontsize=9)
    for ax, metric in zip(axes, ("rotation_deg", "ate_m", "ego_motion_abs_log_ratio")):
        for ego, marker in (("stationary", "x"), ("moving", "o")):
            selected = [r for r in rows if r["ego_motion"] == ego]
            ax.scatter([r["dynamic_share"]*100 for r in selected],
                       [r[f"{metric}_1"]-r[f"{metric}_0"] for r in selected], marker=marker, label=ego)
        ax.axhline(0, color="gray", lw=1)
        ax.set(xlabel="Mean moving-box share (%)", ylabel="Variant - baseline " + metric)
    axes[0].legend()
    fig.tight_layout()
    fig.savefig(path / "changes.png", dpi=160)
    plt.close(fig)
    extremes, extreme_counts = {}, {}
    for metric in ("rotation_deg", "direction_deg", "ate_m", "ego_motion_abs_log_ratio", "depth_abs_rel_0_80"):
        extremes[metric], extreme_counts[metric] = signed_extremes(rows, metric)
    helpers.json_write(path / "extremes.json", extremes)
    helpers.json_write(path / "extremes_counts.json", extreme_counts)
    print(path / "table.md")


if __name__ == "__main__":
    main()
