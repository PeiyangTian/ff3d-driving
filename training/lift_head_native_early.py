"""Evaluate the frozen oracle-trained native head once complete val inputs pass S3 parity.

No detector-mask fitting and no partial val reporting. Reuses the standard transfer
set, phase names and outputs so the complete-cohort coordinator skips finished work.
"""
import argparse
import json
import os
import shutil
from pathlib import Path

from lift_head_replay import CONFIG_SHA, SOURCE
from lift_head_transfer import SCORE_KEYS
from lift_head_workflow import Workflow, now, sha, write


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", required=True, type=Path)
    args = ap.parse_args()
    flow = Workflow(args.project, "detector_transfer")
    p, r, w = flow.p, flow.r, flow.w
    early = r / "native_oracle_early"
    early.mkdir(exist_ok=True)
    if (early / "complete.done").exists():
        return
    running = r / "native_oracle_preparation.running"
    assert not running.exists(), "Inspect the existing native preparation before resuming"
    flow.wait_p1()
    flow.sync()
    replay = p / "runs/s10/producer_replay"
    config = p / "runs/s3/p23/detector_config.json"
    assert sha(config) == CONFIG_SHA
    val = json.loads((replay / "val_complete.json").read_text())
    assert val["clips"] == 2887 and val["output_set"] == "s10_s3_recipe_val"
    parity = json.loads((replay / "official_parity_early.json").read_text())
    assert parity["n_clips"] == 2 and len(parity["checks"]) == 2
    for check in parity["checks"]:
        assert all(check["fields_dtype_and_values_exact"].values())
        name = check["clip"] + ".npz"
        assert sha(p / f"root/outputs/traincal/masks/{SOURCE}" / name) == check["official_sha256"]
        assert sha(p / f"root/outputs/s10_s3_recipe_smoke/masks/{SOURCE}" / name) == check["replay_sha256"]
    clips_path = p / "runs/s1/lists/val.json"
    clips = json.loads(clips_path.read_text())
    assert len(clips) == 2887 and len({c["scene"] for c in clips}) == 150
    frozen = json.loads((replay / "provenance.json").read_text())
    assert frozen["cohort_sha256"]["val"] == sha(clips_path)
    masks = p / f"root/outputs/s10_s3_recipe_val/masks/{SOURCE}"
    assert all((masks / (c["clip_id"] + ".npz")).exists() for c in clips)
    center = p / "runs/s10/priority/unidepth_v2/center_traincal.json"
    head = p / "root/outputs/s10_p1_unidepth_v2_traincal/heads/oracle_gt/unidepth_v2__native"
    provenance = {"time": now(), "scope": "oracle-trained transfer only; detector-mask fitting still waits for full traincal",
                  "val_clips": 2887, "val_scenes": 150, "val_clip_sha256": sha(clips_path),
                  "mask_root": str(masks), "mask_source": SOURCE, "tier": "lidar_free",
                  "config_sha256": sha(config), "center_params_sha256": sha(center),
                  "heads_sha256": sha(head / "heads.pkl"), "fit_metadata": json.loads((head / "cv.json").read_text())["meta"],
                  "replay": frozen, "official_control_parity": parity,
                  "selection": "frozen P1 fits, no fitting or val selection; all GT denominator and S4 matching"}
    write(early / "provenance.json", provenance)
    write(running, {"pid": os.getpid(), "start": now()})
    try:
        output_set = "s10_s3_unidepth_v2_val"
        out = p / "root/outputs" / output_set
        for sub in ("recon", "cache"):
            flow.link(p / f"root/outputs/val/{sub}", out / sub)
        (out / "masks").mkdir(parents=True, exist_ok=True)
        flow.link(masks, out / "masks" / SOURCE)
        env = flow.env(output_set, clips_path, center)
        tag = "unidepth_v2_native"
        jobs = [([flow.python, "geometry/lift.py", "unidepth_v2", "native", SOURCE],
                 dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
        flow.command(tag + "_val_lift", [], env, parallel=jobs)
        jobs = [([flow.python, "training/lift_head_features.py", "unidepth_v2/native", "--src", output_set,
                  "--mask-source", SOURCE, "--inference-only"],
                 dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
        flow.command(tag + "_val_features", [], env, parallel=jobs)
        flow.command(tag + "_oracle_apply", [flow.python, "training/lift_head_apply.py", "unidepth_v2/native",
                     "--src", output_set, "--heads", "s10_p1_unidepth_v2_traincal", "--mask-source", SOURCE,
                     "--head-mask-source", "oracle_gt", "--output-suffix", "head_oracle"], env)
        folder = r / tag / "oracle"
        flow.command(tag + "_oracle_score", [flow.python, "training/lift_head_compare.py", "unidepth_v2/native",
                     "--project", str(p), "--out", str(folder), "--mask-source", SOURCE,
                     "--head-suffix", "head_oracle", "--keys", *SCORE_KEYS], env)
        target = w / "docs/results/s10/detector_transfer/native_oracle_early"
        target.mkdir(parents=True, exist_ok=True)
        for name in ("s4_comparison.md", "s4_metrics.json"):
            shutil.copy2(folder / name, target / name)
        write(target / "provenance.json", provenance)
        md = ["# Frozen oracle-trained native head on final detector masks", "",
              ("Complete val: 2,887 clips / 150 scenes, 5,767 cars and 2,143 pedestrians. All GT objects remain "
               "in recall denominators, including missed detections. S4's frozen score-ordered matching is "
               "repeated at each distance threshold; error medians condition on 4 m matches. Intervals use "
               "1,000 paired val-scene draws, seed 0. Native UniDepth and CAN speed are LiDAR-free inference "
               "inputs. The frozen head was trained on oracle masks from traincal with grouped training CV. "
               "No fitting or selection occurs in this report."), "",
              ("D8 supplies all final detector masks through an identical frozen S3-recipe replay. Both actual "
               "S3 train controls match all five inference arrays exactly in dtype and value. A full-val "
               "producer-array audit remains queued. This report does not use detector-mask training data; "
               "that variant remains queued behind the complete traincal detector-mask cohort."), "",
              "[All fitted rules, heads, ablations, shuffled controls and PGD/FCOS3D comparisons](s4_comparison.md).",
              "[Numerical rows, paired differences and hashes](s4_metrics.json), [input/fit provenance](provenance.json).", ""]
        body = "\n".join(md)
        (target / "README.md").write_text(body)
        readme = w / "docs/results/s10/README.md"
        link = "[Native oracle-trained head on final detector masks](detector_transfer/native_oracle_early/README.md)"
        if link not in readme.read_text():
            with readme.open("a") as stream:
                stream.write("\n" + link + ": complete val, all GT denominators; detector-mask-trained variant still pending.\n")
        flow.publish("docs/results/s10/detector_transfer/native_oracle_early",
                     "Report frozen native oracle-trained head on complete final detections",
                     body + "\n" + (target / "s4_comparison.md").read_text() +
                     "\nDone: native150 oracle-trained transfer only. Not yet done: detector-trained variant and remaining "
                     "source transfers. Standard phase records are reused by the full coordinator. No new fits; GPU0h.\n")
        (early / "complete.done").write_text(now())
    finally:
        running.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
