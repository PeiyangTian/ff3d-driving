"""CPU E8 pipeline with persistent lifting workers; same calculations as parallax_pipeline.sh.

Usage: python analysis/parallax_pipeline.py <vggt|cut3r|pi3> <immutable tag> [--jobs 4]
Every run/scale uses geometry/lift.py unchanged. Only metadata-worker lifetime differs.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "datasets"))
from nuscenes_io import OUT


def main():
    import fcntl

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("model", choices=["vggt", "cut3r", "pi3"])
    ap.add_argument("tag")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    os.chdir(ROOT)
    lock_path = Path(OUT) / "s12/cpu_pipeline.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        run_pipeline(args)


def run_pipeline(args):
    common = Path(OUT) / "s12/clips_common.json"
    clips = json.loads(common.read_text())
    assert clips and args.jobs > 0
    env = dict(os.environ, FF3D_CLIPS=str(common))
    for key in ["FF3D_SHARDS", "FF3D_SHARD"]:
        env.pop(key, None)
    variants = ["n1", "n2", "n4", "n8", "s2", "s4", "shuf"]
    runs = [f"{args.model}_{v}" for v in variants]
    def complete(run):
        return all((Path(OUT) / f"recon/{run}/{c['clip_id']}.npz").is_file() for c in clips)
    assert all(complete(run) for run in runs), "incomplete frame-variant reconstruction"
    refs = [r for r in ["dav2_metric", "unidepth_v2"] if complete(r)]
    scales = ["lidar"]
    if "dav2_metric" in refs:
        scales.append("mono_depth_focal")
    if "unidepth_v2" in refs:
        scales.append("mono_depth.unidepth_v2")
    keys = env.get("FF3D_S12_KEYS", "center_prior").split()
    sources = ["geometry/lift.py", "geometry/center.py", "datasets/nuscenes_io.py", "eval/localization.py",
               "eval/metrics.py", "analysis/parallax_pipeline.py", "analysis/parallax_lift.py",
               "analysis/parallax_frames.py", "analysis/parallax_bootstrap.py", "analysis/parallax_collect.py",
               "analysis/parallax_report.py", "analysis/parallax.py"]
    params = env.get("FF3D_CENTER_PARAMS")
    configuration = {"clip_sha256": hashlib.sha256(common.read_bytes()).hexdigest(), "runs": runs,
                     "scales": scales, "keys": keys, "jobs": args.jobs,
                     "dataset_version": env.get("FF3D_NUSC_VERSION"), "dataroot": env.get("FF3D_DATAROOT"),
                     "inference_seed": env.get("FF3D_SEED", "543"), "bootstrap_seed": 0,
                     "center_params_sha256": hashlib.sha256(Path(params).read_bytes()).hexdigest() if params else None,
                     "source_sha256": {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in sources}}
    fingerprint = hashlib.sha256(json.dumps(configuration, sort_keys=True).encode()).hexdigest()
    done = Path(OUT) / f"s12/pipeline_done/{args.tag}.json"
    folder = Path(OUT) / f"s12/report/{args.tag}"
    names = [f"depth_{args.tag}", "pose"]
    names += [f"localization_s12_{args.tag}_{scale}_{key}" for scale in scales for key in keys]
    names += [f"parallax_{args.model}_{v}_vs_{args.model}_n1" for v in ["n8", "s2", "s4"]]
    names += [f"moving_{args.model}_n1_{args.model}_{v}" for v in ["n8", "s2", "s4"]]
    expected = [folder / f"{name}.{ext}" for name in names for ext in ["json", "md"]]
    expected += [Path(OUT) / f"eval/oracle_gt/s12_{args.tag}_{scale}.md" for scale in scales]
    if done.exists():
        saved = json.loads(done.read_text())
        assert saved["fingerprint"] == fingerprint, "immutable pipeline tag changed configuration; use a new tag"
        if all(p.is_file() for p in expected):
            print(f"reused verified completed CPU pipeline {args.tag}", flush=True)
            return
    print(f"references: {refs}; scales: {scales}; keys: {keys}", flush=True)
    def execute(script, *options, log=None):
        command = [sys.executable, script, *map(str, options)]
        if log:
            with Path(log).open("w") as fh:
                subprocess.run(command, env=env, stdout=fh, stderr=subprocess.STDOUT, check=True)
        else:
            subprocess.run(command, env=env, stdout=subprocess.DEVNULL, check=True)
    jobs = min(args.jobs, len(clips))
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = [pool.submit(execute, "analysis/parallax_lift.py", "--runs", *runs, "--scales", *scales,
                               "--shards", jobs, "--shard", shard) for shard in range(jobs)]
        for future in futures:
            future.result()
    for scale in scales:
        name = f"s12_{args.tag}_{scale}"
        spec = [f"{r}/{scale}" for r in runs]
        execute("eval/localization.py", "oracle_gt", *spec, "--name", name, "--unit", "scene",
                "--keys", ",".join(keys), "--pairs", "scale")
        for key in keys:
            execute("analysis/parallax_frames.py", "localization", args.tag, name, key, *spec)
    execute("analysis/parallax_frames.py", "pose", args.tag,
            *[f"{args.model}_{v}={v}" for v in variants[1:]])
    log_dir = Path(OUT) / "s12"
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = [pool.submit(execute, "analysis/parallax_collect.py", args.tag, *runs, *refs,
                               "--shards", jobs, "--shard", shard,
                               log=log_dir / f"collect_{args.tag}_{shard}.log") for shard in range(jobs)]
        for future in futures:
            future.result()
    execute("analysis/parallax_report.py", args.tag, "depth", "--runs", *runs, *refs, "--name", f"depth_{args.tag}")
    for stride, suffix in [(1, "n8"), (2, "s2"), (4, "s4")]:
        multi = f"{args.model}_{suffix}"
        execute("analysis/parallax_report.py", args.tag, "parallax", "--single", runs[0], "--multi", multi,
                "--stride", stride, "--reference", *refs)
        execute("analysis/parallax_report.py", args.tag, "moving", "--runs", runs[0], multi, "--stride", stride)
    print(f"tables in {OUT}/s12/report/{args.tag}", flush=True)
    assert all(p.is_file() for p in expected), "incomplete pipeline outputs"
    done.parent.mkdir(parents=True, exist_ok=True)
    tmp = done.with_suffix(".json.tmp")
    tmp.write_text(json.dumps({"fingerprint": fingerprint, "configuration": configuration}, indent=2) + "\n")
    tmp.replace(done)


if __name__ == "__main__":
    main()
