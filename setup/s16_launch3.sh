#!/bin/bash
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=/mnt/workspace/users/tianjun/research/cs543
source "$P/envs/activate_ff3d.sh"
cd "$P/wt/s16"
test -f "$P/runs/s16/development_units_3.ok"
if [ -e "$P/runs/s16/driver_3.pid" ]; then
    echo 'S16 attempt 3 launch already recorded' >&2
    exit 1
fi
S16_ATTEMPT=3 nohup "$P/envs/ff3d/bin/python" -u analysis/s16_resume.py > "$P/runs/s16/driver_3.log" 2>&1 < /dev/null &
pid=$!
printf '%s\n' "$pid" > "$P/runs/s16/driver_3.pid"
printf 'Started unattended S16 attempt 3 PID %s; markers s16_done_3 / FAILED_3.\n' "$pid"
