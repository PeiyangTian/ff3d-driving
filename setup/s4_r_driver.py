"""One unattended, resumable S4 surround-reference driver. No training.

CPU download/environment tasks overlap; GPU1 inference is serialized within S4.
All waits happen here. Only owned subprocess groups are terminated at deadlines.
"""
# Every independent job failure must be recorded without cancelling other rows.
# ruff: noqa: BLE001
import argparse
import concurrent.futures
import contextlib
import fcntl
import json
import os
import signal
import string
import subprocess
import threading
import time

from s4_r_common import (
    CODE,
    HARD_STOP,
    OLD_PYTHON,
    PYTHON,
    R1_STOP,
    SPECS,
    P,
    R,
    atomic_json,
    stamp,
    status,
)

LOCK = threading.RLock()
R1_FINISHED = threading.Event()
R2_FINISHED = threading.Event()
STATES = {name: "pending" for name in SPECS}
STARTED = time.time()
LOG = R / "driver.log"


def failure(name, error, log=None):
    with LOCK:
        for index in range(10000):
            suffix = string.ascii_lowercase[index] if index < 26 else str(index + 1)
            path = P / "runs/s4" / ("FAILED_5" + suffix)
            if not path.exists():
                break
        tail = ""
        if log and log.exists():
            tail = log.read_text(errors="replace")[-10000:]
        path.write_text(f"{stamp()} {name}\n{error}\n{tail}\n")
        status(f"R {name}: failed; see {path.name}.")


def ready(name):
    return (P / "gates" / f"s4_surround_{name}_ready").exists()


def run(command, tag, deadline=HARD_STOP):
    deadline = min(deadline, HARD_STOP)
    assert time.time() < deadline, f"Deadline passed before {tag}"
    log = R / (tag + ".log")
    environment = {**os.environ, "OMP_NUM_THREADS": "4", "OPENBLAS_NUM_THREADS": "4", "MPLBACKEND": "Agg",
                   "PYTHONUNBUFFERED": "1", "CUDA_VISIBLE_DEVICES": "1", "CUDA_DEVICE_ORDER": "PCI_BUS_ID"}
    with log.open("a") as stream:
        process = subprocess.Popen([str(x) for x in command], cwd=CODE, env=environment, stdout=stream,
                                   stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = process.wait(timeout=max(1, deadline - time.time()))
            if code:
                raise RuntimeError(f"{tag}: exit {code}; log {log}")
        except BaseException:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(process.pid, signal.SIGKILL)
                process.wait()
            raise


@contextlib.contextmanager
def gpu(tag, deadline):
    # This lock coordinates S4 only; other streams keep their priority. The
    # allocator cap is independently enforced inside each inference process.
    with (R / "gpu.lock").open("w") as handle:
        while True:
            assert time.time() < min(deadline, HARD_STOP), f"GPU wait deadline for {tag}"
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                time.sleep(15)
        while True:
            output = subprocess.check_output(["nvidia-smi", "--id=1", "--query-gpu=memory.free,memory.used,utilization.gpu",
                                              "--format=csv,noheader,nounits"], text=True).strip()
            free = float(output.split(",")[0])
            if free >= 21000:
                break
            assert time.time() < min(deadline, HARD_STOP), f"Insufficient GPU1 memory before {tag} deadline"
            time.sleep(30)
        (P / "gpu/s4.txt").write_text(f"{stamp()} S4 item R {tag}; physical GPU1; Torch cap 18 GB; total process budget <20 GB.\n"
                                     f"nvidia-smi GPU1 free,used,utilization: {output}\nPID driver {os.getpid()}; log {LOG}\n")
        try:
            yield
        finally:
            (P / "gpu/s4.txt").write_text(f"{stamp()} S4 released GPU1 after {tag}; driver may wait for next own phase.\n")
            fcntl.flock(handle, fcntl.LOCK_UN)


def report(final=False):
    with LOCK:
        passed = [name for name in SPECS if ready(name)]
        minimum = all(ready(name) for name in ("pgd", "fcos3d")) and any(ready(name) for name in ("sparse4dv3", "petr"))
        if minimum:
            (P / "gates/s4_done_5").write_text(stamp() + "\n" + ", ".join(passed) + "\n")
        lines = ["# Surround-view checkpoint references (S4 item R)", "",
                 "Full official nuScenes val: 6019 samples, 150 scenes, all ten detection classes. No val tuning or training.",
                 "Only a passed control creates a public output and ready gate. AP values below are measured devkit fractions; — means no accepted result.",
                 "Scale tier: LiDAR-free learned metric camera detector; dataset ego poses for global serialization are an odometry upper bound.", "",
                 "| Detector | Year | Cameras | Frames | Backbone | Input W×H | Training data | Car AP .5/1/2/4 m; mean | Pedestrian AP .5/1/2/4 m; mean | mAP / NDS | Control |",
                 "|---|---:|---:|---|---|---|---|---|---|---|---|"]
        for name, spec in SPECS.items():
            path = R / name / "control.json"
            if path.exists():
                meta = json.loads(path.read_text())
                metrics = meta["devkit"]
                def aps(cls, metrics=metrics):
                    a = metrics["class_AP"][cls]
                    return "/".join(f"{a[f'AP_{d}m']:.5f}" for d in (0.5, 1.0, 2.0, 4.0)) + f"; {a['mean_AP']:.5f}"
                car, ped = aps("car"), aps("pedestrian")
                measured = f"{metrics['mAP']:.5f} / {metrics['NDS']:.5f}"
                control = "PASS" if meta["reference"]["passed"] else "FAIL; row stopped"
                control += "; Δ " + "/".join(f"{meta['reference']['difference'][k]:+.5f}" for k in ("mAP", "NDS"))
            else:
                car = ped = measured = "—"
                control = STATES[name]
            frames = "causal recurrent keyframes" if name == "sparse4dv3" else "1"
            lines.append(f"| {name} | {spec['year']} | 6 | {frames} | {spec['backbone']} | {'×'.join(map(str,spec['input_size']))} | official train only | {car} | {ped} | {measured} | {control} |")
        lines.extend(["| BEVFormer v2 supplied R50-t8 | 2023 | 6 | 8 keyframes | R50 | 1600×640 | official train only | — | — | — | BLOCKED: epoch-24 checkpoint has no epoch-24 validation in supplied log; last val is epoch 20 (.4062/.5088). |", "",
                      "Controls require both |ΔmAP| and |ΔNDS| ≤ 0.005. References were declared before running val:", "",
                      "- PGD .35842/.42492 and FCOS3D .32127/.39484: exact released checkpoint logs, linked in each output meta.json and runs/s4/literature.json.",
                      "- [PETR .383/.435](https://github.com/open-mmlab/mmdetection3d/blob/v1.4.0/projects/PETR/README.md), exact e2191752 checkpoint.",
                      "- [Sparse4D v3 R50 .4646/.5637](https://github.com/HorizonRobotics/Sparse4D/tree/v3.0), exact released sparse4dv3_r50.pth. The config header .4647/.5636 is also retained; no reference selected after evaluation.", "",
                      "BEVFormer v2 code prepares indices -7…0 from keyframe data_infos, not camera sweeps. Additional extraction: 0 files, 0 seconds. Asset hashes and log audit: runs/s4/R/bev_asset_audit.json.",
                      "Compatibility: native MMDet3D test_step and stock NuScenesMetric; prior same-API mono predictions reused only after a fresh equivalence gate. Sparse4D uses its released PyTorch sampling fallback, FP16 test wrapper, and a private old-API environment. Complete commands, hashes, versions, operator substitutions and temporal state are retained with each run.", "",
                      f"Updated {stamp()}. Driver states: {STATES}. {'Driver finished.' if final else 'Unattended driver active.'}"])
        doc = CODE / "docs/results/s4/R_surround_references.md"
        doc.write_text("\n".join(lines) + "\n")
        readme = CODE / "docs/results/s4/README.md"
        current = readme.read_text()
        marker = "\n<!-- S4 item R status -->\n"
        current = current.split(marker)[0]
        readme.write_text(current + marker + f"\nSurround-view references: [R_surround_references.md](R_surround_references.md). Passed: {', '.join(passed) or 'none yet'}. Updated {stamp()}.\n")
        handback = (f"S4 item R {stamp()}\nFull official val: 6019 samples /150 scenes; public-checkpoint inference only, no tuning.\n"
                    f"Passed and gated: {', '.join(passed) or 'none yet'}. Status: {STATES}.\n"
                    "Outputs: $P/root/outputs/surround/<name>/{results_nusc.json,meta.json}; only accepted controls published. Official devkit metrics and car/pedestrian AP in meta and docs/results/s4/R_surround_references.md.\n"
                    "BEVFormer supplied epoch24 lacks final-epoch val log; last val epoch20 .4062/.5088. Allowed Sparse4Dv3 alternative + PETR fallback. Keyframes; zero extra sweep extraction.\n"
                    f"Driver PID {os.getpid()}, log $P/runs/s4/R/driver.log. Hard stop Dec15 12:00 server; R1 cutoff Dec14 20:00. {'Finished.' if final else 'Active; no chat polling needed.'}\n"
                    f"Scale tier: LiDAR-free detector; global serialization uses dataset poses (odometry upper bound). Minimum delivery gate: {'written' if minimum else 'not yet met'}.\n")
        assert len(handback) <= 1500
        (P / "runs/s4/HANDBACK_R.md").write_text(handback)
        # The server's yscdsw remote points at the NAS bare repository.
        remote = subprocess.check_output(["git", "remote", "get-url", "yscdsw"], cwd=CODE, text=True).strip()
        assert remote == str(P / "ff3d.git"), remote
        paths = ["docs/results/s4/R_surround_references.md", "docs/results/s4/README.md"]
        subprocess.run(["git", "add", "--", *paths], cwd=CODE, check=True)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=CODE, check=False).returncode:
            subprocess.run(["git", "commit", "-m", "S4: record surround checkpoint controls and unattended state"], cwd=CODE, check=True, stdout=subprocess.DEVNULL)
            subprocess.run(["git", "push", "--quiet", "yscdsw", "HEAD:s/s4"], cwd=CODE, check=True, timeout=60)
        revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=CODE, text=True).strip()
        (P / "runs/s4/MERGE_REQUEST").write_text(revision + "\nS4 item R: resumable released-checkpoint surround inference and strict official-val controls.\nCurrent delivery states and per-class AP are in docs/results/s4/R_surround_references.md.\n")


def execute_model(name, deadline):
    if ready(name):
        STATES[name] = "delivered (existing)"
        return
    try:
        STATES[name] = "inference"
        python = OLD_PYTHON if name == "sparse4dv3" else PYTHON
        script = CODE / "setup" / ("s4_r_sparse.py" if name == "sparse4dv3" else "s4_r_native.py")
        command = [python, script] + ([] if name == "sparse4dv3" else [name])
        with gpu(name, deadline):
            run(command + ["--smoke"], name + "_smoke", deadline)
            run(command, name + "_test", deadline)
        STATES[name] = "official devkit control"
        run([PYTHON, CODE / "setup/s4_r_publish.py", name], name + "_control", deadline)
        STATES[name] = "delivered"
    except Exception as error:
        STATES[name] = "failed; see FAILED_5* and own logs"
        failure(name, error, R / (name + ("_control.log" if (R / name / "control.json").exists() else "_test.log")))
    finally:
        report()


def r1():
    try:
        execute_model("pgd", min(R1_STOP - 2 * 3600, time.time() + 3.5 * 3600))
        execute_model("fcos3d", R1_STOP)
    finally:
        R1_FINISHED.set()


def temporal():
    try:
        # Explicit input gate failure; do not substitute epoch20 for epoch24.
        failure("BEVFormer v2 reference gate", "Supplied epoch_24.pth has no epoch24 validation reference; own log ends after saving. Last val epoch20. See R/bev_asset_audit.json. Allowed Sparse4Dv3 alternative selected before evaluating val.")
        run(["bash", CODE / "setup/s4_r_old_env.sh"], "sparse_environment")
        run([PYTHON, CODE / "setup/s4_r_download.py", "sparse4dv3"], "sparse4dv3_download")
        R1_FINISHED.wait(timeout=max(0, HARD_STOP - time.time()))
        execute_model("sparse4dv3", HARD_STOP - 300)
    except Exception as error:
        STATES["sparse4dv3"] = "preparation failed"
        failure("Sparse4Dv3 preparation", error, R / "sparse4dv3_download.log")
        report()
    finally:
        R2_FINISHED.set()


def fallback():
    # Start at three hours if temporal delivery is still uncertain, or sooner
    # if its preparation already failed. This overlaps R1 on CPU only.
    R2_FINISHED.wait(timeout=min(3 * 3600, max(0, HARD_STOP - time.time())))
    if ready("sparse4dv3"):
        STATES["petr"] = "fallback not needed"
        return
    try:
        STATES["petr"] = "fallback preparation"
        run([PYTHON, CODE / "setup/s4_r_download.py", "petr"], "petr_download")
        R1_FINISHED.wait(timeout=max(0, HARD_STOP - time.time()))
        if not ready("sparse4dv3"):
            execute_model("petr", HARD_STOP - 300)
    except Exception as error:
        STATES["petr"] = "fallback preparation failed"
        failure("PETR fallback preparation", error, R / "petr_download.log")
        report()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke-only", action="store_true")
    args = parser.parse_args()
    R.mkdir(parents=True, exist_ok=True)
    with (R / "driver.lock").open("w") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        deadline = min(HARD_STOP, time.time() + 15 * 60) if args.smoke_only else HARD_STOP
        status(f"R driver PID {os.getpid()}; log {LOG}; expected end by Dec15 12:00 server (hard stop); R1 by Dec14 20:00. smoke={args.smoke_only}")
        atomic_json(R / "driver.json", {"pid": os.getpid(), "log": str(LOG), "hard_stop_unix": HARD_STOP,
                    "r1_stop_unix": R1_STOP, "started": stamp(), "smoke_only": args.smoke_only})
        run([PYTHON, CODE / "setup/s4_r_infos.py"], "metadata", deadline)
        if args.smoke_only:
            with gpu("driver smoke PGD", deadline):
                run([PYTHON, CODE / "setup/s4_r_native.py", "pgd", "--smoke"], "pgd_smoke", deadline)
            (R / "driver_smoke.ready").write_text(stamp() + "\nOne sample, six camera views; test-step and stock formatter smoke, no scientific metrics.\n")
            return
        assert (R / "driver_smoke.ready").exists(), "Run --smoke-only before detached launch."
        report()
        try:
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
                futures = [pool.submit(fn) for fn in (r1, temporal, fallback)]
                for future in futures:
                    try:
                        future.result()
                    except Exception as error:
                        failure("driver worker", error)
        finally:
            report(final=True)
            if not (P / "gates/s4_done_5").exists():
                failure("minimum delivery incomplete", f"Stopped without satisfying R1 plus temporal/fallback control. States {STATES}. Accepted row gates remain valid.")
            status("R driver finished; no further GPU work. See HANDBACK_R.md.")
            (P / "gpu/s4.txt").write_text(stamp() + " S4 item R finished; GPU1 released.\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        failure("driver fatal", error)
        raise
