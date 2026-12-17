#!/usr/bin/env bash
# Pinned fair-metric cards and wording only; CPU encoder, no polling/git pull/inference/scoring.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
RUN="$P/runs/s13"
LOG="$RUN/video_revision5.log"
exec 9> "$RUN/video_revision5.lock"
flock -n 9 || exit 0
trap 'rc=$?; { date -Iseconds; printf "Revision5 video failed, exit=%s\n" "$rc"; tail -25 "$LOG"; } > "$RUN/FAILED_5.tmp"; mv "$RUN/FAILED_5.tmp" "$RUN/FAILED_5"; exit "$rc"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export FF3D_SEED=543 PYTHONHASHSEED=543 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd "$P/wt/s13"
"$P/envs/s13/bin/python" viz/video_v5.py --smoke --out "$FF3D_ROOT/outputs/s13_visuals/video_smoke5"
"$P/envs/s13/bin/python" viz/video_v5.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v5"
printf '%s Revision5 video complete; await title/one frame per scene/end-card review and local delivery.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
printf '%s\n' "$FF3D_ROOT/outputs/s13_visuals/final_v5/manifest.json" > "$P/gates/s13_done_5.tmp"
mv "$P/gates/s13_done_5.tmp" "$P/gates/s13_done_5"
