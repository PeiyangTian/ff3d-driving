"""Empty-GT clips add no R1 rows; the accepted AP arrays are left untouched."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from front_reference import indices_for_clip


def test_empty_clip():
    result = indices_for_clip({}, "scene-0012_CAM_FRONT_002")
    assert result.shape == (0,)
    assert result.dtype.kind in "iu"


def test_existing_clip_rows_are_preserved():
    values = np.asarray([2, 5], dtype=int)
    assert indices_for_clip({"frame": values}, "frame") is values


if __name__ == "__main__":
    test_empty_clip()
    test_existing_clip_rows_are_preserved()
    print("2 Q empty-clip regression checks passed")
