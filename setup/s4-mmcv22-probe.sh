#!/usr/bin/env bash
# Test the nearest official wheel without mutating the baseline environment.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
RUN=$P/runs/s4
cd "$P/wt/s4"
WHEEL=$RUN/wheels/mmcv-2.2.0-cp310-cp310-manylinux1_x86_64.whl
.venv/bin/python setup/s4-fetch.py https://download.openmmlab.com/mmcv/dist/cu121/torch2.1.0/mmcv-2.2.0-cp310-cp310-manylinux1_x86_64.whl "$WHEEL" --workers 24
.venv/bin/python -m zipfile -e "$WHEEL" "$RUN/mmcv22-probe"
PYTHONPATH=$RUN/mmcv22-probe .venv/bin/python setup/s4-op-smoke.py
