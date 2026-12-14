"""Finalize monochrome print payloads once; run from the S13 checkout after presentation_v2.py."""

import json
import shutil
import subprocess
from pathlib import Path

import pymupdf
from common import identity, json_write
from PIL import Image

p = Path("/mnt/workspace/users/tianjun/research/cs543")
out = p / "root/outputs/s13_visuals/final_v2"
if (
    json.loads((out / "manifest.json").read_text())
    .get("print_export", {})
    .get("version")
    == 1
):
    raise SystemExit(0)
stems = [
    "stage_pipeline",
    "gallery_main",
    "end_to_end",
    "appendix_01",
    "appendix_02",
    "appendix_03",
    "appendix_04",
]
for stem in stems:
    with Image.open(out / (stem + ".png")) as im:
        im.convert("L").save(out / (stem + ".png"))
for stem in stems + ["gallery_appendix"]:
    path = out / (stem + ".pdf")
    doc = pymupdf.open(path)
    seen = set()
    for page in doc:
        for img in page.get_images(full=True):
            xref = img[0]
            if xref in seen:
                continue
            seen.add(xref)
            pix = pymupdf.Pixmap(doc, xref)
            if pix.colorspace is None:
                continue
            if pix.colorspace.n != 1:
                pix = pymupdf.Pixmap(pymupdf.csGRAY, pix)
            page.replace_image(xref, stream=pix.tobytes("jpeg", jpg_quality=90))
            if img[1]:
                doc.xref_set_key(xref, "SMask", f"{img[1]} 0 R")
    temp = out / (stem + ".monochrome.pdf")
    doc.save(temp, garbage=4, deflate=True)
    doc.close()
    temp.replace(path)
manifest = json.loads((out / "manifest.json").read_text())
manifest["print_export"] = {
    "source": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
    "version": 1,
    "command": "python viz/export_monochrome.py",
    "note": "Monochrome photographs/JPEG90; vector primitives and alpha masks retained. Colour video unchanged.",
}
manifest["files"] = [identity(Path(f["path"])) for f in manifest["files"]]
json_write(out / "manifest.json", manifest)
for name in [
    "stage_pipeline.pdf",
    "gallery_main.pdf",
    "gallery_appendix.pdf",
    "end_to_end.pdf",
    "manifest.json",
]:
    shutil.copy2(out / name, Path("docs/figures/final") / name)
print("Printed exports monochrome; colour video unchanged.")
