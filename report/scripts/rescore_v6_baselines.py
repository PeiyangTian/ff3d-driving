"""Precision refresh from immutable per-object CSVs; no inference or fitting.

--fetch copies and hashes existing reporting rows. The default is offline.
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import shlex
import subprocess
import sys
import numpy as np

ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parent;DATA=ROOT/"data"
P="/mnt/workspace/users/tianjun/research/cs543"
MODELS=["vggt","cut3r","mast3r","monst3r","pi3","vggt_omega","mapanything","unidepth_v2","lidar_oracle"]
S1={"vggt","cut3r","mast3r","monst3r","lidar_oracle"}
def git(*args):return subprocess.check_output(["git",*args],cwd=REPO)
def raw_path(model):return "rows/v6/"+model+".csv.gz"
def fetch():
    manifest=json.loads((DATA/"manifest.json").read_text())
    for model in MODELS:
        scale="native" if model in ("unidepth_v2","lidar_oracle") else "lidar"
        if model in S1:
            remote=P+"/root/outputs/val/eval/oracle_gt/rows/localization_scales_val_2887_20261211T202426/"+model+"_"+scale+"__center_prior.csv"
        else:
            code=f'''from pathlib import Path
b=Path({P!r})/"runs/s5/val_root/outputs/eval/oracle_gt/rows"
p=[p for p in b.glob("*/{model}_{scale}__center_prior.csv") if "2887" in str(p) and "_paired" not in str(p)]
assert len(p)==1,p
print(p[0])'''
            remote=subprocess.check_output(["ssh","yscdsw","python -c "+shlex.quote(code)]).decode().strip()
        code="import pathlib,gzip,sys;sys.stdout.buffer.write(gzip.compress(pathlib.Path("+repr(remote)+").read_bytes(),mtime=0))"
        compressed=subprocess.check_output(["ssh","yscdsw","python -c "+shlex.quote(code)])
        raw=gzip.decompress(compressed)
        path=raw_path(model);dest=DATA/"sources"/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(compressed)
        commit=git("rev-parse","9b5afc4" if model in S1 else "3bcc7ca").decode().strip()
        manifest=[r for r in manifest if r["path"]!=path]
        manifest.append({"path":path,"commit":commit,"ref":"immutable full-val reporting CSV", "remote_path":remote,
                         "sha256":hashlib.sha256(compressed).hexdigest(),"raw_sha256":hashlib.sha256(raw).hexdigest()})
        print("Copied",model,len(raw),"bytes",flush=True)
    original=git("show","9b5afc4:datasets/lists/val.json")
    rows=json.loads(original)
    cohort=[{"clip":r["clip_id"],"scene":r["scene"]} for r in rows]
    raw=(json.dumps(cohort,indent=2)+"\n").encode();path="rows/v6/val_cohort.json";(DATA/"sources"/path).write_bytes(raw)
    manifest=[r for r in manifest if r["path"]!=path]
    manifest.append({"path":path,"commit":git("rev-parse","9b5afc4").decode().strip(),"ref":"S1 fixed full-val list projection",
                     "repository_path":"datasets/lists/val.json","original_sha256":hashlib.sha256(original).hexdigest(),"sha256":hashlib.sha256(raw).hexdigest()})
    (DATA/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8",newline="\n")

def rescore():
    manifest=json.loads((DATA/"manifest.json").read_text());records={r["path"]:r for r in manifest}
    cohort=json.loads((DATA/"sources/rows/v6/val_cohort.json").read_text());clips={r["clip"] for r in cohort};scenes=sorted({r["scene"] for r in cohort})
    assert len(clips)==2887 and len(scenes)==150
    scene_index={s:i for i,s in enumerate(scenes)}
    rng=np.random.default_rng(0);samples=rng.integers(0,len(scenes),size=(1000,len(scenes)))
    weights=np.stack([np.bincount(sample,minlength=len(scenes)) for sample in samples])
    summaries=[];identities=None
    for model in MODELS:
        path=raw_path(model);compressed=(DATA/"sources"/path).read_bytes()
        assert hashlib.sha256(compressed).hexdigest()==records[path]["sha256"]
        rows=list(csv.DictReader(io.StringIO(gzip.decompress(compressed).decode("utf-8"))))
        keys={(r["clip"],r["ann_token"],r["label"]) for r in rows}
        assert len(rows)==len(keys)==7910 and {r["clip"] for r in rows}<=clips
        if identities is None:identities=keys
        assert keys==identities,model
        for cls,total in (("car",5767),("pedestrian",2143)):
            rr=[r for r in rows if r["label"]==cls];assert len(rr)==total
            error=np.array([float(r["err"]) for r in rr]);si=np.array([scene_index[r["scene"]] for r in rr])
            den=np.bincount(si,minlength=len(scenes));hit=np.bincount(si,weights=error<2,minlength=len(scenes))
            boot=(weights@hit)/(weights@den);lo,hi=np.percentile(boot,[2.5,97.5])
            summaries.append({"model":model,"class":cls,"N":total,"finite":int(np.isfinite(error).sum()),
                              "R2":{"value":float(np.mean(error<2)*100),"low":float(lo*100),"high":float(hi*100)},
                              "median":float(np.median(error[np.isfinite(error)])),"source":path})
    output={"summary":summaries,"configuration":{"bootstrap":"whole scene, all 150 official scenes, including empty class clusters", "seed":0,"resamples":1000,"interval_percentiles":[2.5,97.5],"tolerance_m":2},
            "report_parent":git("rev-parse","HEAD").decode().strip(),"dirty":bool(git("status","--porcelain")),
            "producer_script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"numpy_version":np.__version__,"python":sys.version,
            "inputs":[records[raw_path(model)] for model in MODELS]}
    path="derived/v6/geometry_summary.json";dest=DATA/"sources"/path;dest.parent.mkdir(parents=True,exist_ok=True)
    raw=(json.dumps(output,indent=2)+"\n").encode();dest.write_bytes(raw)
    manifest=[r for r in manifest if r["path"]!=path]
    manifest.append({"path":path,"commit":output["report_parent"],"dirty":output["dirty"],"ref":"derived statistics, original predictions unchanged; producer script SHA in JSON",
                     "sha256":hashlib.sha256(raw).hexdigest()})
    (DATA/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8",newline="\n")
    for row in summaries:print(row["model"],row["class"],f'{row["R2"]["value"]:.1f} [{row["R2"]["low"]:.1f}, {row["R2"]["high"]:.1f}]')

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--fetch",action="store_true");args=parser.parse_args()
    if args.fetch:fetch()
    rescore()
