"""Derive paired zoom-minus-full 2D recall intervals from the completed, unchanged detector report.

Usage: python perception/report_zoom.py --input /run/p2_val/results.json --out /run/zoom_val
No predictions, labels, thresholds or matches are changed. Both endpoints must contain the same GT rows.
"""
import argparse
import json
from pathlib import Path

from check_video_masks import interval
from common import atomic_json, provenance, sha256


def paired_groups(before, after, clips):
    keys = lambda rows: [(r["clip_id"], r["ann_token"], r["label"], r["range"]) for r in rows]
    if keys(before) != keys(after):
        raise ValueError("Paired recall requires identical GT rows in the same order")
    declared = {c["clip_id"] for c in clips}
    if any(r["clip_id"] not in declared for r in before):
        raise ValueError("GT row outside the declared list")
    groups = [("overall", 0, float("inf")), ("range_0_10", 0, 10), ("range_10_20", 10, 20),
              ("range_20_30", 20, 30), ("range_30_50", 30, 50)]
    results = []
    for label in ("car", "pedestrian"):
        for group, lo, hi in groups:
            agg = {c["clip_id"]: {"scene": c["scene"], "n": 0, "delta": 0} for c in clips}
            for b, a in zip(before, after):
                if b["label"] == label and lo <= b["range"] < hi:
                    row = agg[b["clip_id"]]
                    row["n"] += 1
                    row["delta"] += a["hit"] - b["hit"]
            results.append({"label": label, "group": group, "delta_recall": interval(list(agg.values()), "delta", "n")})
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    parent = json.loads(Path(args.input).read_text())
    assert parent["provenance"]["environment"]["FF3D_OUTPUT_SET"] == "val"
    clip_path = parent["provenance"]["clip_list"]
    assert sha256(clip_path) == parent["provenance"]["clip_list_sha256"]
    clips = json.loads(Path(clip_path).read_text())
    before, after = "gdino2_sam2_full", "gdino2_sam2"
    rows = paired_groups(parent["results"][before]["rows"], parent["results"][after]["rows"], clips)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    atomic_json(out / "results.json", {"before": before, "after": after, "results": rows,
                "parent_report": args.input, "parent_report_sha256": sha256(args.input),
                "parent_provenance": parent["provenance"], "provenance": provenance(vars(args), clip_path)})
    md = ["# Paired effect of horizon zoom", "", f"{len(clips)} val clips / {len({c['scene'] for c in clips})} scenes.",
          "Zoom minus full-image recall, using the same frozen wording, thresholds, class-aware NMS and GT objects.",
          "95% paired scene-bootstrap intervals, 1,000 draws, seed 543. No configuration was chosen from this report.",
          "Scored ranges end at 50 m for cars and 40 m for pedestrians; the last pedestrian bin includes only 30–40 m.", "",
          "| class | group | N GT | recall change (percentage points) [95% CI] |", "|---|---|---:|---|"]
    for r in rows:
        d = r["delta_recall"]
        cell = "NA" if d["value"] is None else f"{100*d['value']:.3f} [{100*d['ci95'][0]:.3f}, {100*d['ci95'][1]:.3f}]"
        md.append(f"| {r['label']} | {r['group']} | {d['n']} | {cell} |")
    (out / "results.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
