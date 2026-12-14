"""Training arrays use NumPy strings; nuScenes requires a native Python str."""

import sys
from pathlib import Path

import numpy as np
from nuscenes.eval.detection.data_classes import DetectionBox

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "training"))
from surround_train import box, suppress


def test_numpy_sample_token_deserializes():
    token = np.str_("a" * 32)
    candidate = box(
        token,
        np.asarray([1.0, 2.0, 3.0]),
        np.str_("car"),
        np.float64(0.9),
        np.str_("CAM_FRONT"),
    )
    assert type(candidate["sample_token"]) is str
    results = suppress({str(token): [candidate]}, 0)
    converted = DetectionBox.deserialize(results[str(token)][0])
    assert type(converted.sample_token) is str
    assert converted.sample_token == str(token)


if __name__ == "__main__":
    test_numpy_sample_token_deserializes()
    print("NumPy sample-token/devkit regression check passed")
