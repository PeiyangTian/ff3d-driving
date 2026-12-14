"""CPU-only E8 scoring lane: score each model when every selected reconstruction is ready.

Usage: python analysis/parallax_ready.py <stage prefix> [--jobs 4]
Uses the same immutable tags and CPU pipeline as the primary watcher. A single lane and exact
configuration fingerprints prevent duplicate scoring. It never starts reconstruction or fits parameters.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "datasets"))
from nuscenes_io import OUT


def headroom(jobs):
    mem = {line.split(":")[0]: int(line.split()[1]) for line in Path("/proc/meminfo").read_text().splitlines()
           if line.startswith("MemAvailable:")}
    if mem["MemAvailable"] * 1024 < (jobs * 9 + 64) * 2 ** 30:
        return False
    cpus = {f"cpu{i}" for i in os.sched_getaffinity(0)}
    def ticks():
        rows = [list(map(int, line.split()[1:9])) for line in Path("/proc/stat").read_text().splitlines()
                if line.split()[0] in cpus]
        return sum(sum(row) for row in rows), sum(row[3] for row in rows)
    total0, idle0 = ticks()
    time.sleep(0.25)
    total1, idle1 = ticks()
    return total1 > total0 and (idle1 - idle0) / (total1 - total0) * len(cpus) >= jobs + 2


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("prefix")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    os.chdir(ROOT)
    ids = {c["clip_id"] for c in json.loads((Path(OUT) / "s12/clips_common.json").read_text())}
    remaining = ["vggt", "pi3", "cut3r"]
    log_dir = Path(OUT) / "s12/ready_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    while remaining:
        for model in remaining[:]:
            if not headroom(args.jobs):
                print("CPU lane defers for memory/load headroom; no workers started", flush=True)
                break
            ready = all(ids.issubset({p.stem for p in (Path(OUT) / f"recon/{model}_{v}").glob("*.npz")})
                        for v in ["n1", "n2", "n4", "n8", "s2", "s4", "shuf"])
            if not ready:
                continue
            print(f"CPU lane ready: {model}, {len(ids)} clips", flush=True)
            with (log_dir / f"{model}.log").open("w") as log:
                subprocess.run([sys.executable, "analysis/parallax_pipeline.py", model,
                                f"{args.prefix}_{model}", "--jobs", str(args.jobs)],
                               stdout=log, stderr=subprocess.STDOUT, check=True)
            print(f"CPU lane completed: {model}", flush=True)
            remaining.remove(model)
        if remaining:
            time.sleep(60)


if __name__ == "__main__":
    main()
