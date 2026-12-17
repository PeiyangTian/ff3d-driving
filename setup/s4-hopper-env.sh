#!/usr/bin/env bash
# Probe a current prebuilt wheel matched to the server's verified Torch stack.
# Keep the original Torch 2.1/MMCV 2.1 environment intact for the failure record.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
RUN=$P/runs/s4
ENV=$P/envs/mmdet3d-hopper
cd "$P/wt/s4"
mkdir -p "$RUN/wheels" "$RUN/tmp"
export TMPDIR=$RUN/tmp
test -x "$ENV/bin/python" || $UV venv --python "$RESEARCH/.tools/python/cpython-3.10.22-linux-x86_64-gnu/bin/python3.10" "$ENV"
WHEEL=$RUN/wheels/mmcv-2.2.0+cu.12.4.torch.2.5-cp310-cp310-manylinux_2_27_x86_64.whl
URL=https://wheels.astral.sh/artifacts/bdd4dbc59515f2cee9d69f67f4def10de4f019b0767fa4cc884a91583a669638/mmcv-2.2.0+cu.12.4.torch.2.5-cp310-cp310-manylinux_2_27_x86_64.whl
if [ ! -f "$WHEEL" ]; then
    curl -fL --retry 2 --connect-timeout 20 --max-time 600 "$URL" -o "$WHEEL.part"
    printf 'bdd4dbc59515f2cee9d69f67f4def10de4f019b0767fa4cc884a91583a669638  %s\n' "$WHEEL.part" | sha256sum -c -
    mv "$WHEEL.part" "$WHEEL"
fi
$UV pip install --python "$ENV/bin/python" --only-binary=:all: 'torch==2.5.1' 'torchvision==0.20.1' --index-url https://download.pytorch.org/whl/cu124
$UV pip install --python "$ENV/bin/python" --only-binary=:all: 'numpy==1.26.4' "$WHEEL" 'mmengine==0.10.7' 'mmdet==3.3.0' 'nuscenes-devkit==1.1.11' 'setuptools<81' ruff
$UV pip freeze --python "$ENV/bin/python" > "$RUN/hopper-env-freeze.txt"
"$ENV/bin/python" setup/s4-op-smoke.py
date -Is > "$RUN/hopper-ops-ready"
