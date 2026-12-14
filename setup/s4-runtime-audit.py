"""Audit complete S4 coverage and recorded GPU-share wall time after execution.

Usage: .venv/bin/python setup/s4-runtime-audit.py --project /.../cs543
This reads S4 records only. It does not launch inference or modify predictions.
"""
import argparse
import csv
import datetime
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path


def json_lines(path):
    with path.open(errors="replace") as stream:
        for line in stream:
            if not line.startswith("{"):
                continue
            try:
                value = json.loads(line)
            except ValueError:
                continue
            if isinstance(value, dict):
                yield value


def table_audit(run, outputs):
    report = outputs / "val/eval/det3d/s4"
    metrics_content = (report / "metrics.json").read_bytes()
    metrics = json.loads(metrics_content)
    result = {"metrics_sha256": hashlib.sha256(metrics_content).hexdigest(),
              "scoring_revision": metrics["revision"], "scoring_dirty": metrics["dirty"],
              "scorer_revision": metrics["scorer_revision"], "clip_list_sha256": metrics["clips_sha256"],
              "command": metrics["command"], "seed": metrics["seed"], "models": {}}
    previous = None
    for model in ("pgd", "fcos3d"):
        path = report / f"{model}_native__center_prior.csv"
        with path.open() as stream:
            rows = list(csv.DictReader(stream))
        keys = [(r["clip"], r["scene"], r["ann_token"], r["label"]) for r in rows]
        assert len(keys) == len(set(keys))
        assert previous is None or keys == previous
        previous = keys
        counts = Counter(r["label"] for r in rows)
        groups = metrics["runs"][model + "/native"]["groups"]
        assert all(counts[label] == groups[label]["n"] for label in counts)
        conditions = {}
        for label in counts:
            for condition in ("day_clear", "rain", "night"):
                selected = [r for r in rows if r["label"] == label and r["condition"] == condition]
                conditions[label + "/" + condition] = {"n": len(selected),
                                                         "nonempty_scenes": sorted({r["scene"] for r in selected})}
        result["models"][model] = {"rows": len(rows), "class_counts": dict(counts),
                                   "missing_speed_counts": dict(Counter(r["label"] for r in rows if not r["speed"])),
                                   "condition_groups": conditions, "csv_path": str(path),
                                   "csv_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                                   "last_pass_provenance": json.loads((outputs / "s4_raw" / model / "provenance.json").read_text())}
    (run / "table-audit.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--tables-only", action="store_true", help="Audit completed tables while verification runs")
    args = parser.parse_args()
    code = args.project / "wt/s4"
    run = args.project / "runs/s4"
    outputs = args.project / "root/outputs"
    tables = table_audit(run, outputs)
    if args.tables_only:
        print(json.dumps({"metrics_sha256": tables["metrics_sha256"],
                          "counts": {model: {k: v for k, v in result.items() if k in
                                             ("rows", "class_counts", "missing_speed_counts", "condition_groups")}
                                     for model, result in tables["models"].items()}}, indent=2))
        return
    frames = json.loads((run / "val-front-frames.json").read_text())
    expected = {frame["token"] for frame in frames}
    assert len(expected) == len(frames) == 6019
    clips_content = (run / "val-clips.json").read_bytes()
    clips = json.loads(clips_content)
    assert len(clips) == 2887 and len({c["scene"] for c in clips}) == 150
    jobs = list(json_lines(run / "gpu-jobs.jsonl"))
    models = {}
    for model in ("pgd", "fcos3d"):
        folder = outputs / "s4_raw" / model
        actual = {p.stem for p in folder.glob("*.json")} - {"coverage", "provenance"}
        assert actual == expected, (model, len(expected - actual), len(actual - expected))
        rows = [r for r in json_lines(run / f"inference-{model}.log") if "token" in r]
        assert len(rows) == len({r["token"] for r in rows}) == 6019
        assert {r["token"] for r in rows} == expected
        peak = max(r["peak_bytes"] for r in rows)
        assert peak < 18e9
        provenance = json.loads((folder / "provenance.json").read_text())
        models[model] = {"frames": len(actual), "coverage": json.loads((folder / "coverage.json").read_text()),
                         "peak_torch_reserved_bytes": peak,
                         "sum_synchronized_inference_api_wall_seconds": sum(r["seconds"] for r in rows),
                         "process_wall_seconds": sum(j["wall_seconds"] for j in jobs if j["model"] == model),
                         "last_pass_provenance": provenance}
    smoke = {str(p.relative_to(outputs)): json.loads(p.read_text())
             for p in sorted((outputs / "s4_smoke").glob("*/coverage.json"))}
    smoke_wall = sum(s.get("process_wall_seconds", 0) for s in smoke.values())
    primary_wall = sum(j["wall_seconds"] for j in jobs)
    literature = json.loads((run / "literature-budget.json").read_text())
    auxiliary = {camera: len([p for p in (outputs / "s4_literature/pgd_raw" / camera).glob("*.json")
                             if p.stem not in ("coverage", "provenance")])
                 for camera in ("CAM_FRONT_RIGHT", "CAM_FRONT_LEFT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT")}
    cuda_pids = subprocess.check_output(["nvidia-smi", "--query-compute-apps=pid", "--format=csv,noheader,nounits"],
                                        text=True).splitlines()
    own_cuda = []
    for pid in sorted(set(cuda_pids)):
        if not pid.strip().isdigit():
            continue
        try:
            if Path(f"/proc/{pid.strip()}/cwd").resolve() == code.resolve():
                own_cuda.append(int(pid))
        except FileNotFoundError:
            continue
    assert not own_cuda, own_cuda
    timezone = datetime.timezone(datetime.timedelta(hours=8))
    archive_times = {p.name: datetime.datetime.fromtimestamp(p.stat().st_mtime, timezone).isoformat()
                     for p in sorted((args.project.parent / "shared/data/nuscenes/raw").glob("v1.0-trainval*blobs.tgz.ok"))}
    assert len(archive_times) == 10
    accounted_wall = primary_wall + smoke_wall + literature["wall_seconds"]
    result = {"timestamp": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),
              "revision": subprocess.check_output(["git", "-C", str(code), "rev-parse", "HEAD"], text=True).strip(),
              "dirty": subprocess.check_output(["git", "-C", str(code), "status", "--porcelain"], text=True).strip(),
              "command": [str(code / "setup/s4-runtime-audit.py"), "--project", str(args.project)],
              "raw_front_frames_per_model": 6019, "reference_clips": len(clips), "scenes": 150,
              "clip_list_sha256": hashlib.sha256(clips_content).hexdigest(), "models": models,
              "table_audit": tables,
              "primary_process_wall_seconds": primary_wall, "primary_jobs": jobs,
              "smoke_records": smoke, "smoke_process_wall_seconds": smoke_wall,
              "literature_budget": literature, "accounted_gpu_share_wall_seconds": accounted_wall,
              "auxiliary_raw_counts": auxiliary, "active_s4_cuda_pids_after_jobs": own_cuda,
              "sensor_archive_extraction_markers": archive_times,
              "environment_gate_started": (run / "gate-start.txt").read_text().strip(),
              "environment_gate_passed": (args.project / "gates/s4_env_ready").read_text().strip(),
              "full_table_gate_passed": (args.project / "gates/s4_val_tables_ready").read_text().strip(),
              "accounted_gpu_share_wall_hours": accounted_wall / 3600,
              "accounting_definition": "Sequential GPU-capable process wall time, including loading, I/O and CPU formatting/evaluation in the bounded verification job; excludes waiting for downloads.",
              "accounting_limits": "Short failed compatibility probes, native-op probes and coordinate-control setup were not individually timed and are excluded. This is recorded GPU-share wall time, not a complete kernel-busy measurement."}
    (run / "runtime-audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
