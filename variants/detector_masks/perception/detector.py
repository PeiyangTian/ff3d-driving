"""Grounding DINO inference with explicit nuScenes label mapping (RGB, original-image xyxy)."""
import numpy as np
import torch

BASE_PROMPT = "car. pedestrian."
MOVABLE_PROMPT = "car. truck. bus. trailer. construction vehicle. pedestrian. motorcycle. bicycle."
ALIASES = (("construction vehicle", "construction_vehicle"), ("motorcycle", "motorcycle"),
           ("motorbike", "motorcycle"),
           ("bicycle", "bicycle"), ("traffic cone", "traffic_cone"), ("barrier", "barrier"),
           ("pedestrian", "pedestrian"), ("person", "pedestrian"), ("people", "pedestrian"),
           ("truck", "truck"), ("bus", "bus"), ("trailer", "trailer"), ("car", "car"))


def map_label(text, baseline=False):
    import re
    if baseline:
        # Preserve November's car-first free-text mapping, including ambiguous phrases.
        return "car" if "car" in text else "pedestrian" if "pedestrian" in text else None
    return next((label for phrase, label in ALIASES if re.search(r"\b" + phrase + r"\b", text.lower())), None)


class Detector:
    def __init__(self, device="cuda"):
        from transformers import AutoModelForZeroShotObjectDetection, AutoProcessor
        self.device = device
        self.processor = AutoProcessor.from_pretrained("IDEA-Research/grounding-dino-base", local_files_only=True)
        self.model = AutoModelForZeroShotObjectDetection.from_pretrained(
            "IDEA-Research/grounding-dino-base", local_files_only=True).to(device).eval()

    @torch.inference_mode()
    def propose(self, image, phrases):
        """Cache all queries for threshold fitting; disambiguate classes by phrase-token mean.

        box_scores is max lexical-token probability in each phrase; text_scores is its mean.
        Articles, punctuation and special tokens do not vote. Offsets refer to the exact caption.
        """
        prompt = ". ".join(phrases) + "."
        encoded = self.processor.tokenizer(prompt, return_offsets_mapping=True)
        spans, start = [], 0
        for phrase in phrases:
            # Ignore the article in the alternate wording so generic 'a' does not define a class.
            left = start + (2 if phrase.startswith("a ") else 0)
            spans.append([i for i, (lo, hi) in enumerate(encoded["offset_mapping"])
                          if lo >= left and hi <= start + len(phrase) and hi > lo])
            start += len(phrase) + 2
        inputs = self.processor(images=image, text=prompt, return_tensors="pt").to(self.device)
        if not all(spans) or inputs.input_ids[0].tolist() != encoded["input_ids"]:
            raise ValueError("Caption token offsets do not match model inputs")
        outputs = self.model(**inputs)
        logits = outputs.logits[0].sigmoid().float()
        bs = torch.stack([logits[:, idx].max(1).values for idx in spans], 1)
        ts = torch.stack([logits[:, idx].mean(1) for idx in spans], 1)
        cx, cy, w, h = outputs.pred_boxes[0].float().unbind(-1)
        boxes = torch.stack([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 1)
        boxes *= boxes.new_tensor([image.width, image.height, image.width, image.height])
        boxes[:, 0::2].clamp_(0, image.width)
        boxes[:, 1::2].clamp_(0, image.height)
        if not (torch.isfinite(boxes).all() and torch.isfinite(bs).all() and torch.isfinite(ts).all()):
            raise ValueError("Non-finite detector output")
        return {"boxes": boxes.cpu().numpy(), "box_scores": bs.cpu().numpy(), "text_scores": ts.cpu().numpy()}

    @torch.inference_mode()
    def detect(self, image, prompt=BASE_PROMPT, box_threshold=0.35, text_threshold=0.25):
        inputs = self.processor(images=image, text=prompt, return_tensors="pt").to(self.device)
        r = self.processor.post_process_grounded_object_detection(
            self.model(**inputs), inputs.input_ids, threshold=box_threshold,
            text_threshold=text_threshold, target_sizes=[image.size[::-1]])[0]
        labels = [map_label(t, baseline=prompt == BASE_PROMPT) for t in r["text_labels"]]
        keep = [i for i, label in enumerate(labels) if label is not None]
        return {"boxes": r["boxes"].float().cpu().numpy()[keep], "labels": np.asarray([labels[i] for i in keep], str),
                    "scores": r["scores"].float().cpu().numpy()[keep],
                    "text_labels": np.asarray([r["text_labels"][i] for i in keep], str)}
