"""Exact points/medians from the supplied full-val object export; retain pinned CIs."""
import collections
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys
import numpy as np
import pull_numbers as p

MODELS={"VGGT (LiDAR-fitted scale, class offset)":"vggt",
        "Pi3 (LiDAR-fitted scale, class offset)":"pi3",
        "UniDepth V2 (class offset)":"unidepth_v2",
        "UniDepth V2 + lifting head (150 scenes)":"unidepth_head150",
        "Metric3D v2 + lifting head (150 scenes)":"metric3d_head150",
        "PGD (one estimate per object, rule R1)":"pgd_R1",
        "FCOS3D (R1)":"fcos3d_R1", "LiDAR in mask (class offset)":"lidar_oracle"}

def summarize():
    manifest=json.loads((p.DATA/"manifest.json").read_text(encoding="utf-8"));pins={r["path"]:r for r in manifest}
    path="rows/v6/teammate_errors_per_object.csv.gz";raw=(p.DATA/"sources"/path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==pins[path]["sha256"]
    rows=list(csv.DictReader(io.StringIO(gzip.decompress(raw).decode("utf-8"))))
    assert set(r["method"] for r in rows)==set(MODELS) and len(rows)==8*7910
    geometry_path="derived/v6/geometry_summary.json"
    geometry=json.loads((p.DATA/"sources"/geometry_path).read_text(encoding="utf-8"))["summary"]
    vp="docs/results/s16/val_table.md";vr=p.tables(vp)[0][1]
    mp="docs/results/s10/budget/M_metric3d_backbone.md";mr=p.tables(mp)[0][1]
    out=[];cohort=None
    for label,key in MODELS.items():
        current=[r for r in rows if r["method"]==label]
        signature=collections.Counter((r["scene"],r["class"],float(r["range_m"])) for r in current)
        if cohort is None:cohort=signature
        assert signature==cohort,key
        for cls,total in (("car",5767),("pedestrian",2143)):
            rr=[r for r in current if r["class"]==cls];assert len(rr)==total
            error=np.array([float(r["bev_error_m"]) if r["bev_error_m"] else np.inf for r in rr])
            recall=float(np.mean(error<2)*100);median=float(np.median(error[np.isfinite(error)]))
            if key in ("metric3d_head150","unidepth_head150"):
                model={"metric3d_head150":"metric3d_v2__head","unidepth_head150":"unidepth_v2__head"}[key]
                r=next(r for r in vr if r["model / estimator"]==model and r["class"]==cls and r["range m"]=="0-inf")
                published=p.floats(r["R@2 [CI]"]);interval_source=vp
                assert f"{median:.2f}"==f'{p.floats(r["median m [CI]"])[0]:.2f}'
            elif key in ("pgd_R1","fcos3d_R1"):
                r=next(r for r in mr if r["method"]==key and r["class"]==cls and r["range m"]=="all")
                published=p.floats(r["R@2"]);interval_source=mp
            else:
                r=next(r for r in geometry if r["model"]==key and r["class"]==cls)
                published=[r["R2"][k] for k in ("value","low","high")];interval_source=geometry_path
                assert np.isclose(median,r["median"])
            assert f"{recall:.1f}"==f"{published[0]:.1f}",(key,cls,recall,published)
            out.append(dict(model=key,label=label,**{"class":cls},N=total,hits2=int((error<2).sum()),
                            finite=int(np.isfinite(error).sum()),median=median,
                            R2=dict(value=recall,low=published[1],high=published[2]),
                            interval_source=pins[interval_source]))
    output=dict(summary=out,input=pins[path],configuration={"tolerance_m":2,"comparison":"strictly less than",
                "missing":"recall miss; excluded from finite median","intervals":"reused from pinned tables, not resampled here",
                "cohort_check":"equal scene/class/true-range multisets; export does not contain clip or object IDs"},
                producer_script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),python=sys.version,numpy=np.__version__)
    target="derived/v6/shared_summary.json";b=(json.dumps(output,indent=2)+"\n").encode()
    (p.DATA/"sources"/target).write_bytes(b)
    manifest=[r for r in manifest if r["path"]!=target]
    manifest.append(dict(path=target,commit=p.git("rev-parse","HEAD").decode().strip(),dirty=bool(p.git("status","--porcelain")),
                         ref="exact shared-export points/medians with supplied marginal CIs",sha256=hashlib.sha256(b).hexdigest()))
    (p.DATA/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8",newline="\n")
    print("Verified 63,280 shared object rows; exact points/medians and pinned intervals summarized.")

if __name__=="__main__":summarize()
