"""After the delivered diagnosis, run only S2/S10 measurements for VGGT, UniDepth V2 and Pi3.

Usage: .venv/bin/python eval/s8_priority_followup.py --project /.../cs543 --watch
Completed per-model generations authorize consumption; no all-model gate is required. Class keys and
free scale come from S2 traincal choices. Only causal KF and offline RTS are scored; no val selection.
"""
import argparse
import hashlib
import json
import os
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from s8_batches import (CODE, audit_split, deliver, digest, downstream, env, execute, gate, now, publish,
                        safe_process, save, sync_final)
from tracks import scale_tier

MODELS = ("vggt", "unidepth_v2", "pi3")
METHODS = ["kf", "kfs"]


def intended(project, kind):
    manifest = json.loads((project / f"runs/s1/lists/{kind}.inputs.json").read_text())
    raw = Path(manifest["clip_list"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == manifest["clip_list_sha256"]
    clips = json.loads(raw)
    assert clips == [entry["clip"] for entry in manifest["entries"]]
    audit_split(clips, "train" if kind == "traincal" else "val")
    return clips


def choose(model, best, free):
    assert model in MODELS
    chosen = best[model]["keys"]
    assert set(chosen) == {"car", "pedestrian"}
    allowed_keys = {"center", "center_prior", "center_prior_fit", "center_bbox_ray", "center_extent",
                    "center_lshape", "surface_q", "center_q", "surface_core", "center_core"}
    assert set(chosen.values()) <= allowed_keys
    keys = list(dict.fromkeys(["center_prior", *chosen.values()]))
    scales = ["native", "lidar"] if model == "unidepth_v2" else ["lidar", free[model]]
    assert model != "pi3" or "native" not in scales, "Pi3 units are not assumed metric"
    assert scale_tier(f"{model}/{scales[0] if model == 'unidepth_v2' else scales[-1]}") == "LiDAR-free"
    return keys, list(dict.fromkeys(scales)), chosen


def s2_configs(project, canonical):
    ready = {}
    for folder in (project / "runs/s2/generations").glob("*"):
        if not all((folder / f"done_{phase}").exists() for phase in ("choose", "val_lifts")):
            continue
        spec = json.loads((folder / "generation.json").read_text())
        model = spec["model"]
        if model not in MODELS:
            continue
        stamp = (folder / "done_val_lifts").stat().st_mtime
        if model not in ready or stamp > ready[model][0]:
            ready[model] = stamp, folder, spec
    configs, free_by_model = [], {}
    for model in MODELS:
        if model not in ready:
            continue
        _, folder, spec = ready[model]
        train = json.loads((folder / "cohorts/traincal.json").read_text())
        val = json.loads((folder / "cohorts/val.json").read_text())
        audit_split(train, "train", canonical["traincal"])
        audit_split(val, "val", canonical["val"])
        choice_path = folder / "best_free_traincal.txt"
        free = dict(line.split()[:2] for line in choice_path.read_text().splitlines()
                    if line.strip() and not line.startswith("#"))
        best = json.loads((folder / "params/best_centers.json").read_text())
        keys, scales, chosen = choose(model, best, free)
        if model in free:
            free_by_model[model] = free[model]
        for scale in scales:
            configs.append(dict(source="s2", run=f"{model}/{scale}", keys=keys, methods=METHODS,
                selected_by_class=chosen, train=train, val=val, expected_val=len(canonical["val"]),
                parameter_schema="s2_official_train_v2",
                train_root=project / f"root/outputs/s2_traincal_{folder.name}",
                val_root=project / f"root/outputs/s2_val_{folder.name}",
                parameter_root=str(folder / "params"), free_choice_path=str(choice_path),
                upstream_manifests=[str(folder / n) for n in
                    ("generation.json", "provenance.json", "source_weights_s1.json", "source_weights_s5.md")],
                upstream_preparation=str(folder),
                calibration_note=f"S2 completed per-model generation {folder.name}; class keys and free scale "
                "selected only on traincal; baseline center_prior retained. Only fixed KF/RTS follow-up."))
    return configs, free_by_model


def allowed_head(model, scale, free):
    if model not in MODELS:
        return False
    if model == "unidepth_v2":
        return scale in ("native", "lidar")
    allowed = {"lidar", free.get(model)}
    if model in ("vggt", "pi3"):
        allowed.add("mono_depth.unidepth_v2")
    return scale in allowed


def head_configs(project, canonical, free):
    roots = sorted((project / "root/outputs").glob("s10*"))
    candidates = {}
    for root in roots:
        for cv in (root / "heads/oracle_gt").glob("*/cv.json"):
            meta = json.loads(cv.read_text())["meta"]
            if meta.get("split") != "train":
                continue
            model, scale = meta["run"].split("/", 1)
            if not allowed_head(model, scale, free) or not cv.with_name("oof.npz").exists():
                continue
            weights = cv.with_name("heads.pkl")
            if not weights.exists() or hashlib.sha256(weights.read_bytes()).hexdigest() != meta["sha256"]:
                continue
            run = meta["run"] + "+head"
            for val_root in roots:
                if val_root.name.startswith("s10_p1_") and not (
                        project / "runs/s10/priority" / model / "apply.done").exists():
                    continue
                folder = val_root / "lifted/oracle_gt" / run
                if not folder.is_dir():
                    continue
                present = {p.stem for p in folder.glob("*.json")}
                clips = [c for c in canonical["val"] if c["clip_id"] in present]
                if not clips:
                    continue
                probe = json.loads((folder / f"{clips[0]['clip_id']}.json").read_text())
                if probe.get("head", {}).get("own", {}).get("sha256") != meta["sha256"]:
                    continue
                rank = len(clips), meta["n_objects"], cv.stat().st_mtime
                if run not in candidates or rank > candidates[run][0]:
                    candidates[run] = rank, cv, meta, val_root, clips
    configs = []
    for run, (_, cv, meta, val_root, val) in candidates.items():
        cv_raw, oof_raw, weights_raw = (cv.read_bytes(), cv.with_name("oof.npz").read_bytes(),
                                        cv.with_name("heads.pkl").read_bytes())
        assert hashlib.sha256(weights_raw).hexdigest() == meta["sha256"]
        tag = digest(dict(cv=hashlib.sha256(cv_raw).hexdigest(), oof=hashlib.sha256(oof_raw).hexdigest(),
                          clips=digest(canonical["traincal"]),
                          adapter=hashlib.sha256((CODE / "eval/head_oof.py").read_bytes()).hexdigest()))[:16]
        prep = project / "runs/s8/prepared" / f"priority_s10_{tag}"
        prep.mkdir(parents=True, exist_ok=True)
        train_list = prep / "traincal_clips.json"
        save(train_list, canonical["traincal"])
        output_set = f"s8_priority_oof_{tag}"
        if not (prep / "DONE").exists():
            artifacts = prep / "artifacts"
            artifacts.mkdir(exist_ok=True)
            for name, raw in (("cv.json", cv_raw), ("oof.npz", oof_raw), ("heads.pkl", weights_raw)):
                (artifacts / name).write_bytes(raw)
            save(prep / "upstream_sources.json", dict(cv=str(cv), val=str(val_root), model=meta["run"]))
            execute([str(project / "wt/s8/.venv/bin/python"), "eval/head_oof.py", "--cv",
                     str(artifacts / "cv.json"), "--clips", str(train_list), "--run", meta["run"]],
                    env(project, output_set, train_list), prep / "export.log", [])
            (prep / "DONE").write_text(now() + "\n")
        configs.append(dict(source="s10", run=run, keys=["center_head"], methods=METHODS,
            train=canonical["traincal"], val=val, expected_val=len(canonical["val"]),
            train_root=project / "root/outputs" / output_set, val_root=val_root,
            head_sha256=meta["sha256"], upstream_preparation=str(prep),
            upstream_manifests=[str(prep / "artifacts/cv.json"), str(prep / "upstream_sources.json")],
            calibration_note="S10 existing scene-grouped OOF predictions on official traincal; CV-selected "
            "settings, not nested CV. Same frozen final head on val. No S8 head training or val selection."))
    return configs


def detector_configs(project):
    """Retain the original gated S3 continuation without resuming the broad S1 refreshes."""
    record = project / "runs/s8/priority_s3_checked.json"
    previous = json.loads(record.read_text()) if record.exists() else {}
    if time.time() - previous.get("epoch", 0) < 600:
        return []
    ready = (project / "gates/s3_video_masks_ready").exists()
    save(record, dict(epoch=time.time(), checked=now(), ready=ready))
    if not ready:
        return []
    gates = {kind: gate(project, kind) for kind in ("traincal", "val")}
    return [dict(cfg, methods=METHODS) for cfg in downstream(project, gates, "s3")]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--watch", action="store_true")
    ap.add_argument("--poll", type=int, default=600)
    ap.add_argument("--workers", type=int, choices=(1, 2), default=2)
    args = ap.parse_args()
    p, run = args.project, args.project / "runs/s8"
    assert args.poll >= 600
    assert Path(sys.prefix).resolve() == (p / "wt/s8/.venv").resolve()
    assert (run / "DIAGNOSIS_DELIVERED").exists(), "deliver the requested diagnosis before new variants"
    import fcntl
    lock = (run / "batch_driver.lock").open("w")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    (run / "priority_followup.pid").write_text(str(os.getpid()) + "\n")
    while True:
        if (run / "STOP_PRIORITY").exists():
            break
        if not (run / "MERGE_REQUEST").exists() and (run / "MERGE_REQUEST_NEXT").exists():
            (run / "MERGE_REQUEST_NEXT").replace(run / "MERGE_REQUEST")
        canonical = {k: intended(p, k) for k in ("traincal", "val")}
        complete = []
        counts = {}
        free = {}
        for phase in ("s2", "s10", "s3"):
            if (run / "STOP_PRIORITY").exists() or not sync_final(p, "priority_" + phase):
                break
            try:
                if phase == "s2":
                    configs, free = s2_configs(p, canonical)
                elif phase == "s10":
                    configs = head_configs(p, canonical, free)
                else:
                    configs = detector_configs(p)
                counts[phase] = len(configs)
                print(now(), phase, "ready", [(c["run"], c["keys"]) for c in configs], flush=True)
                with ThreadPoolExecutor(max_workers=args.workers) as pool:
                    batches = [b for b in pool.map(lambda c: safe_process(p, c), configs) if b]
                complete.extend(b["tag"] for b in batches)
                publish(p, batches)
                deliver(p)
                if phase == "s10":
                    for b in batches:
                        if (run / "diagnosis/heads" / b["tag"] / "DONE.json").exists():
                            continue
                        try:
                            execute([str(p / "wt/s8/.venv/bin/python"), "eval/s8_head_residuals.py",
                                     "--project", str(p), "--batch-tag", b["tag"]],
                                    env(p, "s8_cache_trainval", p / "runs/s8/batches" / b["tag"] /
                                        "val_clips.json"), run / f"head_residuals_{b['tag']}.log", [])
                        except Exception:
                            save(run / f"head_residuals_{b['tag']}_error.json",
                                 dict(updated=now(), error=traceback.format_exc()))
                deliver(p)
            except Exception:
                save(run / f"priority_{phase}_error.json", dict(updated=now(), error=traceback.format_exc()))
        save(run / "priority_state.json", dict(updated=now(), ready=counts, completed=complete,
                                               requested_models=MODELS, methods=METHODS, gpu=False))
        with (run / "STATUS.md").open("a") as fh:
            fh.write(f"\n- {now()} Targeted follow-up: ready {counts}; completed {len(complete)}; "
                     "VGGT/UniDepth V2/Pi3 only, KF/RTS only, CPU <=2; no val selection.\n")
        if not args.watch:
            break
        time.sleep(args.poll)


if __name__ == "__main__":
    main()
