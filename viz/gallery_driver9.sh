#!/usr/bin/env bash
# Gallery phase only. Never launch video before the planner supplies Q numbers.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
LOG="$P/runs/s13/gallery_v9.log"
trap 'tail -35 "$LOG" > "$P/runs/s13/FAILED_9_gallery"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=""
cd "$P/wt/s13"
"$P/envs/s13/bin/python" -u viz/gallery_v9.py --out "$P/root/outputs/s13_visuals/final_v9"
date --iso-8601=seconds > "$P/runs/s13/GALLERY_RENDERED_9"
