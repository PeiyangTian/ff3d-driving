#!/usr/bin/env bash
# Server: source repro/env.sh and activate the pre-G0 ff3d environment first.
# No conda activation or package installation; laptop download path is untested after this port.
set -euo pipefail
CODE="$(cd "$(dirname "$0")/.." && pwd)"
export FF3D_ROOT="${FF3D_ROOT:-$CODE}"
python "$CODE/setup/fetch_weights.py" --manifest "${FF3D_WEIGHT_MANIFEST:-$FF3D_ROOT/weights/manifest.json}"
