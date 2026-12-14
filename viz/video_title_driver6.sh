#!/usr/bin/env bash
# CPU title-only revision; figure files and uploader description are never touched.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
LOG="$P/runs/s13/video_title_v6.log"
trap 'tail -35 "$LOG" > "$P/runs/s13/FAILED_6"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=""
cd "$P/wt/s13"
"$P/envs/s13/bin/python" -u viz/video_title_v6.py --out "$P/root/outputs/s13_visuals/final_v6"
date --iso-8601=seconds > "$P/runs/s13/VIDEO_RENDERED_6"
# Combined done_6 follows preview review and local delivery.
