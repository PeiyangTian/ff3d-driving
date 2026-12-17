"""Predicted camera poses against the dataset's ego poses, per clip.

Reads `cam_to_world` (T, 4, 4) from outputs/recon/<model>/<clip_id>.npz. A model without it is skipped.
Ground truth is the ego pose at each image timestamp times the calibrated camera extrinsics. nuScenes
ego poses come from localisation in a map with translation z fixed at 0, so height changes of the car are
missing from the ground truth and show up as error here. The rotations are full 3D (tilt up to 4 degrees
in our clips).

  rotation     error of the relative rotation over all frame pairs (deg)
  direction    angle between predicted and true translation direction, over pairs whose true baseline is at
               least 0.5 m; the direction of a smaller motion is not defined (deg)
  AUC@t        area under the accuracy curve of max(rotation, direction) up to t degrees, over those pairs
  ATE          camera position error after a Sim(3) alignment, for clips where the camera moved 1 m or more
  pose scale   metres per model unit from the baselines: a scale source that needs odometry but no LiDAR.
               Compared with the LiDAR-fitted scale when outputs/lifted/oracle_gt/<model>/lidar exists.
Writes outputs/eval/pose.md (another name with --name or FF3D_EVAL_NAME).
Usage: python eval/pose.py <model> [...] [--name NAME]"""
import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from metrics import ate_rmse, auc, relative_pose_errors  # noqa: E402
from nuscenes_io import OUT, frame, load_clips  # noqa: E402

MIN_BASELINE, MIN_TRAVEL = 0.5, 1.0  # metres


def evaluate(model, clips):
    rows = []
    for clip in clips:
        path = f"{OUT}/recon/{model}/{clip['clip_id']}.npz"
        with np.load(path) as r:
            if "cam_to_world" not in r:
                return None
            pred = r["cam_to_world"]
        frames = [frame(t) for t in clip["sample_data_tokens"]]
        gt = np.stack([f["T_global_ego"] @ f["T_ego_sensor"] for f in frames])
        used = np.isfinite(pred).all((1, 2))  # frames the model actually saw
        pred, gt = pred[used], gt[used]
        if len(pred) < 2:
            continue
        rot, direction, base = relative_pose_errors(pred, gt, MIN_BASELINE)
        valid = np.isfinite(direction)
        travel = float(np.linalg.norm(gt[-1, :3, 3] - gt[0, :3, 3]))
        row = dict(clip=clip["clip_id"], scene=clip["scene"], travel=travel, rot=rot, direction=direction[valid],
                   both=np.maximum(rot, direction)[valid], ate=np.nan, pose_scale=np.nan, lidar_scale=np.nan)
        if travel >= MIN_TRAVEL:
            row["ate"], _ = ate_rmse(pred, gt)
        if valid.any():
            n = len(pred)
            steps = np.array([np.linalg.norm((np.linalg.inv(pred[i]) @ pred[j])[:3, 3]) for i in range(n) for j in range(i + 1, n)])
            row["pose_scale"] = float(np.median(base[valid] / steps[valid]))
        lifted = f"{OUT}/lifted/oracle_gt/{model}/lidar/{clip['clip_id']}.json"
        if os.path.exists(lifted):
            with open(lifted) as fh:
                row["lidar_scale"] = json.load(fh)["scale"]
        rows.append(row)
    return rows


def cat(rows, key):
    return np.concatenate([r[key] for r in rows]) if rows else np.array([])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("models", nargs="+")
    ap.add_argument("--name", default=os.environ.get("FF3D_EVAL_NAME", "pose"))
    args = ap.parse_args()
    clips = load_clips()
    md = [f"# Camera pose against ego poses, {len(clips)} clips", "",
          f"Frame pairs within a clip. Direction and AUC use pairs with a true baseline of at least {MIN_BASELINE} m; "
          f"ATE uses clips where the camera moved at least {MIN_TRAVEL} m. Medians unless noted.", "",
          "| model / clips | clips | rotation (deg) | pairs with baseline | direction (deg) | AUC@5 | AUC@15 | AUC@30 | ATE (m) |",
          "|---|---|---|---|---|---|---|---|---|"]
    scale_md = ["", "## Scale from the baselines", "",
                "Pose scale is the median of true baseline / predicted baseline per clip (metres per model unit). A "
                "model with metric poses has 1. The last columns compare it with the LiDAR-fitted depth scale of the "
                "same clip: 1 means poses and depth share one scale.", "",
                "| model | clips | pose scale, median (IQR) | pose scale / LiDAR scale, median (IQR) | clips within 10% |",
                "|---|---|---|---|---|"]
    for model in args.models:
        rows = evaluate(model, clips)
        if rows is None:
            md.append(f"| {model} | no `cam_to_world` in the cache, skipped |" + " |" * 7)
            continue
        for name, sel in (("all", rows), ("camera moved", [r for r in rows if r["travel"] >= MIN_TRAVEL]),
                          ("camera still", [r for r in rows if r["travel"] < MIN_TRAVEL])):
            rot, direction, both = cat(sel, "rot"), cat(sel, "direction"), cat(sel, "both")
            ate = np.array([r["ate"] for r in sel])
            ate = ate[np.isfinite(ate)]
            cells = [f"{len(sel)}", f"{np.median(rot):.2f}" if len(rot) else "–", f"{len(both)}"]
            cells += [f"{np.median(direction):.2f}", f"{auc(both, 5):.3f}", f"{auc(both, 15):.3f}", f"{auc(both, 30):.3f}"] \
                if len(both) else ["–"] * 4
            cells.append(f"{np.median(ate):.3f}" if len(ate) else "–")
            md.append(f"| {model} / {name} | " + " | ".join(cells) + " |")
        ok = [r for r in rows if np.isfinite(r["pose_scale"])]
        ps = np.array([r["pose_scale"] for r in ok])
        ratio = np.array([r["pose_scale"] / r["lidar_scale"] for r in ok if np.isfinite(r["lidar_scale"])])
        q = lambda a: f"{np.median(a):.3f} ({np.percentile(a, 25):.3f}–{np.percentile(a, 75):.3f})"  # noqa: E731
        scale_md.append(f"| {model} | {len(ok)} | {q(ps) if len(ps) else '–'} | {q(ratio) if len(ratio) else '–'} | "
                        + (f"{np.mean(np.abs(np.log(ratio)) < np.log(1.1)):.0%}" if len(ratio) else "–") + " |")
    md += scale_md
    os.makedirs(f"{OUT}/eval", exist_ok=True)
    with open(f"{OUT}/eval/{args.name}.md", "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))
