"""S8 scene bootstrap equivalence, missing-key histories and online causality. Synthetic only."""
import sys
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "eval"), str(CODE / "geometry")]
from metrics import cluster_bootstrap  # noqa: E402
from track_fusion import center_keys, fit_sigma, fuse, key_tracks  # noqa: E402
from track_stats import bootstrap_values, interval, scene_draws  # noqa: E402
from s8_batches import audit_split, calibratable_keys, freeze_inputs, inputs, selected  # noqa: E402
from track_maps import evaluation_map, s3_map  # noqa: E402
from head_oof import audit as audit_oof, decode as decode_head  # noqa: E402
import tracks as track_evaluation  # noqa: E402


def test_bootstrap_matches_materialised_scene_resampling():
    groups = [np.array([1., 2., 9.]), np.array([]), np.array([4., 6.]), np.array([np.inf])]
    values = np.concatenate(groups)
    scenes = np.concatenate([np.full(len(g), i) for i, g in enumerate(groups)])
    draws = scene_draws(len(groups), 400)

    def finite_median(x):
        x = x[np.isfinite(x)]
        return np.median(x) if len(x) else np.nan

    actual = interval(bootstrap_values(values, scenes, draws, median=True))
    assert np.allclose(actual, cluster_bootstrap(groups, finite_median, 400))
    hits = [g < 3 for g in groups]
    actual = interval(bootstrap_values(np.concatenate(hits), scenes, draws))
    assert np.allclose(actual, cluster_bootstrap(hits, lambda x: np.mean(x) if len(x) else np.nan, 400))
    # Paired differences must share draws, even with empty scenes and different error orderings.
    other = [g * 2 + (i % 2) for i, g in enumerate(groups)]
    a = bootstrap_values(values, scenes, draws, median=True)
    b = bootstrap_values(np.concatenate(other), scenes, draws, median=True)
    expected = cluster_bootstrap(list(zip(groups, other)), lambda x, y: finite_median(x) - finite_median(y), 400)
    assert np.allclose(interval(a - b), expected)


def test_missing_key_does_not_invent_history_or_remove_other_keys():
    objects = [dict(g={"center_prior": [1, 2, 3]}), dict(g={"center_prior": [2, 3, 4], "center_head": [3, 4, 5]})]
    selected = key_tracks({"track": objects}, "center_head")
    assert selected == {"track": objects[1:]}
    assert len(key_tracks({"track": objects}, "center_prior")["track"]) == 2
    assert center_keys(dict(center_prior=[1, 2, 3], center_head=[1, np.nan, 2])) == ["center_prior"]


def test_evaluator_assigns_zero_history_when_the_requested_key_is_missing():
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory) / "lifted/oracle_gt/vggt/lidar+kf"
        folder.mkdir(parents=True)
        (folder / "a.json").write_text(json.dumps(dict(objects=[
            dict(track_id=1, gt_ann_token="missing", center_prior=[1, 2, 3], n_obs=5, track_len=8),
            dict(track_id=2, gt_ann_token="present", center_head=[1, 2, 3],
                 fusion_by_key=dict(center_head=dict(n_obs=2, track_len=3, fused=True)))])))
        old = track_evaluation.OUT
        track_evaluation.OUT = directory
        try:
            rows = track_evaluation.attach([dict(clip="a", ann_token=t) for t in ("missing", "present")],
                                           "oracle_gt", "vggt/lidar+kf", [dict(clip_id="a")], key="center_head")
            assert [(r["n_obs"], r["track_len"]) for r in rows] == [(0, 0), (2, 3)]
        finally:
            track_evaluation.OUT = old


def test_paired_error_does_not_improve_by_dropping_a_hard_detection():
    base = [dict(clip="a", ann_token="x", scene="a", err=1.),
            dict(clip="b", ann_token="y", scene="b", err=10.)]
    fused = [dict(base[0], err=1.5), dict(base[1], err=np.inf)]
    value, ci = track_evaluation.boot(fused, "err", track_evaluation.finite_median,
                                      SimpleNamespace(boot=400, seed=0), ["a", "b"], base)
    assert value == .5 and ci == (.5, .5)


def test_debias_global_bev_uses_dataset_pose_tier():
    tier = track_evaluation.method_tier
    assert tier("vggt/mono_depth_focal", "single") == "LiDAR-free"
    for method in ("debias", "kf", "kfs", "lastk", "median"):
        assert tier("vggt/mono_depth_focal", method) == "odometry upper bound"
        assert tier("vggt/lidar", method) == "LiDAR"


def test_class_specific_estimators_are_not_discarded():
    counts = dict(center_prior=dict(car=100, pedestrian=100), center_extent=dict(car=25, pedestrian=0),
                  center_q=dict(car=0, pedestrian=25), too_small=dict(car=24, pedestrian=24))
    assert calibratable_keys(counts) == ["center_prior", "center_extent", "center_q"]


def test_small_noise_fit_does_not_call_nnls_with_no_bins():
    r = np.arange(20.) + 1
    a, b = fit_sigma(r, np.ones(20))
    assert a == 1.4826 and b == 0.


def test_cohort_selection_requires_completed_members_and_hashes_input_changes():
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        folder = root / "lifted/oracle_gt/vggt/lidar"
        folder.mkdir(parents=True)
        clips = [dict(clip_id="a"), dict(clip_id="b")]
        record = dict(objects=[dict(label="car", center_prior=[1, 2, 3]),
                               dict(label="pedestrian", center_head=[4, 5, 6])])
        (folder / "a.json").write_text(json.dumps(record))
        (folder / "b.json.tmp").write_text(json.dumps(record))
        assert selected(clips, root, "vggt/lidar") == clips[:1]
        old, counts = inputs(root, "vggt/lidar", clips[:1], ["center_prior", "center_head"])
        assert counts == dict(center_prior=dict(car=1, pedestrian=0), center_head=dict(car=0, pedestrian=1))
        frozen = freeze_inputs(root, root / "private", "vggt/lidar", clips[:1], "oracle_gt", old)
        original = (frozen / "lifted/oracle_gt/vggt/lidar/a.json").read_bytes()
        record["objects"][0]["center_prior"][0] = 2
        (folder / "a.json").write_text(json.dumps(record))
        new, _ = inputs(root, "vggt/lidar", clips[:1], ["center_prior"])
        assert new != old
        assert (frozen / "lifted/oracle_gt/vggt/lidar/a.json").read_bytes() == original
        try:
            freeze_inputs(root, frozen, "vggt/lidar", clips[:1], "oracle_gt", old)
        except AssertionError:
            pass
        else:
            raise AssertionError("an upstream refresh overwrote a frozen measurement")


def test_traincal_guard_rejects_official_val_and_modified_canonical_clips():
    from nuscenes.utils.splits import create_splits_scenes
    splits = create_splits_scenes()
    clip = dict(clip_id="a", scene=splits["train"][0], camera="CAM_FRONT", ref_index=7,
                sample_data_tokens=[str(i) for i in range(8)])
    audit_split([clip], "train", [clip])
    for bad in (dict(clip, scene=splits["val"][0]), dict(clip, ref_index=6)):
        try:
            audit_split([bad], "train", [clip])
        except AssertionError:
            pass
        else:
            raise AssertionError("split/protocol leakage was not rejected")


def test_s3_adapter_preserves_local_ids_and_reference_timestamps():
    clips = [dict(clip_id="a", scene="scene-a"), dict(clip_id="b", scene="scene-b")]
    records = [dict(scene=c["scene"], mask_source="detector", config=dict(fit_clips_sha256="train-only"),
                    mappings=[dict(clip_id=c["clip_id"], track_index=7, scene_track_id=0, timestamp=i)])
               for i, c in enumerate(clips)]
    mapping, source = s3_map(records, clips, dict(a=0, b=1))
    assert source == "detector" and mapping == {"a": {"7": "scene-a:0"}, "b": {"7": "scene-b:0"}}
    try:
        s3_map(records, clips, dict(a=9, b=1))
    except AssertionError:
        pass
    else:
        raise AssertionError("camera timestamp mismatch accepted")


def test_evaluation_strata_use_2d_boxes_and_scores_without_3d_errors():
    gt = [dict(ann_token="car", label="car", box2d=[0, 0, 10, 10]),
          dict(ann_token="ped", label="pedestrian", box2d=[20, 0, 30, 10])]
    mapping = evaluation_map([[0, 0, 10, 10], [0, 0, 10, 10], [20, 0, 30, 10]],
                             ["car", "car", "pedestrian"], [.2, .9, .8], [3, 7, 8], gt)
    assert mapping == {"car": 7, "ped": 8}


def test_head_oof_decoding_and_scene_fold_leakage_guard():
    anchor = np.array([[3., 1., 4.], [0., 2., 10.]])
    targets = np.array([[np.log(2.), 0.], [0., np.pi / 2]])
    truth = np.array([[6., 1., 8.], [10., 2., 0.]])
    assert np.allclose(decode_head(anchor, targets), truth)
    scenes = ["a", "b"]
    order = np.random.default_rng(543).permutation(scenes)
    folds = {s: i for i, s in enumerate(order)}
    data = dict(scene=np.array(scenes), fold=np.array([folds[s] for s in scenes]), anchor=anchor,
                center_head=targets, target=targets, true_xz=truth[:, [0, 2]], clip=np.array(["c", "d"]),
                ann_token=np.array(["ann-a", "ann-b"]))
    meta = dict(split="train", scenes=scenes, n_objects=2, folds=2, seed=543)
    assert audit_oof(data, meta, scenes) < 1e-10
    try:
        audit_oof(data, meta, ["a"])
    except AssertionError:
        pass
    else:
        raise AssertionError("OOF calibration accepted a scene outside official train")


def test_causal_methods_are_invariant_to_future_measurements():
    t = np.arange(9.)
    sensor = np.column_stack([4 * t, np.zeros(len(t))])
    z = sensor + (np.array([70., 8.]) - sensor) * np.random.default_rng(543).uniform(.7, 1.3, (len(t), 1))
    p = dict(k=3, v_static=1., radial={"*":[.3,.1]}, lateral=[.1,.01], q=.1, gate=9., v0=5.,
             bias=dict(b0={"*":-.1}, sb0=.15, radial={"*":[.3,.08]}, q=.1, qb=.001, gate=9.))
    for method in ("kf", "debias", "kfb", "lastk", "median"):
        full = fuse(method, t, z, sensor, p, [None] * len(t))
        for n in range(1, len(t)):
            assert np.allclose(full[:n], fuse(method, t[:n], z[:n], sensor[:n], p, [None] * n))


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
