"""Run E5 on immutable published S1/S2 cohorts, CPU only; never tune on val.

Usage: .venv/bin/python eval/s8_batches.py --project /.../cs543 --watch
Polls readiness gates at least 600 seconds apart, snapshots lists and input hashes, fits only traincal,
then fuses and scores the same centre key/objects on val. Two CPU jobs maximum, BLAS threads = 1.
Each completed batch writes paper tables, figures, an auditable hand-back and a merge request.
--smoke exercises one VGGT/LiDAR mini_train -> mini_val run in an explicitly separate namespace.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from threading import Lock
import traceback

CODE = Path(__file__).resolve().parents[1]
TZ = timezone(timedelta(hours=8))
METHODS = ["kf", "kfs", "debias", "kfb", "kfbs", "lastk", "median"]
RUNS = ["lidar_oracle/native", "dav2_metric/mono_depth_focal"] + [f"{m}/{s}" for m in ("vggt", "cut3r")
                                    for s in ("lidar", "mono_depth_focal", "ground_plane", "ego_or_ground")]
S2_KEYS = ["center_prior", "center_prior_fit", "center_bbox_ray", "center_extent", "center_q",
           "center_core", "center_lshape"]
CONTROL_LOCK = Lock()


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(value, indent=1) + "\n")
    temp.replace(path)


def selected(clips, root, run, mask_source="oracle_gt"):
    """Only committed gate members with a completed lifted file; never discover val by metric quality."""
    folder = root / "lifted" / mask_source / run
    return [c for c in clips if (folder / f"{c['clip_id']}.json").is_file()]


def audit_split(clips, kind, expected=None):
    from nuscenes.utils.splits import create_splits_scenes
    names = create_splits_scenes()[kind]
    assert clips and {c["scene"] for c in clips} <= set(names), f"wrong split: {kind}"
    assert len({c["clip_id"] for c in clips}) == len(clips), "duplicate clip ids"
    assert all(c["camera"] == "CAM_FRONT" and c["ref_index"] == 7 and
               len(c["sample_data_tokens"]) == 8 for c in clips), "clip protocol mismatch"
    if expected is not None:
        declared = {c["clip_id"]: c for c in expected}
        assert all(declared.get(c["clip_id"]) == c for c in clips), "gate differs from frozen canonical list"


def inputs(root, run, clips, keys, mask_source="oracle_gt", head_sha=None):
    """Hash all input bytes, and count usable key/class observations before any val score is examined."""
    hashes, counts = [], {k: {c: 0 for c in ("car", "pedestrian")} for k in keys}
    for clip in clips:
        path = root / "lifted" / mask_source / run / f"{clip['clip_id']}.json"
        raw = path.read_bytes()
        hashes.append((clip["clip_id"], hashlib.sha256(raw).hexdigest()))
        record = json.loads(raw)
        if head_sha:
            assert record.get("head", {}).get("own", {}).get("sha256") == head_sha, "S10 val/OOF head mismatch"
        for obj in record["objects"]:
            for key in keys:
                value = obj.get(key)
                if (obj["label"] in counts[key] and isinstance(value, list) and len(value) == 3
                        and all(isinstance(x, (int, float)) and abs(x) < float("inf") for x in value)):
                    counts[key][obj["label"]] += 1
    return digest(hashes), counts


def calibratable_keys(counts, minimum=25):
    """A class-specific estimator can be calibrated without observations of the other class."""
    return [key for key, classes in counts.items() if any(n >= minimum for n in classes.values())]


def audit_parameter_splits(value):
    """S2 uses both machine-readable 'train' and the documented label 'official train'."""
    if isinstance(value, dict):
        for key, item in value.items():
            if key.endswith("split") and isinstance(item, str):
                assert item in ("train", "traincal", "official train"), "S2 parameter split leakage"
            audit_parameter_splits(item)
    elif isinstance(value, list):
        for item in value:
            audit_parameter_splits(item)


def freeze_inputs(source, destination, run, clips, mask_source, expected_hash):
    """Retain the exact measurement bytes; upstream fitted/head files may be refreshed between stages."""
    hashes = []
    for clip in clips:
        relative = Path("lifted") / mask_source / run / f"{clip['clip_id']}.json"
        raw = (source / relative).read_bytes()
        hashes.append((clip["clip_id"], hashlib.sha256(raw).hexdigest()))
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            assert target.read_bytes() == raw, "frozen input collision; preserve this cohort and use a new identity"
        else:
            temporary = target.with_suffix(".json.tmp")
            temporary.write_bytes(raw)
            temporary.replace(target)
    assert digest(hashes) == expected_hash, "upstream inputs changed during snapshot; defer until next cohort"
    save(destination / "_snapshot.json", dict(source=str(source), run=run, mask_source=mask_source,
                                            aggregate_sha256=expected_hash, files=hashes))
    return destination


def env(project, output_set, clips, smoke=False):
    output = project / "root/outputs" / output_set
    output.mkdir(parents=True, exist_ok=True)
    cache = project / "root/outputs" / ("s8_cache_mini" if smoke else "s8_cache_trainval") / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    if not (output / "cache").exists():
        (output / "cache").symlink_to(cache, target_is_directory=True)
    result = dict(os.environ, FF3D_ROOT=str(project / "root"), FF3D_OUTPUT_SET=output_set,
                  FF3D_CLIPS=str(clips), FF3D_NUSC_VERSION="v1.0-mini" if smoke else "v1.0-trainval",
                  FF3D_DATAROOT=str(project.parent / "shared/data/nuscenes" / ("mini" if smoke else "full")),
                  FF3D_SEED="543", PYTHONHASHSEED="543", CUDA_VISIBLE_DEVICES="", OMP_NUM_THREADS="1",
                  OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", WANDB_MODE="disabled", DO_NOT_TRACK="1",
                  HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    for key in ("FF3D_SHARD", "FF3D_SHARDS", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        result.pop(key, None)
    return result


def execute(argv, environment, log, record):
    started = time.monotonic()
    with log.open("w") as fh:
        result = subprocess.run(argv, cwd=CODE, env=environment, stdin=subprocess.DEVNULL,
                                stdout=fh, stderr=subprocess.STDOUT)
    record.append(dict(command=argv, log=str(log), returncode=result.returncode, seconds=time.monotonic() - started))
    if result.returncode:
        raise RuntimeError(f"exit {result.returncode}: {log}")


def process(project, cfg, smoke=False):
    source, run = cfg["source"], cfg["run"]
    methods = cfg.get("methods", METHODS)
    train_root, val_root = cfg["train_root"], cfg["val_root"]
    train = selected(cfg["train"], train_root, run)
    mask_source = cfg.get("mask_source", "oracle_gt")
    val = selected(cfg["val"], val_root, run, mask_source)
    if not train or not val:
        return None
    requested = cfg["keys"]
    train_hash, counts = inputs(train_root, run, train, requested)
    keys = calibratable_keys(counts)
    if not keys:
        return None
    val_hash, _ = inputs(val_root, run, val, keys, mask_source, cfg.get("head_sha256"))
    code_hash = digest({f: hashlib.sha256((CODE / f).read_bytes()).hexdigest() for f in
                        ("geometry/track_fusion.py", "eval/tracks.py", "eval/track_stats.py",
                         "datasets/nuscenes_io.py", "eval/localization.py", "eval/metrics.py",
                         "eval/gt_filter.py", "setup/audit_s1.py")})
    identity = dict(source=source, run=run, keys=keys, train=train_hash, val=val_hash, code=code_hash,
                    methods=methods, bootstrap_draws=1000, bootstrap_seed=0, smoke=smoke, mask_source=mask_source,
                    association_sha256=cfg.get("association_sha256"), head_sha256=cfg.get("head_sha256"),
                    train_clips_sha256=digest(train), val_clips_sha256=digest(val))
    if cfg.get("selected_by_class"):
        identity["selection_sha256"] = digest(cfg["selected_by_class"])
    if cfg.get("parameter_schema"):
        identity["parameter_schema"] = cfg["parameter_schema"]
    tag = digest(identity)[:16]
    folder = project / "runs/s8/batches" / tag
    # A proven label-only correction can reuse the original numeric measurements. Exact full-code
    # hashes bound this exception; any other scientific-code change gets a fresh cohort as usual.
    equivalence = project / "runs/s8/tier_equivalence.json"
    if equivalence.exists():
        rules = json.loads(equivalence.read_text()).get(code_hash, {})
        for previous in rules.get("prior_codes", []):
            legacy = {k: v for k, v in dict(identity, code=previous).items()
                      if k not in ("train_clips_sha256", "val_clips_sha256")}
            old_tag = digest(legacy)[:16]
            old = project / "runs/s8/batches" / old_tag / "completed.json"
            if old.exists():
                if (json.loads((old.parent / "traincal_clips.json").read_text()) != train or
                        json.loads((old.parent / "val_clips.json").read_text()) != val):
                    continue
                record = json.loads(old.read_text())
                assert record.get("tier_correction", {}).get("code") == code_hash
                return record
    if (folder / "completed.json").exists():
        return json.loads((folder / "completed.json").read_text())
    if (folder / "FAILED.json").exists():
        return None
    folder.mkdir(parents=True, exist_ok=True)
    save(folder / "traincal_clips.json", train)
    save(folder / "val_clips.json", val)
    fit_tag = digest(dict(source=source, run=run, keys=keys, train=train_hash, code=code_hash,
                          clips=digest(train)))[:16]
    fit_set, val_set = f"s8_{source}_fit_{fit_tag}", f"s8_{source}_val_{tag}"
    params = project / "root/outputs" / fit_set / "track_params/oracle_gt" / f"{run}.json"
    python = str(project / "wt/s8/.venv/bin/python")
    revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
    meta = dict(identity, tag=tag, started=now(), revision=revision,
                dirty=subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True),
                train_root=str(train_root), val_root=str(val_root), n_train=len(train), n_val=len(val),
                train_scenes=len({c["scene"] for c in train}), val_scenes=len({c["scene"] for c in val}),
                expected_val=cfg["expected_val"], partial=len(val) != cfg["expected_val"], smoke=smoke,
                published_gate_records=cfg.get("gate_records"),
                calibration_note=cfg.get("calibration_note", "oracle traincal residuals; oracle val association"),
                upstream_preparation=cfg.get("upstream_preparation"),
                seed=543, bootstrap_seed=0, methods=methods, fit_set=fit_set, val_set=val_set,
                selected_by_class=cfg.get("selected_by_class"), parameter_root=cfg.get("parameter_root"),
                device="CPU", precision="NumPy float64", units="metres",
                state_frame="global via reference-camera ego pose", measurement_shape=[3],
                evaluation="BEV xy; current frame z retained; causal KF and offline RTS separated",
                measurement_counts=counts, commands=[],
                versions={d.metadata["Name"]: d.version for d in importlib.metadata.distributions()
                          if d.metadata["Name"]})
    weights = project / "runs/s1/manifest.json"
    if weights.exists():
        raw = weights.read_bytes()
        (folder / "upstream_s1_manifest.json").write_bytes(raw)
        meta["upstream_s1_manifest_sha256"] = hashlib.sha256(raw).hexdigest()
    meta["upstream_manifests"] = {}
    for name in cfg.get("upstream_manifests", []):
        origin = Path(name)
        raw = origin.read_bytes()
        target = folder / ("upstream_" + origin.name)
        target.write_bytes(raw)
        meta["upstream_manifests"][str(origin)] = hashlib.sha256(raw).hexdigest()
    save(folder / "batch.json", meta)
    try:
        if source == "s2":
            parameters = {}
            parameter_root = Path(cfg.get("parameter_root", project / "runs/s2/params"))
            for origin in sorted(parameter_root.glob("*.json")):
                raw = origin.read_bytes()
                audit_parameter_splits(json.loads(raw))
                (folder / ("s2_" + origin.name)).write_bytes(raw)
                parameters[str(origin)] = hashlib.sha256(raw).hexdigest()
            assert parameters, "S2 fitted parameter provenance is absent"
            meta["upstream_s2_parameters"] = parameters
            if cfg.get("free_choice_path"):
                choice = Path(cfg["free_choice_path"])
                raw = choice.read_bytes()
                (folder / "s2_best_free_traincal.txt").write_bytes(raw)
                meta["upstream_s2_scale_choice_sha256"] = hashlib.sha256(raw).hexdigest()
        train_snapshot = project / "root/outputs" / f"s8_inputs_{digest([run, train_hash, 'oracle_gt'])[:16]}"
        val_snapshot = project / "root/outputs" / f"s8_inputs_{digest([run, val_hash, mask_source])[:16]}"
        freeze_inputs(train_root, train_snapshot, run, train, "oracle_gt", train_hash)
        freeze_inputs(val_root, val_snapshot, run, val, mask_source, val_hash)
        meta.update(train_snapshot=str(train_snapshot), val_snapshot=str(val_snapshot))
        fit_env = env(project, fit_set, folder / "traincal_clips.json", smoke)
        if not params.exists():
            execute([python, "geometry/track_fusion.py", "fit", "oracle_gt", run, "--split",
                     "mini_train" if smoke else "traincal", "--keys", *keys, "--source-root", str(train_snapshot)],
                    fit_env, folder / "fit.log", meta["commands"])
        fitted = json.loads(params.read_text())
        assert all(fitted["keys"].get(k) for k in keys), "too few scored residuals"
        meta["fitted_classes"] = {k: sorted(fitted["keys"][k]) for k in keys}
        meta["params"] = str(params)
        meta["params_sha256"] = hashlib.sha256(params.read_bytes()).hexdigest()
        val_env = env(project, val_set, folder / "val_clips.json", smoke)
        control_set = f"s8_control_{'smoke_' if smoke else ''}{digest(val)[:16]}"
        control = project / "root/outputs" / control_set / "lifted/oracle_gt/gt_control/control.json"
        with CONTROL_LOCK:
            if not control.exists():
                execute([python, "setup/audit_s1.py", "control"],
                        env(project, control_set, folder / "val_clips.json", smoke),
                        folder / "control.log", meta["commands"])
        meta["positive_control"] = dict(path=str(control), **json.loads(control.read_text()))
        track_args = ["--tracks", f"s3={cfg['tracks']}"] if cfg.get("tracks") else []
        score_args = ["--tracker", "s3", "--association-map", str(cfg["evaluation_map"])] if cfg.get("tracks") else []
        execute([python, "geometry/track_fusion.py", "run", mask_source, run, "--params", str(params),
                 "--source-root", str(val_snapshot), "--methods", *methods, *track_args],
                val_env, folder / "fuse.log", meta["commands"])
        execute([python, "eval/tracks.py", mask_source, run, "--keys", *keys, "--methods", *methods,
                 "--source-root", str(val_snapshot), "--split", "mini_val" if smoke else "val", "--name", "e5",
                 "--boot", "1000", "--seed", "0", "--figures", *score_args],
                val_env, folder / "eval.log", meta["commands"])
        table_root = project / "root/outputs" / val_set / "eval" / mask_source
        meta.update(completed=now(), summary=str(table_root / "e5_summary.json"), table=str(table_root / "e5.md"),
                    figures=[str(p) for p in table_root.glob("e5*.png")])
        save(folder / "batch.json", meta)
        save(folder / "completed.json", meta)
        return meta
    except Exception:
        meta.update(failed=now(), error=traceback.format_exc())
        save(folder / "FAILED.json", meta)
        save(folder / "batch.json", meta)
        return None


def safe_process(project, cfg, smoke=False):
    try:
        return process(project, cfg, smoke)
    except Exception:
        name = cfg["source"] + "_" + cfg["run"].replace("/", "_")
        save(project / "runs/s8/preflight" / f"{name}.json",
             dict(updated=now(), error=traceback.format_exc(), source=cfg["source"], run=cfg["run"]))
        return None


def gate(project, kind):
    path = project / "gates" / f"s1_{kind}_recon_ready"
    if not path.exists():
        return None
    record = json.loads(path.read_text())
    clip_path = Path(record["clip_list"])
    raw = clip_path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == record["clip_list_sha256"]
    clips = json.loads(raw)
    manifest = json.loads((project / f"runs/s1/lists/{kind}.inputs.json").read_text())
    canonical = Path(manifest["clip_list"]).read_bytes()
    assert hashlib.sha256(canonical).hexdigest() == manifest["clip_list_sha256"]
    expected = json.loads(canonical)
    assert expected == [entry["clip"] for entry in manifest["entries"]]
    assert manifest["version"] == "v1.0-trainval" and manifest["metadata_audit"]["split_checked"] == kind
    audit_split(clips, "train" if kind == "traincal" else "val", expected)
    assert len(clips) == record["clips"]
    return dict(record=record, clips=clips)


def configs(project, gates):
    a, b = gates["traincal"], gates["val"]
    if not a or not b:
        return []
    result = [dict(source="s1", run=r, keys=["center_prior"], train=a["clips"], val=b["clips"],
                   train_root=project / "root/outputs/traincal", val_root=project / "root/outputs/val",
                   expected_val=b["record"]["expected_clips"],
                   gate_records={k: g["record"] for k, g in gates.items()}) for r in RUNS]
    best = project / "runs/s2/best_free_traincal.txt"
    if best.exists() and (project / "gates/s2_traincal_fitted").exists():
        free = dict(line.split() for line in best.read_text().splitlines() if line.strip() and not line.startswith("#"))
        for model in sorted(set(("vggt", "cut3r")) | set(free)):
            for scale in dict.fromkeys(["lidar", free.get(model, "")]):
                if scale:
                    result.append(dict(source="s2", run=f"{model}/{scale}", keys=S2_KEYS,
                                       train=a["clips"], val=b["clips"],
                                       train_root=project / "root/outputs/s2_traincal",
                                       val_root=project / "root/outputs/s2_val",
                                       expected_val=b["record"]["expected_clips"],
                                       gate_records={k: g["record"] for k, g in gates.items()}))
    return result


def downstream(project, gates, only):
    """Prepare existing S10 OOF artifacts and S3 tracks; all generated files belong to S8."""
    a, b = gates["traincal"], gates["val"]
    if not a or not b:
        return []
    result = []
    python = str(project / "wt/s8/.venv/bin/python")
    shared = dict(train=a["clips"], val=b["clips"], expected_val=b["record"]["expected_clips"],
                  gate_records={k: g["record"] for k, g in gates.items()})
    root = project / "root/outputs"
    head_folders = (root / "s10_val/lifted/oracle_gt").glob("*/*+head") if only == "s10" else []
    for folder in head_folders:
        base = f"{folder.parent.name}/{folder.name.removesuffix('+head')}"
        cv = root / "s10_traincal/heads/oracle_gt" / base.replace("/", "__") / "cv.json"
        oof = cv.with_name("oof.npz")
        if not cv.exists() or not oof.exists():
            continue
        try:
            cv_bytes, oof_bytes = cv.read_bytes(), oof.read_bytes()
            meta = json.loads(cv_bytes)["meta"]
            weights_bytes = cv.with_name("heads.pkl").read_bytes()
            assert hashlib.sha256(weights_bytes).hexdigest() == meta["sha256"], "S10 head still changing"
            tag = digest(dict(cv=hashlib.sha256(cv_bytes).hexdigest(),
                              oof=hashlib.sha256(oof_bytes).hexdigest(), clips=digest(a["clips"]),
                              adapter=hashlib.sha256((CODE / "eval/head_oof.py").read_bytes()).hexdigest()))[:16]
            prep = project / "runs/s8/prepared" / f"s10_{tag}"
            prep.mkdir(parents=True, exist_ok=True)
            save(prep / "clips.json", a["clips"])
            output_set = f"s8_s10_oof_{tag}"
            if not (prep / "DONE").exists():
                artifacts = prep / "artifacts"
                artifacts.mkdir(exist_ok=True)
                for name, raw in (("cv.json", cv_bytes), ("oof.npz", oof_bytes), ("heads.pkl", weights_bytes)):
                    (artifacts / name).write_bytes(raw)
                save(prep / "upstream_sources.json",
                     dict(cv=str(cv), oof=str(oof), head=str(cv.with_name("heads.pkl"))))
                execute([python, "eval/head_oof.py", "--cv", str(artifacts / "cv.json"),
                         "--clips", str(prep / "clips.json"),
                         "--run", base], env(project, output_set, prep / "clips.json"), prep / "export.log", [])
                (prep / "DONE").write_text(now() + "\n")
            result.append(dict(shared, source="s10", run=base + "+head", keys=["center_head"],
                               train_root=root / output_set, val_root=root / "s10_val", head_sha256=meta["sha256"],
                               upstream_preparation=str(prep),
                               calibration_note="S10 scene-grouped OOF traincal predictions; CV-selected settings, "
                               "not nested CV; final full-traincal head on val; no S8 model training"))
        except Exception:
            save(project / "runs/s8/preflight/s10_preparation.json", dict(updated=now(), error=traceback.format_exc()))
    tracks = root / "val/tracks/gdino2_dav2"
    paths = [tracks / f"{scene}.json" for scene in sorted({c["scene"] for c in b["clips"]})]
    if only == "s3" and (project / "gates/s3_video_masks_ready").exists() and all(path.exists() for path in paths):
        try:
            track_digests = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
            tag = digest(dict(clips=digest(b["clips"]),
                              tracks=track_digests,
                              adapter=hashlib.sha256((CODE / "eval/track_maps.py").read_bytes()).hexdigest()))[:16]
            prep = project / "runs/s8/prepared" / f"s3_{tag}"
            prep.mkdir(parents=True, exist_ok=True)
            save(prep / "clips.json", b["clips"])
            if not (prep / "DONE").exists():
                frozen = prep / "scene_tracks"
                frozen.mkdir(exist_ok=True)
                for origin in paths:
                    raw = origin.read_bytes()
                    assert hashlib.sha256(raw).hexdigest() == track_digests[str(origin)], "S3 tracks still changing"
                    (frozen / origin.name).write_bytes(raw)
                execute([python, "eval/track_maps.py", "--source-root", str(root / "val"), "--tracks", str(frozen),
                         "--clips", str(prep / "clips.json"), "--out", str(prep)],
                        env(project, f"s8_s3_maps_{tag}", prep / "clips.json"), prep / "maps.log", [])
                (prep / "DONE").write_text(now() + "\n")
            lifted_set = f"s8_s3_lift_{tag}"
            environment = env(project, lifted_set, prep / "clips.json")
            private = root / lifted_set
            for name in ("masks", "recon"):
                if not (private / name).exists():
                    (private / name).symlink_to(root / "val" / name, target_is_directory=True)
            detector_runs = ["dav2_metric/mono_depth_focal"] + [f"{m}/{s}" for m in ("vggt", "cut3r")
                                                                     for s in ("lidar", "mono_depth_focal")]
            for measurement in detector_runs:
                val_root = root / "val" if measurement.startswith("dav2_metric/") else private
                if val_root == private:
                    model, scale = measurement.split("/")
                    execute([python, "geometry/lift.py", model, scale, "gdino2_sam2"], environment,
                            prep / f"lift_{model}_{scale}.log", [])
                result.append(dict(shared, source="s3", run=measurement, keys=["center_prior"],
                                   mask_source="gdino2_sam2", train_root=root / "traincal", val_root=val_root,
                                   tracks=prep / "tracks.json", evaluation_map=prep / "evaluation.json",
                                   association_sha256=tag, upstream_preparation=str(prep),
                                   calibration_note="Noise transferred from oracle-mask traincal residuals for "
                                   "the same "
                                   "measurement key/model/scale; detector tracks from S3; strata fixed by 2D IoU. "
                                   "Detector scales are fixed lidar/mono_depth_focal baselines, not selected on val"))
        except Exception:
            save(project / "runs/s8/preflight/s3_preparation.json", dict(updated=now(), error=traceback.format_exc()))
    return result


def sync_final(project, phase):
    """Merge only into S8, while idle, before a new source phase. Preserve both appended interface sections."""
    prefix = ["git", "-C", str(CODE)]
    final = subprocess.check_output(["git", f"--git-dir={project / 'ff3d.git'}", "rev-parse", "final"],
                                    text=True).strip()
    state_path = project / "runs/s8/phase_sync.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    if state.get(phase, {}).get("final") == final:
        return state[phase]["passed"]
    if subprocess.check_output([*prefix, "status", "--porcelain"], text=True).strip():
        return False
    before = subprocess.check_output([*prefix, "rev-parse", "HEAD"], text=True).strip()
    folder = project / "runs/s8/integration" / f"{phase}_{final[:12]}"
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "merge.log").open("w") as fh:
        merged = subprocess.run([*prefix, "pull", "--no-rebase", "--no-edit", str(project / "ff3d.git"), "final"],
                                stdout=fh, stderr=subprocess.STDOUT)
    if merged.returncode:
        conflicts = subprocess.check_output([*prefix, "diff", "--name-only", "--diff-filter=U"], text=True).splitlines()
        if conflicts == ["docs/interfaces.md"]:
            sides = []
            for index in (2, 1, 3):
                target = folder / f"interfaces_{index}.md"
                target.write_bytes(subprocess.check_output([*prefix, "show", f":{index}:docs/interfaces.md"]))
                sides.append(str(target))
            union = subprocess.run(["git", "merge-file", "--union", *sides])
            if union.returncode not in (0, 1):
                raise RuntimeError("could not preserve appended interfaces")
            (CODE / "docs/interfaces.md").write_bytes(Path(sides[0]).read_bytes())
            subprocess.run([*prefix, "add", "docs/interfaces.md"], check=True)
            subprocess.run([*prefix, "commit", "-m", f"Merge final before S8 {phase} phase"], check=True)
        else:
            subprocess.run([*prefix, "merge", "--abort"], check=True)
            state[phase] = dict(final=final, passed=False, conflicts=conflicts, updated=now())
            save(state_path, state)
            (project / "runs/s8/BLOCKED.md").write_text(
                f"{now()} Phase {phase}: final merge has source conflicts {conflicts}; merge aborted; "
                f"other phases continue on the preserved S8 branch. Evidence: {folder}/merge.log.\n")
            return False
    changed = subprocess.check_output([*prefix, "diff", "--name-only", before, "HEAD"], text=True).splitlines()
    if any(name.startswith(("datasets/", "geometry/", "eval/")) for name in changed):
        for test in ("test_eval", "test_lift", "test_track_fusion", "test_track_stats"):
            with (folder / f"{test}.log").open("w") as fh:
                checked = subprocess.run([str(project / "wt/s8/.venv/bin/python"), f"tests/{test}.py"], cwd=CODE,
                                         stdout=fh, stderr=subprocess.STDOUT)
            if checked.returncode:
                state[phase] = dict(final=final, passed=False, failed=test, updated=now())
                save(state_path, state)
                return False
    subprocess.run([*prefix, "push", str(project / "ff3d.git"), "HEAD:s/s8"], check=True)
    state[phase] = dict(final=final, passed=True, updated=now())
    save(state_path, state)
    return True


def fmt(value, ci):
    if value is None:
        return "unavailable"
    return f"{value:.6f} [{ci[0]:.6f}, {ci[1]:.6f}]"


def write_overview(project):
    """Render existing measured rows for fixed baseline/model comparisons; do not select on val scores."""
    docs = CODE / "docs/results/s8"
    latest = {}
    for path in (project / "runs/s8/batches").glob("*/completed.json"):
        item = json.loads(path.read_text())
        if item["smoke"] or item["source"] != "s1":
            continue
        prior = latest.get(item["run"])
        if prior is None or (item["n_val"], item["n_train"], item["completed"]) > (
                prior["n_val"], prior["n_train"], prior["completed"]):
            latest[item["run"]] = item
    methods = ("single", "kf", "kfs")
    selected = []
    runs = ("lidar_oracle/native", "dav2_metric/mono_depth_focal", "vggt/lidar", "vggt/mono_depth_focal",
            "cut3r/lidar", "cut3r/mono_depth_focal")
    for run in runs:
        if run not in latest:
            continue
        b = latest[run]
        rows = json.loads(Path(b["summary"]).read_text())["rows"]
        for label in ("car", "pedestrian"):
            chosen = {r["method"]: r for r in rows if r["key"] == "center_prior" and r["group"] == label}
            assert all(m in chosen for m in methods)
            selected.append((run, label, b, chosen))
    md = ["# S8 E5: primary oracle comparisons", "",
          "These are existing measured `center_prior` rows, not a selection of the best val result. "
          "The fixed comparisons are the LiDAR/DAV2 baselines and VGGT/CUT3R with LiDAR or focal-corrected "
          "monocular-depth scale. Each linked cohort gives val/traincal coverage, all methods, all four recall "
          "thresholds, range/motion/history/track-length strata, figures and exact provenance. Partial cohorts "
          "do not establish full-val results. Different runs can have different coverage as data arrives.", "",
          "Intervals: 95% scene bootstrap, 1000 draws, seed 0; differences use paired draws and the same "
          "reference-object rows. N is GT / finite-error observations. Missing depth remains a recall miss. "
          "Motion strata use known GT speeds; unknown speeds are not assigned static or moving. "
          "Negative median change means lower error. KF is causal; RTS uses the full track offline. "
          "All post-processing, including single-frame debias, uses dataset ego poses in this implementation; "
          "free input scales become an odometry upper bound after post-processing. Calibration gains must "
          "be distinguished from temporal gains; the full tables include the debiased single-frame baseline.", "",
          "| run / class | input -> fusion tier | N GT / finite | single median m [95%] | KF median m [95%] | "
          "paired KF change m [95%] | RTS median m [95%] | paired RTS change m [95%] |",
          "|---|---|---:|---|---|---|---|---|"]
    for run, label, b, rows in selected:
        single, kf, rts = (rows[m] for m in methods)
        cells = [f"[{run} / {label}](val/{b['tag']}/README.md)", single["tier"] + " -> " + kf["tier"],
                 f"{single['n']} / {single['n_lifted']}"]
        cells += [fmt(r[k], r[k + "_ci"]) for r, k in ((single, "median"), (kf, "median"),
                  (kf, "delta_median"), (rts, "median"), (rts, "delta_median"))]
        md.append("| " + " | ".join(cells) + " |")
    md += ["", "| run / class | N GT | single R@2 % [95%] | KF R@2 % [95%] | paired KF change pp [95%] | "
           "RTS R@2 % [95%] | paired RTS change pp [95%] |", "|---|---:|---|---|---|---|---|"]
    for run, label, b, rows in selected:
        single, kf, rts = (rows[m] for m in methods)
        cells = [f"[{run} / {label}](val/{b['tag']}/README.md)", str(single["n"])]
        cells += [fmt(r[k], r[k + "_ci"]) for r, k in ((single, "r@2"), (kf, "r@2"),
                  (kf, "delta_r@2"), (rts, "r@2"), (rts, "delta_r@2"))]
        md.append("| " + " | ".join(cells) + " |")
    (docs / "OVERVIEW.md").write_text("\n".join(md) + "\n")
    summary = docs / "README.md"
    if "[Primary comparisons](OVERVIEW.md)" not in summary.read_text():
        content = summary.read_text().replace("# S8 E5: track fusion\n", "# S8 E5: track fusion\n\n"
                                             "[Primary comparisons](OVERVIEW.md): same-object medians, recall "
                                             "and paired changes with intervals.\n", 1)
        summary.write_text(content)
    (project / "runs/s8/README.md").write_text(summary.read_text())
    diagnosis = docs / "diagnosis/FINDINGS.md"
    if diagnosis.exists() and "[Regression diagnosis]" not in summary.read_text():
        content = summary.read_text().replace("# S8 E5: track fusion\n\n", "# S8 E5: track fusion\n\n"
                      "[Regression diagnosis](diagnosis/FINDINGS.md): bias persistence, motion lag, train objective "
                      "and pre-gate consistency. The targeted continuation uses S2-selected keys and S10 OOF heads "
                      "for VGGT, UniDepth V2 and Pi3.\n\n", 1)
        summary.write_text(content)
        (project / "runs/s8/README.md").write_text(content)


def write_priority_overview(project):
    """Show traincal-selected class keys and the fixed learned-head key, never val-selected rows."""
    docs = CODE / "docs/results/s8"
    latest = {}
    for path in (project / "runs/s8/batches").glob("*/completed.json"):
        b = json.loads(path.read_text())
        if b["smoke"] or b["source"] not in ("s2", "s10"):
            continue
        key = b["source"], b["run"]
        prior = latest.get(key)
        if prior is None or (b["n_val"], b["n_train"], b["completed"]) > (
                prior["n_val"], prior["n_train"], prior["completed"]):
            latest[key] = b
    if not latest:
        return
    md = ["# S8 E5: fitted centres and learned heads", "",
          "S2 class keys and free scale are selected on traincal. S10 uses its fixed center_head key, "
          "with fusion noise fitted on scene-grouped OOF train predictions for CV-selected settings "
          "(not nested CV). No row or method is selected using val metrics. Each row compares the same "
          "key on the same objects. Missing depth remains a recall miss; error medians condition on "
          "finite estimates. Temporal methods use dataset ego poses and are at least odometry upper bounds.", "",
          "Intervals are 95% paired scene bootstrap (1000 draws, seed 0). N is scored GT / finite "
          "observations. Linked cohorts include all keys, range, motion, history and track-length strata, "
          "figures and provenance. The cohort with most references is shown when generations differ; "
          "cross-model comparisons may have different support. RTS is offline.", "",
          "| source / run / class / key | val references / scenes | input -> fusion tier | N GT / finite | "
          "single R@2 % [95%] | KF change pp [95%] | RTS change pp [95%] | "
          "single median m [95%] | KF change m [95%] | RTS change m [95%] |",
          "|---|---|---|---:|---|---|---|---|---|---|"]
    for (source, run), b in sorted(latest.items()):
        rows = json.loads(Path(b["summary"]).read_text())["rows"]
        for label in ("car", "pedestrian"):
            key = (b.get("selected_by_class") or {}).get(label) if source == "s2" else "center_head"
            if not key:
                continue
            chosen = {r["method"]: r for r in rows if r["key"] == key and r["group"] == label}
            if not all(m in chosen for m in ("single", "kf", "kfs")):
                continue
            single, kf, rts = (chosen[m] for m in ("single", "kf", "kfs"))
            cells = [f"[{source} / {run} / {label} / {key}](val/{b['tag']}/README.md)",
                     f"{b['n_val']}/{b['expected_val']} / {b['val_scenes']}",
                     single["tier"] + " -> " + kf["tier"], f"{single['n']} / {single['n_lifted']}"]
            cells += [fmt(r[k], r[k + "_ci"]) for r, k in
                      ((single, "r@2"), (kf, "delta_r@2"), (rts, "delta_r@2"),
                       (single, "median"), (kf, "delta_median"), (rts, "delta_median"))]
            md.append("| " + " | ".join(cells) + " |")
    (docs / "PRIORITY.md").write_text("\n".join(md) + "\n")
    summary = docs / "README.md"
    content = summary.read_text()
    if "[Fitted centres and heads](PRIORITY.md)" not in content:
        content = content.replace("# S8 E5: track fusion\n\n", "# S8 E5: track fusion\n\n"
                                  "[Fitted centres and heads](PRIORITY.md): fixed class-key comparisons "
                                  "for S2 and S10, with paired intervals.\n\n", 1)
        summary.write_text(content)
        (project / "runs/s8/README.md").write_text(content)


def publish(project, batches, smoke=False):
    """Write self-contained per-batch tables/JSON/figures and measured hand-backs, preserving mini."""
    import shutil
    run_dir, docs = project / "runs/s8", CODE / "docs/results/s8"
    fresh = [b for b in batches if not (run_dir / "batches" / b["tag"] / "PUBLISHED").exists()]
    if not fresh:
        return
    handbacks = [int(p.stem.split("_")[1]) for p in run_dir.glob("HANDBACK_*.md")]
    number = max(handbacks, default=0) + 1
    body = [f"# S8 hand-back {number}: {'mini smoke only' if smoke else 'real-data E5'}", "",
            "All intervals below are 95% paired scene bootstrap (1000 draws, seed 0). Display: six decimals; "
            "the JSON files preserve full precision. No val-based model/scale/method selection.", ""]
    for b in fresh:
        start = len(body)
        dest = docs / ("takeover_smoke" if smoke else "val") / b["tag"]
        dest.mkdir(parents=True, exist_ok=True)
        for source in [b["table"], b["summary"], *b["figures"]]:
            shutil.copyfile(source, dest / Path(source).name)
        shutil.copyfile(run_dir / "batches" / b["tag"] / "batch.json", dest / "provenance.json")
        d = json.loads(Path(b["summary"]).read_text())
        body += [f"## {b['source']} {b['run']}: {b['n_val']}/{b['expected_val']} val references; "
                 f"{b['val_scenes']} scenes; partial={b['partial']}; smoke={b['smoke']}", "",
                 f"Noise fit: {b['n_train']} traincal references, {b['train_scenes']} scenes; "
                 f"keys: {', '.join(b['keys'])}. Commit {b['revision']}; dirty={b['dirty']!r}. "
                 "Source and weight hashes, dependencies, seeds, commands: "
                 f"{dest.relative_to(CODE)}/provenance.json.", "",
                 "| key / class / method | tier | n | scenes | R@2 % [95%] | median m [95%] | "
                 "ΔR@2 pp [95%] | Δ median m [95%] |",
                 "|---|---|---:|---:|---|---|---|---|"]
        for r in d["rows"]:
            if r["group"] not in ("car", "pedestrian") or r["method"] not in ("single", "kf", "kfs"):
                continue
            body.append(f"| {r['key']} / {r['group']} / {r['method']} | {r['tier']} | {r['n']} | {r['n_scenes']} | "
                        + " | ".join(fmt(r[k], r[k + "_ci"]) for k in
                                     ("r@2", "median", "delta_r@2", "delta_median")) + " |")
        body += ["", f"Outputs: root/outputs/{b['val_set']}; fit: {b['params']}; "
                 f"run record: runs/s8/batches/{b['tag']}. No new GPU use (0 GPU-hours).", ""]
        (dest / "README.md").write_text("\n".join(body[start:]) + "\n")
        (run_dir / "batches" / b["tag"] / "PUBLISHED").write_text(now() + "\n")
    body += ["## Limits and remaining work", "",
             "D1-D4: prior mini overlap, extra bias methods, fixed velocity prior, weak mini intervals. "
             "D5: partial cohorts are availability snapshots and are not full val; track length is truncated by "
             "coverage. D6: all temporal fusion uses dataset ego poses and is at least an odometry upper bound. "
             "Single-frame debias also uses global BEV and dataset poses, so its free-scale tier is an odometry "
             "upper bound. "
             "D7: a real per-checkout NAS venv reads frozen shared package paths. Filter/noise choices are fitted "
             "on traincal only. D8: detector noise is transferred from oracle traincal for the same key/model/scale. "
             "D9: S10 uses scene-grouped OOF predictions for CV-selected settings; CV is not nested. S10 requires "
             "matching OOF/final-head hashes; S3 requires its video gate and track files. Detector error medians "
             "follow the standard scorer and condition on a 3D match within 4 m; recall includes every scored GT. "
             "Synthetic and mini smoke checks remain separate from scientific results.", ""]
    handback = "\n".join(body) + "\n"
    (run_dir / f"HANDBACK_{number}.md").write_text(handback)
    if not smoke:
        summary = docs / "README.md"
        mini = docs / "mini_smoke.md"
        if not mini.exists():
            shutil.copyfile(summary, mini)
        latest = {}
        for record in (run_dir / "batches").glob("*/completed.json"):
            item = json.loads(record.read_text())
            if item["smoke"]:
                continue
            key = item["source"], item["run"]
            prior = latest.get(key)
            if prior is None or (item["n_val"], item["n_train"], item["completed"]) > (
                    prior["n_val"], prior["n_train"], prior["completed"]):
                latest[key] = item
        index = ["| source / run | val references | val scenes | traincal references | partial | tables / figures |",
                 "|---|---:|---:|---:|---|---|"]
        for (source, name), item in sorted(latest.items()):
            index.append(f"| {source} / {name} | {item['n_val']}/{item['expected_val']} | {item['val_scenes']} | "
                         f"{item['n_train']} | {item['partial']} | [cohort](val/{item['tag']}/README.md) |")
        primary = latest.get(("s1", "vggt/lidar"))
        if primary:
            index += ["", f"![Error versus observations](val/{primary['tag']}/e5_err_vs_nobs.png)"]
        summary.write_text("# S8 E5: track fusion\n\nLatest measured availability-cohort results follow; "
                           "partial means the official 150-scene val is incomplete. Earlier mini smoke: "
                           "[mini_smoke.md](mini_smoke.md). Coordinate control: "
                           "[val_control](val_control/README.md). Full tables, all methods, strata and one figure per "
                           "run are in the linked cohort folders.\n\n" + "\n".join(index) + "\n\n" + handback)
        (run_dir / "README.md").write_text(summary.read_text())
        write_overview(project)
        write_priority_overview(project)
    with (run_dir / "STATUS.md").open("a") as fh:
        fh.write(f"\n- {now()} Published HANDBACK_{number}.md: {len(fresh)} E5 batches, smoke={smoke}; GPU-hours 0.\n")


def deliver(project, request_merge=True):
    """Only S8 result files are committed; the remote is the local NAS bare repository, never GitHub."""
    prefix = ["git", "-C", str(CODE)]
    status = subprocess.check_output([*prefix, "status", "--porcelain"], text=True)
    outside = [line for line in status.splitlines() if not line[3:].startswith("docs/results/s8/")]
    if outside:
        print(now(), "Result commit deferred: other checkout edits", outside, flush=True)
        return
    if not status:
        return
    subprocess.run([*prefix, "add", "--", "docs/results/s8"], check=True)
    subprocess.run([*prefix, "commit", "-m", "Record E5 track fusion cohorts and paired intervals"], check=True)
    revision = subprocess.check_output([*prefix, "rev-parse", "HEAD"], text=True).strip()
    subprocess.run([*prefix, "push", str(project / "ff3d.git"), "HEAD:s/s8"], check=True)
    if not request_merge:
        return
    request = project / "runs/s8/MERGE_REQUEST"
    if request.exists():
        request = project / "runs/s8/MERGE_REQUEST_NEXT"
    temporary = request.with_suffix(".tmp")
    temporary.write_text(f"{revision}\nRecord E5 measured cohort tables, paired scene intervals and figures.\n"
                         "Preserve exact input/parameter/weight hashes and separate partial val from mini smoke.\n")
    temporary.replace(request)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--watch", action="store_true")
    ap.add_argument("--poll", type=int, default=600)
    ap.add_argument("--workers", type=int, choices=(1, 2), default=2)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--initial-delay", type=int, default=0, help="wait before the first gate read")
    args = ap.parse_args()
    assert args.poll >= 600, "gate polling interval must be at least ten minutes"
    p, run = args.project, args.project / "runs/s8"
    assert Path(sys.prefix).resolve() == (p / "wt/s8/.venv").resolve(), "use this checkout's real NAS .venv"
    import fcntl
    lock = (run / "batch_driver.lock").open("w")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    save(run / "batch_driver.json", dict(pid=os.getpid(), started=now(), command=sys.argv, gpu=False))
    if args.initial_delay:
        print(now(), f"Initial gate-read delay: {args.initial_delay} seconds", flush=True)
        time.sleep(args.initial_delay)
    while True:
        if (run / "STOP_BATCHES").exists():
            print(now(), "STOP_BATCHES requested; no active subprocess", flush=True)
            break
        if args.smoke:
            from nuscenes.utils.splits import create_splits_scenes
            clips = json.loads((p / "root/outputs/mini_tracks/clips.json").read_text())
            splits = create_splits_scenes()
            candidates = [dict(source="smoke", run="vggt/lidar", keys=["center_prior"],
                               train=[c for c in clips if c["scene"] in splits["mini_train"]],
                               val=[c for c in clips if c["scene"] in splits["mini_val"]], expected_val=77,
                               train_root=p / "root/outputs/mini_tracks", val_root=p / "root/outputs/mini_tracks")]
            gates = {}
        else:
            try:
                gates = {kind: gate(p, kind) for kind in ("traincal", "val")}
                candidates = configs(p, gates)
            except Exception:
                save(run / "gate_error.json", dict(updated=now(), error=traceback.format_exc()))
                if not args.watch:
                    raise
                time.sleep(args.poll)
                continue
        print(now(), "gates", {k: v and v["record"]["clips"] for k, v in gates.items()},
              "candidate runs", len(candidates), flush=True)
        upstream = {name: (p / "gates" / name).exists() for name in
                    ("s2_traincal_fitted", "s2_val_tables", "s3_video_masks_ready",
                     "s5_val_recon_ready", "s5_traincal_recon_ready")}
        upstream["s10_val_outputs"] = (p / "root/outputs/s10_val").exists()
        with (run / "STATUS.md").open("a") as fh:
            fh.write(f"\n- {now()} E5 gate snapshot: "
                     f"{ {k: v and v['record']['clips'] for k, v in gates.items()} }; "
                     f"{len(candidates)} candidate runs; CPU-only, <=2 processes.\n")
        completed = []
        for phase in (["smoke"] if args.smoke else ["s1", "s2", "s10", "s3"]):
            if (run / "STOP_BATCHES").exists():
                break
            current = [c for c in candidates if c["source"] == phase]
            if phase in ("s10", "s3") and gates.get("traincal") and gates.get("val"):
                if sync_final(p, phase):
                    current = downstream(p, gates, phase)
            if not current:
                continue
            if not args.smoke and not sync_final(p, phase):
                continue
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                results = [b for b in pool.map(lambda c: safe_process(p, c, args.smoke), current) if b]
            completed += results
            publish(p, results, args.smoke)
            deliver(p)
        save(run / "batch_state.json", dict(updated=now(), candidates=len(candidates),
                                            completed=[b["tag"] for b in completed], smoke=args.smoke,
                                            gates={k: v and v["record"] for k, v in gates.items()}, upstream=upstream))
        if not args.watch or args.smoke:
            break
        time.sleep(args.poll)


if __name__ == "__main__":
    main()
