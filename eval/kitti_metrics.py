"""Statistics for eval/depth_kitti.py with no dataset access, so that tests/test_kitti.py can check them.

Intervals come from a block bootstrap: consecutive reference frames are grouped into blocks (about 100
frames of one sequence) and whole blocks are resampled, because neighbouring frames see the same objects.
Pooled point statistics keep per-block sums and a histogram of log(pred / LiDAR), so a resample is a
weighted sum and millions of points cost nothing; the median ratio is read from the histogram
(bin width 0.002 in log, i.e. 0.2%)."""
import numpy as np

LOG_EDGES = np.linspace(-3.001, 3.001, 3002)  # bins centred on multiples of 0.002, one on 0


def multiplicities(n_blocks, n_boot=1000, seed=0):
    """(n_boot, n_blocks) counts of how often each block is drawn in each resample."""
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, n_blocks, size=(n_boot, n_blocks))
    return np.stack([np.bincount(d, minlength=n_blocks) for d in draws]).astype(float)


class PointStats:
    """AbsRel, share within 1.25 and median of pred / gt, pooled over points, accumulated per block."""

    def __init__(self):
        self.blocks = {}

    def add(self, block, pred, gt):
        r = np.asarray(pred, float) / np.asarray(gt, float)
        if not len(r):
            return
        b = self.blocks.setdefault(block, dict(n=0.0, abs=0.0, d1=0.0, hist=np.zeros(len(LOG_EDGES) - 1)))
        b["n"] += len(r)
        b["abs"] += float(np.abs(r - 1).sum())
        b["d1"] += float((np.maximum(r, 1 / r) < 1.25).sum())
        b["hist"] += np.histogram(np.clip(np.log(r), -3, 3), LOG_EDGES)[0]

    @staticmethod
    def _median(hist):
        c = np.cumsum(hist, -1)
        i = np.argmax(c >= c[..., -1:] / 2, -1)
        return np.exp((LOG_EDGES[i] + LOG_EDGES[i + 1]) / 2)

    def summary(self, keys, M):
        """Point estimates and 95% intervals. `keys` fixes the block order of the multiplicity matrix M."""
        n = np.array([self.blocks[k]["n"] if k in self.blocks else 0.0 for k in keys])
        if n.sum() == 0:
            return dict(n=0)
        a = np.array([self.blocks[k]["abs"] if k in self.blocks else 0.0 for k in keys])
        d = np.array([self.blocks[k]["d1"] if k in self.blocks else 0.0 for k in keys])
        h = np.stack([self.blocks[k]["hist"] if k in self.blocks else np.zeros(len(LOG_EDGES) - 1) for k in keys])
        out = dict(n=int(n.sum()), blocks=int((n > 0).sum()), abs_rel=a.sum() / n.sum(), delta1=d.sum() / n.sum(),
                   median_ratio=float(self._median(h.sum(0))))
        bn = M @ n
        ok = bn > 0
        for name, v in (("abs_rel", (M @ a)[ok] / bn[ok]), ("delta1", (M @ d)[ok] / bn[ok]),
                        ("median_ratio", self._median(M[ok] @ h))):
            out[name + "_ci"] = [float(x) for x in np.percentile(v, [2.5, 97.5])]
        return out

    def abs_rel_difference(self, before, keys, M):
        """After minus before on the identical point cohort, paired over the same temporal blocks."""
        def arrays(stats):
            return (np.array([stats.blocks.get(k, {}).get("n", 0.0) for k in keys]),
                    np.array([stats.blocks.get(k, {}).get("abs", 0.0) for k in keys]))

        n, after_abs = arrays(self)
        before_n, before_abs = arrays(before)
        if not np.array_equal(n, before_n):
            raise ValueError("paired point comparison requires identical counts in each block")
        if n.sum() == 0:
            return dict(n=0)
        delta = after_abs - before_abs
        bn = M @ n
        boot = (M @ delta)[bn > 0] / bn[bn > 0]
        return dict(n=int(n.sum()), blocks=int((n > 0).sum()), value=float(delta.sum() / n.sum()),
                    ci=[float(x) for x in np.percentile(boot, [2.5, 97.5])])


def weighted_median(x, W):
    """Median of x (n,) under each row of weights W (b, n); NaN where a row has no weight."""
    order = np.argsort(x)
    x, W = np.asarray(x, float)[order], W[:, order]
    c = np.cumsum(W, 1)
    i = np.argmax(c >= c[:, -1:] / 2, 1)
    out = x[i]
    out[c[:, -1] == 0] = np.nan
    return out


def instance_summary(values, blocks, keys, M, stat="mean"):
    """Mean (or median) of per-instance values with a block-bootstrap interval."""
    values = np.asarray(values, float)
    if not len(values):
        return dict(n=0)
    col = {k: j for j, k in enumerate(keys)}
    W = M[:, [col[b] for b in blocks]]
    if stat == "mean":
        est = float(values.mean())
        tot = W.sum(1)
        boot = (W @ values)[tot > 0] / tot[tot > 0]
    else:
        est = float(np.median(values))
        boot = weighted_median(values, W)
        boot = boot[np.isfinite(boot)]
    return dict(n=int(len(values)), value=est, ci=[float(x) for x in np.percentile(boot, [2.5, 97.5])])


def range_matched_gap(values, moving, bins, blocks, keys, M):
    """Mean of `values` on moving minus static instances, compared within range bins and averaged with the
    moving instances' bin counts as weights (static instances are re-weighted to the moving range mix).
    Returns the estimate, its block-bootstrap interval, and the bins that have both kinds."""
    values, moving, bins = np.asarray(values, float), np.asarray(moving, bool), np.asarray(bins)
    col = {k: j for j, k in enumerate(keys)}
    W = M[:, [col[b] for b in blocks]] if len(values) else np.zeros((len(M), 0))

    def gap(w):
        num, den = np.zeros(w.shape[0]), np.zeros(w.shape[0])
        for b in np.unique(bins):
            mm, ss = (bins == b) & moving, (bins == b) & ~moving
            wm, ws = w[:, mm].sum(1), w[:, ss].sum(1)
            ok = (wm > 0) & (ws > 0)
            diff = np.where(ok, (w[:, mm] @ values[mm]) / np.maximum(wm, 1e-12)
                            - (w[:, ss] @ values[ss]) / np.maximum(ws, 1e-12), 0)
            num += np.where(ok, wm * diff, 0)
            den += np.where(ok, wm, 0)
        return np.where(den > 0, num / np.maximum(den, 1e-12), np.nan)

    shared = [str(b) for b in np.unique(bins) if ((bins == b) & moving).any() and ((bins == b) & ~moving).any()]
    est = float(gap(np.ones((1, len(values))))[0]) if len(values) else float("nan")
    replicates = gap(W)  # aligned with the rows of M, so two runs on the same blocks can be differenced
    boot = replicates[np.isfinite(replicates)]
    ci = [float(x) for x in np.percentile(boot, [2.5, 97.5])] if len(boot) else [float("nan")] * 2
    return dict(value=est, ci=ci, bins=shared, n_moving=int(moving.sum()), n_static=int((~moving).sum()),
                _replicates=replicates)


def paired_difference(a, b):
    """Estimate and interval of a - b for two range_matched_gap results computed with the same M."""
    d = a["_replicates"] - b["_replicates"]
    d = d[np.isfinite(d)]
    ci = [float(x) for x in np.percentile(d, [2.5, 97.5])] if len(d) else [float("nan")] * 2
    return dict(value=a["value"] - b["value"], ci=ci)
