"""Seeded scale/crop/flip with a single exact original-to-augmented pixel affine."""
import numpy as np
import torch
import torch.nn.functional as F


def augment(item, rng, flip_probability=0.5):
    """Keep the original training canvas; scale<1 uses mean-RGB padding before cropping.

    K'=A K preserves the original camera frame. A horizontal pixel reflection
    therefore has negative fx intentionally; no 3D axis or z-depth is reflected.
    """
    rgb = item["rgb"]
    _, h, w = rgb.shape
    scale = float(rng.uniform(0.8, 1.25))
    nh, nw = max(1, round(h*scale)), max(1, round(w*scale))
    ch, cw = max(h, nh), max(w, nw)
    pad_x, pad_y = int(rng.integers(cw-nw+1)), int(rng.integers(ch-nh+1))
    crop_x, crop_y = int(rng.integers(cw-w+1)), int(rng.integers(ch-h+1))
    flip = bool(rng.random() < flip_probability)
    canvas = torch.tensor([123.675, 116.28, 103.53], dtype=torch.float32)[:, None, None].expand(3, ch, cw).clone()
    resized = F.interpolate(rgb[None].float(), (nh, nw), mode="bilinear", align_corners=False)[0]
    canvas[:, pad_y:pad_y+nh, pad_x:pad_x+nw] = resized
    out = canvas[:, crop_y:crop_y+h, crop_x:crop_x+w]
    sx, sy = nw/w, nh/h
    affine = np.array([[sx, 0, (sx-1)/2+pad_x-crop_x],
                       [0, sy, (sy-1)/2+pad_y-crop_y], [0, 0, 1.]])
    if flip:
        out = out.flip(-1)
        affine = np.array([[-1, 0, w-1], [0, 1, 0], [0, 0, 1.]]) @ affine
    uv = np.c_[item["uv"], np.ones(len(item["uv"]))] @ affine.T
    uv = uv[:, :2]
    valid = (uv[:, 0] >= 0) & (uv[:, 0] <= w-1) & (uv[:, 1] >= 0) & (uv[:, 1] <= h-1)
    assert valid.any(), "Geometric crop has no valid LiDAR target"
    record = {"scale": scale, "resized_hw": [nh, nw], "pad_xy": [pad_x, pad_y],
              "crop_xy": [crop_x, crop_y], "flip": flip, "affine": affine.tolist(),
              "kept": int(valid.sum()), "original": len(valid)}
    return dict(item, rgb=out, uv=uv[valid].astype(np.float32), z=item["z"][valid],
                K=affine @ item["K"], geometry=record)


def below_horizon(frame):
    """Both pixels of a vertical edge lie below the calibrated world-gravity horizon."""
    w, h = frame["size"]
    rotation = frame["T_global_ego"][:3, :3] @ frame["T_ego_sensor"][:3, :3]
    up_camera = rotation.T @ np.array([0., 0., 1.])
    line = np.linalg.inv(frame["K"]).T @ up_camera
    below = line[0] * np.arange(w)[None] + line[1] * np.arange(h)[:, None] + line[2] < 0
    return below[:-1] & below[1:]
