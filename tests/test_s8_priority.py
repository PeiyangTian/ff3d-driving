"""Synthetic readiness/selection policy checks for the targeted E5 follow-up."""
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "eval"), str(CODE / "geometry")]
from s8_priority_followup import allowed_head, choose  # noqa: E402


def test_class_keys_and_scale_are_taken_from_traincal_choices():
    best = dict(vggt=dict(keys=dict(car="center_core", pedestrian="center_bbox_ray")))
    keys, scales, chosen = choose("vggt", best, dict(vggt="fused_weighted_can"))
    assert keys == ["center_prior", "center_core", "center_bbox_ray"]
    assert scales == ["lidar", "fused_weighted_can"]
    assert chosen == best["vggt"]["keys"]


def test_metric_units_and_requested_models_are_respected():
    best = {m: dict(keys=dict(car="center_core", pedestrian="center_core")) for m in ("pi3", "unidepth_v2")}
    assert choose("unidepth_v2", best, {})[1] == ["native", "lidar"]
    assert choose("pi3", best, dict(pi3="mono_depth.unidepth_v2"))[1] == ["lidar", "mono_depth.unidepth_v2"]
    assert allowed_head("unidepth_v2", "native", {})
    assert not allowed_head("pi3", "native", {})
    assert not allowed_head("cut3r", "lidar", {})
    assert not allowed_head("vggt", "ego_or_ground", {})
    assert allowed_head("vggt", "mono_depth.unidepth_v2", {})


def test_selected_surface_quantile_is_an_explicit_three_dimensional_measurement():
    from track_fusion import center_keys
    best = dict(vggt=dict(keys=dict(car="center_core", pedestrian="surface_q")))
    keys, _, _ = choose("vggt", best, dict(vggt="fused_weighted_can"))
    obj = dict(center_prior=[1., 2., 3.], surface_q=[4., 5., 6.], surface_z=6.)
    assert keys == ["center_prior", "center_core", "surface_q"]
    assert center_keys(obj) == ["center_prior"]
    assert center_keys(obj, keys) == ["center_prior", "surface_q"]


def test_official_train_label_does_not_admit_val_or_mini_fitting():
    from s8_batches import audit_parameter_splits
    audit_parameter_splits(dict(choice=dict(split="official train"), parameters=dict(split="train")))
    for bad in ("val", "mini_train", "mini_val"):
        try:
            audit_parameter_splits(dict(parameters=dict(split=bad)))
        except AssertionError:
            continue
        raise AssertionError("non-training parameter split was accepted")


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
