"""Which annotated objects are scored, and which only excuse a detection.
Input is the list from datasets/nuscenes_io.ground_truth (boxes the reference camera sees)."""

EVAL_RANGE = {"car": 50.0, "pedestrian": 40.0}  # classes we score, with the nuScenes detection range limits (m)


def scored(gt):
    """Car / pedestrian, inside the official range, with at least one LiDAR or radar return (the nuScenes
    benchmark drops the rest), and with the box centre inside the image."""
    return [g for g in gt if g["label"] in EVAL_RANGE and g["range"] <= EVAL_RANGE[g["label"]]
            and g["num_pts"] > 0 and g["center_in_image"]]


def excuses(g):
    """The detector class an annotated object can explain, or None."""
    c = g["category"]
    if c.startswith("human."):
        return "pedestrian"
    if c.startswith("vehicle.") and c not in ("vehicle.bicycle", "vehicle.motorcycle"):
        return "car"
    return None


def ignorable(gt):
    """Annotated objects that are not scored but explain a detection: a car beyond 50 m, a truck found by
    the "car" prompt, a pedestrian without a LiDAR return. A detection that lands on one of them is ignored
    instead of counted as a false positive. Returned with `label` set to the class they excuse."""
    keep = {g["ann_token"] for g in scored(gt)}
    return [dict(g, label=excuses(g)) for g in gt if g["ann_token"] not in keep and excuses(g)]
