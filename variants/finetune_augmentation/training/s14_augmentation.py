"""Event-driven V4/V5 extension. --prepare / --smoke / --worker v4 --gpu N --phase train.

The earlier coordinator is paused while its three workers continue. pidfds wait
for actual process exits, with no status polling. V4 starts in the fourth slot;
V5 queues behind the first completed worker. The coordinator resumes after all
five traincal CV scores freeze the expanded choice, then the extension scores
V4/V5 and runs the fixed ring checks. No pulls or merge waits.
"""
import argparse
import json
import os
import selectors
import signal
import subprocess
import sys
import time
import traceback
from pathlib import Path

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / x) for x in ("training", "geometry", "datasets", "eval")]
import s14_variants as base
from s14_train import sha256, write

P, R, PY = base.P, base.R, base.PY
A = P / "runs/s14/augmentation"
ALL = ("v1", "v2", "v3", "v4", "v5")
RULE = ("Choose largest pooled five-fold scene-grouped traincal CV head R@2 among V1..V5, "
        "using the same frozen S10/S15 GBT settings, features, seed543 and all traincal GT denominators; "
        "ties prefer V1,V2,V3,V4,V5. Freeze before V4/V5 val inference, independently of all val metrics.")


def command(tag, argv, env, gpu=None):
    argv = [str(x) for x in argv]
    (A / "logs").mkdir(parents=True, exist_ok=True)
    begun = time.monotonic()
    with open(A / "logs" / f"{tag}.log", "w") as log:
        rc = subprocess.run(argv, cwd=W, env=env, stdout=log, stderr=subprocess.STDOUT, check=False).returncode
    write(A / "commands" / f"{tag}.json", {"argv": argv, "gpu": gpu, "seconds": time.monotonic()-begun,
                                                "returncode": rc, "env": {k:v for k,v in env.items() if k.startswith("FF3D_")}})
    assert rc == 0, f"{tag} exit{rc}; {A}/logs/{tag}.log"


base.command = command
base.RULE = RULE


def prepare():
    A.mkdir(parents=True, exist_ok=True)
    c2 = json.loads((R / "v2/config.json").read_text())
    for name in ("v4", "v5"):
        run = R / name
        run.mkdir(exist_ok=True)
        c = dict(c2, variant=name, run=str(run), teacher=c2["teacher"] if name == "v4" else None,
                 structure_weight=1.0 if name == "v4" else 0.0, object_supervision=False,
                 checkpoint=str(P / f"root/weights/ft/unidepth_v2_ft_{name}/last.pt"),
                 augment_geometry=True, geometric_augmentation={"scale": [.8, 1.25], "canvas": "original training image size",
                 "crop": "uniform crop; when scale<1 random mean-RGB padding before crop", "flip_probability": .5,
                 "mapping": "pixel-centre affine A; RGB, uv and K'=A@K; unchanged camera z; reject out-of-crop returns",
                 "reflection": "negative fx intentionally preserves camera frame under horizontal pixel reflection"})
        write(run / "config.json", c)
        (run / "splits.json").write_bytes((R / "v2/splits.json").read_bytes())
    write(A / "selection_rule.json", {"rule": RULE, "models": list(ALL), "recorded_before_new_val": True,
                                          "motivation": "planner observed LiDAR-ring stripes in original S14 val figure"})
    write(A / "manifest.json", {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
                                    "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
                                    "seed": 543, "steps": 20000, "checkpoint": "last", "rule": RULE,
                                    "crop_check": {"top_pixels": 37, "principal_point": "cy-37", "scale": "native"},
                                    "stripe": "mean abs vertical log-depth gradient below calibrated gravity horizon / zero-shot, same pixels",
                                    "original_splits_sha256": sha256(P / "runs/s14/splits.json")})
    print("V4/V5 configs and expanded traincal choice frozen")


def proc_args(pid):
    try:
        return Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")[:-1]
    except FileNotFoundError:
        return []


def children(pid):
    try:
        return [int(x) for x in Path(f"/proc/{pid}/task/{pid}/children").read_text().split()]
    except FileNotFoundError:
        return []


def legacy(pause=False):
    wrapper = int((P / "runs/s14/driver_3.pid").read_text())
    parent, adopted = None, []
    for pid in children(wrapper):
        argv = proc_args(pid)
        if b"training/s14_variants.py" not in argv or b"--worker" in argv:
            continue
        fd = os.pidfd_open(pid)
        wrapper_fd = None
        if pause:
            assert b"setup/s14_followup.sh" in proc_args(wrapper), "Only the owned S14 wrapper may be paused"
            wrapper_fd = os.pidfd_open(wrapper)
            os.kill(wrapper, signal.SIGSTOP)
            try:
                os.kill(pid, signal.SIGSTOP)
            except BaseException:
                os.kill(wrapper, signal.SIGCONT)
                os.close(wrapper_fd)
                os.close(fd)
                raise
        parent = {"pid": pid, "fd": fd, "paused": pause, "wrapper": wrapper, "wrapper_fd": wrapper_fd, "wrapper_paused": pause}
        for child in children(pid):
            args = proc_args(child)
            if b"training/s14_variants.py" in args and b"--worker" in args:
                variant = args[args.index(b"--worker")+1].decode()
                gpu = int(args[args.index(b"--gpu")+1])
                try:
                    childfd = os.pidfd_open(child)
                except ProcessLookupError:
                    continue
                adopted.append({"pid": child, "fd": childfd, "gpu": gpu, "variant": variant, "old": True, "argv": [x.decode() for x in args]})
        break
    return parent, adopted


def free_gpus():
    raw = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"], text=True)
    return [tuple(map(int, x.split(","))) for x in raw.strip().splitlines()]


def jobs(tasks, adopted=()):
    """At most two stream jobs/GPU. Resource snapshots occur only at real exit events."""
    pending = list(tasks)
    selector = selectors.DefaultSelector()
    active, owned = {}, []
    counts = {0: 0, 1: 0}
    for record in adopted:
        active[record["fd"]] = record
        selector.register(record["fd"], selectors.EVENT_READ)
        counts[record["gpu"]] += 1
    try:
        while pending or active:
            devices = free_gpus() if pending else []
            while pending:
                available = [(gpu, free) for gpu, free in devices if counts.get(gpu, 0) < 2 and free >= 32*1024]
                if not available:
                    break
                gpu, free = max(available, key=lambda x: (2-counts.get(x[0], 0), x[1]))
                variant, phase = pending.pop(0)
                log = open(A / "logs" / f"{variant}_{phase}_worker.log", "w")  # noqa: SIM115 -- close after child completion
                process = subprocess.Popen([str(PY), "training/s14_augmentation.py", "--worker", variant,
                    "--gpu", str(gpu), "--phase", phase], cwd=W, env=base.environment(), stdout=log,
                    stderr=subprocess.STDOUT, start_new_session=True)
                fd = os.pidfd_open(process.pid)
                record = {"pid": process.pid, "fd": fd, "gpu": gpu, "variant": variant, "phase": phase, "old": False, "process": process, "log": log}
                owned.append(record)
                active[fd] = record
                selector.register(fd, selectors.EVENT_READ)
                counts[gpu] = counts.get(gpu, 0)+1
                # Reserve the whole allocator share before another child has loaded its model.
                devices = [(g, m-30*1024 if g == gpu else m) for g, m in devices]
                write(A / f"launch_{variant}_{phase}.json", {"pid": process.pid, "gpu": gpu, "free_mib": free,
                                                                  "stream_slots": counts, "time": time.time()})
            assert active or not pending, "No available GPU memory and no owned completion event to await; no polling"
            if not active:
                break
            for event, _ in selector.select():
                record = active.pop(event.fd)
                selector.unregister(event.fd)
                os.close(event.fd)
                counts[record["gpu"]] -= 1
                if not record["old"]:
                    rc = record["process"].wait()
                    record["log"].close()
                    assert rc == 0, f"{record['variant']}/{record['phase']} exited{rc}; worker log"
    finally:
        for record in owned:
            if record["process"].returncode is None:
                try:
                    os.killpg(record["pid"], signal.SIGTERM)
                except ProcessLookupError:
                    pass
                record["process"].wait()
                record["log"].close()
        for fd in active:
            selector.unregister(fd)
            os.close(fd)
        selector.close()


def worker(variant, gpu, phase):
    marker = P / "gpu" / f"s14_{variant}.txt"
    marker.write_text(f"GPU{gpu}; <=27 decimal GB torch; S14 {variant}/{phase}\n")
    try:
        if phase == "train":
            command(f"{variant}_aug_train", [PY, "training/s14_augmented_train.py", "--config", R/variant/"config.json"],
                    base.environment("traincal", gpu), gpu)
            done = json.loads((R/variant/"training/complete.json").read_text())
            assert done["step"] == 20000 and not done["smoke_only"]
            base.inference(variant, "traincal", gpu)
            marker.write_text("Released GPU; traincal head CPU fit\n")
            base.features(variant, "traincal")
            base.fit_head(variant)
        elif phase == "val":
            base.inference(variant, "val", gpu)
            marker.write_text("Released GPU; val CPU scoring\n")
            base.features(variant, "val")
            base.score_variant(variant)
        else:
            command(f"shift37_{variant}", [PY, "training/s14_rings.py", "--infer", variant, "--gpu", gpu],
                    base.environment("val", gpu), gpu)
    finally:
        marker.write_text("Released S14 augmentation/shift worker\n")


def wait_fd(fd):
    with selectors.DefaultSelector() as selector:
        selector.register(fd, selectors.EVENT_READ)
        selector.select()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--worker", choices=ALL+("zero", "original"))
    ap.add_argument("--gpu", type=int)
    ap.add_argument("--phase", choices=("train", "val", "shift"))
    args = ap.parse_args()
    A.mkdir(parents=True, exist_ok=True)
    (A/"logs").mkdir(exist_ok=True)
    os.environ.update(base.environment())
    if args.prepare:
        prepare()
        return
    if args.worker:
        worker(args.worker, args.gpu, args.phase)
        return
    if args.smoke:
        parent, adopted = legacy(False)
        counts = {0: 0, 1: 0}
        for job in adopted:
            counts[job["gpu"]] += 1
            os.close(job["fd"])
        if parent:
            os.close(parent["fd"])
        candidates = [(g,m) for g,m in free_gpus() if counts.get(g,0)<2 and m>=32*1024]
        assert candidates, "No safe GPU slot for smoke"
        gpu = max(candidates, key=lambda x:x[1])[0]
        command("smoke_v4_flip", [PY, "training/s14_augmented_train.py", "--config", R/"v4/config.json", "--smoke"],
                base.environment("traincal", gpu), gpu)
        command("smoke_shift37", [PY, "training/s14_rings.py", "--infer", "zero", "--gpu", gpu, "--limit", "1"],
                base.environment("traincal", gpu), gpu)
        print("S14 forced-flip augmentation and crop37 GPU smoke passed")
        return
    parent = None
    try:
        write(A/"launch.json", {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
                                     "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
                                     "config_hashes": {v:sha256(R/v/"config.json") for v in ("v4","v5")},
                                     "rule_sha256": sha256(A/"selection_rule.json"), "time": time.time()})
        parent, adopted = legacy(True)
        write(A/"adopted.json", {"parent": {k:v for k,v in parent.items() if k!="fd"} if parent else None,
                                     "workers": [{k:v for k,v in x.items() if k!="fd"} for x in adopted], "time": time.time()})
        jobs([("v4", "train"), ("v5", "train")], adopted)
        scores = {v:json.loads((R/f"head_{v}.json").read_text())["cv_r2"] for v in ALL}
        winner = max(ALL, key=lambda v:(scores[v], -ALL.index(v)))
        selection = {"rule": RULE, "scores": scores, "chosen": winner, "time": time.time(), "new_val_opened": False}
        write(A/"selection.json", selection)
        write(R/"selection_4.json", selection)
        if parent:
            os.kill(parent["pid"], signal.SIGCONT)
            parent["paused"] = False
            wait_fd(parent["fd"])
            os.kill(parent["wrapper"], signal.SIGCONT)
            parent["wrapper_paused"] = False
            wait_fd(parent["wrapper_fd"])
            write(A/"coordinator_released.json", {"parent": parent["pid"], "wrapper": parent["wrapper"], "time": time.time()})
        if (R/"selection.json").exists():
            (A/"legacy_subset_selection.json").write_bytes((R/"selection.json").read_bytes())
        if not (P/"gates/s14_done_3").exists():
            # The adopted coordinator may have failed a conservative free-memory
            # check. Its existing caches are resumable; recover without a merge.
            jobs([(v,"val") for v in ("v1","v2","v3")])
            base.features("zero", "traincal")
            base.features("zero", "val")
            base.score_variant("zero")
        jobs([("v4","val"), ("v5","val")])
        write(R/"selection.json", selection)
        import s14_variants_report as report
        report.MODELS = ("zero",)+ALL
        report.main()
        jobs([(v,"shift") for v in ("zero","original")+ALL])
        command("ring_report", [PY, "training/s14_rings.py"], base.environment("val"))
        doc = W/"docs/results/s14/variants.md"
        augmentation_note = ("\n\n## Geometric augmentation extension\n\nV4 is V2 plus scale[0.8,1.25], random crop and horizontal flip; "
                             "V5 uses the same augmentation without the structure term. For scales below1, random mean-RGB "
                             "padding permits a crop to the original training canvas; no LiDAR targets occupy padding. "
                             "RGB, target pixels and K share the pixel-centre affine; z stays unchanged. Reflected pixels "
                             "use negative fx to preserve the original camera frame. An independent deterministic geometry "
                             "RNG preserves the original sample/color-jitter sequence. All five variants enter the frozen "
                             "traincal CV choice; the earlier three-variant subset choice is superseded.\n")
        normalization = json.loads((R/"v4/training/normalization.json").read_text())
        augmentation_note += "\nV4 step0 normalization: " + json.dumps(normalization) + "\n\n"
        doc.write_text(augmentation_note+"\nAuthoritative expanded choice: "+json.dumps(selection)+"\n\n"+
                       doc.read_text()+(W/"docs/results/s14/ring_checks.md").read_text())
        failure3 = P/"runs/s14/FAILED_3"
        if failure3.exists():
            failure3.rename(A/"legacy_failed3_recovered.txt")
        write(P/"gates/s14_done_3", {"chosen": winner, "expanded": True})
        write(P/"gates/s14_done_4", {"chosen": winner, "table": "docs/results/s14/variants.md", "models": list(ALL)})
    except BaseException:
        (P/"runs/s14/FAILED_4").write_text(traceback.format_exc())
        raise
    finally:
        if parent:
            if parent["paused"]:
                try:
                    os.kill(parent["pid"], signal.SIGCONT)
                except ProcessLookupError:
                    pass
            if parent["wrapper_paused"]:
                try:
                    os.kill(parent["wrapper"], signal.SIGCONT)
                except ProcessLookupError:
                    pass
            os.close(parent["fd"])
            if parent["wrapper_fd"] is not None:
                os.close(parent["wrapper_fd"])
        records = [json.loads(p.read_text()) for p in (A/"commands").glob("*.json")]
        write(A/"gpu_hours.json", {"allocated_gpu_hours": sum(x["seconds"]/3600 for x in records if x["gpu"] is not None)})


if __name__ == "__main__":
    main()
