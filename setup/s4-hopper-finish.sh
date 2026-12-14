#!/usr/bin/env bash
# Finish the private candidate only after both prebuilt CUDA ops have passed.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
RUN=$P/runs/s4
ENV=$P/envs/mmdet3d-hopper
REPO=$P/root/repos/mmdetection3d-s4-hopper
cd "$P/wt/s4"
for (( i=0; i<240; i++ )); do
    test ! -f "$RUN/hopper-ops-ready" || break
    sleep 10
done
test -f "$RUN/hopper-ops-ready"
test -f "$REPO/setup.py" || cp -a "$P/root/repos/mmdetection3d-s4" "$REPO"
"$ENV/bin/python" setup/s4-relax-mmcv.py --mmdet-init "$ENV/lib/python3.10/site-packages/mmdet/__init__.py" --mmdet3d-init "$REPO/mmdet3d/__init__.py" --record "$RUN/patches"
$UV pip install --python "$ENV/bin/python" wheel
$UV pip install --python "$ENV/bin/python" --no-build-isolation -e "$REPO"
$UV pip freeze --python "$ENV/bin/python" > "$RUN/hopper-env-freeze-final.txt"
"$ENV/bin/python" -c 'import torch,mmcv,mmdet,mmdet3d; print(torch.__version__,mmcv.__version__,mmdet.__version__,mmdet3d.__version__)'
# The original watcher has no GPU work and is waiting on S4's gate.
if [ -f "$RUN/watch.pid" ]; then
    WATCH_PID=$(cat "$RUN/watch.pid")
    if [ -r "/proc/$WATCH_PID/cmdline" ] && tr '\0' ' ' < "/proc/$WATCH_PID/cmdline" | grep -Fq "$P/wt/s4/setup/s4-watch.py"; then
        kill "$WATCH_PID"
    fi
fi
test "$(readlink "$P/wt/s4/.venv")" = "$P/envs/mmdet3d" || test "$(readlink "$P/wt/s4/.venv")" = "$ENV"
ln -sfn "$ENV" "$P/wt/s4/.venv"
S4_MMD3D_REPO=$REPO bash setup/s4-gate.sh
nohup "$ENV/bin/python" setup/s4-watch.py --project "$P" --repo "$REPO" > "$RUN/watch-hopper.log" 2>&1 < /dev/null &
echo $! > "$RUN/watch-hopper.pid"
