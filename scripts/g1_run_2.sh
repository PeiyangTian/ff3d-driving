#!/usr/bin/env bash
# One bounded continuation; the external watcher consumes run-2 completion.
set -Eeuo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
source /mnt/workspace/users/tianjun/research/cs543/envs/activate_ff3d.sh
P=/mnt/workspace/users/tianjun/research/cs543
cd "$P/wt/g1"
export CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
export FF3D_ROOT="$P/root" FF3D_OUTPUT_SET=g1_1 FF3D_NUSC_VERSION=v1.0-trainval
export FF3D_DATAROOT=/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full
export WANDB_MODE=disabled HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONHASHSEED=543
finish() {
  result=$?
  printf 'Released GPU 1; G1 continuation ended %s; exit %s\n' "$(date -Is)" "$result" > "$P/gpu/g1.txt"
  if [ "$result" = 0 ]; then
    date -Is > "$P/gates/g1_done_2"
    date -Is > "$P/gates/g1_done_1"
  else
    printf 'exit=%s time=%s; evidence driver_2.log and final_2.json\n' "$result" "$(date -Is)" > "$P/runs/g1/FAILED_2"
  fi
}
trap finish EXIT
printf 'GPU 1, allocation cap 12GB; KITTI-only continuation; hard timeout 6h; %s\n' "$(date -Is)" > "$P/gpu/g1.txt"
timeout --signal=TERM 6h "$P/envs/ff3d/bin/python" analysis/g1_continue_2.py
