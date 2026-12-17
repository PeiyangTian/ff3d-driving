#!/usr/bin/env bash
# CPU presentation only; no git pull, polling, inference, scoring or video writes.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
RUN="$P/runs/s13"
LOG="$RUN/figures_revision4.log"
exec 9> "$RUN/figures_revision4.lock"
flock -n 9 || exit 0
trap 'rc=$?; { date -Iseconds; printf "Revision4 figures failed, exit=%s\n" "$rc"; tail -25 "$LOG"; } > "$RUN/FAILED_4.tmp"; mv "$RUN/FAILED_4.tmp" "$RUN/FAILED_4"; exit "$rc"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export FF3D_SEED=543 PYTHONHASHSEED=543 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd "$P/wt/s13"
"$P/envs/s13/bin/python" viz/figures_v4.py --smoke --out "$FF3D_ROOT/outputs/s13_visuals/figures_smoke4"
"$P/envs/s13/bin/python" viz/figures_v4.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v4"
printf '%s Revision4 complete; await one view of each PNG and local final_v4 delivery.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
printf '%s\n' "$FF3D_ROOT/outputs/s13_visuals/final_v4/manifest.json" > "$P/gates/s13_done_4.tmp"
mv "$P/gates/s13_done_4.tmp" "$P/gates/s13_done_4"
