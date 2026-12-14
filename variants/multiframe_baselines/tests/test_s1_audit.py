"""Synthetic structural cache checks; invalid pixels are reported without changing model output."""
from pathlib import Path
import sys
import tempfile

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "setup"))
from s1_stage import audit_caches  # noqa: E402


def test_depth_audit():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        clips = [dict(clip_id="one", sample_data_tokens=list(range(8)))]
        for model in ("vggt", "cut3r", "mast3r", "monst3r", "dav2_metric"):
            target = root / "recon" / model
            target.mkdir(parents=True)
            np.savez(target / "one.npz", depth=np.ones((2, 2), np.float32))
        masks = root / "masks/oracle_gt"
        masks.mkdir(parents=True)
        np.savez(masks / "one.npz", masks=np.zeros((8, 1, 2, 2), bool))
        target = root / "recon/monst3r/one.npz"
        np.savez(target, depth=np.array([[1., -1.], [0., 2.]], np.float32))
        result = audit_caches(clips, root, ["oracle_gt"], 2)["recon/monst3r"]
        assert result["pixels"] == 4 and result["nonpositive_pixels"] == 2
        assert result["clips_with_nonpositive_depth"][0]["clip_id"] == "one"
        for invalid in (np.full((2, 2), -1., np.float32), np.array([[1., np.nan], [1., 1.]])):
            np.savez(target, depth=invalid)
            try:
                audit_caches(clips, root, ["oracle_gt"], 2)
            except ValueError as exc:
                assert "Invalid depth" in str(exc)
            else:
                raise AssertionError("Unusable or nonfinite depth must block cache readiness")


if __name__ == "__main__":
    test_depth_audit()
    print("1 structural audit test passed")
