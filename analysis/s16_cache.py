"""Required Metric3D/S10 cache contract and strict overlap comparison; no GPU access."""
import json
import zipfile

import numpy as np

REQUIRED = {"depth", "seconds", "vram_mb", "metadata_json"}


def inspect_cache(path, ref_index=None):
    """Read the depth header and scalar provenance without decompressing the depth array."""
    with zipfile.ZipFile(path) as z:
        assert {name+".npy" for name in REQUIRED} <= set(z.namelist()), f"missing cache keys: {path}"
        with z.open("depth.npy") as f:
            version = np.lib.format.read_magic(f)
            if version == (1, 0):
                shape, fortran, dtype = np.lib.format.read_array_header_1_0(f)
            else:
                assert version == (2, 0), f"unsupported depth NPY version {version}"
                shape, fortran, dtype = np.lib.format.read_array_header_2_0(f)
    with np.load(path, allow_pickle=False) as d:
        metadata = json.loads(str(d["metadata_json"].item()))
        seconds, vram_mb = float(d["seconds"]), float(d["vram_mb"])
    assert len(shape) == 2 and min(shape) > 0 and dtype == np.dtype("float32"), f"invalid depth header: {path}"
    assert not fortran, f"unexpected array order: {path}"
    assert metadata["depth_type"] == "z" and "metres" in metadata["units"], f"wrong units/type: {path}"
    assert metadata["model"] == "metric3d_v2", f"wrong model: {path}"
    assert list(shape[::-1]) == metadata["original_wh"] == metadata["saved_wh"], f"not original resolution: {path}"
    if ref_index is not None:
        assert metadata["input_order"] == [ref_index], f"not reference-only: {path}"
    assert np.isfinite(seconds) and seconds >= 0 and np.isfinite(vram_mb) and vram_mb >= 0
    return {"shape": list(shape), "dtype": str(dtype), "seconds": seconds, "vram_mb": vram_mb,
            "metadata": metadata}


def exact_depth(first, second):
    with np.load(first, allow_pickle=False) as a, np.load(second, allow_pickle=False) as b:
        x, y = a["depth"], b["depth"]
        assert x.dtype == y.dtype and x.shape == y.shape, "depth shape/dtype mismatch"
        assert np.isfinite(x).all() and np.isfinite(y).all(), "nonfinite depth"
        equal = bool(np.array_equal(x, y))
        maximum = float(np.max(np.abs(x.astype(float)-y.astype(float))))
    assert equal, f"depth is not exactly equal; maximum absolute difference {maximum} m"
    return {"exact_equal": equal, "maximum_absolute_difference_m": maximum}
