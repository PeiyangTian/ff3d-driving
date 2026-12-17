#!/usr/bin/env bash
# End-card-only update; no git pulls, inference, fitting or uploader description.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
LOG="$P/runs/s13/video_end_v7.log"
trap 'tail -35 "$LOG" > "$P/runs/s13/FAILED_7"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=""
cd "$P/wt/s13"
"$P/envs/s13/bin/python" -u viz/video_end_v7.py --out "$P/root/outputs/s13_visuals/final_v7"
date --iso-8601=seconds > "$P/runs/s13/VIDEO_RENDERED_7"
# done_7 follows the requested visual check and local delivery.
