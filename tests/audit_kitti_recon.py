"""Read every expected KITTI cache before evaluation; never modify reconstruction outputs.

Usage: FF3D_OUTPUT_SET=kitti python tests/audit_kitti_recon.py pi3 pi3_n1 unidepth_v2 --out RUNS/audit
Writes an audit JSON and repair clip lists for missing/unreadable/inconsistent caches. Exit 1 if any fail.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / p) for p in ("datasets", "eval")]
import kitti_io  # noqa: E402
from depth_kitti import model_pixels  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--clips")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    clips = load_clips(args.clips)
    args.out.mkdir(parents=True, exist_ok=True)
    report = {}
    for run in args.runs:
        errors, repair, shapes, seconds, vram = {}, [], set(), [], []
        checked_K = 0
        for clip in clips:
            path = Path(OUT) / "recon" / run / f"{clip['clip_id']}.npz"
            try:
                with np.load(path) as cache:
                    rec = {k: cache[k] for k in cache.files}  # decompress every member, including CRC checks
                d = rec["depth"]
                assert d.ndim == 2 and np.isfinite(d).all() and (d > 0).any(), "invalid z-depth"
                f = kitti_io.frame(clip["sample_data_tokens"][clip["ref_index"]])
                model_pixels(run, d.shape, f["size"], np.array([[0, 0]]))
                shapes.add(tuple(d.shape))
                if "conf" in rec:
                    assert rec["conf"].shape == d.shape and np.isfinite(rec["conf"]).all(), "invalid confidence"
                if "metadata_json" in rec:
                    meta = json.loads(str(rec["metadata_json"]))
                    assert tuple(meta["original_wh"]) == f["size"], "wrong original grid"
                    assert meta["depth_type"] == "z", "not camera z-depth"
                    if run.startswith("pi3"):
                        n = int(run.split("_n")[1]) if "_n" in run else len(clip["sample_data_tokens"])
                        used = list(range(clip["ref_index"] - n + 1, clip["ref_index"] + 1))
                        assert meta["input_order"] == used, "wrong frame subset/order"
                        poses = rec["cam_to_world"]
                        assert poses.shape == (len(clip["sample_data_tokens"]), 4, 4)
                        assert np.isfinite(poses[used]).all(), "invalid used-frame pose"
                        unused = sorted(set(range(len(poses))) - set(used))
                        assert not unused or np.isnan(poses[unused]).all(), "unused poses must be NaN"
                    if run == "unidepth_v2":
                        assert np.allclose(meta["input_intrinsics"], f["K"], atol=1e-4, rtol=0), "wrong calibrated K"
                        assert d.shape == f["size"][::-1], "depth not on original grid"
                        assert meta["input_order"] == [clip["ref_index"]]
                        checked_K += 1
                    if run == "mapanything":
                        assert meta["regime"] == "images" and meta["supplied_poses"] is None, "not images-only"
                        assert meta["pixel_mapping_version"] == 2, "obsolete image mapping"
                if "seconds" in rec:
                    seconds.append(float(rec["seconds"]))
                if "vram_mb" in rec:
                    vram.append(float(rec["vram_mb"]))
            except Exception as exc:
                errors[clip["clip_id"]] = f"{type(exc).__name__}: {exc}"
                repair.append(clip)
        report[run] = dict(expected=len(clips), valid=len(clips) - len(errors), errors=errors,
                           shapes=sorted(shapes), calibrated_K_checked=checked_K,
                           forward_seconds_sum=sum(seconds), peak_allocated_mib=max(vram) if vram else None)
        (args.out / f"repair_{run}.json").write_text(json.dumps(repair, indent=1))
        print(run, json.dumps({k: v for k, v in report[run].items() if k != "errors"}), flush=True)
    (args.out / "audit.json").write_text(json.dumps(report, indent=2))
    raise SystemExit(int(any(r["errors"] for r in report.values())))


if __name__ == "__main__":
    main()
