"""Report the completed traincal wording trials without changing the frozen detector config.

Usage: ff3d_set traincal; python perception/report_calibration.py --config /run/detector_config.json --out /run/calibration
These in-sample calibration intervals condition on the fitted thresholds; they are not val estimates.
"""
import argparse
import json
import os
from pathlib import Path

import numpy as np
from check_video_masks import interval
from common import atomic_json, provenance, sha256
from detector_experiment import (
    PROMPTS,
    class_gt,
    ground_truth,
    load_clips,
    match_2d,
    proposal_path,
    select_proposals,
)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    if (os.environ.get("FF3D_OUTPUT_SET"), os.environ.get("FF3D_NUSC_VERSION")) != ("traincal", "v1.0-trainval"):
        raise RuntimeError("Calibration reporting requires ff3d_set traincal")
    config = json.loads(Path(args.config).read_text())
    clips_path = config["fit_clip_list"]
    assert sha256(clips_path) == config["fit_clip_sha256"]
    clips = load_clips(clips_path)
    assert len(clips) == config["fit_clips"]
    from nuscenes.utils.splits import create_splits_scenes
    assert all(c["scene"] in create_splits_scenes()["train"] for c in clips)
    trials_path = Path(str(args.config) + ".trials.json")
    trials = json.loads(trials_path.read_text())
    gts = {c["clip_id"]: ground_truth(c["sample_data_tokens"][c["ref_index"]]) for c in clips}
    results = []
    for candidate in trials["candidates"]:
        prompt = candidate["prompt"]
        rows = {label: [] for label in ("car", "pedestrian")}
        for clip in clips:
            gt = gts[clip["clip_id"]]
            with np.load(proposal_path(prompt, "full", clip)) as data:
                for label, parts in rows.items():
                    targets = class_gt(gt, label)
                    pred = select_proposals(data, candidate, label)
                    matched, statuses = match_2d(pred, gt, targets)
                    ntp, npred = len(matched), sum(s != "ignored" for s in statuses)
                    parts.append({"scene": clip["scene"], "n_gt": len(targets), "n_pred": npred,
                                  "tp": ntp, "f2_num": 5 * ntp, "f2_den": 4 * len(targets) + npred})
        for label, parts in rows.items():
            box, text = candidate["thresholds"][label]
            trial = next(r for r in trials["threshold_trials"] if
                         (r["prompt"], r["label"], r["box"], r["text"]) == (prompt, label, box, text))
            # Positive consistency check against the original fit's exact point counts.
            for key in ("n_gt", "n_pred", "tp"):
                assert sum(r[key] for r in parts) == trial[key], (prompt, label, key)
            results.append({"prompt": prompt, "phrases": PROMPTS[prompt], "label": label,
                            "box": box, "text": text, "recall": interval(parts, "tp", "n_gt"),
                            "precision": interval(parts, "tp", "n_pred"), "f2": interval(parts, "f2_num", "f2_den"),
                            "rows": parts})
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    atomic_json(out / "results.json", {"results": results, "selected_prompt": config["prompt"],
                "detector_config_sha256": sha256(args.config), "fit_trials_sha256": sha256(trials_path),
                "provenance": provenance(vars(args), clips_path)})
    def cell(r):
        return "NA" if r["value"] is None else f"{100*r['value']:.3f} [{100*r['ci95'][0]:.3f}, {100*r['ci95'][1]:.3f}]"
    md = ["# Traincal prompt calibration", "", f"{len(clips)} references / {len({c['scene'] for c in clips})} official train scenes.",
          "Thresholds were fitted and evaluated on these same references; these are in-sample diagnostics, not generalization estimates.",
          "95% scene-bootstrap intervals use 1,000 draws, seed 543, and condition on the fitted thresholds (selection uncertainty is excluded).",
          f"Selected wording: `{config['prompt']}`, by the mean car/pedestrian F2 point score. This report does not change the config.", "",
          "| wording | class | box / text | N GT | N predictions | recall % [95% CI] | precision % [95% CI] | F2 % [95% CI] |",
          "|---|---|---|---:|---:|---|---|---|"]
    for r in results:
        md.append(f"| {r['prompt']} | {r['label']} | {r['box']:.2f} / {r['text']:.2f} | {r['recall']['n']} | {r['precision']['n']} | "
                  f"{cell(r['recall'])} | {cell(r['precision'])} | {cell(r['f2'])} |")
    md += ["", "Exact phrases and the complete ten-class threshold grid remain in the JSON trial record."]
    (out / "results.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
