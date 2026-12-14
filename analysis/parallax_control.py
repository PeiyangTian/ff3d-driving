"""Positive control of the E8 wrappers (stream S12): the standard input through geometry/recon_frames.py must give
the cache of the standard wrapper.

Compares outputs/<set>/recon/<a>/<clip_id>.npz with recon/<b>/ over clips_common.json: largest absolute and relative
depth difference, largest pose-translation difference (model units) and whether the shapes agree.
Writes outputs/<set>/s12/report/control_<a>_vs_<b>.json.
Usage: python analysis/parallax_control.py <a> <b>     e.g. vggt_n8 vggt"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, load_clips

if __name__ == "__main__":
    a, b = sys.argv[1:3]
    rows, missing = [], []
    for clip in load_clips(f"{OUT}/s12/clips_common.json"):
        pa, pb = (f"{OUT}/recon/{m}/{clip['clip_id']}.npz" for m in (a, b))
        if not (os.path.exists(pa) and os.path.exists(pb)):
            missing.append(clip["clip_id"])
            continue
        with np.load(pa) as ra, np.load(pb) as rb:
            da, db = ra["depth"], rb["depth"]
            row = {"clip": clip["clip_id"], "shape_equal": da.shape == db.shape}
            if row["shape_equal"]:
                diff = np.abs(da - db)
                row.update(max_abs=float(diff.max()), max_rel=float((diff / np.abs(db).clip(1e-6)).max()),
                           median_depth=float(np.median(db)))
                if "cam_to_world" in ra.files and "cam_to_world" in rb.files:
                    ta, tb = ra["cam_to_world"], rb["cam_to_world"]
                    both = np.isfinite(ta).all((1, 2)) & np.isfinite(tb).all((1, 2))
                    row["max_pose_abs"] = float(np.abs(ta[both] - tb[both]).max()) if both.any() else None
            rows.append(row)
    summary = {"a": a, "b": b, "clips": len(rows), "missing": missing, "all_shapes_equal": all(r["shape_equal"] for r in rows),
                   "max_abs": max((r.get("max_abs", np.inf) for r in rows), default=None),
                   "max_rel": max((r.get("max_rel", np.inf) for r in rows), default=None),
                   "max_pose_abs": max((r["max_pose_abs"] for r in rows if r.get("max_pose_abs") is not None), default=None),
                   "median_depth": float(np.median([r["median_depth"] for r in rows if "median_depth" in r])) if rows else None,
                   "rows": rows}
    os.makedirs(f"{OUT}/s12/report", exist_ok=True)
    with open(f"{OUT}/s12/report/control_{a}_vs_{b}.json", "w") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=1))
