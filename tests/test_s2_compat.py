"""Synthetic controls for legacy train-only parameter exports; no dataset, reconstruction or GPU."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
from s2_compat import export_full_output_aliases, export_parameters, load_bundle  # noqa: E402


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value))


def fixture(project, model, tag, offset=1, full=False, scene="train-a"):
    folder = project / "runs/s2/generations" / tag
    clips = [dict(clip_id="synthetic-clip", scene=scene)]
    save(folder / "generation.json", dict(model=model, full=dict(traincal=full, val=full)))
    for kind in ("traincal", "val"):
        save(folder / f"cohorts/{kind}.json", clips)
    center = dict(name="center_traincal", split="train", n_clips=1, dims=dict(car=[4, 2, 1.7]),
                  offsets=dict(car=dict(center_prior_fit=offset)), extent_fallback={},
                  depth_quantile={model: dict(car=dict(q=.4, core=.5))}, depth_quantile_fit={})
    save(folder / "params/center_traincal.json", center)
    save(folder / "params/depth_traincal.json", {model: dict(split="train", kind="none")})
    save(folder / "params/scale_fusion_traincal.json", {model: dict(constant=dict(split="train", scale=3))})
    save(folder / "params/best_centers.json", {model: dict(split="official train", clips=clips, keys=dict(car="center_core"))})
    (folder / "best_free_traincal.txt").write_text(model + " mono_depth_focal\n")
    (folder / "done_choose").write_text(tag)
    return folder


def test_partial_exports_are_train_only_and_pin_immutable_snapshots():
    with tempfile.TemporaryDirectory() as temp:
        project = Path(temp)
        run = project / "runs/s2"
        assert export_parameters(project, models=("vggt", "cut3r"), official_train={"train-a"}) is None
        fixture(project, "vggt", "01")
        save(run / "params/center_mini.json", dict(smoke="preserve"))
        first = export_parameters(project, models=("vggt", "cut3r"), official_train={"train-a"})
        old, old_files = load_bundle(run)
        fixture(project, "cut3r", "02", offset=2)
        second = export_parameters(project, models=("vggt", "cut3r"), official_train={"train-a"})
        current, files = load_bundle(run)
        assert first["id"] != second["id"] and not current["full_train"]
        center = json.loads(files["center_traincal.json"])
        assert center["offsets"]["car"]["center_prior_fit"] == 1  # documented shared anchor, not a silent last-writer base
        assert set(center["depth_quantile"]) == {"vggt", "cut3r"}
        assert set(center["s2_component_provenance"]) == {"vggt", "cut3r"}
        assert json.loads((run / "state/traincal_cut3r").read_text())["official_train_only"]
        assert json.loads((run / "params/center_mini.json").read_text()) == dict(smoke="preserve")
        old_folder = run / "parameter_exports" / old["id"]
        assert all((old_folder / name).read_bytes() == value for name, value in old_files.items())
        assert export_parameters(project, models=("vggt", "cut3r"), official_train={"train-a"})["id"] == current["id"]


def test_validation_calibration_is_rejected_before_publication():
    with tempfile.TemporaryDirectory() as temp:
        project = Path(temp)
        fixture(project, "vggt", "01", scene="val-a")
        try:
            export_parameters(project, official_train={"train-a"})
        except AssertionError:
            pass
        else:
            raise AssertionError("accepted a validation-scene fit")
        assert not (project / "runs/s2/compatibility.json").exists()


def test_full_exports_and_aliases_preserve_prototypes():
    with tempfile.TemporaryDirectory() as temp:
        project = Path(temp)
        fixture(project, "vggt", "01")
        published = {}
        for index, model in enumerate(("vggt", "cut3r")):
            tag = f"1{index}"
            folder = fixture(project, model, tag, offset=3, full=True)
            published[model] = dict(tag=tag, generation=str(folder), full=dict(traincal=True, val=True))
            for kind in ("traincal", "val"):
                base = project / f"root/outputs/{kind}"
                for name in ("masks", "recon", "cache"):
                    (base / name).mkdir(parents=True, exist_ok=True)
                for name in (model, "lidar_oracle"):
                    (project / f"root/outputs/s2_{kind}_{tag}/lifted/oracle_gt/{name}").mkdir(parents=True)
        result = export_parameters(project, models=("vggt", "cut3r"), official_train={"train-a"})
        assert result["full_train"] and result["anchor"]["folder"].endswith("10")
        prototype = project / "root/outputs/s2_traincal/lifted/oracle_gt/vggt"
        prototype.mkdir(parents=True)
        (prototype / "preserve.txt").write_text("historical smoke")
        saved = export_full_output_aliases(project, published, models=("vggt", "cut3r"))
        assert len(saved) == 1 and (Path(saved[0]) / "preserve.txt").read_text() == "historical smoke"
        assert prototype.is_symlink()
        assert export_full_output_aliases(project, published, models=("vggt", "cut3r")) == []


if __name__ == "__main__":
    test_partial_exports_are_train_only_and_pin_immutable_snapshots()
    test_validation_calibration_is_rejected_before_publication()
    test_full_exports_and_aliases_preserve_prototypes()
    print("3 compatibility export controls passed (synthetic)")
