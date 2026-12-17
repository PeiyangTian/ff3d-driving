#!/usr/bin/env bash
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
R=$P/runs/s15
mkdir -p "$R" "$P/gates" "$P/gpu"
finish() {
  rc=$?
  printf 'Released S15 GPU allocation; driver exited %s.\n' "$rc" > "$P/gpu/s15.txt"
  if [ "$rc" -eq 0 ]; then
    date -Iseconds > "$P/gates/s15_done_1"
  else
    printf 'Driver exit %s at %s; scientific stages and traceback are in the S15 run record.\n' "$rc" "$(date -Iseconds)" > "$R/failure_summary.txt"
    printf 'S15 failed with exit %s. See %s/failure.json and driver_1.log.\n' "$rc" "$R" > "$R/FAILED_1"
    if [ ! -f "$R/HANDBACK_1.md" ]; then
      printf 'S15 run failed (exit %s). No incomplete result is claimed. Evidence: %s/failure.json and driver_1.log. Code branch s/s15; GPU released.\n' "$rc" "$R" > "$R/HANDBACK_1.md"
    fi
  fi
}
trap finish EXIT
source /mnt/workspace/users/tianjun/research/repro/env.sh
source "$P/envs/activate_ff3d.sh"
export FF3D_SEED=543 PYTHONHASHSEED=543
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
cd "$P/wt/s15"
timeout --signal=TERM 24h "$P/envs/ff3d/bin/python" -u analysis/s15_zoom.py --run
