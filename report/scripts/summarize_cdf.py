"""Values quoted with the error-distribution figure: located shares at several tolerances and paired differences.

Input is the pinned per-object error table (data/sources/rows/v6/teammate_errors_per_object.csv.gz). Objects
without an estimate count as not located. Intervals are 95% percentile intervals over 1,000 resamples of the
150 validation scenes (seed 0, scenes without objects included), the convention of eval/metrics.cluster_bootstrap.
Writes data/sources/derived/v6/cdf_summary.json and registers it in data/manifest.json. No model is run.
"""
import csv, gzip, hashlib, io, json, math
from pathlib import Path
import numpy as np
import pull_numbers as p

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/sources/rows/v6/teammate_errors_per_object.csv.gz"
COHORT = ROOT / "data/sources/rows/v6/val_cohort.json"
METHODS = {"metric3d_head": "Metric3D v2 + lifting head (150 scenes)",
           "unidepth_head": "UniDepth V2 + lifting head (150 scenes)",
           "unidepth_offset": "UniDepth V2 (class offset)",
           "pgd": "PGD (one estimate per object, rule R1)", "fcos3d": "FCOS3D (R1)",
           "lidar_offset": "LiDAR in mask (class offset)",
           "pi3": "Pi3 (LiDAR-fitted scale, class offset)", "vggt": "VGGT (LiDAR-fitted scale, class offset)"}
TOLERANCES = (0.25, 0.3, 0.5, 1.0, 2.0, 3.0, 4.0, 5.0)
GRID = np.round(np.arange(1, 101) * 0.05, 2)


def main():
    raw = gzip.decompress(SOURCE.read_bytes())
    rows = {}
    for r in csv.DictReader(io.StringIO(raw.decode("utf-8"))):
        rows.setdefault((r["method"], r["class"]), []).append(
            (r["scene"], float(r["range_m"]), float(r["bev_error_m"]) if r["bev_error_m"] else math.inf))
    scenes = sorted({c["scene"] for c in json.loads(COHORT.read_text(encoding="utf-8"))})
    assert len(scenes) == 150
    index = {s: i for i, s in enumerate(scenes)}
    draws = np.random.default_rng(0).integers(0, 150, size=(1000, 150))
    out = {"source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(), "scenes": 150, "draws": 1000, "seed": 0,
           "located_percent": {}, "paired": {}, "lead_from": {}}
    for cls in ("car", "pedestrian"):
        err = {k: np.array([x[2] for x in rows[m, cls]]) for k, m in METHODS.items()}
        identity = [(x[0], x[1]) for x in rows[METHODS["metric3d_head"], cls]]
        scene = np.array([index[s] for s, _ in identity])
        count = np.bincount(scene, minlength=150)
        for k, m in METHODS.items():
            assert [(x[0], x[1]) for x in rows[m, cls]] == identity
            out["located_percent"].setdefault(cls, {})[k] = {
                **{f"{t:g}": round(100 * float((err[k] < t).mean()), 1) for t in TOLERANCES},
                "no_estimate": int(np.isinf(err[k]).sum()), "objects": len(identity)}
        for other in ("pgd", "fcos3d"):
            for t in TOLERANCES:
                d = np.bincount(scene, weights=(err["metric3d_head"] < t).astype(float) - (err[other] < t), minlength=150)
                v = 100 * d[draws].sum(1) / count[draws].sum(1)
                out["paired"].setdefault(cls, {}).setdefault(other, {})[f"{t:g}"] = [
                    round(float(100 * d.sum() / count.sum()), 1), *(round(float(x), 1) for x in np.percentile(v, [2.5, 97.5]))]
            lead = [(err["metric3d_head"] < t).mean() > (err[other] < t).mean() for t in GRID]
            out["lead_from"].setdefault(cls, {})[other] = float(next(GRID[i] for i in range(len(GRID)) if all(lead[i:])))
        best = [all((err["metric3d_head"] < t).mean() > (err[k] < t).mean() for k in METHODS if k != "metric3d_head") for t in GRID]
        out["lead_from"][cls]["all_methods"] = float(next(GRID[i] for i in range(len(GRID)) if all(best[i:])))
    # Published intervals at 2 m, as a control on the resampling convention.
    assert out["paired"]["car"]["pgd"]["2"] == [10.3, 8.5, 12.1] and out["paired"]["pedestrian"]["pgd"]["2"] == [11.6, 9.0, 14.6]
    target, blob = "derived/v6/cdf_summary.json", (json.dumps(out, indent=1) + "\n").encode()
    (ROOT / "data/sources" / target).write_bytes(blob)
    manifest = [r for r in json.loads((ROOT / "data/manifest.json").read_text(encoding="utf-8")) if r["path"] != target]
    manifest.append(dict(path=target, commit=p.git("rev-parse", "HEAD").decode().strip(), dirty=True,
                         ref="derived from the pinned per-object error table by scripts/summarize_cdf.py",
                         sha256=hashlib.sha256(blob).hexdigest()))
    (ROOT / "data/manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out["paired"]), "\n", out["lead_from"])


if __name__ == "__main__":
    main()
