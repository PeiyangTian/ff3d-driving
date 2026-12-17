"""S10-only resumable CPU phases; resource locks, train/val environments and audit records."""
import fcntl
import hashlib
import json
import os
import subprocess
import time
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=1) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def merge_request_text(revision, title, evidence):
    return (f"{revision}\n{title.rstrip('.')}. Shared geometry/lift.py uses PRIOR_OFFSET.get(label, 0.0), "
            "identical to S3 71a1e0f, to support non-target detector classes without KeyError; docs/interfaces.md is additive.\n"
            "Backward compatibility: car/pedestrian pushes remain 0.98/0.34 m, existing CLI defaults "
            "(including training-scene exclusion), lifted keys/frames/units are preserved; new probe flags are opt-in. "
            f"No integrator code edits. Evidence: {evidence}\n")


@contextmanager
def lock(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


@contextmanager
def cpu_slot(project):
    """At most two independent four-worker phases; one remains the default."""
    run = project / "runs/s10"
    setting = run / "CPU_PHASE_SLOTS"
    slots = int(setting.read_text()) if setting.exists() else 1
    assert slots in (1, 2)
    paths = [run / "cpu.lock", run / "cpu_second.lock"][:slots]
    handles = [path.open("a") for path in paths]
    acquired = None
    try:
        while acquired is None:
            for i, handle in enumerate(handles):
                try:
                    fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    acquired = i
                    break
                except BlockingIOError:
                    continue
            if acquired is None:
                time.sleep(.1)
        yield {"slot": paths[acquired].name, "max_parallel_phases": slots, "threads_per_fit": 4}
    finally:
        for handle in handles:
            handle.close()
        # Give older waiters a chance before the same controller queues another phase.
        if acquired is not None:
            time.sleep(.2)


class Workflow:
    def __init__(self, project, name):
        self.p = Path(project)
        self.w = Path(os.environ.get("FF3D_CODE_ROOT", str(self.p / "wt/s10")))
        self.r = self.p / "runs/s10" / name
        self.r.mkdir(parents=True, exist_ok=True)
        self.python = os.environ.get("FF3D_PYTHON", str(self.w / ".venv/bin/python"))
        os.environ.update(GIT_OPTIONAL_LOCKS="0", GIT_AUTHOR_NAME="juntian", GIT_AUTHOR_EMAIL="ff3d-research-client",
                          GIT_COMMITTER_NAME="juntian", GIT_COMMITTER_EMAIL="ff3d-research-client")

    def status(self, message):
        print(now(), message, flush=True)
        with (self.p / "runs/s10/STATUS.md").open("a") as f:
            f.write(f"\n- {now()} {message}\n")

    def wait_p1(self):
        while not all((self.p / f"runs/s10/priority/{m}/published.done").exists()
                      for m in ("unidepth_v2", "pi3", "vggt", "lidar_oracle")):
            self.status(f"{self.r.name} queued behind P1; no CPU worker or GPU held")
            time.sleep(600)

    def sync(self):
        # Explicit refs avoid FETCH_HEAD races with other S10 controllers. This is
        # the fetch+merge equivalent of pulling the integrator's final before a phase.
        with lock(self.p / "runs/s10/workflow_git.lock"):
            subprocess.run(["git", "fetch", "--quiet", "--no-write-fetch-head", "origin",
                            "refs/heads/s/s10:refs/remotes/origin/s/s10"], cwd=self.w, check=True)
            subprocess.run(["git", "merge", "--quiet", "--no-edit", "refs/remotes/origin/s/s10"],
                           cwd=self.w, check=True)
            subprocess.run(["git", "fetch", "--quiet", "--no-write-fetch-head", "origin",
                            "refs/heads/final:refs/remotes/origin/final"], cwd=self.w, check=True)
            subprocess.run(["git", "merge", "--quiet", "--no-edit", "refs/remotes/origin/final"],
                           cwd=self.w, check=True)

    def env(self, output_set, clips, center=None):
        assert output_set.startswith("s10_")
        env = dict(os.environ, FF3D_ROOT=os.environ.get("FF3D_ROOT", str(self.p / "root")), FF3D_OUTPUT_SET=output_set,
                   FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=os.environ.get("FF3D_DATAROOT", str(self.p.parent / "shared/data/nuscenes/full")),
                   FF3D_CAN_ROOT=os.environ.get("FF3D_CAN_ROOT", str(self.p.parent / "shared/data/nuscenes/full")), FF3D_CLIPS=str(clips),
                   FF3D_SEED="543", PYTHONHASHSEED="543", OMP_NUM_THREADS="4", MKL_NUM_THREADS="4",
                   OPENBLAS_NUM_THREADS="4", OPENCV_FOR_THREADS_NUM="1", CUDA_VISIBLE_DEVICES="", WANDB_MODE="disabled")
        for key in ("FF3D_SHARD", "FF3D_SHARDS"):
            env.pop(key, None)
        env["FF3D_CENTER_PARAMS"] = str(center or self.p / "runs/s10/priority/unidepth_v2/center_traincal.json")
        env["FF3D_DEPTH_PARAMS"] = str(self.p / "runs/s2/params/depth_traincal.json")
        env["FF3D_FUSION_PARAMS"] = str(self.p / "runs/s2/params/scale_fusion_traincal.json")
        return env

    def link(self, source, target):
        assert str(target).startswith(str(self.p / "root/outputs/s10_"))
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.is_symlink():
            assert target.resolve() == source.resolve(), (target, source)
        elif not target.exists():
            target.symlink_to(source, target_is_directory=source.is_dir())
        else:
            raise RuntimeError(f"Refuse to replace existing real path {target}")

    def command(self, tag, argv, env, parallel=None):
        marker = self.r / f"{tag}.done"
        if marker.exists():
            return
        if parallel:
            parallel = [(a, dict(e, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
                                 OPENCV_FOR_THREADS_NUM="1")) for a, e in parallel]
        with cpu_slot(self.p) as resources:
            self.sync()
            self.status(f"{self.r.name}: {tag}")
            start = time.monotonic()
            rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.w, text=True).strip()
            paths = list((self.w / "training").glob("lift_head*.py")) + [self.w / "geometry/lift_head.py"]
            parallel_record = [{"argv": a, "environment": {k: v for k, v in e.items()
                if k.startswith("FF3D_") or k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")}}
                for a, e in parallel] if parallel else None
            record = {"argv": argv, "parallel": parallel_record, "revision_start": rev, "CPU_resources": resources,
                      "code_sha256": {str(p.relative_to(self.w)): sha(p) for p in paths},
                      "dirty_start": subprocess.check_output(["git", "status", "--porcelain"], cwd=self.w, text=True),
                      "environment": {k: v for k, v in env.items() if k.startswith("FF3D_")}, "started": now()}
            write(self.r / f"{tag}.command.json", record)
            with (self.r / f"{tag}.log").open("a") as f:
                if parallel:
                    children = [subprocess.Popen(a, cwd=self.w, env=e, stdout=f, stderr=f) for a, e in parallel]
                    results = [c.wait() for c in children]
                else:
                    results = [subprocess.run(argv, cwd=self.w, env=env, stdout=f, stderr=f, check=False).returncode]
            record.update(seconds=time.monotonic() - start, returncodes=results, finished=now())
            write(self.r / f"{tag}.command.json", record)
            if any(results):
                raise RuntimeError(f"{tag} failed: {self.r}/{tag}.log")
            marker.write_text(now() + "\n")

    def publish(self, relative, title, text):
        self.sync()
        with lock(self.p / "runs/s10/workflow_git.lock"):
            n = max([int(p.stem.split("_")[1]) for p in (self.p / "runs/s10").glob("HANDBACK_*.md")] + [0]) + 1
            (self.p / f"runs/s10/HANDBACK_{n}.md").write_text(f"# S10 hand-back {n}: {title}\n\n{now()}\n\n{text}")
            subprocess.run(["git", "add", relative, "docs/results/s10/README.md"], cwd=self.w, check=True)
            if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=self.w, check=False).returncode:
                # Older live controllers may refresh the index in an unlocked
                # read-only status query. Retry only that observed transient lock.
                for attempt in range(20):
                    commit = subprocess.run(["git", "commit", "-m", title], cwd=self.w,
                                            capture_output=True, text=True, check=False)
                    if not commit.returncode:
                        print(commit.stdout, end="", flush=True)
                        break
                    if "index.lock" not in commit.stderr or "File exists" not in commit.stderr or attempt == 19:
                        raise subprocess.CalledProcessError(commit.returncode, commit.args, commit.stdout, commit.stderr)
                    time.sleep(.25)
            rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.w, text=True).strip()
            subprocess.run(["git", "push", "origin", "HEAD:s/s10"], cwd=self.w, check=True)
            request = self.p / "runs/s10/MERGE_REQUEST"
            pending = request.with_suffix(".workflow.tmp")
            pending.write_text(merge_request_text(rev, title, relative))
            pending.replace(request)
            self.status(f"Published {title}: {rev}; HANDBACK_{n}")
            return rev
