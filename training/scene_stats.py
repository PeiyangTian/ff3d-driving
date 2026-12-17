"""Scene-bootstrap tables from the standard scorer's object rows; no model or dataset access."""
import numpy as np
from metrics import cluster_bootstrap

BOOT, SEED = 1000, 543


def interval(groups, fn):
    return list(cluster_bootstrap(groups, fn, n_boot=BOOT, seed=SEED))


def groups(rows, scenes, field):
    return [np.array([r[field] for r in rows if r["scene"] == s], dtype=float) for s in scenes]


def finite_median(values):
    values = values[np.isfinite(values)]
    return float(np.median(values)) if len(values) else float("nan")


def defined_mean(values):
    return float(np.mean(values)) if len(values) else float("nan")


def row_stats(rows, scenes):
    result = dict(n=len(rows), n_lifted=int(sum(np.isfinite(r["err"]) for r in rows)),
                  n_scenes_with_objects=len({r["scene"] for r in rows}), n_scene_clusters=len(scenes))
    for field in ("hit@0.5", "hit@1", "hit@2", "hit@4", "err"):
        fn = finite_median if field == "err" else defined_mean
        result[field] = dict(value=float(fn(np.array([r[field] for r in rows]))), ci=interval(groups(rows, scenes, field), fn))
    return result


def pair_stats(a, b, scenes):
    assert [(r["clip"], r["ann_token"]) for r in a] == [(r["clip"], r["ann_token"]) for r in b]
    result = dict(n=len(a), n_scene_clusters=len(scenes))
    for field in ("hit@0.5", "hit@1", "hit@2", "hit@4", "err"):
        ga, gb = groups(a, scenes, field), groups(b, scenes, field)
        fn = finite_median if field == "err" else defined_mean
        def stat(x, y):
            return fn(x) - fn(y)
        result[field] = dict(value=float(stat(np.array([r[field] for r in a]), np.array([r[field] for r in b]))),
                             ci=interval(list(zip(ga, gb)), stat))
    return result
