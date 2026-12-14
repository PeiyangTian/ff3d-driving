"""Positive and negative controls for S7 scene intervals and same-object pairing; synthetic only."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "eval"), str(ROOT / "training")]
from scene_stats import pair_stats, row_stats  # noqa: E402


def rows(error, hit):
    return [dict(scene=s, clip=str(i), ann_token=str(i), err=error,
                 **{f"hit@{t}": hit for t in ("0.5", "1", "2", "4")})
            for i, s in enumerate(("one", "one", "two"))]


def test_perfect_control_and_empty_scene():
    stat = row_stats(rows(0, 1), ["one", "two", "empty"])
    assert stat["n"] == 3 and stat["n_scene_clusters"] == 3 and stat["n_scenes_with_objects"] == 2
    assert stat["hit@2"]["value"] == 1 and stat["hit@2"]["ci"] == [1, 1]
    assert stat["err"]["value"] == 0 and stat["err"]["ci"] == [0, 0]


def test_pairing_identical_outputs_and_known_improvement():
    a = rows(0.2, 1)
    same = pair_stats(a, a, ["one", "two", "empty"])
    assert same["hit@2"]["ci"] == [0, 0] and same["err"]["ci"] == [0, 0]
    different = pair_stats(a, rows(2.2, 0), ["one", "two", "empty"])
    assert different["hit@2"]["value"] == 1 and different["hit@2"]["ci"] == [1, 1]
    assert np.allclose(different["err"]["ci"], [-2, -2])
    b = rows(2.2, 0)
    b[0]["ann_token"] = "wrong-object"
    try:
        pair_stats(a, b, ["one", "two"])
    except AssertionError:
        pass
    else:
        raise AssertionError("unpaired objects were accepted")


if __name__ == "__main__":
    test_perfect_control_and_empty_scene()
    test_pairing_identical_outputs_and_known_improvement()
    print("2 synthetic S7 reporting controls passed")
