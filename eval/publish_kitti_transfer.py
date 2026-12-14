"""Publish a completed, validated frozen KITTI transfer as reviewable stream artifacts.

Usage: .venv/bin/python eval/publish_kitti_transfer.py EVAL_HASH_DIR
No fitting, model selection, git mutation or messages occur here. The S6 watcher commits these files and
requests integration only after the checkout is clean and its earlier merge request has completed.
"""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

from depth_kitti import fmt, fmt_gap, scale_tier


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("evaluation", type=Path)
    ap.add_argument("--docs", type=Path, default=Path("docs/results/s6"))
    args = ap.parse_args()
    completed = json.loads((args.evaluation / "COMPLETE.json").read_text())
    digest = completed["sha256"]
    assert re.fullmatch(r"[0-9a-f]{64}", digest)
    assert completed["n_kitti_clips"] == 903
    frozen = Path(completed["frozen"])
    assert hashlib.sha256(frozen.read_bytes()).hexdigest() == digest
    params = json.loads(frozen.read_text())
    assert completed["models"]
    for model in completed["models"]:
        assert params[model]["split"] == "train", f"{model}: not an official-train fit"
        d = json.loads((args.evaluation / f"{model}.json").read_text())
        assert d["clips"] == 903 and d["missing"] == 0 and d["correction_effects"]
    target = args.docs / "transfer" / digest
    target.mkdir(parents=True, exist_ok=True)
    for source, name in ((args.evaluation / "summary.md", "summary.md"),
                         (args.evaluation / "manifest.json", "evaluation_manifest.json"),
                         (args.evaluation / "COMPLETE.json", "transfer_manifest.json"), (frozen, "depth_traincal.json")):
        shutil.copyfile(source, target / name)
    lines = ["### 6. Frozen nuScenes traincal range correction transferred to KITTI", "",
             f"Parameter SHA256 `{digest}`. Applied unchanged to n=903 KITTI clips, 91 temporal blocks, "
             "1000 paired bootstrap resamples, seed 0. No KITTI fitting or selection. This version covers "
             f"{len(completed['models'])} models with published S2 curves; each later parameter version is preserved separately.", "",
             "Original and corrected background AbsRel have separate 95% intervals; change is corrected minus original "
             "in percentage points, paired on identical points and temporal blocks. A LiDAR-free base scale uses no "
             "KITTI LiDAR at inference, while its correction was learned with nuScenes training LiDAR.", "",
             "| model | curve | train scenes | train clips | train points | fit commit |", "|---|---|---|---|---|---|"]
    for model in completed["models"]:
        p = completed["provenance"][model]
        lines.append(f"| {model} | {p['kind']} | {p['n_scenes']} | {p['n_clips']} | {p['n_points']} | {p['fit_commit']} |")
    lines += ["", "| model | fit | scale tier | clips | background points | original AbsRel | corrected AbsRel | change (pp) |",
              "|---|---|---|---|---|---|---|---|"]
    for model in completed["models"]:
        d = json.loads((args.evaluation / f"{model}.json").read_text())
        assert d["clips"] == 903 and d["missing"] == 0
        for fit in ("static", "native", "ground_plane", "ego_motion"):
            if fit == "native" and model in ("vggt", "pi3", "monst3r"):
                continue  # Arbitrary-unit diagnostics stay in the full transfer summary, outside this metric table.
            key = f"{fit}/background/0-80"
            effect = d["correction_effects"].get(key, {})
            if not effect.get("n"):
                continue
            lines.append(f"| {model} | {fit} | {scale_tier(fit)} | {d['scales'][fit]['n']} | {effect['n']} | "
                         f"{fmt(d['points'][key], 'abs_rel')} | "
                         f"{fmt(d['points'][f'{fit}_rc/background/0-80'], 'abs_rel')} | {fmt_gap(effect).replace('%', '')} |")
    relative = f"transfer/{digest}"
    lines += ["", f"[Full ratio-by-range and instance tables]({relative}/summary.md), "
              f"[exact parameters]({relative}/depth_traincal.json), "
              f"[training provenance]({relative}/transfer_manifest.json), "
              f"[evaluation revision/configuration/dependencies]({relative}/evaluation_manifest.json).", ""]
    readme = (args.docs / "README.md").read_text()
    assert "### 6." in readme and "### 7." in readme
    readme = re.sub(r"### 6\..*?(?=### 7\.)", "\n".join(lines) + "\n", readme, count=1, flags=re.S)
    (args.docs / "README.md").write_text(readme)
    (target / "headline.md").write_text("\n".join(lines))
    print(target)


if __name__ == "__main__":
    main()
