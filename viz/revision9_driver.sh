#!/usr/bin/env bash
# Authorised continuation: verify Q, restyle same gallery, replace only end card.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
OUT="$P/root/outputs/s13_visuals/final_v9"
LOG="$P/runs/s13/revision9.log"
trap 'tail -40 "$LOG" > "$P/runs/s13/FAILED_9"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=""
cd "$P/wt/s13"
PY="$P/envs/s13/bin/python"
"$PY" viz/q_rows_v9.py --out "$OUT/Q_verified_rows.json"
"$PY" viz/gallery_v9.py --out "$OUT"
date --iso-8601=seconds > "$P/runs/s13/GALLERY_READABLE_9"
"$PY" viz/video_end_v9.py --numbers "$OUT/Q_verified_rows.json" --out "$OUT"
date --iso-8601=seconds > "$P/runs/s13/VIDEO_RENDERED_9"
# Final gate follows requested PNG/video preview review and local delivery.
