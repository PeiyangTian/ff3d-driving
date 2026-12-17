"""Stock S12 lifting with unrequested L-shape work omitted, CPU only.

FF3D_S12_SELECTED_KEYS pins the reported estimator union. All retained estimates
come from the unchanged geometry.center.estimate; no L-shape result/diagnostic
is emitted. The frozen S2 choices must not contain center_lshape.
Arguments are analysis/parallax_lift.py's. Separate immutable output sets only.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'geometry'))
import center
from parallax_lift import main

KEYS = set(os.environ['FF3D_S12_SELECTED_KEYS'].split(','))
assert KEYS and 'center_lshape' not in KEYS
assert KEYS <= {'surface_q', 'surface_core', 'center_extent', 'center_core', 'center_q',
                'center_prior_fit', 'center_bbox_ray', 'surface_bbox'}
ORIGINAL = center.estimate


def estimate(*args, **kwargs):
    original_lshape = center.lshape_center
    try:
        center.lshape_center = lambda *a, **k: (None, None)
        estimates, diagnostics = ORIGINAL(*args, **kwargs)
    finally:
        center.lshape_center = original_lshape
    return ({k: v for k, v in estimates.items() if k in KEYS},
            {k: v for k, v in diagnostics.items() if not k.startswith('lshape_')})


if __name__ == '__main__':
    center.estimate = estimate
    main()
