"""Write outputs/masks/<source>/<clip_id>.npz for every clip (format in docs/interfaces.md).
Only the reference frame is filled for now: there is no tracking yet, so the other frames stay empty
with score 0.
  gdino_sam2: Grounding DINO boxes -> SAM 2 masks (same settings as vis_detections.py)
  oracle_gt:  ground-truth 3D boxes projected to 2D -> SAM 2 masks. Every scored object gets a mask, so
              localization error can be measured without the detector's misses.
Usage: python perception/export_masks.py <gdino_sam2|oracle_gt> [clips.json]"""
import os
import sys

import numpy as np
import torch
from PIL import Image
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval"]
from gt_filter import scored  # noqa: E402
from nuscenes_io import OUT, ROOT, frame, ground_truth, load_clips  # noqa: E402

source = sys.argv[1]
assert source in ("gdino_sam2", "oracle_gt"), __doc__
clips = load_clips(sys.argv[2] if len(sys.argv) > 2 else None)
dev = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
out_dir = f"{OUT}/masks/{source}"
os.makedirs(out_dir, exist_ok=True)

sam = SAM2ImagePredictor(build_sam2("configs/sam2.1/sam2.1_hiera_l.yaml", f"{ROOT}/weights/sam2.1_hiera_large.pt", device=dev))
if source == "gdino_sam2":
    from transformers import AutoModelForZeroShotObjectDetection, AutoProcessor
    proc = AutoProcessor.from_pretrained("IDEA-Research/grounding-dino-base")
    det = AutoModelForZeroShotObjectDetection.from_pretrained("IDEA-Research/grounding-dino-base").to(dev)


def detect(img):
    """Boxes (K, 4) xyxy, labels and scores from Grounding DINO. Free-text labels are mapped to our classes."""
    inputs = proc(images=img, text="car. pedestrian.", return_tensors="pt").to(dev)
    with torch.no_grad():
        r = proc.post_process_grounded_object_detection(
            det(**inputs), inputs.input_ids, threshold=0.35, text_threshold=0.25, target_sizes=[img.size[::-1]])[0]
    labels = ["car" if "car" in t else "pedestrian" if "pedestrian" in t else "" for t in r["text_labels"]]
    keep = [i for i, l in enumerate(labels) if l]
    return r["boxes"].cpu().numpy()[keep], [labels[i] for i in keep], r["scores"].cpu().numpy()[keep]


def segment(img, boxes):
    """One SAM 2 mask per box prompt, (K, H, W) bool."""
    if not len(boxes):
        return np.zeros((0, img.size[1], img.size[0]), bool)
    sam.set_image(np.array(img))
    masks = sam.predict(box=np.asarray(boxes, np.float32), multimask_output=False)[0]
    return masks.reshape(len(boxes), *masks.shape[-2:]).astype(bool)


for clip in clips:
    path = f"{out_dir}/{clip['clip_id']}.npz"
    if os.path.exists(path):
        continue
    T, ref = len(clip["sample_data_tokens"]), clip["ref_index"]
    ref_token = clip["sample_data_tokens"][ref]
    img = Image.open(frame(ref_token)["path"]).convert("RGB")
    extra = {}
    if source == "gdino_sam2":
        boxes, labels, scores = detect(img)
    else:
        gt = scored(ground_truth(ref_token))
        boxes = np.array([g["box2d"] for g in gt]).reshape(-1, 4)
        labels, scores = [g["label"] for g in gt], np.ones(len(gt))
        extra = dict(gt_ann_tokens=np.array([g["ann_token"] for g in gt]),
                     gt_instance_tokens=np.array([g["instance_token"] for g in gt]))
    K = len(boxes)
    masks = np.zeros((T, K, img.size[1], img.size[0]), bool)
    masks[ref] = segment(img, boxes)
    s = np.zeros((T, K), np.float32)
    s[ref] = scores
    np.savez_compressed(path, masks=masks, track_ids=np.arange(K), labels=np.array(labels, dtype=str),
                        scores=s, boxes=np.asarray(boxes, np.float32).reshape(-1, 4), **extra)
    print(clip["clip_id"], {l: labels.count(l) for l in ("car", "pedestrian")}, flush=True)
print("saved to", out_dir)
