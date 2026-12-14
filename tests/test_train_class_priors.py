"""Synthetic metadata control for train-only class priors, annotation weighting and wlh order."""
import contextlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "geometry"))
import fit_center  # noqa: E402
import train_class_priors as priors  # noqa: E402
from nuscenes.utils.splits import train, val  # noqa: E402


def test_train_only_annotation_weighted_lwh_and_archive_revision():
    dataset = SimpleNamespace(
        scene=[dict(token=s, name=s) for s in train + val[:1]],
        sample=[dict(token="car", scene_token=train[0]), dict(token="ped", scene_token=train[1]),
                dict(token="heldout", scene_token=val[0])],
        sample_annotation=[dict(sample_token="car", category_name="vehicle.car", size=[2, 4, 1.5]),
                           dict(sample_token="car", category_name="vehicle.car", size=[4, 6, 2.5]),
                           dict(sample_token="ped", category_name="human.pedestrian.adult", size=[.5, .7, 1.8]),
                           dict(sample_token="heldout", category_name="vehicle.car", size=[1000, 1000, 1000])])
    original = (priors.nusc, fit_center.nusc, priors.VERSION, sys.argv)
    with tempfile.TemporaryDirectory() as temp:
        try:
            priors.nusc = fit_center.nusc = lambda: dataset
            priors.VERSION = "v1.0-trainval"
            sys.argv = ["train_class_priors.py", "--out", temp, "--source-revision", "synthetic-archive"]
            with contextlib.redirect_stdout(io.StringIO()):
                priors.main()
            result = json.loads((Path(temp) / "results.json").read_text())
            assert result["provenance"]["code"] == "synthetic-archive"
            car, ped = (result["metrics"][label] for label in ("car", "pedestrian"))
            assert car["n_annotations"] == 2 and ped["n_annotations"] == 1
            assert [car["lwh"][k]["value"] for k in ("length", "width", "height")] == [5, 3, 2]
            assert ped["lwh"]["length"]["value"] == .7 and ped["lwh"]["width"]["value"] == .5
            assert car["n_scenes"] == ped["n_scenes"] == 1
        finally:
            priors.nusc, fit_center.nusc, priors.VERSION, sys.argv = original


if __name__ == "__main__":
    test_train_only_annotation_weighted_lwh_and_archive_revision()
    print("Train-only metadata, lwh order and archived revision control passed (synthetic)")
