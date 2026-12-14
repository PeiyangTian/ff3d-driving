#!/usr/bin/env bash
# One marker-producing foreground body, detached separately for A and B.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
cd "$P/wt/s14"
source "$P/envs/activate_ff3d.sh"
export FF3D_ROOT=$P/root FF3D_NUSC_VERSION=v1.0-trainval
export FF3D_DATAROOT=/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
export FF3D_SEED=543 PYTHONHASHSEED=543
item=$1
finish() {
  rc=$?
  if (( rc != 0 )) && [[ ! -e "$P/runs/s14/FAILED_$item" ]]; then
    printf 'S14 item %s exit %s; see driver_%s.log and stage logs.\n' "$item" "$rc" "$item" > "$P/runs/s14/FAILED_$item"
  fi
}
trap finish EXIT
if [[ "$item" == 2 ]]; then
  export CUDA_VISIBLE_DEVICES= FF3D_OUTPUT_SET=val
  "$P/envs/ff3d/bin/python" -u training/s14_diagnosis.py
elif [[ "$item" == 3 ]]; then
  export FF3D_OUTPUT_SET=traincal
  "$P/envs/ff3d/bin/python" -u training/s14_variants.py
else
  exit 2
fi
