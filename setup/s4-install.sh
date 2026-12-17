#!/usr/bin/env bash
# Install the isolated, wheel-only MMDetection3D inference environment on yscdsw.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
RUN=$P/runs/s4
mkdir -p "$RUN" "$P/envs" "$P/root/repos" "$P/root/weights/mono3d"
test -f "$RUN/gate-start.txt" || date -Is > "$RUN/gate-start.txt"
printf 'GPU1; <=20 GB; S4 FCOS3D/PGD environment gate and inference; gate deadline 2026-12-11 16:24 UTC+8\n' > "$P/gpu/s4.txt"
printf '\n%s Start/resume environment installation.\n' "$(date -Is)" >> "$RUN/STATUS.md"
PY=$RESEARCH/.tools/python/cpython-3.10.22-linux-x86_64-gnu/bin/python3.10
test -x "$P/envs/mmdet3d/bin/python" || $UV venv --python "$PY" "$P/envs/mmdet3d"
test -e "$P/wt/s4/.venv" || ln -s "$P/envs/mmdet3d" "$P/wt/s4/.venv"
$UV pip install --python "$P/envs/mmdet3d/bin/python" --only-binary=:all: 'torch==2.1.0' 'torchvision==0.16.0' --index-url https://download.pytorch.org/whl/cu121
WHEEL=$RUN/wheels/mmcv-2.1.0-cp310-cp310-manylinux1_x86_64.whl
if [ -f "$WHEEL" ]; then
    $UV pip install --python "$P/envs/mmdet3d/bin/python" --only-binary=:all: 'numpy==1.26.4' "$WHEEL"
else
    $UV pip install --python "$P/envs/mmdet3d/bin/python" --only-binary=:all: 'numpy==1.26.4' 'mmcv==2.1.0' -f https://download.openmmlab.com/mmcv/dist/cu121/torch2.1/index.html
fi
$UV pip install --python "$P/envs/mmdet3d/bin/python" 'mmengine==0.10.7' 'mmdet==3.3.0' 'setuptools<81' wheel 'nuscenes-devkit==1.1.11' ruff
# Resolve the small tag ref once; the full commits API can exceed its timeout.
# Verified against both git ls-remote and GitHub's git/ref/tags/v1.4.0 endpoint.
SHA=fe25f7a51d36e3702f961e198894580d83c4387b
printf '%s\n' "$SHA" > "$RUN/mmdet3d-revision.txt"
test -f "$P/root/repos/mmdetection3d-s4/setup.py" || gh_archive open-mmlab/mmdetection3d "$SHA" "$P/root/repos/mmdetection3d-s4"
printf '%s\n' "$SHA" > "$P/root/repos/mmdetection3d-s4/.ff3d-revision"
$UV pip install --python "$P/envs/mmdet3d/bin/python" --no-build-isolation -e "$P/root/repos/mmdetection3d-s4"
$UV pip freeze --python "$P/envs/mmdet3d/bin/python" > "$RUN/env-freeze.txt"
"$P/envs/mmdet3d/bin/python" -c 'import torch,mmcv,mmcv.ops,mmdet,mmdet3d; print(torch.__version__,torch.version.cuda,mmcv.__version__,mmdet.__version__,mmdet3d.__version__)'
printf '%s Environment imports passed; forward gate pending.\n' "$(date -Is)" >> "$RUN/STATUS.md"
