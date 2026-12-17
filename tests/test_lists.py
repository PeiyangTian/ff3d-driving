"""Synthetic protocol checks: traincal cannot select val scenes and causal clips cannot use future frames.

Usage: python tests/test_lists.py
"""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
from make_clips import available, make_clips, select_traincal  # noqa: E402
from nuscenes_io import scene_conditions  # noqa: E402


def test_conditions_match_weather_words_and_include_after_rain():
    assert scene_conditions("Train crossing, overcast afternoon") == dict(night=False, rain=False, condition="day_clear")
    assert scene_conditions("NIGHT, after rain") == dict(night=True, rain=True, condition="night")
    assert scene_conditions("Rainy street") == dict(night=False, rain=True, condition="rain")
    assert scene_conditions("Raining at nighttime") == dict(night=True, rain=True, condition="night")


def test_traincal_is_fixed_disjoint_and_stratified():
    rows = []
    for split, count in (("train", 400), ("val", 150)):
        for i in range(count):
            rows.append(dict(scene=f"{split}-{i:04d}", split=split, location=("boston", "singapore")[i % 2],
                             night=i % 5 == 0, rain=i % 7 == 0))
    selected = select_traincal(rows)
    assert selected == select_traincal(rows) and len(selected) == 150 and len(set(selected)) == 150
    assert all(s.startswith("train-") for s in selected)
    group = lambda r: (r["location"], r["night"], r["rain"])  # noqa: E731
    assert Counter(group(r) for r in rows if r["scene"] in selected) == Counter(
        group(r) for r in rows if r["split"] == "val")


class FakeNuScenes:
    scene = [dict(name="test", first_sample_token="sample-0")]

    def get(self, table, token):
        i = int(token.split("-")[-1])
        if table == "sample":
            return dict(data=dict(CAM_FRONT=f"camera-{i * 6}", LIDAR_TOP=f"lidar-{i * 6}"),
                        next=f"sample-{i + 1}" if i < 4 else "")
        if table == "sample_data":
            return dict(prev=f"camera-{i - 1}" if i else "", sample_token=f"sample-{i // 6}")
        raise ValueError(table)

    def get_sample_data_path(self, token):
        return __file__ if token.startswith("camera-") else __file__ + ".missing"


def test_clips_are_causal_strided_and_need_lidar():
    n = FakeNuScenes()
    clips = make_clips(n, {"test"}, frames=3, every=2, stride=3)
    assert [c["clip_id"] for c in clips] == ["test_CAM_FRONT_002", "test_CAM_FRONT_004"]
    assert clips[0]["sample_data_tokens"] == ["camera-6", "camera-9", "camera-12"]
    assert clips[0]["ref_index"] == 2
    assert not available(n, clips[0])  # all images exist, but keyframe LiDAR is missing


if __name__ == "__main__":
    for name, test in sorted(list(globals().items())):
        if name.startswith("test_") and callable(test):
            test()
            print("ok", name)
