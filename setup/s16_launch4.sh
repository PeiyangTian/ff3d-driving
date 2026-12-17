#!/bin/bash
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=/mnt/workspace/users/tianjun/research/cs543
source "$P/envs/activate_ff3d.sh"
cd "$P/wt/s16"
test -f "$P/runs/s16/development_units_4.ok"
if [ -e "$P/runs/s16/driver_4.pid" ]; then
    echo 'S16 attempt 4 launch already recorded' >&2
    exit 1
fi
nohup "$P/envs/ff3d/bin/python" -u analysis/s16_m1.py > "$P/runs/s16/driver_4.log" 2>&1 < /dev/null &
pid=$!
printf '%s\n' "$pid" > "$P/runs/s16/driver_4.pid"
printf 'Started S16 M1/M2 driver PID %s; markers s16_done_4 / FAILED_4.\n' "$pid"
