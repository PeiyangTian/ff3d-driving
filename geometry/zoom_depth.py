"""Training-free pinhole crops and log-depth stitching for frozen UniDepth V2.

No target depth, masks, poses or labels enter this module. Crops retain camera
axes and metric z units; only the principal point changes before official infer.
"""
import math

import numpy as np


def crop_intrinsics(K, box):
    x, y, _, _ = box
    transform = np.array([[1., 0., -x], [0., 1., -y], [0., 0., 1.]])
    return transform @ np.asarray(K)


def tile_boxes(hw, K, variant):
    h, w = hw
    if variant == "Z2":
        th, tw, n = round(h / 2), round(w / 2), 3
        ys = np.rint(np.linspace(0, h - th, n)).astype(int)
    elif variant == "Z3":
        th, tw, n = round(h / 3), round(w / 3), 5
        # Fixed calibration-only band; for a level pinhole camera its centre is
        # the horizon. No object boxes or validation observations set the band.
        ys = [int(np.clip(round(float(K[1, 2]) - th / 2), 0, h - th))]
    else:
        raise ValueError(variant)
    xs = np.rint(np.linspace(0, w - tw, n)).astype(int)
    return [(int(x), int(y), int(x + tw), int(y + th)) for y in ys for x in xs]


def taper(hw):
    h, w = hw
    y = np.sin(np.pi * (np.arange(h) + .5) / h) ** 2
    x = np.sin(np.pi * (np.arange(w) + .5) / w) ** 2
    return (y[:, None] * x[None, :]).astype(np.float32)


def blend_log(base, boxes, depths, band=False):
    """Positive sine-squared border weights; Z3 fades to baseline outside band."""
    base = np.asarray(base, np.float32)
    accum = np.zeros_like(base)
    total = np.zeros_like(base)
    strongest = np.zeros_like(base)
    for (x0, y0, x1, y1), depth in zip(boxes, depths):
        depth = np.asarray(depth, np.float32)
        assert depth.shape == (y1 - y0, x1 - x0)
        assert np.isfinite(depth).all() and (depth > 0).all()
        weight = taper(depth.shape)
        accum[y0:y1, x0:x1] += weight * np.log(depth)
        total[y0:y1, x0:x1] += weight
        strongest[y0:y1, x0:x1] = np.maximum(strongest[y0:y1, x0:x1], weight)
    covered = total > 0
    out = np.log(base)
    tile_log = accum[covered] / total[covered]
    if band:
        alpha = strongest[covered]
        out[covered] = alpha * tile_log + (1 - alpha) * out[covered]
    else:
        assert covered.all(), "Z2 must cover the original image"
        out[covered] = tile_log
    return np.exp(out).astype(np.float32)


def shape_record(hw, K, constraints, level=9):
    """Reproduce official aspect padding and 14-pixel ceil, including rounding."""
    h, w = hw
    low_ratio, high_ratio = constraints["ratio_bounds"]
    target_ratio = np.clip(w / h, low_ratio, high_ratio)
    if w / h > target_ratio:
        ph, pw = int(w / target_ratio), w
    else:
        ph, pw = h, int(h * target_ratio)
    interval = (constraints["pixels_max"] - constraints["pixels_min"]) / 10
    low = constraints["pixels_min"] + level * interval
    high = low + interval
    factor = math.sqrt(np.clip(ph * pw, low, high) / (ph * pw))
    nh = math.ceil(int(ph * factor) / 14) * 14
    nw = math.ceil(int(pw * factor) / 14) * 14
    left, top = (pw - w) // 2, (ph - h) // 2
    # Mean angular sampling across the field, plus the local rate at the axis.
    fx, fy, cx, cy = K[0, 0], K[1, 1], K[0, 2], K[1, 2]
    hfov = np.degrees(np.arctan((w - cx) / fx) - np.arctan(-cx / fx))
    vfov = np.degrees(np.arctan((h - cy) / fy) - np.arctan(-cy / fy))
    return dict(model_hw=[nh, nw], padded_hw=[ph, pw], padding_left_top=[left, top],
                official_K_scale=factor, actual_xy_scale=[nw / pw, nh / ph],
                fov_degrees=[float(hfov), float(vfov)],
                mean_pixels_per_degree=[float(nw / pw * w / hfov), float(nh / ph * h / vfov)],
                axis_pixels_per_degree=[float(fx * nw / pw * np.pi / 180),
                                       float(fy * nh / ph * np.pi / 180)])


def cluster_samples(values, codes, weights, kind="median"):
    """Exact bootstrap means/medians without a draws-by-pixels allocation.

    Median ranks are located by binary search in the pooled order statistics.
    Per-scene searchsorted gives the exact weighted CDF, including tied values.
    """
    values, codes = np.asarray(values, float), np.asarray(codes, int)
    good = np.isfinite(values)
    values, codes = values[good], codes[good]
    if not len(values):
        return np.nan, np.full(len(weights), np.nan)
    counts = np.bincount(codes, minlength=weights.shape[1])
    totals = weights @ counts
    if kind == "mean":
        sums = np.bincount(codes, weights=values, minlength=weights.shape[1])
        return float(values.mean()), np.divide(weights @ sums, totals,
            out=np.full(len(weights), np.nan), where=totals > 0)
    assert kind == "median"
    ordered = np.sort(values)
    grouped = values[np.argsort(codes, kind="stable")]
    by_scene = [np.sort(a) for a in np.split(grouped, np.cumsum(counts)[:-1])]

    def kth(rank):
        lo, hi = np.zeros(len(weights), int), np.full(len(weights), len(ordered) - 1, int)
        for _ in range(math.ceil(math.log2(len(ordered))) + 1):
            mid = (lo + hi) // 2
            pivots = ordered[mid]
            cdf = np.zeros(len(weights), np.int64)
            for i, scene in enumerate(by_scene):
                if len(scene):
                    cdf += weights[:, i] * np.searchsorted(scene, pivots, side="right")
            greater = cdf > rank
            hi = np.where(greater, mid, hi)
            lo = np.where(greater, lo, np.minimum(mid + 1, hi))
        return ordered[lo]

    result = (kth((totals - 1) // 2) + kth(totals // 2)) / 2
    return float(np.median(values)), np.where(totals > 0, result, np.nan)
