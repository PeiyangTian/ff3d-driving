#!/usr/bin/env bash
# One presentation revision; frozen selection inputs; no polling, GPU work or fitting.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
RUN="$P/runs/s13"
LOG="$RUN/presentation_revision2.log"
exec 9> "$RUN/presentation_revision2.lock"
flock -n 9 || exit 0
trap 'rc=$?; { date -Iseconds; printf "Presentation revision2 failed, exit=%s\n" "$rc"; tail -25 "$LOG"; } > "$RUN/FAILED_2.tmp"; mv "$RUN/FAILED_2.tmp" "$RUN/FAILED_2"; exit "$rc"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export FF3D_SEED=543 PYTHONHASHSEED=543 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd "$P/wt/s13"
"$P/envs/s13/bin/python" viz/presentation_v2.py --smoke --out "$FF3D_ROOT/outputs/s13_visuals/presentation_smoke2"
"$P/envs/s13/bin/python" viz/presentation_v2.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v2"
"$P/envs/s13/bin/python" viz/export_monochrome.py
printf '%s Presentation revision2 rendered; awaiting visual review, local recopy and PDF commit.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
printf '%s\n' "$FF3D_ROOT/outputs/s13_visuals/final_v2/manifest.json" > "$P/gates/s13_done_2.tmp"
mv "$P/gates/s13_done_2.tmp" "$P/gates/s13_done_2"
