#!/bin/bash
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=/mnt/workspace/users/tianjun/research/cs543
source "$P/envs/activate_ff3d.sh"
cd "$P/wt/s16"
test -f "$P/runs/s16/surround_units.ok"
if [ -e "$P/runs/s16/surround_5.pid" ]; then
    echo 'S16 surround launch already recorded' >&2
    exit 1
fi
nohup "$P/envs/ff3d/bin/python" -u analysis/s16_surround.py > "$P/runs/s16/surround_5.log" 2>&1 < /dev/null &
pid=$!
printf '%s\n' "$pid" > "$P/runs/s16/surround_5.pid"
printf 'Started GPU-0 surround driver PID %s; val gate 5, traincal gate 6, failure FAILED_5a.\n' "$pid"
