"""Part A summary of experiment E8 (stream S12): camera pose and object localization for every frame variant.

  pose          eval/pose.py's measures for each run, with the run's own clip list (the strided variants see
                other frames): rotation and translation-direction error over frame pairs, AUC, and the pose scale
                against the LiDAR scale of the depth
  localization  from the per-object rows of eval/localization.py (run it first with --name): recall at 2 m and
                median BEV error per run and class, and paired differences against a base run, overall and by
                motion (box speed above 0.5 m/s), range and ego speed; scene bootstrap
Writes outputs/<set>/s12/report/<tag>/<table>.md and .json.
Usage: python analysis/parallax_frames.py pose <tag> <run>=<variant> [...]       e.g. vggt_n2=n2 vggt=n8
       python analysis/parallax_frames.py localization <tag> <rows name> <key> <base run> <run> [...]
         e.g. localization vggt s12_vggt_lidar center_prior vggt_n1/lidar vggt_n2/lidar ... vggt/lidar"""
import csv
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "datasets"), os.path.join(HERE, "..", "eval")]
from metrics import auc, cluster_bootstrap
from nuscenes_io import OUT, load_clips
from parallax_bootstrap import auc_samples, draw_weights, mean_samples, median_samples
from parallax_bootstrap import interval as scene_interval
from parallax_report import fmt, write

N_BOOT = 1000


def pose_table(tag, specs):
    from pose import evaluate
    md = ["# Camera pose against ego poses, per frame variant", "",
          ("eval/pose.py's measures on each run's own frames. Direction and AUC use frame pairs with a true baseline of "
          "at least 0.5 m. Pose scale / LiDAR scale: per clip, the scale implied by the baselines over the LiDAR-fitted "
          "depth scale (1: poses and depth share one scale). The n1 input has no pairwise pose metric. "
          "Rotation/direction/AUC intervals resample scenes (1000 draws)."), "",
          ("| run | frames | clips | pairs | rotation (deg) | pairs ≥ 0.5 m | direction (deg) | AUC@5 | AUC@30 | "
          "pose / LiDAR scale, median (IQR) | within 10% |"), "|---|---|---|---|---|---|---|---|---|---|---|"]
    data = {}
    for spec in specs:
        run, variant = spec.split("=")
        clips = load_clips(f"{OUT}/s12/clips_{variant}.json")
        rows = evaluate(run, clips)
        if rows is None:
            md.append(f"| {run} | {variant} | no poses |" + " |" * 8)
            continue
        rot, direction, both = (np.concatenate([r[k] for r in rows]) if rows else np.array([])
                                for k in ("rot", "direction", "both"))
        ratio = np.array([r["pose_scale"] / r["lidar_scale"] for r in rows
                          if np.isfinite(r["pose_scale"]) and np.isfinite(r["lidar_scale"])])
        data[run] = {"variant": variant, "clips": len(rows), "pairs": len(rot), "rot": float(np.median(rot)) if len(rot) else None,
                         "direction": float(np.median(direction)) if len(direction) else None,
                         "auc5": auc(both, 5), "auc30": auc(both, 30),
                         "scale_ratio": float(np.median(ratio)) if len(ratio) else None,
                         "within10": float(np.mean(np.abs(np.log(ratio)) < np.log(1.1))) if len(ratio) else None}
        q = (f"{np.median(ratio):.3f} ({np.percentile(ratio, 25):.3f}–{np.percentile(ratio, 75):.3f})" if len(ratio) else "–")
        scene_names = list(dict.fromkeys(c["scene"] for c in clips))
        weights = draw_weights(len(scene_names), N_BOOT)
        def interval(field, stat, digits, key=None, rows=rows, scene_names=scene_names, run=run, weights=weights):
            groups = [np.concatenate([r[field] for r in rows if r["scene"] == s])
                      if any(r["scene"] == s for r in rows) else np.array([]) for s in scene_names]
            values = np.concatenate(groups)
            if not len(values):
                return "–"
            ids = np.concatenate([np.full(len(g), i, int) for i, g in enumerate(groups)])
            if field == "both":
                boot = auc_samples(values, ids, weights, int(key.removeprefix("auc")))
                lo, hi = scene_interval(boot)
            elif np.isfinite(values).all():
                lo, hi = scene_interval(median_samples(values, ids, weights))
            else:
                lo, hi = cluster_bootstrap(groups, stat, N_BOOT)
            data[run][(key or field) + "_ci"] = [float(stat(values)), lo, hi]
            return fmt(stat(values), lo, hi, digits)
        rot_ci = interval("rot", np.median, 3)
        dir_ci = interval("direction", np.median, 2)
        auc5_ci = interval("both", lambda x: auc(x, 5), 3, "auc5")
        auc30_ci = interval("both", lambda x: auc(x, 30), 3, "auc30")
        md.append(f"| {run} | {variant} | {len(rows)} | {len(rot)} | {rot_ci} | {len(both)} | "
                  + f"{dir_ci} | {auc5_ci} | {auc30_ci} | {q} | "
                  + (f"{data[run]['within10']:.0%}" if len(ratio) else "–") + " |")
    write(tag, "pose", md, data)


def read_rows(name, run, key):
    with open(f"{OUT}/eval/oracle_gt/rows/{name}/{run.replace('/', '_')}__{key}.csv") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        r["err"] = float(r["err"])
        r["hit@2"] = r["hit@2"] == "True"
        r["range"] = float(r["range"])
        r["speed"] = None if r["speed"] in ("", "None") else float(r["speed"])
        r["ego_speed"] = float(r["ego_speed"])
    return rows


def localization_table(tag, name, key, base, runs):
    table = {run: read_rows(name, run, key) for run in [base] + runs}
    tokens = [r["ann_token"] for r in table[base]]
    assert all([r["ann_token"] for r in rows] == tokens for rows in table.values()), "runs must score the same objects"
    scenes = list(dict.fromkeys(c["scene"] for c in load_clips(f"{OUT}/s12/clips_common.json")))

    weights = draw_weights(len(scenes), N_BOOT)
    scene_ids = {s: i for i, s in enumerate(scenes)}

    def finite_median(a):
        a = a[np.isfinite(a)]
        return np.median(a) if len(a) else np.nan

    subsets = [("all", lambda r: True), ("moving", lambda r: r["speed"] is not None and r["speed"] > 0.5),
               ("static", lambda r: r["speed"] is not None and r["speed"] <= 0.5),
               ("range 0–20 m", lambda r: r["range"] < 20), ("range 20–50 m", lambda r: r["range"] >= 20),
               ("ego under 0.5 m/s", lambda r: r["ego_speed"] < 0.5), ("ego 0.5–5 m/s", lambda r: 0.5 <= r["ego_speed"] < 5),
               ("ego 5 m/s and more", lambda r: r["ego_speed"] >= 5)]
    md = [f"# Localization per frame variant (`{key}`, rows `{name}`)", "",
          (f"{len(tokens)} scored objects from {len(scenes)} scenes. Recall at 2 m and median BEV error with 95% "
          f"scene-bootstrap intervals ({N_BOOT} resamples); Δ: run minus {base} on the same objects (paired). "
          "Median error uses finite lifted predictions; recall counts failed lifts as misses."), "",
          "| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |",
          "|---|---|---|---|---|---|---|"]
    data = {}
    for label in ("car", "pedestrian"):
        for sub, keep in subsets:
            idx = [i for i, r in enumerate(table[base]) if r["label"] == label and keep(r)]
            if not idx:
                continue
            base_rows = [table[base][i] for i in idx]
            sc = np.array([scene_ids[r["scene"]] for r in base_rows])
            base_h = mean_samples([r["hit@2"] for r in base_rows], sc, weights)
            base_e = median_samples([r["err"] for r in base_rows], sc, weights)
            for run in [base] + runs:
                rows = [table[run][i] for i in idx]
                both = [dict(r, hb=table[base][i]["hit@2"], eb=table[base][i]["err"]) for r, i in zip(rows, idx)]
                r2 = 100 * np.mean([r["hit@2"] for r in rows])
                h = mean_samples([r["hit@2"] for r in rows], sc, weights)
                e = median_samples([r["err"] for r in rows], sc, weights)
                lo, hi = scene_interval(100 * h)
                err = finite_median(np.array([r["err"] for r in rows]))
                elo, ehi = scene_interval(e)
                cells = [fmt(r2, lo, hi, 0), fmt(err, elo, ehi, 2)]
                if run != base:
                    dh = r2 - 100 * np.mean([r["hb"] for r in both])
                    dlo, dhi = scene_interval(100 * (h - base_h))
                    de = err - finite_median(np.array([r["eb"] for r in both]))
                    delo, dehi = scene_interval(e - base_e)
                    cells += [fmt(dh, dlo, dhi, 0, sign=True), fmt(de, delo, dehi, 2, sign=True)]
                    data[f"{label}/{sub}/{run}"] = {"n": len(rows), "r2": [r2, lo, hi], "err": [err, elo, ehi],
                                                        "d_r2": [dh, dlo, dhi], "d_err": [de, delo, dehi]}
                else:
                    cells += ["", ""]
                    data[f"{label}/{sub}/{run}"] = {"n": len(rows), "r2": [r2, lo, hi], "err": [err, elo, ehi]}
                md.append(f"| {label} / {sub} | {run} | {len(rows)} | " + " | ".join(cells) + " |")
    write(tag, f"localization_{name}_{key}", md, data)


if __name__ == "__main__":
    if sys.argv[1] == "pose":
        pose_table(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "localization":
        localization_table(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6:])
    else:
        sys.exit(__doc__)
