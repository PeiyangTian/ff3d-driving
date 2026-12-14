"""Validate PDF sizes/fonts/JPEGs, missing-key behaviour, coordinate controls and an entire encoded video.

python viz/verify_outputs.py /path/to/s13_visuals/mini_v3
Writes verification.json and review previews/contact sheets. Visual inspection remains a human/agent step.
"""
import argparse
import math
import subprocess
from pathlib import Path

import imageio_ffmpeg
import numpy as np
import pymupdf
from common import Method, activate, identity, json_write, load_predictions
from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root", type=Path)
    ap.add_argument("--figures-only", action="store_true", help="verify a preview without claiming full scene/coordinate coverage")
    args = ap.parse_args()
    root = args.root
    review = root / "review"
    review.mkdir(exist_ok=True)
    pdfs = []
    for path in sorted(root.rglob("*.pdf")):
        doc = pymupdf.open(path)
        for pi, page in enumerate(doc):
            sizes = [s["size"] for b in page.get_text("dict")["blocks"] if "lines" in b
                     for line in b["lines"] for s in line["spans"] if s["text"].strip()]
            assert abs(page.rect.width - 468) < .01, (path, page.rect)
            assert sizes and min(sizes) >= 6.99, (path, min(sizes))
            images = page.get_images(full=True)
            filters = [doc.xref_get_key(im[0], "Filter")[1] for im in images]
            assert all("DCTDecode" in f for f in filters), (path, filters)
            record = {"file": identity(path), "width_pt": page.rect.width, "minimum_font_pt": min(sizes),
                          "image_filters": filters, "vector_drawings": len(page.get_drawings())}
            assert record["vector_drawings"] > 0
            pix = page.get_pixmap(dpi=220)
            rendered = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
            original = np.asarray(Image.open(path.with_suffix(".png")).convert("RGB"))
            differences = []
            for img in images:
                for rect in page.get_image_rects(img[0]):
                    if rect.width < 40 or rect.height < 20:
                        continue
                    x0, y0, x1, y1 = np.rint(np.array(rect) * 220 / 72).astype(int)
                    a = rendered[y0:y1, x0:x1]
                    b = original[y0:y1, x0:x1]
                    delta = float(np.max(np.abs(a.mean((0, 1)) - b.mean((0, 1)))))
                    differences.append(delta)
            assert not differences or max(differences) < 5, (path, differences)
            record["photo_mean_rgb_delta_pdf_vs_png"] = differences
            pdfs.append(record)
            page.get_pixmap(dpi=150).save(review / f"pdf_{path.stem}_{pi}.png")
        doc.close()
    if args.figures_only:
        json_write(root / "verification.json", {"pdfs": pdfs, "scope": "figure previews only; no package-wide coordinate/video certification"})
        print("verified", len(pdfs), "figure previews")
        return
    import json
    coords = json.loads((root / "coordinates.json").read_text())["checks"]
    coordinate = {"clips": len(coords), "boxes": sum(x["n_boxes"] for x in coords),
                      "inside_masks": sum(x["centers_inside"] for x in coords), "tested": sum(x["centers_tested"] for x in coords),
                      "boxes_with_lidar": sum(x["boxes_with_lidar"] for x in coords),
                      "boxes_with_displayed_lidar": sum(o["above_ground_points"] > 0 for x in coords for o in x["objects"]),
                      "max_pixel_roundtrip": max(x["pixel_roundtrip_max"] for x in coords),
                      "max_camera_roundtrip_m": max(x["lidar_camera_roundtrip_max_m"] for x in coords),
                      "max_gt_center_roundtrip_m": max(o["center_camera_roundtrip_m"] for x in coords for o in x["objects"])}
    assert coordinate["max_pixel_roundtrip"] < 1e-9
    assert coordinate["max_camera_roundtrip_m"] < 1e-9
    assert coordinate["max_gt_center_roundtrip_m"] < 1e-9
    activate("mini")
    clip = json.loads((root / "stage_selection.json").read_text())["clip_ids"][0]
    objects, missing = load_predictions(Method("vggt/lidar", "__s13_absent__", "missing", "mini"), "oracle_gt", clip)
    assert not objects and missing["missing_key"] > 0
    _, absent = load_predictions(Method("__s13_missing__/native", "center", "missing", "mini"), "oracle_gt", clip)
    assert absent["status"] == "missing_file"
    videos = []
    for path in root.glob("*.mp4"):
        generator = imageio_ffmpeg.read_frames(str(path), pix_fmt="rgb24")
        meta = next(generator)
        width, height = meta["size"]
        assert (width, height) == (1280, 720) and meta["codec"] == "h264", meta
        thumbs = []
        for fi, raw in enumerate(generator):
            rgb = np.frombuffer(raw, np.uint8).reshape(height, width, 3)
            thumb = Image.fromarray(rgb).resize((320, 180))
            canvas = Image.new("RGB", (320, 202), "white")
            canvas.paste(thumb, (0, 22))
            ImageDraw.Draw(canvas).text((5, 3), f"encoded frame {fi}", fill="black")
            thumbs.append(canvas)
        manifest = json.loads(path.with_suffix(".json").read_text())
        expected = 2 * manifest["fps"] + round(manifest["keyframes"] * manifest["fps"] / 2)
        assert len(thumbs) == expected, (len(thumbs), expected)
        sheet = Image.new("RGB", (1280, math.ceil(len(thumbs) / 4) * 202), "white")
        for i, thumb in enumerate(thumbs):
            sheet.paste(thumb, ((i % 4) * 320, (i // 4) * 202))
        sheet.save(review / (path.stem + "_all_frames.jpg"), quality=90)
        decoded = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-i", str(path),
                                  "-f", "null", "-"], capture_output=True, text=True, check=False)
        assert decoded.returncode == 0 and "Audio:" not in decoded.stderr
        assert path.stat().st_size < 25_000_000
        videos.append({"file": identity(path), "metadata": meta, "decoded_frames": len(thumbs), "audio": False})
    result = {"pdfs": pdfs, "coordinate_summary": coordinate, "missing_key_check": missing, "missing_file_check": absent,
                  "videos": videos, "note": "All controls are mini smoke checks. Mask/LiDAR coverage failures are recorded, not repaired."}
    json_write(root / "verification.json", result)
    print(json.dumps({"pdfs": len(pdfs), "coordinates": coordinate,
                          "videos": [{"frames": v["decoded_frames"], "bytes": v["file"]["bytes"]} for v in videos]}, indent=2))


if __name__ == "__main__":
    main()
