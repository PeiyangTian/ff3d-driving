"""E4 auditable examples and galleries for each metric's 20 largest changes in each direction.

Usage: python eval/mask_dynamic_examples.py BASE MASKED --table-dir /run/table --out /run/examples
Writes three full examples plus contact sheets and a JSON index of every extreme. All depth panels
share a fixed 0-50 m colour scale, using the respective standard LiDAR fit. Galleries show ref RGB,
the mask overlay, baseline depth and masked depth; oracle previews separately cover all eight frames.
"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry")]
from nuscenes_io import OUT, frame, load_clips
from s9_utils import json_write


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("baseline")
    ap.add_argument("masked")
    ap.add_argument("--table-dir", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    output = Path(args.out)
    output.mkdir(parents=True, exist_ok=True)
    clips = {c["clip_id"]: c for c in load_clips()}
    extremes = json.loads((Path(args.table_dir) / "extremes.json").read_text())
    cache = {}

    def panels(cid, width):
        if (cid, width) in cache:
            return cache[cid, width]
        clip = clips[cid]
        ref = clip["ref_index"]
        rgb = np.asarray(Image.open(frame(clip["sample_data_tokens"][ref])["path"]).convert("RGB"))
        source = "s9_oracle_moving_v1" if "_oracle_" in args.masked else "movable_union_gdino_v1"
        with np.load(Path(OUT) / "masks" / source / (cid + ".npz")) as masks:
            union = masks["movable_union"][ref]
        overlay = rgb.copy()
        overlay[union] = (.5*overlay[union] + .5*np.array([255, 40, 40])).astype(np.uint8)
        ims = [rgb, overlay]
        for model in (args.baseline, args.masked):
            scale_path = Path(OUT) / f"lifted/oracle_gt/{model}/lidar/{cid}.json"
            scale = json.loads(scale_path.read_text())["scale"]
            with np.load(Path(OUT) / "recon" / model / (cid + ".npz")) as rec:
                depth = rec["depth"] * scale
            colored = cv2.applyColorMap(np.clip(depth/50*255, 0, 255).astype(np.uint8), cv2.COLORMAP_TURBO)
            ims.append(cv2.cvtColor(colored, cv2.COLOR_BGR2RGB))
        height = round(width*9/16)
        tile = Image.new("RGB", (width*4, height + 44))
        mask_label = "mask (reference intact)" if "_ctx_" in args.masked else "mask (reference painted)"
        for i, (im, title) in enumerate(zip(ims, ("RGB", mask_label, "before, 0-50m", "after, 0-50m"))):
            tile.paste(Image.fromarray(im).resize((width, height)), (width*i, 24))
            ImageDraw.Draw(tile).text((width*i+3, 7), title, fill="white")
        ImageDraw.Draw(tile).text((3, height+27), cid, fill="white")
        cache[cid, width] = tile
        return tile

    for metric, directions in extremes.items():
        for direction, rows in directions.items():
            # Split into five-row pages so each example remains legible.
            for start in range(0, len(rows), 5):
                selected = rows[start:start+5]
                tiles = [panels(r["clip"], 320).copy() for r in selected]
                height = tiles[0].height+20
                sheet = Image.new("RGB", (1280, height*len(tiles)))
                for i, (row, tile) in enumerate(zip(selected, tiles)):
                    sheet.paste(tile, (0, i*height))
                    ImageDraw.Draw(sheet).text((3, i*height+tile.height),
                                              f"{metric}: delta={row['delta']:.9g}; share={row['dynamic_share']:.9g}; {row['ego_motion']}",
                                              fill="white")
                sheet.save(output / f"{metric}_{direction}_{start//5:02d}.jpg")
    chosen = []
    candidates = [c["clip_id"] for c in clips.values() if c["scene"] == "scene-0553"][:1] + \
               [r["clip"] for r in extremes["depth_abs_rel_0_80"]["decreased"][:1]] + \
               [r["clip"] for r in extremes["depth_abs_rel_0_80"]["increased"][:1]]
    for cid in candidates + list(clips):
        if cid not in chosen:
            chosen.append(cid)
            panels(cid, 640).save(output / ("example_" + cid + ".png"))
        if len(chosen) == 3:
            break
    json_write(output / "index.json", {"examples": chosen, "extremes": extremes, "depth_color_max_m": 50,
                                      "note": "Directions require strict sign; up to 20 each. Extra neutral examples use first declared clips. Inspect before conclusions."})
    print(output)


if __name__ == "__main__":
    main()
