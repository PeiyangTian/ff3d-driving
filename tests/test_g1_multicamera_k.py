"""Synthetic unit checks for K cache reuse/grouping. No models or real data."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
import g1_multicamera_k as k


def test_reuse_requires_exact_gt_set_and_reorders():
    data = {name: np.array([10., 20.]) for name in k.FIELDS}
    data["ann"] = np.array(["a", "b"])
    data["image"] = np.array(["old", "old"])
    item = {"id": "new", "gts": [{"ann": "b"}, {"ann": "a"}]}
    result = k.reuse_rows(data, np.array([0, 1]), item)
    assert list(result["ann"]) == ["b", "a"] and list(result["image"]) == ["new", "new"]
    np.testing.assert_array_equal(result["X"], [20., 10.])
    assert list(data["image"]) == ["old", "old"]
    assert k.reuse_rows(data, np.array([0, 1]), {"id": "x", "gts": [{"ann": "a"}]}) is None
    assert k.reuse_rows(data, None, item) is None


def test_scene_folds_preserve_groups_and_do_not_depend_on_input_order():
    scenes = [f"s{i}" for i in range(20)]
    a, b = k.fold_map(scenes), k.fold_map(list(reversed(scenes)))
    assert a == b and set(a.values()) == set(range(5))
    observations = np.repeat(scenes, 3)
    assigned = np.array([a[str(s)] for s in observations])
    for scene in scenes:
        assert len(set(assigned[observations == scene])) == 1


def test_missing_inputs_stay_out_of_fit_only():
    data = {"anchor": np.array([[1., 0, 10.], [np.nan, 0, 10.], [1., 0, 10.]]),
            "target": np.array([[0., 0], [0., 0], [np.nan, 0]]),
            "label": np.array(["car", "car", "pedestrian"])}
    assert list(k.valid_fit(data)) == [True, False, False]
    assert len(data["anchor"]) == 3
    assert k.class_counts(data) == dict(car=2, pedestrian=1, fit_car=1, fit_pedestrian=0)


if __name__ == "__main__":
    test_reuse_requires_exact_gt_set_and_reorders()
    test_scene_folds_preserve_groups_and_do_not_depend_on_input_order()
    test_missing_inputs_stay_out_of_fit_only()
    print("K synthetic units passed; not scientific results")
