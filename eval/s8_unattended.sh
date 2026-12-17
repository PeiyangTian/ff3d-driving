#!/usr/bin/env bash
# One detached S8 driver; finish the legacy step before replacing its watcher.
set -Eeuo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=/mnt/workspace/users/tianjun/research/cs543
RUN="$P/runs/s8"
JOB=20261211
PY="$P/wt/s8/.venv/bin/python"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
export FF3D_ROOT="$P/root" FF3D_OUTPUT_SET=s8_cache_trainval FF3D_NUSC_VERSION=v1.0-trainval
export FF3D_DATAROOT=/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full

on_error() {
    rc=$?
    trap - ERR
    {
        printf '%s S8 unattended bootstrap/driver failed, rc=%s; judgement requires integrator wake.\n' "$(date -Is)" "$rc"
        tail -n 80 "$RUN/unattended.log"
    } > "$RUN/FAILED_$JOB"
    "$PY" - "$RUN" "$JOB" <<'PY'
import sys
from pathlib import Path
run, job = Path(sys.argv[1]), sys.argv[2]
number = max([int(f.stem.split('_')[1]) for f in run.glob('HANDBACK_*.md')] + [0]) + 1
(run / f'HANDBACK_{number}.md').write_text(
    f'# S8 hand-back {number}: unattended failure\n\n' + (run / f'FAILED_{job}').read_text() +
    '\nStop before repair/protocol judgement; await integrator wake. Completed results are preserved. GPU-hours 0.\n')
PY
    exit "$rc"
}
trap on_error ERR

printf '%s Finish active legacy phase; no new legacy phase.\n' "$(date -Is)"
printf 'Quota-mode handoff; finish current phase then exit.\n' > "$RUN/STOP_PRIORITY"
"$PY" - "$RUN" <<'PY'
import json, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path
run = Path(sys.argv[1])
pid_file = run / 'priority_followup.pid'
if pid_file.exists():
    pid = int(pid_file.read_text())
    path = Path(f'/proc/{pid}/cmdline')
    while True:
        try:
            command = path.read_bytes()
        except FileNotFoundError:
            break
        if b'eval/s8_priority_followup.py' not in command:
            break
        time.sleep(30)
p = run.parents[1]
checkout = p / 'wt/s8'
prefix = ['git', '-C', str(checkout)]
status = subprocess.check_output([*prefix, 'status', '--porcelain'], text=True)
assert all(line[3:].startswith('docs/results/s8/') for line in status.splitlines()), status
if status:
    subprocess.run([*prefix, 'add', '--', 'docs/results/s8'], check=True)
    subprocess.run([*prefix, 'commit', '-m', 'Preserve completed S8 results at the unattended boundary'], check=True)
subprocess.run([*prefix, 'pull', '--no-rebase', '--no-edit', str(p / 'ff3d.git'), 's/s8'], check=True)
subprocess.run([*prefix, 'push', str(p / 'ff3d.git'), 'HEAD:s/s8'], check=True)
state = run / 'priority_state.json'
if state.exists():
    updated = datetime.fromisoformat(json.loads(state.read_text())['updated'])
    delay = max(0, 600 - (datetime.now(timezone.utc) - updated).total_seconds())
    if delay:
        print(f'Internal handoff grace: {delay:.1f} seconds; no chat polling.', flush=True)
        time.sleep(delay)
PY
if [ -f "$RUN/STOP_PRIORITY" ]; then
    mv "$RUN/STOP_PRIORITY" "$RUN/STOP_PRIORITY_applied_$(date +%Y%m%dT%H%M%S)"
fi
cd "$P/wt/s8"
printf '\n- %s Unattended successor entered: job %s, log runs/s8/unattended.log; no GPU, <=2 CPU workers.\n' \
    "$(date -Is)" "$JOB" >> "$RUN/STATUS.md"
"$PY" -u eval/s8_unattended.py --project "$P" --job "$JOB"
