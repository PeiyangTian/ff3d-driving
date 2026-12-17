"""Apply a frozen S2 official-train range correction to KITTI, without fitting on KITTI.

Usage: FF3D_OUTPUT_SET=kitti .venv/bin/python eval/transfer_kitti.py --params RUNS/s2/params/depth_traincal.json
Snapshots the exact parameter bytes by SHA256, verifies train-scene provenance and complete caches, then
runs depth_kitti.py. Outputs are versioned by parameter hash; reruns skip a completed identical transfer.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "datasets")]
from nuscenes_io import OUT, load_clips  # noqa: E402

MODELS = ("vggt", "cut3r", "mast3r", "monst3r", "dav2_metric", "pi3", "unidepth_v2", "mapanything")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--params", type=Path, required=True)
    ap.add_argument("--record-dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path(OUT) / "eval" / "depth_kitti_transfer")
    args = ap.parse_args()
    from nuscenes.utils.splits import create_splits_scenes
    from depth_calib import correct

    payload = args.params.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    params = json.loads(payload)
    allowed = set(create_splits_scenes()["train"])
    clips = load_clips()
    models, provenance = [], {}
    for model in MODELS:
        curve = params.get(model)
        if not isinstance(curve, dict) or "kind" not in curve:
            continue
        assert curve["split"] == "train", f"{model}: requires official train fit, found {curve.get('split')}"
        source = Path(curve["source"])
        with np.load(source) as sample:
            keep = np.isin(sample["scene"], list(allowed)) & (sample["lidar"] > 0) & (sample["pred"] > 0)
            scenes = sorted(set(sample["scene"][keep].tolist()))
            assert len(scenes) == curve["n_scenes"] and int(keep.sum()) == curve["n_points"]
            assert len(set(sample["clip"][keep])) == curve["n_clips"]
        probe = correct(np.geomspace(0.1, 200, 1000), curve)
        assert np.isfinite(probe).all() and (probe > 0).all() and (np.diff(probe) >= 0).all()
        assert all((Path(OUT) / "recon" / model / f"{c['clip_id']}.npz").is_file() for c in clips), model
        provenance[model] = dict(scenes=scenes, n_scenes=len(scenes), n_points=curve["n_points"],
                                 n_clips=curve["n_clips"], fit_commit=curve["commit"], kind=curve["kind"])
        models.append(model)
    assert models, "no train-fitted curve for a completed KITTI model"
    args.record_dir.mkdir(parents=True, exist_ok=True)
    frozen = args.record_dir / f"depth_traincal_{digest}.json"
    if not frozen.exists():
        frozen.write_bytes(payload)
    assert hashlib.sha256(frozen.read_bytes()).hexdigest() == digest
    out = args.out / digest
    out.mkdir(parents=True, exist_ok=True)
    if (out / "COMPLETE.json").exists():
        print("already complete", out)
        return
    # The correction is learned in metric depth; native arbitrary-unit rows are retained only as diagnostics.
    command = [sys.executable, str(Path(__file__).with_name("depth_kitti.py")), *models,
               "--fits", "static", "native", "ground_plane", "ego_motion", "--depth-params", str(frozen), "--out", str(out)]
    subprocess.run(command, check=True)
    record = dict(source=str(args.params), frozen=str(frozen), sha256=digest, models=models,
                  n_kitti_clips=len(clips), provenance=provenance, output=str(out), command=command)
    (out / "COMPLETE.json").write_text(json.dumps(record, indent=2))
    print("transfer complete", out, flush=True)


if __name__ == "__main__":
    # Keep the same import path as depth_kitti.py for the already-tested frozen correction function.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "geometry"))
    main()
