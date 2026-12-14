#!/usr/bin/env bash
# Private Sparse4D compatibility environment, prebuilt CUDA binaries only.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
ENV=$P/envs/s4-sparse4d
RUN=$P/runs/s4/R
test ! -f "$RUN/sparse_env.ready" || exit 0
test -x "$ENV/bin/python" || $UV venv --python "$P/envs/mmdet3d-hopper/bin/python" "$ENV"
SITE=$ENV/lib/python3.10/site-packages
printf '%s\n' "$P/envs/mmdet3d-hopper/lib/python3.10/site-packages" > "$SITE/s4_base.pth"
# Reuse frozen read-only Torch/SDK dependencies; override only this new env.
MMCV_WITH_OPS=0 $UV pip install --python "$ENV/bin/python" --target "$SITE" --no-deps --no-build-isolation \
  'mmcv==1.7.2' 'mmdet==2.28.2' 'numpy==1.23.5' 'yapf==0.33.0' 'motmetrics==1.4.0'
# The Python 1.x wrappers use the same exported extension functions. The ABI is
# provided by the already verified Torch2.5/CUDA12.4 sm90 wheel, never compiled.
cp "$P/envs/mmdet3d-hopper/lib/python3.10/site-packages/mmcv/"_ext*.so "$SITE/mmcv/"
"$ENV/bin/python" - <<'PY'
import importlib.metadata,json,sys
from pathlib import Path
import mmcv,mmcv.ops,mmdet,torch
p=Path('/mnt/workspace/users/tianjun/research/cs543')
r=p/'runs/s4/R'
record={'python':sys.executable,'versions':{x:importlib.metadata.version(x) for x in ('torch','mmcv','mmdet','numpy')},'extension':mmcv.ops.__file__,'compatibility':'MMCV1.7 Python API with the prebuilt MMCV2.2 Torch2.5/CUDA12.4 extension. Released pure-PyTorch Sparse4D aggregation fallback; no CUDA compilation.'}
(r/'sparse_environment.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
PY
$UV pip freeze --python "$ENV/bin/python" > "$RUN/sparse_environment.freeze.txt"
date -Is > "$RUN/sparse_env.ready"
