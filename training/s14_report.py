"""S14 full-val paired scene-bootstrap tables. Usage: python training/s14_report.py --config PATH"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / d) for d in ("datasets", "eval", "training")]
from localization import context, evaluate
from nuscenes_io import OUT, frame, lidar_in_camera, load_clips
from s14_train import sha256, write
from scene_stats import pair_stats, row_stats

MODELS = ("unidepth_v2", "unidepth_v2_ft")
BINS = (("overall", 0, 80), ("0-10", 0, 10), ("10-20", 10, 20), ("20-30", 20, 30),
        ("30-40", 30, 40), ("40+", 40, 80))


def paired_depth(groups, n_boot=1000):
    """Point-pooled AbsRel and median pred/GT; resample identical scene indices."""
    def stat(g):
        a, b = (np.concatenate([x[k] for x in g]) for k in (0, 1))
        if not len(a):
            return np.full(6, np.nan)
        av, bv = np.mean(np.abs(a - 1)), np.mean(np.abs(b - 1))
        am, bm = np.median(a), np.median(b)
        return np.array([av, bv, bv - av, am, bm, bm - am])
    point = stat(groups)
    rng = np.random.default_rng(543)
    boot = [stat([groups[i] for i in idx]) for idx in rng.integers(len(groups), size=(n_boot, len(groups)))]
    boot = np.asarray(boot)
    ci = []
    for k in range(6):
        good = boot[:, k][np.isfinite(boot[:, k])]
        ci.append(np.percentile(good, [2.5, 97.5]).tolist() if len(good) else [float("nan")] * 2)
    return {"n": sum(len(x[0]) for x in groups), "n_scene_clusters": len(groups),
                "fields": ["absrel_zero", "absrel_ft", "absrel_delta", "ratio_zero", "ratio_ft", "ratio_delta"],
                "values": point.tolist(), "ci": ci}


def cell(value, ci):
    if not np.isfinite(value):
        return "NA"
    return f"{value:.4f} [{ci[0]:.4f}, {ci[1]:.4f}]"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    c = json.loads(Path(ap.parse_args().config).read_text())
    clips = load_clips()
    assert len(clips) == 2887 and len({x["scene"] for x in clips}) == 150
    scenes = sorted({x["scene"] for x in clips})
    scene_index = {s: i for i, s in enumerate(scenes)}
    depth = {name: [[] for _ in scenes] for name, _, _ in BINS}
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        uv, xyz = lidar_in_camera(f["token"])
        uv = np.round(uv).astype(int)
        z = xyz[:, 2]
        ratios = []
        for model in MODELS:
            with np.load(Path(OUT) / "recon" / model / f"{clip['clip_id']}.npz") as d:
                pred = cv2.resize(d["depth"], f["size"], interpolation=cv2.INTER_NEAREST)[uv[:, 1], uv[:, 0]]
            assert np.isfinite(pred).all() and (pred > 0).all()
            ratios.append((pred / z).astype(np.float64))
        for name, lo, hi in BINS:
            keep = (z >= lo) & (z < hi)
            depth[name][scene_index[clip["scene"]]].append(tuple(r[keep] for r in ratios))
    results = {"depth": {}, "localization": {}}
    md = ["# S14: in-domain single-image UniDepth V2", "",
          ("Full official val: 2887 CAM_FRONT clips, 150 scenes. LiDAR-free at inference; "
          "fine-tuned depth model trained with nuScenes LiDAR depth (train scenes only). "
          "Oracle masks, given intrinsics, native metric scale, single reference image. "
          "Last step 20000, seed 543; no val selection or learned lifting head."), "",
          ("Point-pooled depth metrics at occlusion-filtered keyframe LiDAR pixels. Ratio = median predicted / LiDAR z-depth. "
          "95% percentile intervals: 1000 scene resamples, paired FT minus zero-shot; empty scene clusters retained. "
          "Depth 40+ is [40,80) m; localization uses the scorer's car <=50 m and pedestrian <=40 m limits."), "",
          "| Range m | Points | Zero AbsRel | FT AbsRel | Paired delta | Zero ratio | FT ratio | Paired delta |",
          "|---|---:|---|---|---|---|---|---|"]
    for name, _, _ in BINS:
        groups = [tuple(np.concatenate([x[k] for x in group]) if group else np.empty(0) for k in (0, 1))
                  for group in depth[name]]
        stats = paired_depth(groups)
        results["depth"][name] = stats
        md.append(f"| {name} | {stats['n']} | " + " | ".join(cell(v, ci) for v, ci in zip(stats["values"], stats["ci"])) + " |")
    del depth
    ctx = {clip["clip_id"]: context(clip) for clip in clips}
    for key in ("center", "center_prior"):
        rows = [evaluate(f"{model}/native", key, "oracle_gt", clips, ctx)[0] for model in MODELS]
        write(Path(c["run"]) / f"rows_{key}.json", rows)
        md += ["", f"## Oracle localization: {key}", "",
               ("R@1/R@2 are fractions; median error (m) is over finite lifted predictions; "
               "missing predictions remain misses in recall denominators."), "",
               "| Class/range | N | Zero R@1 | FT R@1 | Delta R@1 | Zero R@2 | FT R@2 | Delta R@2 | Zero med m | FT med m | Delta med m |",
               "|---|---:|---|---|---|---|---|---|---|---|---|"]
        results["localization"][key] = {}
        for label in ("car", "pedestrian"):
            for name, lo, hi in BINS:
                subsets = [[r for r in rs if r["label"] == label and lo <= r["range"] < hi] for rs in rows]
                a, b = (row_stats(rs, scenes) for rs in subsets)
                delta = pair_stats(subsets[1], subsets[0], scenes)
                results["localization"][key][f"{label}/{name}"] = {"zero": a, "ft": b, "delta": delta}
                cells = [cell(stats[f]["value"], stats[f]["ci"])
                         for f in ("hit@1", "hit@2", "err") for stats in (a, b, delta)]
                md.append(f"| {label}/{name} | {a['n']} | " + " | ".join(cells) + " |")
    d = results["depth"]["overall"]
    car = results["localization"]["center_prior"]["car/overall"]
    ped = results["localization"]["center_prior"]["pedestrian/overall"]
    md += ["", (f"Fine-tuning changes raw full-val AbsRel from {d['values'][0]:.4f} to {d['values'][1]:.4f}. "
           f"With center_prior, car R@2 changes from {car['zero']['hit@2']['value']:.4f} to {car['ft']['hit@2']['value']:.4f}, "
           f"and pedestrian R@2 from {ped['zero']['hit@2']['value']:.4f} to {ped['ft']['hit@2']['value']:.4f}. "
           "The paired intervals above quantify uncertainty, including the separate range bins. "
           "These geometric lifting results do not establish whether a multi-frame model is needed; "
           "that requires the matched S7 and S10 comparisons."), ""]
    deviations = (Path(c["run"]) / "DEVIATIONS.md").read_text()
    md += [deviations, "", ("Exact configuration, splits, base/checkpoint hashes, dependencies, dirty state, "
           "commands and GPU-hours: `$P/runs/s14/`. Training monitor is held-out train only; "
           "no fitted head is trained by S14.")]
    doc = ROOT / "docs/results/s14"
    doc.mkdir(parents=True, exist_ok=True)
    report = "\n".join(md) + "\n"
    (doc / "README.md").write_text(report)
    (Path(c["run"]) / "README.md").write_text(report)
    write(Path(c["run"]) / "tables.json", results)
    write(Path(c["run"]) / "report_inputs.json", {"clips_sha256": sha256(Path(OUT) / "clips.json"),
                                                       "checkpoint_sha256": sha256(c["checkpoint"]), "config": c})
    print("S14 final tables written", flush=True)


if __name__ == "__main__":
    main()
