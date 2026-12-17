#!/usr/bin/env bash
set -euo pipefail
CODE="$(git rev-parse --show-toplevel)"
"${FF3D_PYTHON:-python3}" "$CODE/scripts/package_submission.py" "$@"
