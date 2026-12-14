#!/usr/bin/env bash
# K: one frozen checkout and one unattended driver, no git pull or polling.
set -Eeuo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
source /mnt/workspace/users/tianjun/research/cs543/envs/activate_ff3d.sh
P=/mnt/workspace/users/tianjun/research/cs543
cd "$P/wt/g1"
export CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
export FF3D_ROOT="$P/root" FF3D_OUTPUT_SET=g1_K_3 FF3D_NUSC_VERSION=v1.0-trainval
export FF3D_DATAROOT=/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full
export WANDB_MODE=disabled HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONHASHSEED=543
finish() {
  result=$?
  printf 'Released GPU 1; G1 K ended %s, exit %s\n' "$(date -Is)" "$result" > "$P/gpu/g1.txt"
  if [ "$result" = 0 ]; then date -Is > "$P/gates/g1_done_3";
  else printf 'exit=%s time=%s; K_3/failure.json or K_3/driver.log\n' "$result" "$(date -Is)" > "$P/runs/g1/FAILED_3"; fi
}
trap finish EXIT
printf 'GPU 1; G1 K all-keyframe six-camera inference; torch cap 12GB; four CPU threads; hard limit 36h; %s\n' "$(date -Is)" > "$P/gpu/g1.txt"
timeout --signal=TERM 36h "$P/envs/ff3d/bin/python" analysis/g1_multicamera_k.py --run
