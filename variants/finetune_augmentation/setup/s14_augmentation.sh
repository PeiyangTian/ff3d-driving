#!/usr/bin/env bash
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
mkdir -p "$P/runs/s14/augmentation"
trap 'rc=$?; if (( rc != 0 )) && [[ ! -e "$P/runs/s14/FAILED_4" ]]; then printf "S14 augmentation exit %s; see augmentation/driver.log\n" "$rc" > "$P/runs/s14/FAILED_4"; fi' EXIT
source "$P/envs/activate_ff3d.sh"
export FF3D_OUTPUT_SET=traincal FF3D_NUSC_VERSION=v1.0-trainval
export FF3D_DATAROOT=/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full
export FF3D_SEED=543 PYTHONHASHSEED=543 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=4
cd "$P/wt/s14"
"$P/envs/ff3d/bin/python" -u training/s14_augmentation.py
