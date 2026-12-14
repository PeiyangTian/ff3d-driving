"""Filter reference-image mask columns, including archives with no proposals."""

import numpy as np


def filter_mask_arrays(arrays, ref_index, cutoff):
    result = dict(arrays)
    keep = np.asarray(
        [
            score >= cutoff(label)
            for label, score in zip(arrays["labels"], arrays["scores"][ref_index])
        ],
        dtype=bool,
    )
    for key in ("masks", "scores"):
        result[key] = arrays[key][:, keep]
    for key in ("boxes", "labels", "track_ids"):
        result[key] = arrays[key][keep]
    return result
