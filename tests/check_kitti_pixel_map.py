"""Positive control for eval/depth_kitti.py model_pixels: put bright markers at known pixels of a KITTI-sized
image, run a model's own image loader on it, find the markers in the model input, and compare with where
model_pixels says they go. Needs the shared environment and FF3D_ROOT/repos; no GPU.
pi3 (S5 .venv): the adapter's own input size and LANCZOS resize. unidepth_v2 (S5 .venv-unidepth): the markers
go through infer()'s padding and resize and then through its own _postprocess back to the image grid (the
cached depth is restored to the original size), so they must come back where they started.
Usage: python tests/check_kitti_pixel_map.py <vggt | cut3r | mast3r | monst3r | dav2_metric | pi3 | unidepth_v2> [W H]"""
import os
import sys
import tempfile
import types

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "eval"), os.path.join(HERE, "..", "datasets")]
from depth_kitti import model_pixels  # noqa: E402
from nuscenes_io import ROOT  # noqa: E402

model = sys.argv[1]
W, H = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1226, 370)
us, vs = np.meshgrid(np.linspace(60, W - 60, 9).round(), np.linspace(40, H - 40, 5).round())
markers = np.stack([us.ravel(), vs.ravel()], 1)
img = np.zeros((H, W, 3), np.uint8)
for u, v in markers.astype(int):
    img[v - 2:v + 3, u - 2:u + 3] = 255  # 5x5 square centred on pixel (u, v)

with tempfile.TemporaryDirectory() as d:
    path = f"{d}/m.png"
    Image.fromarray(img).save(path)
    if model.startswith("pi3"):
        sys.path[:0] = [os.path.join(HERE, "..", "geometry")]
        from recon_pi3 import input_size
        x = np.asarray(Image.open(path).convert("RGB").resize(input_size(W, H), Image.Resampling.LANCZOS), float).mean(2)
    elif model == "unidepth_v2":
        import torch
        sys.path[:0] = [f"{ROOT}/repos/s5_unidepth"]
        from unidepth.models import UniDepthV2
        from unidepth.models.unidepthv2.unidepthv2 import get_paddings, get_resize_factor
        import kitti_io
        net = UniDepthV2.from_pretrained(f"{ROOT}/weights/s5_unidepth_v2").eval()
        net.resolution_level = 9
        c, level = net.shape_constraints, 9  # resolution level used by geometry/recon_unidepth_v2.py
        paddings, padded = get_paddings((H, W), c["ratio_bounds"])
        interval = (c["pixels_max"] - c["pixels_min"]) / 10
        factor, model_hw = get_resize_factor(padded, (c["pixels_min"] + level * interval, c["pixels_min"] + (level + 1) * interval))
        seq = {(1226, 370): "08", (1241, 376): "01"}[(W, H)]
        K = kitti_io.calib(seq)["K"].astype(np.float32)
        captured = {}

        def capture(self, inputs, image_metas):
            # Exercise the real infer() padding, K conversion and postprocess without a neural forward.
            captured["K"] = inputs["camera"].K.detach().cpu().numpy().reshape(3, 3)
            captured["hw"] = tuple(inputs["image"].shape[-2:])
            t = inputs["image"].float()
            return inputs, {"points": t, "confidence": t[:, :1], "rays": torch.ones_like(t),
                            "intrinsics": inputs["camera"].K.reshape(1, 3, 3), "depth_features": t[:, :1]}

        net.encode_decode = types.MethodType(capture, net)
        pred = net.infer(torch.from_numpy(img).permute(2, 0, 1), torch.from_numpy(K.copy()), normalize=False)
        # infer returns the last point coordinate as depth, so all three marker channels are identical.
        x = pred["depth"][0, 0].numpy()
        expected_K = K.copy()
        expected_K[:2, 2] += [paddings[0], paddings[2]]
        expected_K[:2] *= factor
        assert captured["hw"] == tuple(model_hw)
        assert np.allclose(captured["K"], expected_K, atol=1e-4)
        assert np.allclose(pred["intrinsics"].numpy().reshape(3, 3), K, atol=1e-4)
        sx, sy = model_hw[1] / padded[1], model_hw[0] / padded[0]
        print(f"unidepth_v2 calibrated K (seq {seq}): {K.tolist()}; internal K: {captured['K'].tolist()}")
        print(f"unidepth_v2 official K factor {factor:.9f}; actual image scales x={sx:.9f}, y={sy:.9f}; "
              f"focal mismatch x={100 * (factor / sx - 1):+.6f}%, y={100 * (factor / sy - 1):+.6f}%")
        print(f"unidepth_v2: padded {padded[::-1]}, model input {model_hw[::-1]}, restored {x.shape[::-1]}")
    elif model.startswith("vggt"):
        from vggt.utils.load_fn import load_and_preprocess_images
        x = load_and_preprocess_images([path])[0].numpy().mean(0)
    elif model == "dav2_metric":
        from transformers import AutoImageProcessor
        proc = AutoImageProcessor.from_pretrained("depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf")
        x = proc(images=Image.open(path), return_tensors="np")["pixel_values"][0].mean(0)
    else:
        if model == "cut3r":
            sys.path[:0] = [f"{ROOT}/repos/CUT3R"]
            from src.dust3r.utils.image import load_images
        elif model == "mast3r":
            sys.path[:0] = [f"{ROOT}/repos/mast3r", f"{ROOT}/repos/mast3r/dust3r"]
            from dust3r.utils.image import load_images
        else:
            sys.path[:0] = [f"{ROOT}/repos/monst3r"]
            from dust3r.utils.image import load_images
        x = load_images([path], size=512, verbose=False)[0]["img"][0].numpy().mean(0)

h, w = x.shape
blobs, n = ndimage.label(x > (x.min() + x.max()) / 2)
found = np.array(ndimage.center_of_mass(x - x.min(), blobs, range(1, n + 1)))[:, ::-1]  # (x, y)
xi, yi, ok, (sx, sy, x0, y0) = model_pixels(model, (h, w), (W, H), markers)
expected = np.stack([(markers[:, 0] + 0.5) * sx - 0.5 - x0, (markers[:, 1] + 0.5) * sy - 0.5 - y0], 1)[ok]
err = np.array([np.min(np.hypot(*(found - e).T)) for e in expected])
print(f"{model}: input {W}x{H} -> model {w}x{h}; {len(found)} markers found, {ok.sum()} expected inside; "
      f"distance to the nearest found marker: max {err.max():.2f} px, mean {err.mean():.2f} px (model pixels)")
sys.exit(0 if len(found) == ok.sum() and err.max() < 1.0 else 1)
