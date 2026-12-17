"""Copy completed S5 val reports into the paper-results folder without recomputing metrics.

Usage: python setup/s5_publish.py --project /.../cs543
Reads progressive_state.json and immutable evaluation records; never touches raw caches or Git.
"""
import argparse
import hashlib
import json
from pathlib import Path

from s5_models import ORDER
from s5_tiers import annotate_directory

INPUTS = {"pi3": "images", "vggt_omega": "images", "mapanything": "images",
          "mapanything_k": "K", "mapanything_kp": "K + odometry", "unidepth_v2": "K",
          "da3_metric": "analytic focal(K)"}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    p = args.project
    state = json.loads((p / "runs/s5/progressive_state.json").read_text())
    target = p / "wt/s5/docs/results/s5"
    (target / "val").mkdir(exist_ok=True)
    rows, costs = [], []
    for model in ORDER:
        entry = state["evaluations"].get(f"val/{model}/own")
        if not entry:
            continue
        folder = Path(entry["directory"]) / "evaluation"
        record = json.loads((folder / "run.json").read_text())
        assert record["complete"] and not record.get("smoke_only", False)
        identity = record["model_identity"]
        banner = (f"S5 official val reporting, {'PARTIAL' if record['partial'] else 'FULL'} cohort: "
                  f"{record['clips']}/2887 clips, {record['scenes']}/150 scenes. "
                  f"Code `{record['code_revision']}`; seed 0. "
                  f"Clip SHA256 `{record['clips_sha256']}`. "
                  f"Weights `{identity['weights']}`, SHA256 `{identity['expected_sha256']}`. "
                  f"Auditable command/dependency record: `{folder / 'run.json'}`.\n\n")
        for name in ("localization", "depth", "pose", "scale_runtime"):
            body = (folder / f"{name}.md").read_text()
            if name == "scale_runtime":
                body += "\nTiming is synchronized inference on shared GPU1; scheduling may overlap across batches.\n"
                if model in ("pi3", "vggt_omega"):
                    body += ("The raw/LiDAR ratio is in arbitrary reconstruction units. "
                             "This model does not claim native metric scale.\n")
            (target / f"val/{model}_{name}.md").write_text((banner + body).rstrip() + "\n")
        summary = json.loads((folder / "summary.json").read_text())
        for label, cells in summary["classes"].items():
            rows.append(f"| [{model}](val/{model}_localization.md) | {INPUTS[model]} | {record['clips']} | {record['scenes']} | "
                        f"{label} | " + " | ".join(cells) + " |")
        cost = json.loads((folder / "scale_runtime.json").read_text())[0]
        costs.append((model, cost))
        paired = state["evaluations"].get(f"val/{model}/paired")
        if paired:
            other = Path(paired["directory"]) / "evaluation"
            legacy = other / "baseline_manifest_at_publication.json"
            if not legacy.exists():
                legacy.write_bytes((p / "runs/s1/manifest.json").read_bytes())
            legacy_identity = json.loads(legacy.read_text())
            weights = [w for w in legacy_identity["weights"]
                       if w["repo"] in ("facebook/VGGT-1B", "blanchon/CUT3R")
                       and w["file"] != "config.json"]
            assert {w["repo"] for w in weights} == {"facebook/VGGT-1B", "blanchon/CUT3R"}
            note = (f"Paired common cohort: {paired['clips']}/2887 clips, {paired['scenes']}/150 scenes. "
                    f"{'PARTIAL' if paired['partial'] else 'FULL'}. Code `{paired['revision']}`; "
                    f"clip SHA256 `{paired['clips_sha256']}`; seed 0. Source `{other / 'run.json'}`. "
                    f"S1 baseline manifest captured at publication: `{legacy}`, SHA256 "
                    f"`{hashlib.sha256(legacy.read_bytes()).hexdigest()}`.\n\n")
            note += "\n".join(f"- {w['repo']}: `{w['path']}`, SHA256 `{w['sha256']}`."
                              for w in weights) + "\n\n"
            (target / f"val/{model}_paired.md").write_text(
                (note + (other / "paired.md").read_text()).rstrip() + "\n")
    if not rows:
        print("No completed val reports yet")
        return
    md = ["# S5 progressive validation results", "",
          ("Each row names its reporting cohort. Partial cohorts contain the extracted/masked clips only; "
           "different cohort sizes are not a paired model comparison. Models and protocols were frozen before "
           "viewing val metrics. Localization uses oracle masks and `center_prior`, LiDAR-fitted scale, "
           "and 1000 scene-bootstrap resamples with seed 0. [Training-data exposure audit](TRAINING_DATA.md)."), "",
          "| model | model inputs | clips | scenes | class | objects | R@1 [95% CI] | R@2 [95% CI] | R@4 [95% CI] | median BEV error m [95% CI] |",
          "|---|---|---:|---:|---|---:|---|---|---|---|", *rows, "",
          ("Per-model links include every requested scale method and weather/range/visibility/motion breakdowns. "
           "Adjacent depth, pose and scale_runtime files retain valid-point counts, native-scale accuracy and "
           "cost. Paired VGGT/CUT3R files appear once S1's baseline gate and common caches are available. "
           "MapAnything K+poses is odometry-conditioned; its pose error is conditional on the supplied input."), "",
          "Runtime/native-scale report files: " + ", ".join(
              f"[{model}](val/{model}_scale_runtime.md)" for model, _ in costs) + ".", ""]
    (target / "VAL.md").write_text("\n".join(md))
    annotate_directory(target)
    print(f"Published {len(costs)} model reports -> {target / 'VAL.md'}")


if __name__ == "__main__":
    main()
