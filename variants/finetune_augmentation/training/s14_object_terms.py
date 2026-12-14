"""Scale-invariant teacher gradients and camera-z ray/box surface supervision."""
import os
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F


def log_gradients(depth):
    x = depth.float().clamp_min(1e-6).log()
    out = []
    for scale in (1, 2, 4, 8):
        y = F.avg_pool2d(x, scale, scale) if scale > 1 else x
        out.extend((y[..., 1:, :] - y[..., :-1, :], y[..., :, 1:] - y[..., :, :-1]))
    return out


def gradient_loss(student, teacher):
    return torch.stack([(a - b).abs().mean() for a, b in zip(log_gradients(student), log_gradients(teacher))]).mean()


def gradient_amplitude(teacher):
    return torch.stack([x.abs().mean() for x in log_gradients(teacher)]).mean()


def render_boxes(boxes, K, hw):
    """Nearest visible solid-box front surface and far side, original pixel centres, camera z metres.

    boxes entries: centre in camera coordinates, object-to-camera rotation, local xyz half-size.
    Ray direction has z=1, so the slab parameter is z-depth, not ray length.
    """
    h, w = hw
    near, far = np.full((h, w), np.inf, np.float32), np.full((h, w), np.inf, np.float32)
    inverse = np.linalg.inv(K)
    for centre, rotation, half in boxes:
        corners = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]) * half
        corners = corners @ rotation.T + centre
        if (corners[:, 2] <= 0).all():
            continue
        if (corners[:, 2] <= 0).any():
            x0, y0, x1, y1 = 0, 0, w, h
        else:
            pixels = corners @ K.T
            pixels = pixels[:, :2] / pixels[:, 2:]
            x0, y0 = np.maximum(np.floor(pixels.min(0)), 0).astype(int)
            x1, y1 = np.minimum(np.ceil(pixels.max(0)) + 1, [w, h]).astype(int)
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1]
        rays = np.stack([xx, yy, np.ones_like(xx)], -1) @ inverse.T
        direction = rays @ rotation
        origin = -np.asarray(centre) @ rotation
        with np.errstate(divide="ignore", invalid="ignore"):
            a, b = (-half-origin) / direction, (half-origin) / direction
        parallel = np.abs(direction) < 1e-12
        inside = np.abs(origin) <= half
        low = np.where(parallel, np.where(inside, -np.inf, np.inf), np.minimum(a, b))
        high = np.where(parallel, np.where(inside, np.inf, -np.inf), np.maximum(a, b))
        enter, leave = low.max(-1), high.min(-1)
        surface = np.where(enter > 1e-4, enter, leave)
        valid = (leave >= np.maximum(enter, 0)) & (surface > 1e-4) & np.isfinite(surface)
        dest = near[y0:y1, x0:x1]
        take = valid & (surface < dest)
        dest[take] = surface[take]
        far[y0:y1, x0:x1][take] = leave[take]
    flat = np.flatnonzero(np.isfinite(near))
    return flat, near.flat[flat].copy(), far.flat[flat].copy()


def object_targets(item, config):
    assert item["scene"] in config["train_scenes"] and item["scene"] not in config["traincal_scenes"]
    path = Path(config["run"]) / "box_surfaces" / f"{item['clip']}.npz"
    if path.exists():
        with np.load(path) as data:
            return data["index"], data["near"], data["far"]
    from nuscenes.utils.geometry_utils import BoxVisibility
    from nuscenes_io import nusc
    _, boxes, _ = nusc().get_sample_data(item["ref_token"], box_vis_level=BoxVisibility.ANY)
    shapes = [(b.center, b.rotation_matrix, np.asarray(b.wlh)[[1, 0, 2]] / 2) for b in boxes]
    index, near, far = render_boxes(shapes, item["K"], item["rgb"].shape[-2:])
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = str(path) + ".tmp.npz"
    np.savez_compressed(temporary, index=index, near=near, far=far)
    os.replace(temporary, path)
    return index, near, far


def metric_loss(depth, item, objects=None):
    uv = np.round(item["uv"]).astype(int)
    z = item["z"]
    flat = uv[:, 1] * depth.shape[-1] + uv[:, 0]
    removed = 0
    if objects is not None:
        index, near, far = objects
        pos = np.searchsorted(index, flat)
        hit = pos < len(index)
        safe = np.minimum(pos, max(0, len(index)-1))
        if len(index):
            hit &= index[safe] == flat
            reject = hit & ((z < near[safe] - 1) | (z > far[safe] + 1))
            removed = int(reject.sum())
            flat, z = flat[~reject], z[~reject]
    device = depth.device
    prediction = depth[0, 0].flatten()[torch.as_tensor(flat, device=device)].float()
    target = torch.as_tensor(z, device=device)
    residual = (prediction.clamp_min(1e-6).log() - target.log()).abs().sum()
    count = len(z)
    if objects is not None:
        index, near, _ = objects
        p = depth[0, 0].flatten()[torch.as_tensor(index, device=device)].float()
        t = torch.as_tensor(near, device=device)
        residual = residual + (p.clamp_min(1e-6).log() - t.log()).abs().sum()
        count += len(index)
    assert count > 0
    return residual / count, {"lidar_kept": len(z), "lidar_removed": removed,
                               "box_pixels": len(objects[0]) if objects is not None else 0}
