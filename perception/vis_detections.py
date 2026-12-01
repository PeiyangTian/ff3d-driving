"""Run Grounding DINO + SAM 2 on a clip and draw boxes and masks. Usage: python vis_detections.py <img_dir> [n_frames]"""
import glob, os, sys
import numpy as np
import torch
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from transformers import AutoProcessor, AutoModelForZeroShotObjectDetection
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor

ROOT = os.environ.get("FF3D_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
img_dir = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
imgs = sorted(glob.glob(f"{img_dir}/*.jpg"))[:n]
out_dir = f"{ROOT}/outputs/{os.path.basename(img_dir.rstrip('/'))}"
os.makedirs(out_dir, exist_ok=True)
dev = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
COLORS = {"car": (0.12, 0.47, 0.71), "pedestrian": (1.0, 0.5, 0.05)}

proc = AutoProcessor.from_pretrained("IDEA-Research/grounding-dino-base")
det = AutoModelForZeroShotObjectDetection.from_pretrained("IDEA-Research/grounding-dino-base").to(dev)
sam = SAM2ImagePredictor(build_sam2("configs/sam2.1/sam2.1_hiera_l.yaml", f"{ROOT}/weights/sam2.1_hiera_large.pt", device=dev))


def detect(img):
    inputs = proc(images=img, text="car. pedestrian.", return_tensors="pt").to(dev)
    with torch.no_grad():
        r = proc.post_process_grounded_object_detection(
            det(**inputs), inputs.input_ids, threshold=0.35, text_threshold=0.25,
            target_sizes=[img.size[::-1]])[0]
    boxes = r["boxes"].cpu().numpy()
    if not len(boxes):
        return boxes, [], r["scores"].cpu().numpy(), np.zeros((0, img.size[1], img.size[0]), bool)
    sam.set_image(np.array(img))
    masks = sam.predict(box=boxes, multimask_output=False)[0]
    masks = masks.reshape(len(boxes), *masks.shape[-2:]).astype(bool)
    return boxes, r["text_labels"], r["scores"].cpu().numpy(), masks


def draw(ax, img, boxes, labels, scores, masks, fontsize):
    canvas = np.asarray(img).astype(float) / 255
    for m, lab in zip(masks, labels):
        canvas[m] = 0.55 * canvas[m] + 0.45 * np.array(COLORS.get(lab, (0.2, 0.7, 0.2)))
    ax.imshow(canvas)
    for (x0, y0, x1, y1), lab, s in zip(boxes, labels, scores):
        c = COLORS.get(lab, (0.2, 0.7, 0.2))
        ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, color=c, lw=2))
        ax.text(x0, y0 - 4, f"{lab} {s:.2f}", color="white", fontsize=fontsize,
                bbox=dict(facecolor=c, edgecolor="none", pad=1.5))
    ax.axis("off")


results = []
for p in imgs:
    img = Image.open(p).convert("RGB")
    results.append((img, *detect(img)))
    print(os.path.basename(p), {l: list(results[-1][2]).count(l) for l in COLORS})

fig, ax = plt.subplots(figsize=(16, 9))
draw(ax, *results[0], fontsize=11)
ax.set_title(f"{os.path.basename(img_dir)} frame 0: Grounding DINO boxes + SAM 2 masks", fontsize=13)
fig.savefig(f"{out_dir}/frame00_detections.png", dpi=100, bbox_inches="tight")

cols = 4
rows = (len(results) + cols - 1) // cols
fig, axes = plt.subplots(rows, cols, figsize=(5 * cols, 2.9 * rows))
for i, ax in enumerate(np.atleast_1d(axes).ravel()):
    if i < len(results):
        draw(ax, *results[i], fontsize=6)
        ax.set_title(f"frame {i}", fontsize=9)
    else:
        ax.axis("off")
fig.tight_layout()
fig.savefig(f"{out_dir}/all_frames_detections.png", dpi=110, bbox_inches="tight")
print("saved to", out_dir)
