"""Real train-mask procedural control: free inference with GT/LiDAR/pose values unavailable.

The normal path uses frozen S3 detections. The blocked path also removes stored
boxes/GT identifiers from those masks. Features and all fitted centre keys must
remain exact. These two train clips are smoke, never an accuracy estimate.
Usage: python training/lift_head_deployment_probe.py --project /.../cs543
"""
import argparse
import json
import runpy
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from lift_head_transfer import SCORE_KEYS
from lift_head_workflow import Workflow, sha, write

RUNS = ("unidepth_v2/native", "pi3/mono_depth.unidepth_v2", "vggt/mono_depth.unidepth_v2")


def output_name(run, mode):
    return f"s10_deployprobe_{run.split('/')[0]}_{mode}_v2"


def worker(flow, run, mode):
    sys.path[:0] = [str(flow.w / x) for x in ("datasets", "geometry", "training", "eval")]
    import nuscenes_io as io
    calls = {"ground_truth": 0, "lidar_in_camera": 0, "clip_info": 0}

    def observe(name, original):
        def call(*values, **options):
            calls[name] += 1
            if mode == "blocked":
                raise RuntimeError("Forbidden inference API: " + name)
            return original(*values, **options)
        return call

    for name in calls:
        setattr(io, name, observe(name, getattr(io, name)))
    original_frame = io.frame

    def frame(token):
        value = dict(original_frame(token))
        if mode == "blocked":
            value["T_global_ego"] = None
        return value

    io.frame = frame
    output = output_name(run, mode)
    commands = [("geometry/lift.py", [*run.split("/"), "gdino2_sam2"]),
                ("training/lift_head_features.py", [run, "--src", output, "--mask-source", "gdino2_sam2", "--inference-only"]),
                ("training/lift_head_apply.py", [run, "--src", output, "--heads", f"s10_p1_{run.split('/')[0]}_traincal",
                 "--mask-source", "gdino2_sam2", "--head-mask-source", "oracle_gt", "--output-suffix", "probe",
                 "--procedural-training-probe"])]
    for script, argv in commands:
        sys.argv = [str(flow.w / script), *argv]
        runpy.run_path(sys.argv[0], run_name="__main__")
    assert not any(calls.values()), calls
    write(flow.r / f"{run.split('/')[0]}_{mode}_v2_calls.json", calls)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--run", choices=RUNS)
    ap.add_argument("--mode", choices=("normal", "blocked"))
    args = ap.parse_args()
    flow = Workflow(args.project, "deployment_probe")
    p, w, r = flow.p, flow.w, flow.r
    if args.run:
        assert args.mode
        worker(flow, args.run, args.mode)
        return
    if (r / "complete.done").exists():
        return
    while not (p / "runs/s10/producer_replay/procedural_parity.json").exists():
        flow.status("Deployment input probe waits for frozen detector smoke masks; no resources held")
        time.sleep(600)
    clips = json.loads((p / "runs/s10/producer_replay/parity_clips.json").read_text())
    assert len(clips) == 2
    write(r / "clips.json", clips)
    source = p / "root/outputs/s10_s3_recipe_smoke/masks/gdino2_sam2"
    clean = p / "root/outputs/s10_deployprobe_sanitized/masks/gdino2_sam2"
    clean.mkdir(parents=True, exist_ok=True)
    for clip in clips:
        name = clip["clip_id"] + ".npz"
        with np.load(source / name) as data:
            assert "gt_ann_tokens" not in data
            arrays = {k: data[k] for k in ("masks", "scores", "labels", "track_ids")}
        if not (clean / name).exists():
            np.savez_compressed(clean / name, **arrays)
    for mode in ("normal", "blocked"):
        jobs = []
        for run in RUNS:
            name = output_name(run, mode)
            out = p / "root/outputs" / name
            flow.link(p / "root/outputs/traincal/recon", out / "recon")
            flow.link(source if mode == "normal" else clean, out / "masks/gdino2_sam2")
            (out / "cache").mkdir(exist_ok=True)
            env = flow.env(name, r / "clips.json", p / f"runs/s10/priority/{run.split('/')[0]}/center_traincal.json")
            jobs.append(([flow.python, "training/lift_head_deployment_probe.py", "--project", str(p), "--run", run, "--mode", mode], env))
        flow.command(mode + "_v2", [], jobs[0][1], parallel=jobs)
    sys.path.insert(0, str(w / "training"))
    from lift_head_features import load
    result = {"scope": "two official-train predicted-mask clips; procedural smoke only", "clips": len(clips),
              "stored_boxes_and_GT_identifiers_removed": True, "global_pose_values_unavailable": True,
              "standard_adapter_eager_metadata_tables": True, "GPU_hours": 0, "runs": {}}
    for run in RUNS:
        roots = {mode: p / "root/outputs" / output_name(run, mode) for mode in ("normal", "blocked")}
        normal, blocked = [load(run, "gdino2_sam2", str(roots[mode])) for mode in ("normal", "blocked")]
        assert len(normal["X"]) and np.array_equal(normal["names"], blocked["names"])
        assert np.array_equal(normal["X"], blocked["X"], equal_nan=True)
        assert np.isnan(normal["target"]).all() and np.isnan(blocked["target"]).all()
        assert (normal["ann_token"] == "").all() and (blocked["ann_token"] == "").all()
        predictions = 0
        for clip in clips:
            objects = [json.loads((roots[mode] / f"lifted/gdino2_sam2/{run}+probe/{clip['clip_id']}.json").read_text())["objects"]
                       for mode in ("normal", "blocked")]
            assert [(o["track_id"], o["label"]) for o in objects[0]] == [(o["track_id"], o["label"]) for o in objects[1]]
            for a, b in zip(*objects):
                for key in SCORE_KEYS:
                    if a.get(key) is None or b.get(key) is None:
                        assert a.get(key) is None and b.get(key) is None
                    else:
                        assert np.array_equal(np.asarray(a[key]), np.asarray(b[key]), equal_nan=True), (run, key)
                predictions += int(a.get("center_head") is not None)
        assert predictions > 0
        result["runs"][run] = {"n_input_objects": len(normal["X"]), "n_by_class": dict(Counter(normal["label"])),
            "n_head_predictions": predictions, "features_exact": True, "predictions_exact": True, "targets_all_NaN": True,
            "API_calls": {mode: json.loads((r / f"{run.split('/')[0]}_{mode}_v2_calls.json").read_text()) for mode in roots},
            "heads_sha256": sha(p / f"root/outputs/s10_p1_{run.split('/')[0]}_traincal/heads/oracle_gt/{run.replace('/', '__')}/heads.pkl")}
    target = w / "docs/results/s10/provenance/deployment_mask_input_probe.json"
    write(target, result)
    flow.publish("docs/results/s10/provenance", "Verify free head inference on predicted masks with GT APIs and poses unavailable",
                 json.dumps(result, indent=1)+"\nThis is a train-input procedural control, not an accuracy estimate. No fit or GPU use.\n")
    (r / "complete.done").write_text("Free predicted-mask input probe passed\n")


if __name__ == "__main__":
    main()
