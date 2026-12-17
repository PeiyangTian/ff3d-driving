"""Deduplicate the existing five-metric E4 galleries into reference panels for visual review.

Usage: python setup/s9_review_boards.py --run-dir /P/runs/s9/val/phase_...
No metric or model output changes. Boards contain up to 20 distinct ranked clips, with source-page
and rank mappings in index.json. Generation alone does not constitute visual review.
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "geometry"))
from s9_reporting import coverage_info, coverage_text
from s9_utils import json_write, metadata, sha256


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--examples-dir", help="defaults to RUN/examples; archived corrected mini galleries use examples_strict_sign")
    ap.add_argument("--out", help="defaults to RUN/review_boards")
    args = ap.parse_args()
    run = Path(args.run_dir)
    manifest = json.loads((run / "manifest.json").read_text())
    label = "mini smoke" if manifest["config"]["arguments"]["set"] == "mini" else "val"
    coverage = manifest["config"].get("coverage") or coverage_info(json.loads((run / "clips.json").read_text()), {"set": label})
    target = Path(args.out) if args.out else run / "review_boards"
    target.mkdir(exist_ok=True)
    audit = {"provenance": metadata(vars(args)), "inference_phase_revision": manifest["git_revision"],
             "coverage": coverage, "reviewed": False,
             "scope": "reference RGB, mask overlay, paired LiDAR-scaled depth (0-50m); no trajectory plots",
             "variants": {}}
    examples = Path(args.examples_dir) if args.examples_dir else run / "examples"
    for folder in sorted(p for p in examples.iterdir() if p.is_dir() and (p / "index.json").is_file()):
        index = json.loads((folder / "index.json").read_text())
        variant_coverage = json.loads((run / "tables" / folder.name / "manifest.json").read_text())["config"]["coverage"]
        clips, pages = {}, {}
        for metric, directions in index["extremes"].items():
            for direction, rows in directions.items():
                for i, row in enumerate(rows):
                    source = folder / f"{metric}_{direction}_{i//5:02d}.jpg"
                    if source not in pages:
                        pages[source] = Image.open(source).convert("RGB")
                    sheet = pages[source]
                    nrows = len(rows[(i//5)*5:(i//5+1)*5])
                    if sheet.height % nrows or sheet.width != 1280:
                        raise ValueError("Unexpected source gallery layout: " + str(source))
                    height = sheet.height // nrows
                    cid = row["clip"]
                    if cid not in clips:
                        tile = sheet.crop((0, (i%5)*height, 1280, (i%5+1)*height))
                        clips[cid] = {"tile": tile.resize((1024, round(height*.8))), "ranks": [], "source_page": str(source)}
                    clips[cid]["ranks"].append({"metric": metric, "direction": direction, "rank": i+1, "delta": row["delta"]})
        output = target / folder.name
        output.mkdir(exist_ok=True)
        ordered, records = sorted(clips), []
        for start in range(0, len(ordered), 20):
            chosen = ordered[start:start+20]
            height = max(clips[cid]["tile"].height for cid in chosen)
            board = Image.new("RGB", (2048, 36 + height*((len(chosen)+1)//2)))
            ImageDraw.Draw(board).text((5, 8), folder.name + ": " + coverage_text(variant_coverage) + " LiDAR depth, 0-50m", fill="white")
            for i, cid in enumerate(chosen):
                board.paste(clips[cid]["tile"], ((i%2)*1024, 36+(i//2)*height))
            path = output / f"board_{start//20:03d}.jpg"
            board.save(path, quality=95)
            records.append({"path": str(path), "sha256": sha256(path), "clips": chosen, "reviewed": False})
        audit["variants"][folder.name] = {"coverage": variant_coverage, "boards": records, "unique_ranked_clips": len(clips),
                                          "clips": {cid: {k: v for k, v in value.items() if k != "tile"} for cid, value in clips.items()}}
        print(folder.name, len(clips), "unique ranked clips;", len(records), "boards generated, not yet reviewed")
    json_write(target / "index.json", audit)


if __name__ == "__main__":
    main()
