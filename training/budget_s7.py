"""Unattended S7 completion under the planner's final quota order. No KITTI or extra ablations.

Called by the existing detached training supervisor after both 20000-step exposures exist.
Each failed stage is attempted at most twice; unavailable inputs/resources wait without consuming attempts.
"""
import json
import os
import runpy
import subprocess
import sys
import time
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

import evaluate_s7 as e

FAIL = e.RUNS / "budget_failures.json"
failures = json.loads(FAIL.read_text()) if FAIL.exists() else {}
failure_lock = threading.Lock()


def task(name, cmd, env, gpu=None):
    while failures.get(name, 0) < 2:
        try:
            e.stage(name, cmd, env, gpu)
            return True
        except SystemExit as ex:
            if ex.code != 75:
                raise
            time.sleep(600)
        except Exception:
            with failure_lock:
                if FAIL.exists():
                    failures.update(json.loads(FAIL.read_text()))
                failures[name] = failures.get(name, 0) + 1
                e.write(FAIL, failures)
            if failures[name] < 2:
                time.sleep(600)
    return False


def ready(path, count):
    while True:
        if path.exists():
            clips = json.loads(path.read_text())
            if len(clips) == count:
                return clips
        time.sleep(600)


def lift(model, scale, env, split):
    return task(f"budget_{split}_lift_{model}_{scale}",
                [str(e.PY), "geometry/lift.py", model, scale, "oracle_gt"], env)


def tables(frozen, runs, env):
    os.environ.update(env)
    sys.path[:0] = [str(e.W / "datasets"), str(e.W / "eval"), str(e.W / "geometry")]
    from scene_stats import interval, row_stats, pair_stats
    import cv2
    depth = runpy.run_path(str(e.W / "eval/depth.py"), run_name="s7_depth_library")
    clips = json.loads(Path(frozen["clips"]).read_text())
    scenes = sorted({c["scene"] for c in clips})
    groups = [np.array([i]) for i in range(len(scenes))]
    lidar = {}
    kernel = np.ones((2 * depth["MARGIN_PX"] + 1,) * 2, np.uint8)
    out = e.ROOT / "outputs/s7_val"
    for c in clips:
        f = depth["frame"](c["sample_data_tokens"][c["ref_index"]])
        uv, xyz = depth["lidar_in_camera"](f["token"])
        lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
        with np.load(out / "masks/oracle_gt" / (c["clip_id"] + ".npz")) as m:
            covered = m["masks"][c["ref_index"]].any(0)
        bg = ~cv2.dilate(covered.astype(np.uint8), kernel).astype(bool)
        lidar[c["clip_id"]] = f["size"], lu, lv, xyz[:, 2], covered[lv, lu], bg[lv, lu]
    result = {}
    md = ["# S7 final val depth", "", "2887 common intended clips, 150 scene clusters; 1000 scene resamples, seed 543, 95% intervals.",
          "AbsRel is point-weighted; ratio is the median of scene medians. Failed scales omit depth pixels and their counts are explicit.",
          "Tiers: lidar = LiDAR; ego_or_ground = odometry upper bound; native/mono/ground/CAN/class-size = LiDAR-free at inference. Fine-tuning uses training LiDAR.", "",
          "| run | subset | range m | points | scene clusters | AbsRel [95% CI] | ratio [95% CI] |", "|---|---|---|---|---|---|---|"]
    for run in runs:
        if run.startswith("lidar_oracle/"):
            continue
        d = depth["collect"](run, "oracle_gt", clips, lidar)
        for subset in ("background", "on_object"):
            for lo, hi in ((0, 80), (0, 10), (10, 20), (20, 30), (30, 50), (50, 80)):
                mask = d[subset] & (d["lidar"] >= lo) & (d["lidar"] < hi)
                counts, sums, ratios = [], [], []
                for scene in scenes:
                    m = mask & (d["scene"] == scene)
                    counts.append(int(m.sum()))
                    sums.append(float(np.abs(d["pred"][m] / d["lidar"][m] - 1).sum()))
                    ratios.append(float(np.median(d["pred"][m] / d["lidar"][m])) if m.any() else np.nan)
                n, s, r = np.array(counts), np.array(sums), np.array(ratios)
                def ar(idx):
                    i = idx.astype(int)
                    return float(s[i].sum() / n[i].sum()) if n[i].sum() else np.nan
                def rat(idx):
                    a = r[idx.astype(int)]; a = a[np.isfinite(a)]
                    return float(np.median(a)) if len(a) else np.nan
                ix = np.arange(len(scenes))
                rec = dict(n=int(n.sum()), scenes=len(scenes), abs_rel=ar(ix), abs_rel_ci=interval(groups, ar), ratio=rat(ix), ratio_ci=interval(groups, rat))
                result[f"{run}|{subset}|{lo}-{hi}"] = rec
                md.append(f"| {run} | {subset} | {lo}-{hi} | {rec['n']} | {len(scenes)} | {rec['abs_rel']:.6f} {rec['abs_rel_ci']} | {rec['ratio']:.6f} {rec['ratio_ci']} |")
    docs = e.W / "docs/results/s7"
    (docs / "depth_by_range.md").write_text("\n".join(md) + "\n")
    e.write(docs / "depth_by_range.json", result)
    import csv
    rows_dir = out / "eval/oracle_gt/rows/s7_final"
    loc = {}; lines = ["# S7 localization", "", "Oracle masks; identical objects; 1000 paired scene resamples, seed 543. Scale tiers are identical to depth_by_range.md.", ""]
    for path in sorted(rows_dir.glob("*.csv")):
        with path.open() as f:
            rows = list(csv.DictReader(f))
        for row in rows:
            row["err"] = float(row["err"])
            for t in ("0.5", "1", "2", "4"):
                row[f"hit@{t}"] = float(row[f"hit@{t}"].lower() == "true")
        for label in ("car", "pedestrian"):
            selected = [r for r in rows if r["label"] == label]
            if selected:
                stat = row_stats(selected, scenes); loc[path.stem + "|" + label] = stat
                lines.append(f"{path.stem} {label}: n={stat['n']}, scenes={len(scenes)}, R@2={stat['hit@2']}, median error={stat['err']}")
        model, key = path.stem.split("__")
        for prefix in ("vggt_ft_metric_", "vggt_ft_shape_"):
            if model.startswith(prefix):
                baseline = rows_dir / ("vggt_" + model[len(prefix):] + "__" + key + ".csv")
                if baseline.exists():
                    with baseline.open() as f:
                        base = list(csv.DictReader(f))
                    for row in base:
                        row["err"] = float(row["err"])
                        for t in ("0.5", "1", "2", "4"):
                            row[f"hit@{t}"] = float(row[f"hit@{t}"].lower() == "true")
                    for label in ("car", "pedestrian"):
                        a = [r for r in rows if r["label"] == label]; b = [r for r in base if r["label"] == label]
                        if a:
                            stat = pair_stats(a, b, scenes); loc["paired|" + path.stem + "|" + label] = stat
                            lines.append(f"Paired {path.stem} minus zero-shot {label}: n={len(a)}, scenes={len(scenes)}, delta R@2={stat['hit@2']}, delta median error={stat['err']}")
    (docs / "localization.md").write_text("\n\n".join(lines) + "\n")
    e.write(docs / "localization.json", loc)


def main():
    for variant in ("ft_metric", "ft_shape"):
        while not (e.RUNS / variant / "exposure.json").exists():
            time.sleep(600)
        assert json.loads((e.RUNS / variant / "exposure.json").read_text())["steps"] == 20000
    cohorts = {}; frozen = dict(checkpoints={}, cohorts={})
    for variant in ("ft_metric", "ft_shape"):
        a = json.loads((e.RUNS / variant / "exposure.json").read_text())
        p = e.ROOT / "weights/ft" / variant / "step_020000.pt"
        frozen["checkpoints"]["vggt_" + variant] = dict(path=str(p), sha256=e.sha(p), selected_on="planner-fixed final step; no val choice", step=20000)
    for split, count in (("val", 2887), ("traincal", 2898)):
        source = e.ROOT / "outputs" / split
        clips = source / "clips.json"; cohorts[split] = ready(clips, count)
        env = e.env_for(split, clips)
        frozen["cohorts"][split] = dict(clips=str(clips), sha256=e.sha(clips), n=count)
        def reconstruct(item):
            gpu, model = item
            return task(f"budget_recon_{split}_{model}", [str(e.PY), "geometry/recon_vggt_ft.py", model],
                        dict(env, CKPT=frozen["checkpoints"][model]["path"], VRAM_FRACTION="0.26",
                             S7_EXACT_GPU="1", S7_GPU_MARKER="s7_recon_" + model), gpu)
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(reconstruct, enumerate(e.MODELS[1:])))
    if not any(k.startswith("budget_recon_") and v >= 2 for k, v in failures.items()):
        e.write(e.P / "gates/s7_recon_ready", frozen)
    params = e.P / "runs/s2/params/center_traincal.json"
    while not params.exists():
        time.sleep(600)
    data = json.loads(params.read_text())
    for field in ("depth_quantile", "depth_quantile_fit"):
        if "vggt" in data.get(field, {}):
            for model in e.MODELS[1:]:
                data[field][model] = data[field]["vggt"]
    fixed = e.RUNS / "frozen/budget_center.json"; e.write(fixed, data)
    scales = ["lidar", "ego_or_ground", "mono_depth_focal", "ground_plane", "ego_motion_can", "class_size"]
    chosen = {}; runs = []
    for split in ("traincal", "val"):
        source = e.ROOT / "outputs" / split
        clips = Path(frozen["cohorts"][split]["clips"])
        dest = e.ROOT / "outputs" / ("s7_" + split); dest.mkdir(exist_ok=True)
        e.link(dest / "masks", source / "masks")
        for model in (*e.MODELS, "dav2_metric"):
            e.link(dest / "recon" / model, source / "recon" / model)
        env = dict(e.env_for("s7_" + split, clips), FF3D_CENTER_PARAMS=str(fixed))
        while not all((source / "masks/oracle_gt" / (c["clip_id"] + ".npz")).exists() and
                      (source / "recon/dav2_metric" / (c["clip_id"] + ".npz")).exists() and
                      (source / "recon/vggt" / (c["clip_id"] + ".npz")).exists() for c in cohorts[split]):
            time.sleep(600)
        use = scales if split == "traincal" else list(dict.fromkeys(["lidar", "ego_or_ground", *chosen.values()]))
        runs = []
        for model in e.MODELS:
            options = ["lidar", "native"] if model == "vggt_ft_metric" else use + (["native"] if model == "vggt" else [])
            for scale in options:
                if lift(model, scale, env, split):
                    runs.append(model + "/" + scale)
        if task(f"budget_{split}_depth", [str(e.PY), "eval/depth.py", "oracle_gt", *runs], dict(env, FF3D_EVAL_NAME="s7_depth")) and split == "traincal":
            stats = json.loads((dest / "eval/oracle_gt/s7_depth.json").read_text())
            for model in ("vggt", "vggt_ft_shape"):
                candidates = [s for s in scales if s not in ("lidar", "ego_or_ground") and model + "/" + s in stats]
                chosen[model] = min(candidates, key=lambda s: stats[model + "/" + s]["background/0-80"]["abs_rel"])
            frozen["traincal_chosen_lidar_free"] = chosen; e.write(e.RUNS / "frozen/budget_final.json", frozen)
        if split == "val":
            frozen["clips"] = str(clips)
            task("budget_val_localization", [str(e.PY), "eval/localization.py", "oracle_gt", *runs, "--unit", "scene", "--pairs", "model", "--keys", e.KEYS, "--name", "s7_final"], env)
            for attempt in range(2):
                try:
                    tables(frozen, runs, env)
                    break
                except Exception:
                    failures["budget_tables"] = failures.get("budget_tables", 0) + 1; e.write(FAIL, failures)
    docs = e.W / "docs/results/s7"
    task("budget_oneframe_item", [str(e.PY), "training/oneframe_s7.py"], dict(os.environ, S7_INLINE_ONEFRAME="1"))
    task("budget_curves", [str(e.PY), "training/s7_curves.py", "--runs", str(e.RUNS), "--out", str(docs)], dict(os.environ))
    e.write(docs / "provenance.json", frozen)
    (docs / "README.md").write_text("# S7 final completion\n\nBoth runs reached 20000 steps; inference uses the planner-fixed final checkpoints, with no val choice. Val: 2887 clips; traincal:2898.\n\n[Depth range tables and scene intervals](depth_by_range.md), [paired localization](localization.md), [training accounting](training_accounting.json), [training curves](training_curves.png), [frozen provenance](provenance.json), [one versus eight frames depth](depth_1_vs_8frames.md), [one versus eight frames localization](localization_1_vs_8frames.md).\n\nTraining used 8-frame source clips, sampling 2–8 contiguous frames per update.\n\nTraincal-chosen LiDAR-free scales: " + json.dumps(chosen) + "\n\nFailures after two attempts: " + json.dumps({k:v for k,v in failures.items() if v >= 2}) + "\n")
    subprocess.run(["git", "add", "docs/results/s7"], cwd=e.W, check=True)
    subprocess.run(["git", "commit", "-m", "Report S7 final val tables and training accounting"], cwd=e.W)
    subprocess.run(["git", "push", str(e.P / "ff3d.git"), "HEAD:s/s7"], cwd=e.W, check=True)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=e.W, text=True).strip()
    text = f"S7 items a,b,d ended. Commit {commit}, s/s7. Both runs: 20000 steps; fixed final checkpoints, no val selection. Recon: val 2887/traincal 2898, standard caches; gate s7_recon_ready. Tables with n/scene intervals: docs/results/s7/depth_by_range.md and localization.md. Same-checkpoint native one-versus-eight-frame results: depth_1_vs_8frames.md and localization_1_vs_8frames.md (car/pedestrian, all/static/moving). Training used 8-frame source clips, sampling 2–8 frames/update. Accounting/curves/provenance alongside. Traincal LiDAR-free choices: {chosen}. Failed twice: { {k:v for k,v in failures.items() if v>=2} }. Run record: {e.RUNS}.\n"
    (e.RUNS / "HANDBACK_FINAL.md").write_text(text[:1500])
    (e.RUNS / "REPORTING_COMPLETE").write_text(commit + "\n")
    marker = e.RUNS / "FAILED_1" if any(v >= 2 for v in failures.values()) else e.P / "gates/s7_done_1"
    marker.write_text(commit + "\n")
    (e.P / "gpu/s7.txt").write_text("S7 RELEASED: final budget chain ended.\n")


if __name__ == "__main__":
    import fcntl
    guard = open(e.RUNS / "budget_driver.lock", "a")
    try:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise SystemExit(0)
    for outer_attempt in range(2):
        try:
            main()
            break
        except Exception as ex:
            if outer_attempt == 0:
                time.sleep(600)
            else:
                (e.RUNS / "HANDBACK_FINAL.md").write_text(("S7 completion driver failed twice: " + repr(ex) + ". Completed stage markers and logs remain under runs/s7; tables already written remain under docs/results/s7. Training workers were left untouched. No extra ablations or KITTI.\n")[:1500])
                (e.RUNS / "FAILED_1").write_text(repr(ex) + "\n")
                (e.P / "gpu/s7.txt").write_text("S7 RELEASED: completion driver failed twice.\n")
