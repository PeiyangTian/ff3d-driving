"""Planner item (d), queued after S7 val tables. Two attempts per step; no LLM polling.

Same held-out-train-selected metric checkpoint, native scale, reference-only versus eight-frame inference.
Training used eight-frame source clips with random 2--8 contiguous-frame subsets per optimizer update.
"""
import csv
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

import budget_s7 as b
import evaluate_s7 as e

ONE, EIGHT = "vggt_ft_metric_1frame", "vggt_ft_metric"
NOTE = ("The same checkpoint and native metric scale are used for both runs. Fine-tuning used 8-frame source clips, "
        "with 2–8 contiguous frames sampled per training update. This comparison changes inference context only. "
        "Motion uses the standard scorer's ground-truth xy speed: moving >0.5 m/s; static <=0.5 m/s; unknown speed is included only in all. "
        "Native scale is LiDAR-free at inference; fine-tuning used LiDAR supervision. Intervals use 1000 paired scene resamples, seed 543.\n")


def read_rows(path):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["err"] = float(r["err"])
        try:
            r["speed"] = float(r["speed"])
        except (ValueError, TypeError):
            r["speed"] = np.nan
        for t in ("0.5", "1", "2", "4"):
            r[f"hit@{t}"] = float(r[f"hit@{t}"].lower() == "true")
    return rows


def motion(speed, mode):
    return mode == "all" or bool(np.isfinite(speed) and ((speed > 0.5) if mode == "moving" else (speed <= 0.5)))


def report(clips, out, docs):
    import cv2
    sys.path[:0] = [str(e.W / "eval"), str(e.W / "datasets")]
    from scene_stats import interval, pair_stats, row_stats
    from nuscenes_io import frame, lidar_in_camera
    scenes = sorted({c["scene"] for c in clips})
    rows_dir = out / "eval/oracle_gt/rows/s7_oneframe"
    result = {}; md = ["# One-frame versus eight-frame localization", "", NOTE, "",
        "| centre | class | motion | objects | scenes | 1-frame R@2 [CI] | 8-frame R@2 [CI] | paired delta R@2 [CI] | paired delta median error m [CI] |",
        "|---|---|---|---|---|---|---|---|---|---|"]
    reference_rows = None
    for key in e.KEYS.split(","):
        a = read_rows(rows_dir / f"{ONE}_native__{key}.csv")
        z = read_rows(rows_dir / f"{EIGHT}_native__{key}.csv")
        if key == "center_prior":
            reference_rows = z
        for label in ("car", "pedestrian"):
            for mode in ("all", "static", "moving"):
                x = [r for r in a if r["label"] == label and motion(r["speed"], mode)]
                y = [r for r in z if r["label"] == label and motion(r["speed"], mode)]
                if not x:
                    continue
                sx, sy, diff = row_stats(x, scenes), row_stats(y, scenes), pair_stats(x, y, scenes)
                result[f"{key}|{label}|{mode}"] = dict(one=sx, eight=sy, paired_one_minus_eight=diff)
                md.append(f"| {key} | {label} | {mode} | {len(x)} | {len(scenes)} | {sx['hit@2']} | {sy['hit@2']} | {diff['hit@2']} | {diff['err']} |")
    (docs / "localization_1_vs_8frames.md").write_text("\n".join(md) + "\n")
    e.write(docs / "localization_1_vs_8frames.json", result)
    object_info = {(r["clip"], r["ann_token"]): r for r in reference_rows}
    bins = ((0, 80), (0, 10), (10, 20), (20, 30), (30, 50), (50, 80))
    groups = [(label, mode, lo, hi) for label in ("car", "pedestrian") for mode in ("all", "static", "moving") for lo, hi in bins]
    # Per-scene point sums and ratio samples retain paired pixels without resampling individual points.
    stats = {g: {} for g in groups}
    for clip in clips:
        cid, scene, ref = clip["clip_id"], clip["scene"], clip["ref_index"]
        f = frame(clip["sample_data_tokens"][ref]); uv, xyz = lidar_in_camera(f["token"])
        lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
        depths = []
        for model in (ONE, EIGHT):
            with np.load(out / "recon" / model / (cid + ".npz")) as rec:
                depths.append(cv2.resize(rec["depth"], f["size"], interpolation=cv2.INTER_NEAREST)[lv, lu])
        gt = xyz[:, 2]
        valid = np.isfinite(depths[0]) & np.isfinite(depths[1]) & (depths[0] > 0) & (depths[1] > 0) & (gt > 0)
        masks = {(label, mode): np.zeros(len(gt), bool) for label in ("car", "pedestrian") for mode in ("all", "static", "moving")}
        with np.load(out / "masks/oracle_gt" / (cid + ".npz")) as rec:
            for k, token in enumerate(rec["gt_ann_tokens"]):
                r = object_info.get((cid, str(token)))
                if r is None or r["label"] not in ("car", "pedestrian"):
                    continue
                points = rec["masks"][ref, k][lv, lu]
                for mode in ("all", "static", "moving"):
                    if motion(r["speed"], mode):
                        masks[r["label"], mode] |= points
        for label in ("car", "pedestrian"):
            ambiguous = masks[label, "static"] & masks[label, "moving"]
            masks[label, "static"] &= ~ambiguous
            masks[label, "moving"] &= ~ambiguous
        for g in groups:
            label, mode, lo, hi = g
            m = masks[label, mode] & valid & (gt >= lo) & (gt < hi)
            if not m.any():
                continue
            d = stats[g].setdefault(scene, dict(n=0, error=np.zeros(2), ratios=[[], []]))
            d["n"] += int(m.sum())
            for j in (0, 1):
                r = depths[j][m] / gt[m]
                d["error"][j] += float(np.abs(r - 1).sum()); d["ratios"][j].append(r)
    result = {}; md = ["# Native depth: one versus eight frames", "", NOTE,
        "Depth pixels lie in oracle masks of scored objects; ambiguous static/moving overlap pixels are excluded from both motion strata. "
        "Bins use camera z-depth in metres. AbsRel is point-weighted; ratio is the median of scene medians. Deltas are one minus eight.", "",
        "| class | motion | range m | matched pixels | scenes with points / clusters | 1-frame AbsRel [CI] | 8-frame AbsRel [CI] | delta AbsRel [CI] | 1-frame ratio [CI] | 8-frame ratio [CI] | delta ratio [CI] |",
        "|---|---|---|---|---|---|---|---|---|---|---|"]
    indices = [np.array([i]) for i in range(len(scenes))]
    for g in groups:
        counts = np.array([stats[g].get(s, {}).get("n", 0) for s in scenes])
        if not counts.sum():
            continue
        errors = np.array([stats[g].get(s, {}).get("error", np.zeros(2)) for s in scenes])
        ratios = np.array([[float(np.median(np.concatenate(stats[g][s]["ratios"][j]))) if s in stats[g] else np.nan for j in (0, 1)] for s in scenes])
        def value(idx, j, field):
            i = idx.astype(int)
            if field == "absrel":
                return float(errors[i, j].sum() / counts[i].sum()) if counts[i].sum() else np.nan
            v = ratios[i, j]; v = v[np.isfinite(v)]
            return float(np.median(v)) if len(v) else np.nan
        rec = dict(n_matched_pixels=int(counts.sum()), scenes_with_points=int((counts > 0).sum()), scene_clusters=len(scenes))
        cells = []
        for field in ("absrel", "ratio"):
            for j in (0, 1, 2):
                def fn(idx):
                    return value(idx, j, field) if j < 2 else value(idx, 0, field) - value(idx, 1, field)
                entry = dict(value=fn(np.arange(len(scenes))), ci=interval(indices, fn))
                rec[f"{field}_{j}"] = entry; cells.append(str(entry))
        result["|".join(map(str, g))] = rec
        md.append(f"| {g[0]} | {g[1]} | {g[2]}-{g[3]} | {rec['n_matched_pixels']} | {rec['scenes_with_points']}/{len(scenes)} | " + " | ".join(cells) + " |")
    (docs / "depth_1_vs_8frames.md").write_text("\n".join(md) + "\n")
    e.write(docs / "depth_1_vs_8frames.json", result)


def main():
    while os.environ.get("S7_INLINE_ONEFRAME") != "1" and not ((e.P / "gates/s7_done_1").exists() or (e.RUNS / "FAILED_1").exists()):
        time.sleep(600)
    frozen = json.loads((e.RUNS / "frozen/budget_final.json").read_text())
    checkpoint = frozen["checkpoints"][EIGHT]
    assert e.sha(checkpoint["path"]) == checkpoint["sha256"], "metric checkpoint changed"
    clips_file = Path(frozen["cohorts"]["val"]["clips"])
    clips = json.loads(clips_file.read_text())
    assert len(clips) == 2887
    params = json.loads((e.RUNS / "frozen/budget_center.json").read_text())
    for field in ("depth_quantile", "depth_quantile_fit"):
        if EIGHT in params.get(field, {}):
            params[field][ONE] = params[field][EIGHT]
    fixed = e.RUNS / "frozen/oneframe_center.json"; e.write(fixed, params)
    env = dict(e.env_for("val", clips_file), CKPT=checkpoint["path"], VRAM_FRACTION="0.26", FF3D_REFERENCE_ONLY="1")
    if not b.task("oneframe_recon", [str(e.PY), "geometry/recon_vggt_ft.py", ONE], env, 0):
        raise RuntimeError("Reference-only reconstruction failed twice")
    out = e.ROOT / "outputs/s7_1frame"; out.mkdir(exist_ok=True)
    e.link(out / "masks", e.ROOT / "outputs/val/masks")
    for model in (ONE, EIGHT):
        e.link(out / "recon" / model, e.ROOT / "outputs/val/recon" / model)
    env = dict(e.env_for("s7_1frame", clips_file), FF3D_CENTER_PARAMS=str(fixed))
    for model in (ONE, EIGHT):
        old = e.ROOT / "outputs/s7_val/lifted/oracle_gt" / model / "native"
        if model == EIGHT and old.exists():
            e.link(out / "lifted/oracle_gt" / model / "native", old)
        elif not b.task("oneframe_lift_" + model, [str(e.PY), "geometry/lift.py", model, "native", "oracle_gt"], env):
            raise RuntimeError("Native lifting failed twice: " + model)
    if not b.task("oneframe_localization", [str(e.PY), "eval/localization.py", "oracle_gt", ONE + "/native", EIGHT + "/native", "--unit", "scene", "--pairs", "model", "--keys", e.KEYS, "--name", "s7_oneframe"], env):
        raise RuntimeError("Paired localization failed twice")
    os.environ.update(env)
    docs = e.W / "docs/results/s7"
    report(clips, out, docs)
    e.write(docs / "oneframe_provenance.json", dict(checkpoint=checkpoint, clips=frozen["cohorts"]["val"], input_frames=[1, 8], training_context_note=NOTE, center_params_sha256=e.sha(fixed)))
    with (docs / "README.md").open("a") as f:
        f.write("\n[Reference-only versus eight-frame depth](depth_1_vs_8frames.md) and [paired car/pedestrian localization, all/static/moving](localization_1_vs_8frames.md).\n\n" + NOTE)
    if os.environ.get("S7_INLINE_ONEFRAME") == "1":
        return
    subprocess.run(["git", "add", "docs/results/s7"], cwd=e.W, check=True)
    subprocess.run(["git", "commit", "-m", "Report paired one versus eight frame metric inference"], cwd=e.W)
    subprocess.run(["git", "push", str(e.P / "ff3d.git"), "HEAD:s/s7"], cwd=e.W, check=True)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=e.W, text=True).strip()
    (e.RUNS / "HANDBACK_FINAL.md").write_text((f"S7 items (a-d) finished; commit {commit}, s/s7. Main recon gate s7_recon_ready; final item marker s7_done_2. Val2887/traincal2898, checkpoints selected on held-out train only. Same metric checkpoint: native 1-frame versus 8-frame inference; 2887 clips/150 scene clusters. Car/pedestrian all/static/moving, paired scene-bootstrap CIs and n in docs/results/s7/depth_1_vs_8frames.md and localization_1_vs_8frames.md. Main val tables/accounting/curves remain alongside. Fine-tuning used 8-frame source clips, with random2–8 contiguous frames per update. Unknown speed excluded from motion strata; native scale is LiDAR-free at inference, LiDAR-supervised in training. Run record {e.RUNS}.\n")[:1500])
    (e.P / "gates/s7_done_2").write_text(commit + "\n")
    (e.P / "gpu/s7_oneframe.txt").write_text("S7 reference-only item RELEASED.\n")


if __name__ == "__main__":
    import fcntl
    guard = open(e.RUNS / "oneframe.lock", "a")
    try:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise SystemExit(0)
    if os.environ.get("S7_INLINE_ONEFRAME") == "1":
        main()
        raise SystemExit(0)
    for attempt in range(2):
        try:
            main()
            break
        except Exception as ex:
            if attempt == 0:
                time.sleep(600)
            else:
                (e.RUNS / "HANDBACK_FINAL.md").write_text(("S7 reference-only item failed twice: " + repr(ex) + ". Main results remain under docs/results/s7; stage logs/markers under runs/s7. Same-checkpoint comparison was queued; no new training or checkpoint choice on val.\n")[:1500])
                (e.RUNS / "FAILED_2").write_text(repr(ex) + "\n")
                (e.P / "gpu/s7_oneframe.txt").write_text("S7 reference-only item RELEASED after failure.\n")
