#!/usr/bin/env bash
# Stage mask-ID-only update, CPU, immutable accepted inputs; no git pull/video access.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
LOG="$P/runs/s13/stage_v8.log"
trap 'tail -35 "$LOG" > "$P/runs/s13/FAILED_8"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=""
cd "$P/wt/s13"
"$P/envs/s13/bin/python" -u viz/stage_v8.py --out "$P/root/outputs/s13_visuals/final_v8"
date --iso-8601=seconds > "$P/runs/s13/FIGURE_RENDERED_8"
# Final done_8 follows PNG inspection and delivery.
