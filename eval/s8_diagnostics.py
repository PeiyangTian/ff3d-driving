"""Diagnose existing E5 residual persistence, motion lag and pre-gate innovation consistency.

Usage: .venv/bin/python eval/s8_diagnostics.py --project /.../cs543 --n-val 1299
Reads immutable S8 snapshots and traincal parameters. Writes only runs/s8/diagnosis and
docs/results/s8/diagnosis. No filter parameter is fitted or selected on val; GT controls are diagnostic.
"""
import argparse
import csv
import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import chi2

from s8_batches import CODE, digest, now
from s8_diagnostic_math import compression, correlation, metric, paired, replay, static_information, variance_split
from track_stats import scene_draws

sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry")]
from gt_filter import scored  # noqa: E402
from metrics import radial_lateral  # noqa: E402
from track_fusion import load_params, sigma, to_ego  # noqa: E402

RUNS = ("lidar_oracle/native", "dav2_metric/mono_depth_focal", "vggt/lidar", "vggt/mono_depth_focal",
        "cut3r/lidar", "cut3r/mono_depth_focal")
METHODS = ("single", "kf", "kfs", "gt_kf", "gt_kfs", "static_causal", "static_offline")
GAP = 1.5
MIN_TRACK = 3


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def clean(value):
    if isinstance(value, dict):
        return {str(k): clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    if isinstance(value, np.ndarray):
        return clean(value.tolist())
    if isinstance(value, (float, np.floating)):
        return float(value) if np.isfinite(value) else None
    if isinstance(value, np.integer):
        return int(value)
    return value


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(clean(data), indent=1, allow_nan=False) + "\n")
    temp.replace(path)


def select_batches(project, n_val, runs):
    batches = {}
    for path in (project / "runs/s8/batches").glob("*/completed.json"):
        b = json.loads(path.read_text())
        if b["smoke"] or b["source"] != "s1" or b["n_val"] != n_val or b["run"] not in runs:
            continue
        if b["run"] not in batches or b["completed"] > batches[b["run"]]["completed"]:
            batches[b["run"]] = b
    assert set(batches) == set(runs), "requested existing cohorts are incomplete; do not invent measurements"
    reference = next(iter(batches.values()))
    for kind, filename in (("train", "traincal_clips.json"), ("val", "val_clips.json")):
        clips = json.loads((project / "runs/s8/batches" / reference["tag"] / filename).read_text())
        for b in batches.values():
            own = json.loads((project / "runs/s8/batches" / b["tag"] / filename).read_text())
            assert clips == own, f"{kind} source comparisons need identical clip records"
    return [batches[run] for run in runs]


def contexts(clips, split):
    from nuscenes.utils.splits import create_splits_scenes
    from nuscenes_io import frame, ground_truth, nusc
    allowed = set(create_splits_scenes()["train" if split == "traincal" else "val"])
    assert {c["scene"] for c in clips} <= allowed
    order = list(dict.fromkeys(c["scene"] for c in clips))
    by_clip = {}
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        gt = {g["ann_token"]: g for g in scored(ground_truth(f["token"]))}
        by_clip[clip["clip_id"]] = dict(f=f, gt=gt, scene=order.index(clip["scene"]))
    return by_clip, order, nusc()


def csv_scores(project, b, key):
    folder = project / "root/outputs" / b["val_set"] / "eval/oracle_gt/rows/e5"
    result = {}
    for method in ("single", "kf", "kfs"):
        path = folder / f"{b['run'].replace('/', '_')}__{key}__{method}.csv"
        with path.open() as fh:
            result[method] = {(r["clip"], r["ann_token"]): float(r["err"]) for r in csv.DictReader(fh)}
    return result


def extract(project, b, split, clips, context, nusc, key, out):
    """Replay every valid observation, including unscored frames that influenced the original filter."""
    source = Path(b["train_snapshot"] if split == "traincal" else b["val_snapshot"])
    snapshot = json.loads((source / "_snapshot.json").read_text())
    hashes = dict(snapshot["files"])
    assert snapshot["aggregate_sha256"] == b["train" if split == "traincal" else "val"]
    params_path = Path(b["params"])
    assert sha(params_path.read_bytes()) == b["params_sha256"]
    params = load_params(params_path)
    assert params["split"] == "traincal"
    tracks = defaultdict(list)
    for clip in clips:
        cid = clip["clip_id"]
        path = source / "lifted/oracle_gt" / b["run"] / f"{cid}.json"
        raw = path.read_bytes()
        assert sha(raw) == hashes[cid], "immutable measurement snapshot changed"
        record = json.loads(raw)
        ctx = context[cid]
        f, transform = ctx["f"], ctx["f"]["T_global_ego"]
        camera = (transform @ f["T_ego_sensor"])[:2, 3]
        for obj in record["objects"]:
            token = obj.get("gt_ann_token")
            if obj["label"] not in ("car", "pedestrian") or not token or key not in obj:
                continue
            point = np.asarray(obj[key], float)
            if point.shape != (3,) or not np.isfinite(point).all():
                continue
            annotation = nusc.get("sample_annotation", token)
            true = np.asarray(annotation["translation"], float)
            surface = np.asarray(obj.get("center", [np.nan] * 3), float)
            tracks[annotation["instance_token"]].append(dict(
                cid=cid, token=token, label=obj["label"], scene=ctx["scene"], t=f["timestamp"] / 1e6,
                ego=point, surface=surface, g=transform[:3, :3] @ point + transform[:3, 3], true=true,
                T=transform, camera=camera, camera_ego=f["T_ego_sensor"][:2, 3], gt=ctx["gt"].get(token),
                velocity=nusc.box_velocity(token), source=record.get("scale_source")))
    rows, maxima = [], {m: 0. for m in ("single", "kf", "kfs")}
    gold = csv_scores(project, b, key) if split == "val" else None
    for tid, (track, obs) in enumerate(sorted(tracks.items())):
        obs.sort(key=lambda o: o["t"])
        labels = {o["label"] for o in obs}
        assert len(labels) == 1
        label = obs[0]["label"]
        p = params["keys"][key][label]
        t = np.array([o["t"] for o in obs])
        z = np.array([o["g"][:2] for o in obs])
        camera = np.array([o["camera"] for o in obs])
        sources = [o["source"] for o in obs]
        measured = replay(t, z, camera, p, sources)
        truth = np.array([o["true"] for o in obs])
        gt_control = replay(t, truth[:, :2], camera, p, sources)
        velocity = np.array([o["velocity"][:2] for o in obs])
        speed = np.linalg.norm(velocity, axis=1)
        stationary = bool(len(obs) >= MIN_TRACK and np.isfinite(speed).all() and speed.max() <= .5 and
                          np.linalg.norm(truth[:, :2] - truth[0, :2], axis=1).max() <= .5)
        static_causal, static_offline = static_information(z, camera, p, sources) if stationary else (None, None)
        for k, o in enumerate(obs):
            g = o["gt"]
            if g is None:
                continue
            assert np.linalg.norm(o["T"][:3, :3] @ np.asarray(g["center"]) + o["T"][:3, 3] - o["true"]) < 1e-5
            true_ego = np.asarray(g["center"], float)
            radial, lateral = radial_lateral(o["ego"][:2], true_ego[:2], o["camera_ego"])
            surface_radial = radial_lateral(o["surface"][:2], true_ego[:2], o["camera_ego"])[0]
            sensor_range = np.linalg.norm(true_ego[:2] - o["camera_ego"])
            radial_coeff = p["radial"].get(o["source"], p["radial"]["*"])
            sigma_r, sigma_l = sigma(sensor_range, radial_coeff), sigma(sensor_range, p["lateral"])
            estimates = dict(single=o["g"][:2], kf=measured["kf"][k], kfs=measured["kfs"][k],
                             gt_kf=gt_control["kf"][k], gt_kfs=gt_control["kfs"][k])
            if stationary:
                estimates.update(static_causal=static_causal[k], static_offline=static_offline[k])
            r = dict(track=track, track_index=tid, scene=o["scene"], clip=o["cid"], ann_token=o["token"],
                     label=label, t=o["t"], n_obs=k + 1, speed=g["speed"], stationary=stationary,
                     radial=radial, lateral=lateral, relative_radial=radial / sensor_range,
                     surface_radial=surface_radial, range=sensor_range, norm_radial=radial / sigma_r,
                     norm_lateral=lateral / sigma_l, nis=measured["nis"][k],
                     innovation_radial=measured["innovation_radial"][k], above_gate=measured["above_gate"][k],
                     restart=measured["restart"][k], inflated=float(measured["inflated"][k]))
            v_ego = o["T"][:3, :3].T @ np.r_[o["velocity"][:2], 0.]
            v_norm = np.linalg.norm(v_ego[:2])
            for method in METHODS:
                r[f"err_{method}"] = r[f"lag_m_{method}"] = r[f"lag_s_{method}"] = np.nan
                if method not in estimates:
                    continue
                height = o["true"][2] if method.startswith("gt_") else o["g"][2]
                predicted = to_ego(o["T"], estimates[method], height)
                error = predicted[:2] - true_ego[:2]
                r[f"err_{method}"] = float(np.linalg.norm(error))
                if g["speed"] is not None and g["speed"] > .5 and np.isfinite(v_norm) and v_norm > 0:
                    lag = -error @ v_ego[:2] / v_norm
                    r[f"lag_m_{method}"], r[f"lag_s_{method}"] = float(lag), float(lag / v_norm)
                if gold is not None and method in gold:
                    saved = gold[method][o["cid"], o["token"]]
                    maxima[method] = max(maxima[method], abs(saved - r[f"err_{method}"]))
            rows.append(r)
    assert max(maxima.values()) < 1e-7, f"replay differs from the measured cohort: {maxima}"
    if gold is not None:
        clip_ids = {c["clip_id"] for c in clips}
        expected = {key for key, error in gold["single"].items() if np.isfinite(error) and key[0] in clip_ids}
        assert {(r["clip"], r["ann_token"]) for r in rows} == expected, "scored finite support changed"
    fields = list(rows[0])
    arrays = {name: np.asarray([r[name] if r[name] is not None else np.nan for r in rows]) for name in fields}
    path = out / f"{b['run'].replace('/', '__')}__{split}.npz"
    np.savez_compressed(path, **arrays)
    print(now(), "extracted", b["run"], split, len(rows), "replay max", maxima, flush=True)
    return arrays, maxima


def auto_summary(data, mask, draws, field="radial"):
    values, tracks, scenes, times = (data[k][mask] for k in (field, "track", "scene", "t"))
    x, y, dx, dy, pair_scenes, gaps = [], [], [], [], [], []
    for track in np.unique(tracks):
        idx = np.flatnonzero(tracks == track)
        idx = idx[np.argsort(times[idx])]
        if len(idx) < MIN_TRACK:
            continue
        mean = np.nanmean(values[idx])
        for a, b in zip(idx[:-1], idx[1:]):
            gap = times[b] - times[a]
            if not 0 < gap <= GAP:
                continue
            x.append(values[a])
            y.append(values[b])
            dx.append(values[a] - mean)
            dy.append(values[b] - mean)
            pair_scenes.append(scenes[a])
            gaps.append(gap)
    return dict(raw=correlation(x, y, pair_scenes, draws), demeaned=correlation(dx, dy, pair_scenes, draws),
                gap_seconds=metric(gaps, pair_scenes, draws, median=True))


def profile(data, draws, coefficients, common=None):
    result = []
    for label in ("car", "pedestrian"):
        population = data["label"] == label
        for scope in ("source_support", "common_support") if common is not None else ("source_support",):
            mask = population.copy()
            if scope == "common_support":
                mask &= np.array([(c, a) in common for c, a in zip(data["clip"], data["ann_token"])])
            s, tr = data["scene"][mask].astype(int), data["track"][mask]
            r = dict(label=label, scope=scope, n_finite=int(mask.sum()), n_tracks=int(len(set(tr))))
            for channel in ("radial", "relative_radial", "lateral"):
                r[channel] = variance_split(data[channel][mask], tr, s, draws, MIN_TRACK)
            r["autocorrelation"] = auto_summary(data, mask, draws)
            fitted = coefficients[label]["center_prior"]
            a, b = fitted["intercept_m"]["value"], fitted["slope"]["value"]
            r["after_traincal_range_trend"] = variance_split(data["radial"][mask] - a - b * data["range"][mask],
                                                           tr, s, draws, MIN_TRACK)
            result.append(r)
    return result


def motion_consistency(data, draws):
    records = []
    speed = data["speed"].astype(float)
    for label in ("car", "pedestrian"):
        groups = dict(all=data["label"] == label,
                      static=(data["label"] == label) & np.isfinite(speed) & (speed <= .5),
                      moving=(data["label"] == label) & np.isfinite(speed) & (speed > .5),
                      strict_stationary=(data["label"] == label) & data["stationary"].astype(bool))
        for name, mask in groups.items():
            scenes = data["scene"][mask].astype(int)
            r = dict(label=label, group=name, n_finite=int(mask.sum()),
                     n_tracks=int(len(set(data["track"][mask]))), methods={})
            for method in METHODS:
                error = data[f"err_{method}"][mask].astype(float)
                lag = data[f"lag_m_{method}"][mask].astype(float)
                valid = np.isfinite(error)
                moving = np.isfinite(lag)
                r["methods"][method] = dict(n=int(valid.sum()), median_error=metric(error, scenes, draws, True),
                    r2=metric((error[valid] < 2).astype(float) * 100, scenes[valid], draws),
                    delta_median=paired(error, data["err_single"][mask], scenes, draws, True),
                    lag_n=int(moving.sum()), lag_m=metric(lag[moving], scenes[moving], draws, True),
                    lag_s=metric(data[f"lag_s_{method}"][mask][moving], scenes[moving], draws, True),
                    delta_lag_m=paired(lag, data["lag_m_single"][mask], scenes, draws, True))
            valid = np.isfinite(data["nis"][mask].astype(float))
            nsc = scenes[valid]
            nis = data["nis"][mask][valid].astype(float)
            r["consistency"] = dict(n_updates=int(valid.sum()),
                mean_nis=metric(nis, nsc, draws), median_nis=metric(nis, nsc, draws, True),
                exceed_95_percent=metric((nis > chi2.ppf(.95, 2)).astype(float) * 100, nsc, draws),
                above_gate_percent=metric(data["above_gate"][mask][valid].astype(float) * 100, nsc, draws),
                restart_percent=metric(data["restart"][mask][valid].astype(float) * 100, nsc, draws),
                radial_95_coverage=metric((np.abs(data["norm_radial"][mask]) <= 1.959963984540054) * 100,
                                          scenes, draws),
                lateral_95_coverage=metric((np.abs(data["norm_lateral"][mask]) <= 1.959963984540054) * 100,
                                           scenes, draws),
                radial_normalised_mean=metric(data["norm_radial"][mask].astype(float), scenes, draws),
                radial_normalised_mse=metric(data["norm_radial"][mask].astype(float) ** 2, scenes, draws),
                lateral_normalised_mse=metric(data["norm_lateral"][mask].astype(float) ** 2, scenes, draws),
                innovation_acf=auto_summary(data, mask, draws, "innovation_radial"))
            records.append(r)
    return records


def display(item, percent=False):
    if item["value"] is None:
        return "unavailable"
    scale = 100 if percent else 1
    return f"{scale * item['value']:.4f} [{scale * item['ci'][0]:.4f}, {scale * item['ci'][1]:.4f}]"


def render(results, destination, coverage, smoke=False):
    md = ["# E5 diagnosis: persistence, motion lag and noise consistency", "",
          ("SMOKE ONLY. Two complete scenes per split; these are not scientific results. " if smoke else "") +
          f"Frozen {coverage['val']['clips']}-reference / {coverage['val']['scenes']}-scene val cohort; "
          f"range-trend fits use {coverage['traincal']['clips']} references / "
          f"{coverage['traincal']['scenes']} official-train scenes. Existing noise remains fitted on the "
          "original 1182-reference traincal cohort. No val filter tuning. "
          "All intervals: 95% scene bootstrap, 1000 draws, seed 0. Full precision/counts/provenance: "
          "[diagnostics.json](diagnostics.json). [Prespecified protocol](../PROTOCOL.md).", "",
          "Variance components use tracks with >=3 finite scored observations. Between-track variance includes "
          "finite-track mean noise; within-track variance can include correlated drift. The random-intercept "
          "estimate assumes iid within-track noise, tested descriptively by residual autocorrelation. "
          "Lag-one is at the observed reference cadence, not every annotated keyframe.", "",
          "| source / class | tier | observations / tracks in split | mean radial bias m [95%] | "
          "between-track variance % [95%] | lag-one raw rho [95%] | demeaned rho [95%] |",
          "|---|---|---:|---|---|---|---|"]
    for run, result in results.items():
        for row in result["val_profile"]:
            if row["scope"] != "source_support":
                continue
            v, ac = row["radial"], row["autocorrelation"]
            md.append(f"| {run} / {row['label']} | {result['tier']} | {v['n']} / {v['tracks']} | "
                      f"{display(v['mean_bias'])} | {display(v['between_fraction'], True)} | "
                      f"{display(ac['raw']['rho'])} | {display(ac['demeaned']['rho'])} |")
    md += ["", "## Offset and range compression: traincal only", "",
           "OLS diagnostic: signed radial error = a + b * GT camera-BEV range. a is metres; b is m/m. "
           "Both fits use the same finite training observations; no coefficient is fitted on val. "
           "Surface-to-prior uses the existing fixed ray push (0.98 m car, 0.34 m pedestrian in 3D). "
           "The regression cannot uniquely identify surface geometry versus depth compression.", "",
           "| source / class | input tier | n | surface a [95%] | surface b [95%] | prior a [95%] | prior b [95%] |",
           "|---|---|---:|---|---|---|---|"]
    for run, result in results.items():
        for label, fits in result["traincal_compression"].items():
            surface, prior = fits["center"], fits["center_prior"]
            cells = [f"{run} / {label}", result["tier"], str(prior["n"])]
            cells += [display(x[k]) for x, k in ((surface, "intercept_m"), (surface, "slope"),
                                               (prior, "intercept_m"), (prior, "slope"))]
            md.append("| " + " | ".join(cells) + " |")
    md += ["", "## Motion and lag (finite-input subset)", "",
           "Positive lag means behind the GT world-velocity direction, expressed in the reference ego BEV. "
           "Signed lag changes use the same objects as the single-frame row. Exact GT input and the "
           "GT-conditioned stationary prior are LiDAR oracle diagnostics, not deployable predictions. "
           "The full original-GT-denominator static/moving tables are retained in each cohort's e5.md.", "",
           "| source / class / group | input -> KF/RTS tier | n | single median m [95%] | "
           "KF median m [95%] | RTS median m [95%] | "
           "KF lag change m [95%] | GT-input KF median m [95%] | static-prior offline median m [95%] |",
           "|---|---|---:|---|---|---|---|---|---|"]
    for run, result in results.items():
        for row in result["val_motion"]:
            if row["group"] not in ("static", "moving", "strict_stationary"):
                continue
            methods = row["methods"]
            cells = [f"{run} / {row['label']} / {row['group']}", result["tier"] + " -> " + result["fusion_tier"],
                     str(row["n_finite"])]
            cells += [display(methods[m]["median_error"]) for m in ("single", "kf", "kfs")]
            cells += [display(methods["kf"]["delta_lag_m"]), display(methods["gt_kf"]["median_error"]),
                      display(methods["static_offline"]["median_error"])]
            md.append("| " + " | ".join(cells) + " |")
    md += ["", "## Pre-gate noise consistency", "",
           "The nominal chi-square(2) reference has mean 2 and 5% above 5.991465, conditional on unbiased "
           "Gaussian noise and a correct motion model. NIS is recorded before inflation/restart, excluding "
           "initial observations. Fitted sigma coverage uses the training-fit camera radial/lateral recipe.", "",
           "| source / class / group | filter tier | updates | mean NIS [95%] | NIS >95th % [95%] | "
           "radial 95% coverage [95%] | lateral 95% coverage [95%] |",
           "|---|---|---:|---|---|---|---|"]
    for run, result in results.items():
        for row in result["val_motion"]:
            if row["group"] not in ("static", "moving"):
                continue
            d = row["consistency"]
            cells = [f"{run} / {row['label']} / {row['group']}", result["fusion_tier"], str(d["n_updates"])]
            cells += [display(d[k]) for k in ("mean_nis", "exceed_95_percent", "radial_95_coverage",
                                              "lateral_95_coverage")]
            md.append("| " + " | ".join(cells) + " |")
    md += ["", "Traincal coefficients, traincal variance/consistency, common-source support, normalised residuals, "
           "pair counts, cadence, all GT controls, restart rates and exact saved-score replay tolerances are in JSON. "
           "A negative fitted range slope is evidence of range-dependent underestimation; it does not uniquely "
           "separate depth compression from geometry/visibility effects. No val corrections are applied.", ""]
    (destination / "README.md").write_text("\n".join(md))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--n-val", type=int, default=1299)
    ap.add_argument("--runs", nargs="+", default=list(RUNS))
    ap.add_argument("--key", default="center_prior")
    ap.add_argument("--smoke", action="store_true", help="only two whole scenes per split; separate smoke artifacts")
    args = ap.parse_args()
    project = args.project
    assert Path(sys.prefix).resolve() == (project / "wt/s8/.venv").resolve()
    os.environ.update(FF3D_ROOT=str(project / "root"), FF3D_OUTPUT_SET="s8_cache_trainval",
                      FF3D_NUSC_VERSION="v1.0-trainval",
                      FF3D_DATAROOT=str(project.parent / "shared/data/nuscenes/full"), CUDA_VISIBLE_DEVICES="")
    batches = select_batches(project, args.n_val, args.runs)
    configuration = dict(n_val=args.n_val, runs=args.runs, key=args.key, min_track=MIN_TRACK, max_gap=GAP,
                         bootstrap=1000, bootstrap_seed=0, seed=543, static_speed=.5, static_displacement=.5,
                         smoke=args.smoke)
    tag = digest(dict(configuration=configuration, batches=[b["tag"] for b in batches],
                      code={n: sha((CODE / n).read_bytes()) for n in
                            ("eval/s8_diagnostics.py", "eval/s8_diagnostic_math.py", "geometry/track_fusion.py")}))[:16]
    out = project / "runs/s8/diagnosis" / tag
    out.mkdir(parents=True, exist_ok=True)
    data, scene_orders, replays, coverage = {}, {}, {}, {}
    for split, filename in (("traincal", "traincal_clips.json"), ("val", "val_clips.json")):
        clips = json.loads((project / "runs/s8/batches" / batches[0]["tag"] / filename).read_text())
        if args.smoke:
            chosen = list(dict.fromkeys(c["scene"] for c in clips))[:2]
            clips = [c for c in clips if c["scene"] in chosen]
        save(out / filename, clips)
        context, order, nusc = contexts(clips, split)
        coverage[split] = dict(clips=len(clips), scenes=len(order))
        scene_orders[split] = order
        for b in batches:
            path = out / f"{b['run'].replace('/', '__')}__{split}.npz"
            replay_path = path.with_suffix(".replay.json")
            if path.exists() and replay_path.exists():
                with np.load(path) as arrays:
                    data[b["run"], split] = {name: arrays[name] for name in arrays.files}
                replays[b["run"], split] = json.loads(replay_path.read_text())
            else:
                arrays, maxima = extract(project, b, split, clips, context, nusc, args.key, out)
                data[b["run"], split] = arrays
                replays[b["run"], split] = maxima
                save(replay_path, maxima)
    common = set.intersection(*[{(c, a) for c, a in zip(data[run, "val"]["clip"], data[run, "val"]["ann_token"])}
                                for run in args.runs])
    results = {}
    for b in batches:
        run = b["run"]
        train, val = data[run, "traincal"], data[run, "val"]
        td = scene_draws(len(scene_orders["traincal"]), 1000, 0)
        vd = scene_draws(len(scene_orders["val"]), 1000, 0)
        coefficients = {}
        for label in ("car", "pedestrian"):
            mask = train["label"] == label
            coefficients[label] = {key: compression(train["range"][mask], train[field][mask],
                                  train["scene"][mask].astype(int), td)
                                  for key, field in (("center", "surface_radial"), ("center_prior", "radial"))}
        source_tier = "LiDAR" if run.startswith("lidar_oracle/") or run.endswith("/lidar") else "LiDAR-free"
        results[run] = dict(batch=b, tier=source_tier, fusion_tier="LiDAR" if source_tier == "LiDAR" else
                            "odometry upper bound", traincal_compression=coefficients,
                            traincal_profile=profile(train, td, coefficients),
                            val_profile=profile(val, vd, coefficients, common),
                            traincal_motion=motion_consistency(train, td), val_motion=motion_consistency(val, vd),
                            replay_max_error=dict(traincal=replays[run, "traincal"], val=replays[run, "val"]))
        print(now(), "summarised", run, flush=True)
    revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
    provenance = dict(configuration=configuration, started_or_resumed=now(), tag=tag, revision=revision,
                      dirty=subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True),
                      command=sys.argv, device="CPU", precision="NumPy float64", scene_orders=scene_orders,
                      coverage=coverage,
                      common_val_observations=len(common),
                      dependencies={p: importlib.metadata.version(p) for p in ("numpy", "scipy", "nuscenes-devkit")})
    save(out / "diagnostics.json", dict(provenance=provenance, sources=results))
    destination = CODE / "docs/results/s8/diagnosis" / ("smoke" if args.smoke else "real")
    destination.mkdir(parents=True, exist_ok=True)
    save(destination / "diagnostics.json", dict(provenance=provenance, sources=results))
    render(clean(results), destination, coverage, args.smoke)
    save(out / "DONE.json", dict(completed=now(), result=str(destination), rows=len(results)))
    print(now(), "DONE", out, flush=True)


if __name__ == "__main__":
    main()
