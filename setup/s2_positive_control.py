"""Real-data GT-centre coordinate/evaluator control; never a reconstruction result.

Usage: FF3D_OUTPUT_SET=s2_positive_control .venv/bin/python setup/s2_positive_control.py
           --clips /immutable/published/val/clips.json --out /runs/s2/positive_control
Converts GT camera-frame centres back to reference-camera-timestamp ego, then runs S2's evaluator.
Writes only a new S2 output set and the requested control record. No fitting or selection.
"""
import argparse
import hashlib
import importlib.metadata
import os
import subprocess
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / d) for d in ("datasets", "eval", "geometry")]
from fit_center import git_commit  # noqa: E402
from localization import context  # noqa: E402
from nuscenes_io import OUT, cam_to_ego, frame, load_clips  # noqa: E402
from s2_stats import SceneBootstrap, cell, object_summary  # noqa: E402
from s2_tables import rows_for, table_header, write_json  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clips", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    assert os.environ["FF3D_OUTPUT_SET"].startswith("s2_"), "control outputs must be S2-owned"
    clips = load_clips(str(args.clips))
    contexts = {c["clip_id"]: context(c) for c in clips}
    folder = Path(OUT) / "lifted/oracle_gt/positive_control/native"
    folder.mkdir(parents=True, exist_ok=True)
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        objects = [{"gt_ann_token": g["ann_token"], "label": g["label"], "score": 1.0,
                    "center": cam_to_ego(f, g["center_cam"]).tolist()} for g in contexts[clip["clip_id"]]["scored"]]
        write_json(folder / f"{clip['clip_id']}.json", dict(scale=1.0, objects=objects,
                   diagnostic="GT-centre positive control, not a reconstruction result"))
    rows = rows_for("positive_control/native", ["center"], clips, contexts, args.out / "rows")["center"]
    bootstrap = SceneBootstrap([c["scene"] for c in clips], 1000, 0)
    metrics = {}
    md = ["# Real-data GT-centre positive control (diagnostic only)", "",
          "Ground-truth camera-frame centres transformed to the ego frame at the reference camera timestamp, "
          "then scored by S2's oracle evaluator. No inference, fitting or selection; this is not a scientific "
          "model result. 95% scene bootstrap intervals, 1000 draws, seed 0.", "",
          f"{len(clips)} clips; {len(bootstrap.scenes)} scenes.", ""]
    names = ["R@0.5", "R@1", "R@2", "R@4", "median_error", "radial_bias", "abs_tangential"]
    md += table_header(["class", "N"] + names)
    for label in ("car", "pedestrian"):
        selected = [r for r in rows if r["label"] == label]
        metrics[label] = dict(n=len(selected), metrics=object_summary(selected, bootstrap))
        md.append(f"| {label} | {len(selected)} | " + " | ".join(
            cell(metrics[label]["metrics"][k], percent=k.startswith("R@")) for k in names) + " |")
        assert all(r["err"] < 1e-9 for r in selected), "GT-centre coordinate/evaluator control failed"
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    write_json(args.out / "metrics.json", metrics)
    write_json(args.out / "provenance.json", dict(code=git_commit(), clips=str(args.clips),
               clip_list_sha256=hashlib.sha256(args.clips.read_bytes()).hexdigest(), n_clips=len(clips),
               n_scenes=len(bootstrap.scenes), argv=sys.argv, seed=0, boot=1000, unit="scene",
               dependencies={n: importlib.metadata.version(n) for n in ("numpy", "nuscenes-devkit")},
               dirty=bool(subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=CODE)),
               gpu_hours=0, weights="none: ground-truth control"))
    print("\n".join(md))


if __name__ == "__main__":
    main()
