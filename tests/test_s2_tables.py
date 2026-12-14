"""Positive control for S2's oracle evaluator and parity with the existing localization path."""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / d) for d in ("eval", "datasets", "geometry")]
import localization  # noqa: E402
import s2_tables  # noqa: E402


def test_gt_centres_and_missing_keys_match_existing_evaluator():
    clips = [dict(clip_id="synthetic", scene="scene-synthetic")]
    gt = [dict(ann_token=str(i), label=label, center=center, range=float(np.linalg.norm(center[:2])),
               visibility=4, speed=0.0) for i, (label, center) in enumerate([
                   ("car", [10.0, 2.0, 0.0]), ("pedestrian", [5.0, -1.0, 0.0])])]
    ctx = {"synthetic": dict(scored=gt, ignore=[], camera_xy=np.array([1.0, 0.0]), ego_speed=2.0,
                             dynamic_share=0.0, night=False, rain=False, condition="day_clear", location="synthetic")}
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary) / "lifted/oracle_gt/control/native"
        folder.mkdir(parents=True)
        objects = [dict(gt_ann_token=g["ann_token"], label=g["label"], center=g["center"], score=1.0) for g in gt]
        (folder / "synthetic.json").write_text(json.dumps(dict(scale=1.0, objects=objects)))
        old_a, old_b = s2_tables.OUT, localization.OUT
        try:
            s2_tables.OUT = localization.OUT = temporary
            actual = s2_tables.rows_for("control/native", ["center", "absent"], clips, ctx)
            for key in ("center", "absent"):
                existing = localization.evaluate("control/native", key, "oracle_gt", clips, ctx)[0]
                for a, b in zip(actual[key], existing):
                    for field in a:
                        assert a[field] == b[field] or (isinstance(a[field], float) and np.isnan(a[field]) and np.isnan(b[field]))
            assert all(r["err"] == r["radial"] == r["lateral"] == 0 for r in actual["center"])
            assert all(r["hit@0.5"] for r in actual["center"])
            assert not any(r["hit@4"] for r in actual["absent"])
        finally:
            s2_tables.OUT, localization.OUT = old_a, old_b


if __name__ == "__main__":
    test_gt_centres_and_missing_keys_match_existing_evaluator()
    print("GT-centre positive control and existing-evaluator parity passed (synthetic)")
