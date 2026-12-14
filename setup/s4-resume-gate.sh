#!/usr/bin/env bash
# Continue after the parallel MMCV wheel download; preserve the two-hour gate.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
RUN=$P/runs/s4
for (( i=0; i<180; i++ )); do
    test ! -f "$RUN/wheels/mmcv-2.1.0-cp310-cp310-manylinux1_x86_64.whl" || break
    sleep 10
done
test -f "$RUN/wheels/mmcv-2.1.0-cp310-cp310-manylinux1_x86_64.whl"
bash "$P/wt/s4/setup/s4-install.sh"
S4_PYTHON=$P/envs/mmdet3d/bin/python bash "$P/wt/s4/setup/s4-gate.sh"
