"""Finish S2 without chat polling; hand over only at an idle phase checkpoint.

Usage: .venv/bin/python setup/s2_unattended.py --project /.../cs543 --handoff-pid PID
       .venv/bin/python setup/s2_unattended.py --self-test /NAS/path/to/new-test-dir
The existing watcher owns scientific fitting, frozen cohorts, skip-existing and gate sleeps.
This supervisor adds terminal markers and defers merge requests until the integrator wakes S2.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import signal
import subprocess
import sys
import time
import traceback
from collections import deque
from datetime import datetime, timedelta, timezone
from pathlib import Path

TZ = timezone(timedelta(hours=8))


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def read(path, default=None):
    return json.loads(path.read_text()) if path.exists() else default


def number(run):
    return 1 + max((int(p.stem.split("_")[-1]) for p in run.glob("HANDBACK_*.md")), default=0)


def tail(path, lines=50):
    if not path.exists():
        return ""
    with path.open(errors="replace") as stream:
        return "".join(deque(stream, maxlen=lines))[-12000:]


def finish(project, run, state, revision):
    n = number(run)
    body = (f"# S2 final unattended hand-back {n} ({now()})\n\n"
            f"Branch s/s2; commit {revision}. All seven full traincal/val protocols completed; "
            "pose models include UniDepth V2 scale sources. Fits/selections use official train only. "
            "Final interpretation and MERGE_REQUEST await the integrator wake-up. No further experiment "
            "choice is needed to produce these predeclared tables. GPU-hours: 0; no GPU share held.\n\n"
            "Run record: runs/s2; per-generation manifests retain commands, seeds, versions, weights, "
            "cohorts and parameters. D1-D11 remain applicable.\n\n"
            + (run / "README.md").read_text() + "\n")
    handback = run / f"HANDBACK_{n}.md"
    atomic(handback, body)
    marker = project / f"gates/s2_done_{n}"
    atomic(marker, json.dumps(dict(time=now(), revision=revision, handback=str(handback),
                                  handback_sha256=hashlib.sha256(body.encode()).hexdigest(),
                                  state=state, log=str(run / "logs/unattended.log"),
                                  merge_request_deferred=True, gpu_hours=0), indent=1) + "\n")
    return marker


def failed(run, error):
    n = number(run)
    checkpoint = read(run / "inflight.json", {})
    logs = [run / "logs/unattended.log", run / "logs/pipeline.log"]
    if checkpoint.get("tag"):
        generation = run / "generations" / checkpoint["tag"]
        logs += sorted(generation.glob("*.log"), key=lambda p: p.stat().st_mtime)[-1:]
        logs += sorted((generation / "logs").glob("*.log"), key=lambda p: p.stat().st_mtime)[-2:]
    body = (f"# S2 unattended failure {n} ({now()})\n\n{type(error).__name__}: {error}\n\n"
            "Stopped for integrator wake-up. Frozen checkpoint and completed outputs are preserved; "
            "do not delete inflight.json or done_* markers. No automatic MERGE_REQUEST was filed.\n\n"
            + traceback.format_exc() + "\n")
    for log in logs:
        body += f"\n## {log}\n\n```text\n{tail(log)}\n```\n"
    marker = run / f"FAILED_{n}"
    atomic(run / f"HANDBACK_{n}.md", body)
    atomic(marker, body)
    return marker


def load_watch(worktree):
    spec = importlib.util.spec_from_file_location("s2_unattended_watch", worktree / "setup/s2_watch.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def handoff(project, run, pid):
    expected = str(project / "wt/s2/setup/s2_watch.py").encode()
    assert expected in Path(f"/proc/{pid}/cmdline").read_bytes(), "handoff PID is not the S2 watcher"
    assert int((run / "successor.pid").read_text()) == pid
    pause = run / "PAUSE"
    assert not pause.exists(), "existing operator pause requires judgement; leave it intact"
    pipeline = run / "logs/pipeline.log"
    start = pipeline.stat().st_size
    pause.touch()
    print(f"{now()} Requested checkpoint handoff from {pid}; current workers finish first", flush=True)
    while alive(pid):
        with pipeline.open() as stream:
            stream.seek(start)
            recent = stream.read()
        children = subprocess.run(["ps", "--ppid", str(pid), "-o", "pid="],
                                  capture_output=True, text=True).stdout.strip()
        if "current subprocesses have finished" in recent and not children:
            assert expected in Path(f"/proc/{pid}/cmdline").read_bytes()
            os.kill(pid, signal.SIGTERM)
            for _ in range(60):
                if not alive(pid):
                    break
                time.sleep(1)
            assert not alive(pid), "old watcher did not exit"
            break
        time.sleep(10)
    pause.unlink(missing_ok=True)
    print(f"{now()} Old watcher stopped at idle checkpoint; completed work retained", flush=True)


def supervise(project, handoff_pid):
    run, worktree = project / "runs/s2", project / "wt/s2"
    try:
        import fcntl
        lock = (run / "unattended.lock").open("w")
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        atomic(run / "unattended.pid", str(os.getpid()) + "\n")
        os.environ["S2_NPROC"] = "12"
        if handoff_pid:
            handoff(project, run, handoff_pid)
        watch = load_watch(worktree)
        revision = watch.integrate_final(project, worktree)
        watch = load_watch(worktree)

        def defer_merge(_run, body):
            atomic(run / "DEFERRED_MERGE.txt", body)

        def stop_on_failure(_run, model, error, status):
            status(f"FAILED {model}; preserving checkpoint for integrator wake-up: {error}")
            raise RuntimeError(f"{model}: {error}") from error

        watch.queue_merge_request = defer_merge
        watch.promote_merge_request = lambda _run: None
        watch.record_failure = stop_on_failure
        previous = sys.argv
        try:
            sys.argv = [str(worktree / "setup/s2_watch.py"), "--project", str(project), "--poll", "600"]
            watch.main()
        finally:
            sys.argv = previous
        state = read(run / "successor_state.json", {})
        assert watch.completed_full_protocol(state), "driver ended before all full protocols completed"
        revision = watch.run_command(["git", "rev-parse", "HEAD"], worktree)
        marker = finish(project, run, state, revision)
        print(f"{now()} Completed: {marker}", flush=True)
    except Exception as error:
        marker = failed(run, error)
        print(f"{now()} Stopped: {marker}", flush=True)
        raise


def self_test(directory):
    """One tiny child-process case, with success and injected-error marker controls; no science."""
    assert not directory.exists(), "use a fresh NAS diagnostic directory"
    project = directory / "project"
    run = project / "runs/s2"
    (run / "logs").mkdir(parents=True)
    (run / "README.md").write_text("Synthetic driver control only; no experimental results.\n")
    log = run / "logs/unattended.log"
    with log.open("w") as output:
        subprocess.run([sys.executable, "-c", "print('one small driver case')"], stdout=output, check=True)
    success = finish(project, run, {"synthetic_fixture": True}, "synthetic")
    assert success.name == "s2_done_1" and (run / "HANDBACK_1.md").exists()
    checkpoint = b'{"model":"synthetic","tag":"synthetic"}\n'
    (run / "inflight.json").write_bytes(checkpoint)
    try:
        with log.open("a") as output:
            subprocess.run([sys.executable, "-c", "import sys; print('failure-tail-control'); sys.exit(7)"],
                           stdout=output, stderr=subprocess.STDOUT, check=True)
    except subprocess.CalledProcessError as error:
        failure = failed(run, error)
    assert failure.name == "FAILED_2" and "failure-tail-control" in failure.read_text()
    assert (run / "inflight.json").read_bytes() == checkpoint
    assert not (run / "MERGE_REQUEST").exists()
    atomic(directory / "PASS.json", json.dumps(dict(diagnostic_only=True, child_cases=1,
           success_marker=True, failure_tail=True, checkpoint_preserved=True, gpu_hours=0,
           driver_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=1) + "\n")
    print(f"Small driver control passed: {directory / 'PASS.json'}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path)
    parser.add_argument("--handoff-pid", type=int)
    parser.add_argument("--self-test", type=Path)
    args = parser.parse_args()
    if args.self_test:
        self_test(args.self_test.resolve())
    else:
        assert args.project
        supervise(args.project.resolve(), args.handoff_pid)
