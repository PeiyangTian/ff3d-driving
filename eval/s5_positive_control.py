"""Push camera-frame GT centres through lifting's conversion and oracle scoring.

Usage: python eval/s5_positive_control.py
Writes only the new s5_gt_center_control/native output; this is a pipeline control,
not a reconstruction result. Shared localization.py scores it without special cases.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datasets"))
from gt_filter import scored
from localization import context, evaluate
from nuscenes_io import OUT, cam_to_ego, frame, ground_truth, load_clips


def main():
    clips = load_clips()
    model = "s5_gt_center_control"
    folder = Path(OUT) / "lifted" / "oracle_gt" / model / "native"
    folder.mkdir(parents=True, exist_ok=True)
    for clip in clips:
        path = folder / f"{clip['clip_id']}.json"
        if path.exists():
            continue
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        objects = []
        for g in scored(ground_truth(f["token"])):
            center = cam_to_ego(f, g["center_cam"]).tolist()
            objects.append({"label": g["label"], "score": 1., "center": center, "center_prior": center,
                            "gt_ann_token": g["ann_token"]})
        path.write_text(json.dumps({"clip_id": clip["clip_id"], "model": model, "scale_method": "native",
                                    "scale": 1., "objects": objects}))
    ctx = {c["clip_id"]: context(c) for c in clips}
    rows, _ = evaluate(f"{model}/native", "center", "oracle_gt", clips, ctx)
    errors = np.array([r["err"] for r in rows])
    assert len(errors) and np.isfinite(errors).all() and errors.max() < 1e-8
    assert all(r["hit@0.5"] for r in rows)
    result = {"control_only": True, "n_clips": len(clips), "n_objects": len(rows),
              "max_bev_error_m": float(errors.max()), "median_bev_error_m": float(np.median(errors)),
              "recall_at_0.5m": 1.}
    (folder / "control_summary.json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
