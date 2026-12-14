#!/usr/bin/env bash
# Validate imports, required regressions, one real GPU forward, and GT conversion.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
RUN=$P/runs/s4
cd "$P/wt/s4"
export CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=1
export FF3D_ROOT=$P/root WANDB_MODE=disabled HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
PY=${S4_PYTHON:-.venv/bin/python}
RUFF=$(dirname "$PY")/ruff
REPO=${S4_MMD3D_REPO:-$P/root/repos/mmdetection3d-s4}
nvidia-smi --query-gpu=index,uuid,memory.used,memory.total --format=csv
printf '%s Gate GPU jobs begin.\n' "$(date -Is)" >> "$RUN/STATUS.md"
"$PY" tests/test_eval.py
"$PY" tests/test_lift.py
"$PY" tests/test_det3d.py
"$PY" tests/test_det3d_score.py
"$RUFF" check perception/mono3d.py geometry/det3d.py eval/det3d_control.py eval/det3d_score.py tests/test_det3d.py tests/test_det3d_score.py setup/s4-fetch.py setup/s4-literature.py setup/s4-watch.py
"$PY" perception/mono3d.py --model fcos3d --repo "$REPO" --weights "$P/root/weights/mono3d/fcos3d.pth" --data-root "$RESEARCH/shared/data/nuscenes/mini" --version v1.0-mini --split mini_val --output "$P/root/outputs/s4_smoke/fcos3d" --limit 1
printf '%s FCOS3D GPU forward passed on mini_val (smoke only).\n' "$(date -Is)" >> "$RUN/STATUS.md"
date -Is > "$P/gates/s4_env_ready"
"$PY" eval/det3d_control.py --data-root "$RESEARCH/shared/data/nuscenes/full" --output "$P/root/outputs/s4_positive_control_scored" --frames 50
printf '%s 50-frame positive control passed.\n' "$(date -Is)" >> "$RUN/STATUS.md"
printf 'GPU1; S4 gate finished; idle awaiting val sensor files / PGD weights; <=20 GB when active\n' > "$P/gpu/s4.txt"
