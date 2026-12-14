#!/usr/bin/env bash
# Colour report figures only. No git pull, polling, inference, fitting or video writes.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
RUN="$P/runs/s13"
LOG="$RUN/figures_revision3.log"
exec 9> "$RUN/figures_revision3.lock"
flock -n 9 || exit 0
trap 'rc=$?; { date -Iseconds; printf "Colour figures failed, exit=%s\n" "$rc"; tail -25 "$LOG"; } > "$RUN/FAILED_3.tmp"; mv "$RUN/FAILED_3.tmp" "$RUN/FAILED_3"; exit "$rc"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export FF3D_SEED=543 PYTHONHASHSEED=543 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd "$P/wt/s13"
"$P/envs/s13/bin/python" viz/figures_v3.py --smoke --out "$FF3D_ROOT/outputs/s13_visuals/figures_smoke3"
"$P/envs/s13/bin/python" viz/figures_v3.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v3"
printf '%s Colour figures complete; await four-PNG review/local delivery. Video untouched.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
printf '%s\n' "$FF3D_ROOT/outputs/s13_visuals/final_v3/manifest.json" > "$P/gates/s13_done_3.tmp"
mv "$P/gates/s13_done_3.tmp" "$P/gates/s13_done_3"
