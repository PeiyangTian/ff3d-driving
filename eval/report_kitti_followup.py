"""Copy measured KITTI follow-up tables/figures and refresh the stream summary.

Usage: .venv/bin/python eval/report_kitti_followup.py --eval DIR --seq08 DIR --figures DIR --run-record DIR
Run from the checkout root after depth_kitti.py completes. This script derives tables only; it fits nothing.
"""
import argparse
import json
import re
import shutil
from pathlib import Path

from depth_kitti import fmt, fmt_gap, scale_tier

MODELS = ("vggt", "cut3r", "mast3r", "monst3r", "dav2_metric", "pi3", "unidepth_v2", "mapanything")
BINS = ("0-10", "10-20", "20-30", "30-50")


def section(md, prefix):
    start = md.index("## " + prefix)
    end = md.find("\n## ", start + 1)
    return md[start:end if end >= 0 else None].strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--eval", dest="evaluation", type=Path, required=True)
    ap.add_argument("--seq08", type=Path, required=True)
    ap.add_argument("--figures", type=Path, required=True)
    ap.add_argument("--run-record", type=Path, required=True)
    ap.add_argument("--docs", type=Path, default=Path("docs/results/s6"))
    args = ap.parse_args()
    results = {p.stem: json.loads(p.read_text()) for p in args.evaluation.glob("*.json") if p.stem != "manifest"}
    assert all(r["clips"] == 903 and r["missing"] == 0 for r in results.values())
    assert len(results) == 14
    summary = (args.evaluation / "summary.md").read_text()
    readme = (args.docs / "README.md").read_text()
    # A rerun replaces only the generated sections, leaving the completed baseline's observations intact.
    readme = re.sub(r"\nFollow-ups in progress .*?(?=\n## Question)", "", readme, flags=re.S)
    readme = re.sub(r"### 7\. Static-background error.*?(?=## Deviations)", "", readme, flags=re.S)
    readme = re.sub(r"\* D1[123] [^\n]+\n", "", readme)
    if "| pi3, pi3_n1/n2/n4 |" not in readme:
        model_rows = ("| pi3, pi3_n1/n2/n4 | original Pi3 | yyfz/Pi3 model.safetensors `33580e47…` | 8 or last 1/2/4 frames, images-only |\n"
                      "| unidepth_v2 | UniDepth V2 ViT-L, general checkpoint | S5 verified weights `ba73d3de…` | reference RGB + calibrated K, resolution level 9 |\n"
                      "| mapanything | MapAnything Apache | S5 verified weights `fa06c0fd…` | 8 frames, images-only; no supplied K or poses at inference |\n")
        readme = readme.replace("\nPixel mapping from LiDAR", "\n" + model_rows + "\nPixel mapping from LiDAR", 1)
    mapping = ("Pixel mapping was checked with marker controls for the five original loaders and Pi3/UniDepth V2 at "
               "1226×370 and 1241×376. Pi3: n=45 markers per size, max 0.17/0.23 model px. UniDepth V2: n=45 per "
               "size, max 0.01/0.02 original-image px through the actual official `infer()` padding, K conversion "
               "and postprocess (neural forward stubbed for this control). Every UniDepth cache passes calibrated-input-K "
               "equality (n=903). Official K/image focal-scale mismatch: x=−0.548323%/−0.548813%, y=−0.061610%/−0.061117%, "
               "retained. Real-data edge shifts (n=80 clips each): Pi3 +1 model px x/y (+1.3/+1.4 image px); "
               "MapAnything +1/+3 image px, with y at the pre-existing 3-pixel criterion. UniDepth's earlier +1/+3 "
               "image-pixel edge shift is also at that boundary. These edge shifts include LiDAR-camera parallax; "
               "they were not used to alter the mapping or tune models. MapAnything uses S5 mapping-v2 inverse-affine "
               "restoration and zero invalid borders; no new MapAnything marker control is claimed.")
    readme = re.sub(r"Pixel mapping (?:from LiDAR pixels|was checked).*?(?=\n\n)", mapping, readme, count=1, flags=re.S)
    readme = readme.replace("\n## Method (eval/depth_kitti.py)", "\nThe S5 training-data audit is in [TRAINING_DATA.md](../s5/TRAINING_DATA.md). "
                            "The general UniDepth checkpoint is used without KITTI/NYU fine-tuning; the paper separates "
                            "this from its KITTI-fine-tuned results ([UniDepth V2 v2, §IV-A](https://arxiv.org/html/2502.20110v2)). "
                            "Pi3's private training data are not independently auditable. VGGT-Omega was excluded because "
                            "the official loader guard rejects KITTI's aspect ratio below 0.5.\n\n## Method (eval/depth_kitti.py)", 1) if "The S5 training-data audit is in" not in readme else readme
    gap = ["| run | car gap (moving/static n) | person gap (moving/static n) | all-group gap (moving/static n) |",
           "|---|---|---|---|"]
    for model in MODELS:
        cells = []
        for group in ("car", "person", "all"):
            g = results[model]["gaps"][f"static/{group}/abs_err"]
            cells.append(f"{fmt_gap(g)} ({g['n_moving']}/{g['n_static']})")
        gap.append(f"| {model} | " + " | ".join(cells) + " |")
    readme = re.sub(r"\| run \| car[^\n]*\n.*?(?=\n\n)", "\n".join(gap), readme, count=1, flags=re.S)
    readme = readme.replace("(fit `static`):", "(fit `static`, tier **LiDAR**; n=903 clips, 91 temporal blocks):", 1)
    readme = readme.replace("Yes for every multi-frame model, over all groups", "For the four first-round multi-frame models, yes over all groups")
    readme = readme.replace("the cleanest motion effect", "a comparison with fewer class confounds, without identifying causation")
    readme = readme.replace("Over all groups, after subtracting DAv2's gap, only MASt3R", "Among the four first-round models, over all groups after subtracting DAv2's gap, only MASt3R")

    frames = "### 2. VGGT and Pi3: number of input frames\n\n"
    frames += "Tier **LiDAR**, fit `static`; n=903 clips and 91 blocks per run. Counts by class are in the gap table and full tables. Differences are paired.\n\n"
    for base in ("vggt", "pi3"):
        body = section(summary, f"{base} input frames")
        frames += body.replace("## ", "#### ", 1) + "\n\n"
        vals = [results[r]["points"]["static/background/0-80"]["abs_rel"]
                for r in (f"{base}_n1", f"{base}_n2", f"{base}_n4", base)]
        frames += f"{base} point-weighted background AbsRel for 1/2/4/8 frames: " + " / ".join(f"{v:.3f}" for v in vals) + ".\n\n"
    readme = re.sub(r"### 2\..*?(?=### 3\.)", frames, readme, count=1, flags=re.S)

    ratio = ["| run | fit | scale tier | clips | 0-10 | 10-20 | 20-30 | 30-50 |", "|---|---|---|---|---|---|---|---|"]
    for model in MODELS:
        res = results[model]
        fits = ["static", "ground_plane", "ego_motion"]
        if model in ("cut3r", "mast3r", "dav2_metric", "unidepth_v2", "mapanything"):
            fits.insert(1, "native")
        for fit in fits:
            if not res["scales"][fit]["n"]:
                continue
            ratio.append(f"| {model} | {fit} | {scale_tier(fit)} | {res['scales'][fit]['n']} | " + " | ".join(
                fmt(res["points"][f"{fit}/background/{b}"], "median_ratio") for b in BINS) + " |")
    readme = re.sub(r"\| run \| fit \|[^\n]*\n.*?(?=\n\n)", "\n".join(ratio), readme, count=1, flags=re.S)

    moving = "### 7. Static-background error versus moving coverage\n\n"
    moving += ("Tier **LiDAR**, fit `static`; n=903 clips, 91 blocks, 1000 resamples, seed 0. "
               "Cells are mean per-clip background AbsRel as percent [95% CI] (n clips). Coverage is the fraction "
               "of original-image pixels covered by visible moving LiDAR returns below 80 m, each splatted over "
               "5×9 pixels. It is a sparse-return proxy, not dense segmentation area. Bins were fixed before full-set evaluation. "
               "Differences are within sequence; the last column subtracts DAv2's difference on paired blocks and is descriptive.\n\n")
    moving += "| run | 0 | (0,1%] | (1%,5%] | >5% | >1% − 0 (pp) | same change minus DAv2 (pp) |\n|---|---|---|---|---|---|---|\n"
    moving_section = section(summary, "Does a moving object degrade")
    table_rows = [line for line in moving_section.splitlines() if line.startswith("| ")][1:]
    for line in table_rows:
        cells = [c.strip() for c in line.strip("|").split("|")]
        moving += "| " + " | ".join(cells[:5] + cells[-2:]) + " |\n"
    moving += "\nThe all-points scale sensitivity table and each coverage-bin difference are in [summary_all.md](summary_all.md).\n\n"
    readme = readme.replace("## Deviations", moving + "## Deviations", 1)
    readme = readme.replace("The 50-80 m bin exists only for all points together, labelled or not.",
                            "The headline 50-80 m comparison uses all points, labelled or not; surviving semantic labels there are sparse and unrepresentative.")
    readme = readme.replace("\n## Compute", "\n* D11 Moving image coverage is a visible-return splat proxy; unsampled/unlabelled moving image regions are absent.\n"
                            "* D12 UniDepth V2 retains the official nominal K resize factor, whose focal scale differs from the integer image resize by about 0.55% horizontally.\n"
                            "* D13 The inherited reverse-order GPU workers collided on two temporary filenames; all 14×903 expected caches passed full read/decompression/shape audits after both workers ended.\n\n## Compute", 1)
    (args.docs / "README.md").write_text(readme)
    shutil.copyfile(args.evaluation / "summary.md", args.docs / "summary_all.md")
    shutil.copyfile(args.seq08 / "summary.md", args.docs / "summary_08.md")
    for name in ("gap", "ratio_by_range", "vggt_frames"):
        for ext in ("pdf", "png"):
            shutil.copyfile(args.figures / f"{name}.{ext}", args.docs / f"{name}.{ext}")
    audit = json.loads((args.run_record / "audit_final/audit.json").read_text())
    manifests = {name: json.loads((path / "manifest.json").read_text())
                 for name, path in (("all", args.evaluation), ("seq08", args.seq08))}
    records = {p.name: json.loads(p.read_text()) for p in (args.run_record / "records").glob("*.json")
               if p.name.endswith(("_kitti_clips.json", "_kitti_clips_rev.json"))}
    provenance = dict(evaluation=manifests, cache_audit=audit, reconstruction_records=records)
    (args.docs / "followup_provenance.json").write_text(json.dumps(provenance, indent=2))
    print("updated", args.docs)


if __name__ == "__main__":
    main()
