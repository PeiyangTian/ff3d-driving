#!/bin/zsh
# Smoke-test every model on an 8-frame CAM_FRONT clip from nuScenes-mini. Usage: zsh tests/run_smoke_nuscenes.sh [scene_idx]
ROOT="${FF3D_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
export FF3D_ROOT=$ROOT PYTORCH_ENABLE_MPS_FALLBACK=1
[ -d $ROOT/data/nuscenes/v1.0-mini ] || { echo "missing $ROOT/data/nuscenes/v1.0-mini"; exit 1; }
cd ~
python -c "
from nuscenes.nuscenes import NuScenes
n = NuScenes('v1.0-mini', dataroot='$ROOT/data/nuscenes', verbose=False)
print('devkit ok:', len(n.scene), 'scenes,', len(n.sample), 'samples,', len(n.sample_annotation), 'boxes')"
CLIP=$(python $ROOT/datasets/nuscenes_clips.py ${1:-0} 8 | tee /dev/stderr | sed 's/.*-> //')
for m in vggt mast3r monst3r cut3r gdino_sam2 depth; do
  echo "=== $m"
  python $ROOT/tests/smoke_test.py $m "$CLIP" 8 2>&1 \
    | grep -v -i "warn\|^\s*$\|Loading weights\|Redirects\|autocast\|it/s\]\|instantiating\|keys matched\|adding\|found\|inference with" | tail -3
done
