#!/usr/bin/env bash
# Download the checkpoints of the seven models listed in setup/fetch_weights.py to $FF3D_ROOT/weights
# (default: weights/ in this checkout). Activate the ff3d environment first. Every file is checked against
# its pinned hash; interrupted downloads resume. weights/manifest.json is written by the script.
# Linux and macOS only (WSL on Windows).
set -euo pipefail
CODE="$(cd "$(dirname "$0")/.." && pwd)"
export FF3D_ROOT="${FF3D_ROOT:-$CODE}"
python "$CODE/setup/fetch_weights.py" --manifest "${FF3D_WEIGHT_MANIFEST:-$FF3D_ROOT/weights/manifest.json}"
