"""Score an immutable available S5 val cohort; S1 baselines are optional.

Usage: python setup/s5_eval.py pi3 --clips CLIPS --out BATCH --workers 4 [--baselines]
Runs existing lifting and evaluators without tuning. Private lifted/eval outputs; public raw caches
and oracle masks are read-only inputs. Every report records whether its cohort is partial.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "eval"))
from s5_models import spec
from s5_reuse import ARTIFACTS, sha256
from s5_reuse import validate as validate_reuse
from s5_summary import localization_row


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("model")
    ap.add_argument("--clips", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--baselines", action="store_true")
    ap.add_argument("--reuse-evaluation", type=Path, help="completed own-model diagnostics; exact guards required")
    args = ap.parse_args()
    assert args.baselines or args.reuse_evaluation is None
    clips = json.loads(args.clips.read_text())
    assert clips and len({c["clip_id"] for c in clips}) == len(clips)
    out = Path(os.environ["FF3D_ROOT"]) / "outputs"
    dest = args.out / "evaluation"
    dest.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, FF3D_CLIPS=str(args.clips.resolve()), OMP_NUM_THREADS="1",
               OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    for key in ("FF3D_SHARDS", "FF3D_SHARD", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        env.pop(key, None)
    record = {"started_utc": datetime.now(UTC).isoformat(),
                  "code_revision": (CODE / "REVISION").read_text().strip(), "seed": 0, "bootstrap_seed": 0,
                  "clips": len(clips), "scenes": len({c["scene"] for c in clips}), "expected_clips": 2887,
                  "partial": len(clips) != 2887, "clip_list": str(args.clips),
                  "clips_sha256": hashlib.sha256(args.clips.read_bytes()).hexdigest(),
                  "model": args.model, "paired_baselines": args.baselines,
                  "environment": {k: v for k, v in env.items() if k.startswith("FF3D_")},
                  "runtime_threads": {k: env.get(k) for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
                                                              "MKL_NUM_THREADS", "OPENCV_FOR_THREADS_NUM")},
                  "dependencies": {d.metadata["Name"]: d.version for d in importlib.metadata.distributions()}, "commands": []}
    record["smoke_only"] = env.get("FF3D_NUSC_VERSION") != "v1.0-trainval"
    project = Path(env["FF3D_ROOT"]).parents[2]
    record["model_identity"] = spec(args.model, project)
    reuse = validate_reuse(args.reuse_evaluation, record, CODE, project) if args.reuse_evaluation else None
    if args.reuse_evaluation:
        record["reuse_candidate"] = str(args.reuse_evaluation)
        record["reused_evaluation"] = reuse

    def command(name, argv, extra=None):
        tick = time.monotonic()
        full = [sys.executable, *argv]
        with (dest / f"{name}.log").open("w") as log:
            result = subprocess.run(full, cwd=CODE, env=dict(env, **(extra or {})), stdin=subprocess.DEVNULL,
                                    stdout=log, stderr=subprocess.STDOUT, check=False)
        row = {"name": name, "command": full, "environment": extra or {}, "returncode": result.returncode,
                   "seconds": time.monotonic() - tick}
        record["commands"].append(row)
        print(name, row["returncode"], row["seconds"], flush=True)
        if result.returncode:
            raise RuntimeError(f"Failed {name}: see {dest / (name + '.log')}")

    def save_record():
        (dest / "run.json").write_text(json.dumps(record, indent=2))

    save_record()
    try:
        if reuse:
            for name in ARTIFACTS:
                (dest / name).write_bytes((args.reuse_evaluation / name).read_bytes())
                assert sha256(dest / name) == reuse["artifact_sha256"][name]
            print("reused_completed_diagnostics", args.reuse_evaluation, flush=True)
        else:
            command("coordinate_control", ["eval/s5_positive_control.py"])
            control = out / "lifted/oracle_gt/s5_gt_center_control/native/control_summary.json"
            (dest / "coordinate_control.json").write_bytes(control.read_bytes())
        methods = ["lidar", "ground_plane"]
        if args.model not in ("unidepth_v2", "da3_metric"):
            methods += ["ego_motion", "ego_or_ground", "mono_depth.unidepth_v2"]
        if args.model.startswith("mapanything") or args.model in ("unidepth_v2", "da3_metric"):
            methods.append("native")
        runs = [f"{args.model}/{m}" for m in methods]
        lift_runs = ([] if reuse else runs) + (["vggt/lidar", "cut3r/lidar"] if args.baselines else [])

        def lift(job):
            run, shard = job
            model, method = run.split("/")
            command(f"lift_{model}_{method}_{shard}", ["geometry/lift.py", model, method, "oracle_gt"],
                    {"FF3D_SHARDS": str(args.workers), "FF3D_SHARD": str(shard)})

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            list(pool.map(lift, [(r, i) for r in lift_runs for i in range(args.workers)]))
        name = args.out.name
        if not reuse:
            command("localization_scales", ["eval/localization.py", "oracle_gt", *runs,
                    "--unit", "scene", "--boot", "1000", "--pairs", "scale", "--name", name, "--keys", "center,center_prior"])
            localization = out / f"eval/oracle_gt/{name}.md"
            (dest / "localization.md").write_bytes(localization.read_bytes())
        if args.baselines:
            command("localization_paired", ["eval/localization.py", "oracle_gt", f"{args.model}/lidar",
                    "vggt/lidar", "cut3r/lidar", "--unit", "scene", "--boot", "1000", "--name", name + "_paired",
                    "--keys", "center,center_prior"])
            (dest / "paired.md").write_bytes((out / f"eval/oracle_gt/{name}_paired.md").read_bytes())
        if not reuse:
            depth_runs = [f"{args.model}/lidar"] + ([f"{args.model}/native"] if "native" in methods else [])
            command("depth", ["eval/depth.py", "oracle_gt", *depth_runs])
            for suffix in ("md", "json"):
                (dest / f"depth.{suffix}").write_bytes((out / f"eval/oracle_gt/depth.{suffix}").read_bytes())
            command("pose", ["eval/pose.py", args.model])
            (dest / "pose.md").write_bytes((out / "eval/pose.md").read_bytes())
            command("runtime", ["eval/s5_scale_runtime.py", args.model, "--out", str(dest / "scale_runtime.md")])
            summary = {"model": args.model, "clips": len(clips), "scenes": len({c["scene"] for c in clips}),
                           "partial": len(clips) != 2887, "classes": {}}
            for label in ("car", "pedestrian"):
                summary["classes"][label] = localization_row(localization, f"{args.model}/lidar", label)
            (dest / "summary.json").write_text(json.dumps(summary, indent=2))
        record["finished_utc"] = datetime.now(UTC).isoformat()
        record["complete"] = True
    finally:
        save_record()


if __name__ == "__main__":
    main()
