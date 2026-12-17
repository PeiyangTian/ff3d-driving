#!/bin/bash
# One-shot launch only; do not check/poll the detached process afterwards.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=/mnt/workspace/users/tianjun/research/cs543
source "$P/envs/activate_ff3d.sh"
cd "$P/wt/s16"
test -f "$P/runs/s16/development_smoke.json"
if [ -e "$P/runs/s16/driver.pid" ]; then
    echo 'S16 launch already recorded; refusing a second driver' >&2
    exit 1
fi
nohup "$P/envs/ff3d/bin/python" -u analysis/s16_driver.py > "$P/runs/s16/driver.log" 2>&1 < /dev/null &
pid=$!
printf '%s\n' "$pid" > "$P/runs/s16/driver.pid"
printf 'Started unattended S16 driver PID %s; terminal marker will wake the stream.\n' "$pid"
