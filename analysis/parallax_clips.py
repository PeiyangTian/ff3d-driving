"""Frame variants of the standard clips for experiment E8 (stream S12): how many frames, how far apart, in what order.

Writes outputs/<set>/s12/clips_<variant>.json (clips.json format, docs/interfaces.md) for every variant:
  n1, n2, n4, n8  the last n frames of the standard clip (8 CAM_FRONT frames at 12 Hz ending at the keyframe);
                  n8 is the standard input and the positive control for the wrappers
  s2, s4          8 frames taking every 2nd / 4th CAM_FRONT image (6 Hz, 1.2 s; 3 Hz, 2.3 s), ending at the same
                  reference keyframe
  shuf            the standard 8 frames with the 7 context frames fed in a fixed random order (not the identity)
All variants keep the clip id, the reference token and ref_index = 7, so masks, ground truth and the lifted runs
line up. A clip is kept only if every variant has all its frames, in the same scene and on disk, so every
comparison is paired; clips_common.json holds the unchanged base records of the kept clips.
Added record keys: `variant`, `stride`, `frames_used` (indices into sample_data_tokens the model sees, time
order) and `context_order` (the context indices in the order they are fed; the reference goes where the model
expects it: first for VGGT, last for CUT3R and Pi3).
Usage: python analysis/parallax_clips.py [base clips.json]   (default: FF3D_CLIPS or outputs/<set>/clips.json)"""
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from nuscenes_io import OUT, nusc

VARIANTS = {"n1": (1, 1), "n2": (2, 1), "n4": (4, 1), "n8": (8, 1), "s2": (8, 2), "s4": (8, 4), "shuf": (8, 1)}
FRAMES = 8
SEED = 543


def shuffle_order(clip_id, n_context=FRAMES - 1, seed=SEED):
    """A fixed permutation of the context indices per clip, never the time order."""
    rng = np.random.default_rng(int.from_bytes(hashlib.sha256(f"{seed}:{clip_id}".encode()).digest()[:4], "big"))
    while True:
        order = [int(i) for i in rng.permutation(n_context)]
        if order != list(range(n_context)):
            return order


def strided_tokens(n, ref_token, stride, frames=FRAMES):
    """Tokens of `frames` images taking every `stride`-th CAM_FRONT image, ending at ref_token; None if the scene
    starts earlier."""
    scene = n.get("sample", n.get("sample_data", ref_token)["sample_token"])["scene_token"]
    tokens = [ref_token]
    while len(tokens) < frames:
        token = tokens[0]
        for _ in range(stride):
            token = n.get("sample_data", token)["prev"]
            if not token or n.get("sample", n.get("sample_data", token)["sample_token"])["scene_token"] != scene:
                return None
        tokens.insert(0, token)
    return tokens


def variants_of(n, clip):
    """{variant: record} for one base clip, or None if any variant lacks a frame."""
    tokens, ref = clip["sample_data_tokens"], clip["ref_index"]
    assert ref == len(tokens) - 1 == FRAMES - 1, "variants assume 8 frames with the reference last"
    out = {}
    for name, (count, stride) in VARIANTS.items():
        chosen = tokens if stride == 1 else strided_tokens(n, tokens[ref], stride)
        if chosen is None:
            return None
        if stride == 1:  # the walk must reproduce the base clip, or the base list is not what we assume
            assert strided_tokens(n, tokens[ref], 1) == tokens, clip["clip_id"]
        used = list(range(FRAMES - count, FRAMES))
        context = shuffle_order(clip["clip_id"]) if name == "shuf" else used[:-1]
        out[name] = dict(clip, sample_data_tokens=chosen, variant=name, stride=stride, frames_used=used,
                         context_order=context)
    return out


def on_disk(n, record):
    return all(Path(n.get_sample_data_path(record["sample_data_tokens"][i])).is_file() for i in record["frames_used"])


def main():
    base_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json")
    with open(base_path) as f:
        base = json.load(f)  # not load_clips(): the lists must cover the whole base list, never one shard
    n = nusc()
    lists, kept, dropped = {v: [] for v in VARIANTS}, [], {}
    for clip in base:
        variants = variants_of(n, clip)
        reason = "scene starts too late" if variants is None else None
        if variants is not None and not all(on_disk(n, r) for r in variants.values()):
            reason = "image missing on disk"
        if reason:
            dropped[clip["clip_id"]] = reason
            continue
        kept.append(clip)
        for v, record in variants.items():
            lists[v].append(record)
    out_dir = Path(OUT) / "s12"
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, records in [("common", kept)] + [(v, r) for v, r in lists.items()]:
        tmp = out_dir / f"clips_{name}.json.tmp"
        tmp.write_text(json.dumps(records, indent=1) + "\n")
        tmp.replace(out_dir / f"clips_{name}.json")
    summary = {"base": os.path.abspath(base_path), "base_sha256": hashlib.sha256(Path(base_path).read_bytes()).hexdigest(),
                   "base_clips": len(base), "kept": len(kept), "kept_scenes": len({c["scene"] for c in kept}),
                   "dropped": dropped, "variants": VARIANTS, "seed": SEED}
    (out_dir / "clips_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    reasons = {r: sum(v == r for v in dropped.values()) for r in set(dropped.values())}
    print(f"{len(kept)}/{len(base)} clips from {summary['kept_scenes']} scenes kept for all variants; dropped: {reasons}")


if __name__ == "__main__":
    main()
