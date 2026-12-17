#!/usr/bin/env bash
# CPU-only producer application/control and compact figure rendering; never pulls Git.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
OUT="$P/root/outputs/s13_visuals/final_v6"
LOG="$P/runs/s13/render_v6.log"
trap 'tail -35 "$LOG" > "$P/runs/s13/FAILED_6"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export FF3D_SEED=543 PYTHONHASHSEED=543 CUDA_VISIBLE_DEVICES=""
cd "$P/wt/s13"
PY="$P/envs/s13/bin/python"
"$PY" viz/apply_cached_v6.py --out "$OUT/predictions.json"
"$PY" viz/compact_v6.py --predictions "$OUT/predictions.json" --out "$OUT"
date --iso-8601=seconds > "$P/runs/s13/RENDERED_6"
# The final done_6 gate is written after PNG review and delivery, outside this driver.
