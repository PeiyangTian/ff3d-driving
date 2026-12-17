#!/usr/bin/env bash
# Fixed unattended driver; completion markers are consumed by an external watcher.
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
mkdir -p "$P/runs/g1" "$P/gates"
finish() {
  result=$?
  printf 'Released GPU 1; G1 run ended %s; exit %s\n' "$(date -Is)" "$result" > "$P/gpu/g1.txt"
  if [ "$result" = 0 ]; then
    printf '%s\n' "$(date -Is)" > "$P/gates/g1_done_1"
  else
    printf 'exit=%s time=%s; evidence driver_1.log and *_FAILED.json\n' "$result" "$(date -Is)" > "$P/runs/g1/FAILED_1"
  fi
}
trap finish EXIT
printf 'GPU 1, torch allocation cap 12 GB, one sequential UniDepth/SAM worker; hard timeout 20h; %s\n' "$(date -Is)" > "$P/gpu/g1.txt"
nvidia-smi --query-gpu=index,name,driver_version,memory.free --format=csv,noheader > "$P/runs/g1/gpu_start.csv"
"$P/envs/ff3d/bin/python" -m pip freeze > "$P/runs/g1/dependencies.txt"
timeout --signal=TERM 20h "$P/envs/ff3d/bin/python" analysis/g1_generalization.py --run
