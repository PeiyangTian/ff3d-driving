"""Clips and LiDAR targets for fine-tuning, read from the per-scene files of training/make_targets.py.

An item is (clip index, n): the last n frames of the clip, ordered as geometry/recon_vggt.py orders them
(reference frame first, then the older frames in time order), preprocessed with VGGT's own
load_and_preprocess_images (518 px wide). Targets are the LiDAR points of the reference frame as flat indices into
the (h, w) depth map, their z-depth and class code."""
import os

import numpy as np
import torch
from common import model_pixel_index


def scene_files(target_dir, scenes):
    return [f"{target_dir}/{s}.npz" for s in scenes if os.path.exists(f"{target_dir}/{s}.npz")]


class Clips(torch.utils.data.Dataset):
    def __init__(self, files, dataroot, every=1, max_clips=None, augment=False, model_hw=(294, 518)):
        self.dataroot, self.augment, self.model_hw = dataroot, augment, model_hw
        self.clip_ids, self.scenes, self.paths, self.idx, self.z, self.cls, self.poses = [], [], [], [], [], [], []
        for f in files:
            d = np.load(f)
            o = d["offsets"]
            size = tuple(int(v) for v in d["size"])
            flat = model_pixel_index(d["uv"], size, model_hw)
            for i in range(0, len(d["clip_ids"]), every):
                self.clip_ids.append(str(d["clip_ids"][i]))
                self.scenes.append(str(d["scene"]))
                self.paths.append([str(p) for p in d["paths"][i]])
                self.idx.append(flat[o[i]:o[i + 1]])
                self.z.append(d["z"][o[i]:o[i + 1]])
                self.cls.append(d["cls"][o[i]:o[i + 1]])
                self.poses.append(d["cam_to_global"][i])
        if max_clips:
            for a in ("clip_ids", "scenes", "paths", "idx", "z", "cls", "poses"):
                setattr(self, a, getattr(self, a)[:max_clips])
        self.n_points = int(sum(len(z) for z in self.z))

    def __len__(self):
        return len(self.clip_ids)

    def __getitem__(self, item):
        from vggt.utils.load_fn import load_and_preprocess_images
        if isinstance(item, tuple):
            i, n = item[:2]
            augmentation_seed = item[2] if len(item) == 3 else None
        else:
            i, n, augmentation_seed = item, len(self.paths[item]), None
        paths = self.paths[i][-n:]
        order = [n - 1] + list(range(n - 1))  # VGGT's first image defines the reference frame
        images = load_and_preprocess_images([f"{self.dataroot}/{paths[j]}" for j in order])
        assert tuple(images.shape[-2:]) == self.model_hw, images.shape
        if self.augment:
            images = colour_jitter(images, np.random.default_rng(augmentation_seed))
        # odometry in the same frame order as the images
        poses = self.poses[i][-n:][order]
        return dict(images=images, idx=torch.from_numpy(self.idx[i]), z=torch.from_numpy(self.z[i]),
                    cls=torch.from_numpy(self.cls[i]), poses=torch.from_numpy(poses), item=i)


def colour_jitter(images, rng, brightness=0.15, contrast=0.15, saturation=0.15):
    """One random brightness, contrast and saturation change for all frames of a clip (they come from the
    same camera a fraction of a second apart). No flips or crops: they would change the geometry."""
    b, c, s = (1 + rng.uniform(-v, v) for v in (brightness, contrast, saturation))
    x = images * b
    mean = x.mean(dim=(1, 2, 3), keepdim=True)
    x = (x - mean) * c + mean
    grey = (0.299 * x[:, 0:1] + 0.587 * x[:, 1:2] + 0.114 * x[:, 2:3])
    x = (x - grey) * s + grey
    return x.clamp(0, 1)


def collate(batch):
    return dict(images=torch.stack([b["images"] for b in batch]), idx=[b["idx"] for b in batch],
                z=[b["z"] for b in batch], cls=[b["cls"] for b in batch], poses=[b["poses"] for b in batch],
                item=[b["item"] for b in batch])


def epoch_batches(n_items, epoch, seed, frames_per_batch, min_frames, max_frames):
    """The batches of one epoch as lists of (clip index, n), deterministic in (seed, epoch) so that a resumed
    run continues the same sequence. n is drawn per batch (one n for all clips of a batch, as the aggregator
    needs) and the batch holds frames_per_batch // n clips, so every step costs about the same."""
    rng = np.random.default_rng([seed, epoch])
    order, batches, pos = rng.permutation(n_items), [], 0
    while pos < n_items:
        n = int(rng.integers(min_frames, max_frames + 1))
        b = max(1, frames_per_batch // n)
        # Per-clip seeds make augmentation identical after resume and independent of worker scheduling.
        batches.append([(int(i), n, int(np.random.SeedSequence([seed, epoch, int(i)]).generate_state(
            1, dtype=np.uint64)[0])) for i in order[pos:pos + b]])
        pos += b
    return batches
