"""Unattended S12 stride-eight extension; fixed existing estimators and scale sources.

Driver: python analysis/parallax_s8.py
Depth workers: python analysis/parallax_s8.py --depth MODEL --shard I --shards N
No CUT3R, other new variants, parameter fitting, or external tracking.
"""
import argparse
import csv
import fcntl
import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
P = Path('/mnt/workspace/users/tianjun/research/cs543')
RUN = P / 'runs/s12/s8'
BASE = P / 'root/outputs/val'
OLD = P / 'runs/s12/s2_selected'
VARIANTS = ['n1', 'n8', 's2', 's4', 's8']
SCALES = ['lidar', 'mono_depth_focal', 'mono_depth.unidepth_v2']
BINS = [0, .2, 2, 5, 10, 20, 40, float('inf')]
sys.path[:0] = [str(REPO / 'datasets'), str(REPO / 'geometry')]


def read(path):
    return json.loads(Path(path).read_text())


def save(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(obj, indent=2, allow_nan=True) + '\n')
    tmp.replace(path)


def invoke(args, env, name):
    with (RUN / f'{name}.log').open('a') as fh:
        subprocess.run([sys.executable, *map(str, args)], cwd=REPO, env=env,
                       stdout=fh, stderr=subprocess.STDOUT, check=True)


def step(name, fn):
    marker = RUN / f'{name}.done'
    if marker.exists():
        return True
    for attempt in range(2):
        try:
            fn()
            marker.write_text(datetime.now().astimezone().isoformat() + '\n')
            return True
        except Exception as error:
            save(RUN / f'{name}_failure_{attempt + 1}.json', {'error': repr(error)})
            if attempt == 0:
                time.sleep(30)
    return False


def setup():
    from nuscenes_io import frame, nusc
    from parallax_clips import on_disk, strided_tokens

    oldout = P / 'root/outputs/s12_val_a034d83617a3'
    source = read(oldout / 's12/clips_common.json')
    n = nusc()
    kept, s8, travel, spans = [], [], {}, []
    for clip in source:
        cid = clip['clip_id']
        tokens = strided_tokens(n, clip['sample_data_tokens'][7], 8)
        if tokens is None:
            continue
        rec = dict(clip, sample_data_tokens=tokens, variant='s8', stride=8,
                   frames_used=list(range(8)), context_order=list(range(7)))
        if not on_disk(n, rec):
            continue
        kept.append(clip); s8.append(rec)
        travel[cid] = {}
        for v in VARIANTS[1:]:
            r = rec if v == 's8' else next(x for x in lists[v] if x['clip_id'] == cid)
            a, b = frame(r['sample_data_tokens'][0]), frame(r['sample_data_tokens'][7])
            travel[cid][v] = float(np.linalg.norm(b['T_global_ego'][:3, 3] - a['T_global_ego'][:3, 3]))
        spans.append((frame(tokens[-1])['timestamp'] - frame(tokens[0])['timestamp']) / 1e6)
    assert kept
    save(RUN / 'common.json', kept); save(RUN / 'travel.json', travel)
    save(RUN / 'cohort.json', {'clips': len(kept), 'scenes': len({c['scene'] for c in kept}),
         'parent_clips': len(source), 'dropped_for_history_or_missing_images': len(source)-len(kept),
         'span_seconds_median_min_max': [float(np.median(spans)), min(spans), max(spans)],
         'baseline_metres_bins': BINS, 'pose_tier': 'odometry upper bound',
         'clip_sha256': hashlib.sha256((RUN/'common.json').read_bytes()).hexdigest()})
    frozen = read(OLD / 'frozen.json')
    for m in ['vggt', 'pi3']:
        out = P / f'root/outputs/s12_s8_{m}'
        (out / 's12').mkdir(parents=True, exist_ok=True)
        for name in ['recon', 'masks', 'cache']:
            if not (out/name).exists():
                (out/name).symlink_to(BASE/name, target_is_directory=True)
        save(out/'s12/clips_common.json', kept)
        for v in VARIANTS:
            save(out/f's12/clips_{v}.json', s8 if v == 's8' else [c for c in lists[v] if c['clip_id'] in travel])
        prior = Path(read(OLD/m/'completed.json')['output'])
        for v in VARIANTS[:-1]:
            link = out/f'lifted/oracle_gt/{m}_{v}'
            link.parent.mkdir(parents=True, exist_ok=True)
            if not link.exists():link.symlink_to(prior/f'lifted/oracle_gt/{m}_{v}', target_is_directory=True)
        params = read(OLD/m/'center_aliased.json')
        params['depth_quantile'][f'{m}_s8'] = params['depth_quantile'][m]
        save(RUN/f'{m}_params.json', params)
    save(RUN/'training_snapshot.json', frozen)


lists = {}


def environment(model):
    out = P/f'root/outputs/s12_s8_{model}'
    env = dict(os.environ, FF3D_OUTPUT_SET=out.name, FF3D_CLIPS=str(RUN/'common.json'),
               FF3D_CENTER_PARAMS=str(RUN/f'{model}_params.json'), CUDA_VISIBLE_DEVICES='',
               FF3D_S12_SELECTED_KEYS=','.join(sorted(set(read(OLD/'frozen.json')['models'][model]['keys'].values()))))
    for k in ['FF3D_SHARDS', 'FF3D_SHARD', 'FF3D_DEPTH_PARAMS', 'FF3D_FUSION_PARAMS']:
        env.pop(k, None)
    return out, env


def inference(model):
    out, env = environment(model)
    ids = [c['clip_id'] for c in read(RUN/'common.json')]
    if all((BASE/f'recon/{model}_s8/{cid}.npz').exists() for cid in ids):return
    while True:
        snapshot = subprocess.check_output(['nvidia-smi','--query-gpu=index,memory.used,memory.total',
                                           '--format=csv,noheader,nounits'], text=True)
        markers = {f.name:f.read_text() for f in (P/'gpu').glob('*.txt')}
        save(RUN/'gpu_last_check.json', {'time':datetime.now().astimezone().isoformat(),'cards':snapshot,'markers':markers})
        row = next(x for x in snapshot.splitlines() if x.split(',')[0].strip()=='0')
        _, used, total = map(float, row.split(','))
        if total-used >= 12500:break
        time.sleep(600)
    (P/'gpu/s12.txt').write_text(f'GPU0; S12 s8 {model}; <=15GB total, torch cap '+('9' if model=='vggt' else '8')+'GB; ends after this fixed inference\n')
    start = time.time()
    try:
        env.update(CUDA_VISIBLE_DEVICES='0', VRAM_GB='9' if model=='vggt' else '8', FF3D_SHARDS='1',FF3D_SHARD='0')
        invoke(['geometry/recon_frames.py',model,'s8'],env,f'inference_{model}')
    finally:
        save(RUN/f'gpu_{model}_{int(start)}.json', {'reserved_seconds':time.time()-start,'start':start,'model':model})
        (P/'gpu/s12.txt').write_text('GPU0; S12 released; s8 worker ended\n')


def lift_score(model):
    out, env = environment(model)
    while int(next(x.split()[1] for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:'))) < 100*1024**2:
        time.sleep(600)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures=[pool.submit(invoke,['analysis/parallax_s2_lift.py','--runs',f'{model}_s8','--scales',*SCALES,
                                    '--shards','4','--shard',str(i)],env,f'lift_{model}_{i}') for i in range(4)]
        for f in futures:f.result()
    chosen=read(OLD/'frozen.json')['models'][model]['keys']
    keys=list(dict.fromkeys(['center_prior',*chosen.values()]))
    keep={c['clip_id'] for c in read(RUN/'common.json')}
    previous=Path(read(OLD/model/'completed.json')['output'])
    oldtag=read(OLD/model/'completed.json')['tag']
    for scale in SCALES:
        name=f's12_s8_{model}_{scale}'
        invoke(['analysis/parallax_s2_eval.py','oracle_gt',f'{model}_s8/{scale}','--name',name,
                '--unit','scene','--keys',','.join(keys),'--pairs','scale'],env,f'eval_{model}_{scale}')
        dest=out/f'eval/oracle_gt/rows/{name}'
        for v in VARIANTS[:-1]:
            for key in keys:
                file=f'{model}_{v}_{scale}__{key}.csv'
                src=previous/f'eval/oracle_gt/rows/s12_s2_{model}_{oldtag}_{scale}/{file}'
                with src.open() as f: rows=[r for r in csv.DictReader(f) if r['clip'] in keep]
                with (dest/file).open('w',newline='') as f:
                    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures=[pool.submit(invoke,['analysis/parallax_s8.py','--depth',model,'--shard',str(i),'--shards','4'],
                             env,f'depth_{model}_{i}') for i in range(4)]
        for f in futures:f.result()


def depth_worker(model, shard, shards):
    import cv2
    from nuscenes_io import frame, lidar_in_camera
    out,_=environment(model)
    file=RUN/f'depth_{model}_{shard}.npz'
    if file.exists():return
    clips=read(RUN/'common.json');scenes=list(dict.fromkeys(c['scene'] for c in clips));si={s:i for i,s in enumerate(scenes)}
    count=np.zeros((len(scenes),3,5,2));total=np.zeros_like(count);rel=np.zeros_like(count)
    kernel=np.ones((11,11),np.uint8)
    for c in clips[shard::shards]:
        cid=c['clip_id'];f=frame(c['sample_data_tokens'][7]);w,h=f['size'];uv,xyz=lidar_in_camera(f['token'])
        u,v=np.round(uv[:,0]).astype(int),np.round(uv[:,1]).astype(int);z=xyz[:,2]
        with np.load(out/f'masks/oracle_gt/{cid}.npz') as a:mask=a['masks'][7].any(0)
        near=cv2.dilate(mask.astype(np.uint8),kernel).astype(bool)
        selects=[~near[v,u],mask[v,u]]
        depth=[]
        for variant in VARIANTS:
            with np.load(out/f'recon/{model}_{variant}/{cid}.npz') as a:d=cv2.resize(a['depth'],(w,h),interpolation=cv2.INTER_NEAREST)
            depth.append(d[v,u])
        valid=(z>0)&(z<80)&np.all([np.isfinite(d)&(d>0) for d in depth],axis=0)
        for sk,scale in enumerate(SCALES):
            factors=[read(out/f'lifted/oracle_gt/{model}_{variant}/{scale}/{cid}.json')['scale'] for variant in VARIANTS]
            if any(x is None for x in factors):continue
            for j,(d,s) in enumerate(zip(depth,factors)):
                ratio=d*s/z
                for k,sel in enumerate(selects):
                    take=valid&sel;ix=(si[c['scene']],sk,j,k)
                    count[ix]+=take.sum();total[ix]+=np.abs(np.log(ratio[take])).sum();rel[ix]+=np.abs(ratio[take]-1).sum()
    tmp=file.with_suffix('.tmp.npz')
    np.savez_compressed(tmp,count=count,total=total,rel=rel)
    tmp.replace(file)


def tables(model):
    from parallax_bootstrap import draw_weights, interval, mean_samples, median_samples
    out,_=environment(model);clips=read(RUN/'common.json');scenes=list(dict.fromkeys(c['scene'] for c in clips));si={s:i for i,s in enumerate(scenes)}
    weights=draw_weights(len(scenes),1000,0);travel=read(RUN/'travel.json');chosen=read(OLD/'frozen.json')['models'][model]['keys']
    dest=REPO/f'docs/results/s12/s8/{model}';dest.mkdir(parents=True,exist_ok=True)
    def tr(v):return f'{v[0]:+.4f} [{v[1]:+.4f}, {v[2]:+.4f}]'
    def triple(value,samples):return [float(value),*map(float,interval(samples))]
    rows=[];bins=[];saturation=[]
    def pair(a,b):
        a=sorted(a,key=lambda r:(r['clip'],r['ann_token']));b=sorted(b,key=lambda r:(r['clip'],r['ann_token']))
        assert [(r['clip'],r['ann_token']) for r in a]==[(r['clip'],r['ann_token']) for r in b]
        ids=np.array([si[r['scene']] for r in a]);e=np.array([float(r['err']) for r in a]);eb=np.array([float(r['err']) for r in b])
        hit=np.array([r['hit@2']=='True' for r in a]);hb=np.array([r['hit@2']=='True' for r in b]);ok=np.isfinite(e)&np.isfinite(eb)
        if not len(e) or not ok.any():return None
        x=median_samples(e[ok],ids[ok],weights);y=median_samples(eb[ok],ids[ok],weights)
        return {'n':len(a),'finite_both':int(ok.sum()),'r2':triple(100*hit.mean(),100*mean_samples(hit,ids,weights)),
                'err':triple(np.median(e[np.isfinite(e)]),median_samples(e,ids,weights)),
                'd_r2':triple(100*(hit.mean()-hb.mean()),100*mean_samples(hit.astype(float)-hb,ids,weights)),
                'd_err':triple(np.median(e[ok])-np.median(eb[ok]),x-y)}
    for scale in SCALES:
        name=f's12_s8_{model}_{scale}';folder=out/f'eval/oracle_gt/rows/{name}'
        for cls in ['car','pedestrian']:
            for key in dict.fromkeys(['center_prior',chosen[cls]]):
                data={}
                for variant in VARIANTS:
                    with (folder/f'{model}_{variant}_{scale}__{key}.csv').open() as f:data[variant]=[r for r in csv.DictReader(f) if r['label']==cls]
                for subset in ['all','static','moving']:
                    def keep(r):return subset=='all' or (r['speed'] not in ['', 'None'] and ((float(r['speed'])<=.5) if subset=='static' else (float(r['speed'])>.5)))
                    base=[r for r in data['n1'] if keep(r)]
                    for variant in VARIANTS:
                        result=pair([r for r in data[variant] if keep(r)],base)
                        rows.append(dict(model=model,scale=scale,tier='LiDAR' if scale=='lidar' else 'LiDAR-free',cls=cls,key=key,subset=subset,variant=variant,metrics=result))
                if cls=='car':
                    keep_static=lambda r:r['speed'] not in ['', 'None'] and float(r['speed'])<=.5
                    saturation.append(dict(scale=scale,key=key,metrics=pair([r for r in data['s8'] if keep_static(r)],[r for r in data['s4'] if keep_static(r)])))
                    for variant in VARIANTS[1:]:
                        for lo,hi in zip(BINS,BINS[1:]):
                            def keep(r):return r['speed'] not in ['', 'None'] and float(r['speed'])<=.5 and lo<=travel[r['clip']][variant]<hi
                            result=pair([r for r in data[variant] if keep(r)],[r for r in data['n1'] if keep(r)])
                            bins.append(dict(scale=scale,key=key,variant=variant,baseline_m=[lo,hi],metrics=result))
    save(dest/'localization.json',rows);save(dest/'static_car_translation.json',bins);save(dest/'s8_vs_s4.json',saturation)
    md=[f'# {model}: s8 paired extension','',f'{len(clips)} clips /{len(scenes)} official-val scenes. Fixed train keys; 95% scene bootstrap (1000, seed0).',
        'Scale tiers explicit; ego-pose translation is an **odometry upper bound**. Static speed≤0.5m/s; moving>0.5m/s. No val selection.','',
        '|class|key|subset|tier/source|variant|GT/finite pair|R@2 %|median BEV m|ΔR@2 points vs n1|Δmedian m vs n1|','|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        x=r['metrics']
        if x:md.append(f"|{r['cls']}|{r['key']}|{r['subset']}|{r['tier']}/{r['scale']}|{r['variant']}|{x['n']}/{x['finite_both']}|{tr(x['r2'])}|{tr(x['err'])}|{tr(x['d_r2'])}|{tr(x['d_err'])}|")
    md+=['','## Static cars by ego displacement over each variant window','',
         'Same paired clip cohort; bins use start-to-reference ego-position displacement in metres for that variant. Dataset poses are an **odometry upper bound**. R@2 counts misses; paired medians use common finite predictions.','',
         '|key|scale tier/source|variant|ego baseline m|GT/finite pair|ΔR@2 points vs n1|Δmedian m vs n1|','|---|---|---|---|---|---|---|']
    for r in bins:
        x=r['metrics']
        if x:md.append(f"|{r['key']}|{'LiDAR' if r['scale']=='lidar' else 'LiDAR-free'}/{r['scale']}|{r['variant']}|{r['baseline_m']}|{x['n']}/{x['finite_both']}|{tr(x['d_r2'])}|{tr(x['d_err'])}|")
    counts=[];totals=[];rels=[]
    for i in range(4):
        with np.load(RUN/f'depth_{model}_{i}.npz') as a:counts.append(a['count']);totals.append(a['total']);rels.append(a['rel'])
    count=sum(counts);total=sum(totals);rel=sum(rels);depthrows=[]
    md+=['','## Depth on common positive LiDAR-reference points, 0–80m','', 'Background excludes masks dilated5px; object pixels lie in masks. Scale source is labelled; LiDAR remains the diagnostic reference.','',
         '|tier/source|region|variant|points|mean absolute log error|AbsRel|Δ log error vs n1|','|---|---|---|---|---|---|---|']
    for sk,scale in enumerate(SCALES):
        for k,region in enumerate(['background','object']):
            for j,variant in enumerate(VARIANTS):
                c=count[:,sk,j,k];t=total[:,sk,j,k];a=rel[:,sk,j,k];den=weights@c
                with np.errstate(divide='ignore',invalid='ignore'):
                    log=triple(t.sum()/c.sum(),(weights@t)/den);ar=triple(a.sum()/c.sum(),(weights@a)/den)
                    d=t-total[:,sk,0,k];delta=triple(d.sum()/c.sum(),(weights@d)/den)
                r=dict(scale=scale,region=region,variant=variant,n=int(c.sum()),mean_abs_log=log,abs_rel=ar,d_log=delta);depthrows.append(r)
                md.append(f"|{'LiDAR' if scale=='lidar' else 'LiDAR-free'}/{scale}|{region}|{variant}|{r['n']}|{tr(log)}|{tr(ar)}|{tr(delta)}|")
    summary=['','## Static-car saturation contrast: s8 minus s4','', '|scale|key|GT/finite pair|R@2 difference points|median error difference m|interpretation|','|---|---|---|---|---|---|']
    for r in saturation:
        x=r['metrics']
        if x:
            lo,hi=x['d_r2'][1:]
            verdict='unresolved' if lo<=0<=hi or not np.isfinite([lo,hi]).all() else ('increase' if lo>0 else 'decrease')
            summary.append(f"|{r['scale']}|{r['key']}|{x['n']}/{x['finite_both']}|{tr(x['d_r2'])}|{tr(x['d_err'])}|{verdict}|")
    save(dest/'depth.json',depthrows);(dest/'README.md').write_text('\n'.join(md+summary)+'\n')


def main():
    global lists
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--depth');ap.add_argument('--shard',type=int,default=0);ap.add_argument('--shards',type=int,default=4);args=ap.parse_args()
    RUN.mkdir(parents=True,exist_ok=True)
    if args.depth:return depth_worker(args.depth,args.shard,args.shards)
    lock=(RUN/'driver.lock').open('w')
    try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:return
    os.environ.update(FF3D_ROOT=str(P/'root'),FF3D_NUSC_VERSION='v1.0-trainval',FF3D_DATAROOT='/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full',FF3D_SEED='543',PYTHONHASHSEED='543',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1')
    original=P/'root/outputs/s12_val_a034d83617a3/s12'
    lists={v:read(original/f'clips_{v}.json') for v in VARIANTS[:-1]}
    save(RUN/'configuration.json',{'start':datetime.now().astimezone().isoformat(),'git_revision':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
        'dirty_state':subprocess.check_output(['git','status','--porcelain'],text=True),'seed':543,'bootstrap_seed':0,'bootstrap_draws':1000,
        'variants':VARIANTS,'scales':SCALES,'bins':BINS,'python':sys.executable,'versions':{x:importlib.metadata.version(x) for x in ['torch','numpy','scipy','nuscenes-devkit']}})
    failed=[]
    if not step('setup',setup):raise RuntimeError('setup failed twice')
    for model in ['vggt','pi3']:
        if not step(f'inference_{model}',lambda m=model:inference(m)):failed.append(f'inference_{model}');continue
        if not step(f'cpu_{model}',lambda m=model:lift_score(m)):failed.append(f'cpu_{model}');continue
        if not step(f'tables_{model}',lambda m=model:tables(m)):failed.append(f'tables_{model}')
    dest=REPO/'docs/results/s12/s8';dest.mkdir(parents=True,exist_ok=True)
    cohort=read(RUN/'cohort.json')
    (dest/'README.md').write_text('# S12 stride-eight saturation extension\n\n'+f"Common paired cohort: {cohort['clips']} clips /{cohort['scenes']} official-val scenes; s8 span median/min/max seconds {cohort['span_seconds_median_min_max']}.\n\n"+
        'Only s8 is new: 8frames/stride8. n1,n8,s2,s4 reuse existing caches and fixed train-selected estimators. Each model table includes both center_prior and its frozen class key, all/static/moving, all three scale sources and scene intervals. Dataset ego displacement is an odometry upper bound. Unresolved intervals remain unresolved; no variant is selected on val.\n\n'+
        '\n'.join(f'- [{m}]({m}/README.md)' for m in ['vggt','pi3'] if (dest/m/'README.md').exists())+'\n\nFailures after two attempts: '+repr(failed)+'\n')
    save(dest/'cohort.json',cohort);save(dest/'configuration.json',read(RUN/'configuration.json'));save(dest/'training_snapshot.json',read(OLD/'frozen.json'))
    current=REPO/'docs/results/s12/README.md'
    addition=f"\n\nStride-eight extension: [{cohort['clips']} paired clips / {cohort['scenes']} scenes](s8/README.md); n1,n8,s2,s4,s8 with fixed train keys. Static-car s8-minus-s4 scene intervals are reported; intervals crossing zero remain unresolved.\n"
    if '](s8/README.md)' not in current.read_text():current.write_text(current.read_text()+addition)
    subprocess.run(['git','add','analysis/parallax_s8.py','docs/results/s12'],check=True)
    if subprocess.run(['git','diff','--cached','--quiet']).returncode:
        subprocess.run(['git','-c','user.name=juntian','-c','user.email=ff3d-research-client','commit','-m','Report the fixed stride-eight val extension'],check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['git','push',str(P/'ff3d.git'),'HEAD:s/s12-s8'],check=True,stdout=subprocess.DEVNULL)
    sha=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    save(RUN/'result.json',{'commit':sha,'cohort':cohort,'failed':failed})
    marker=P/'runs/s12/FAILED_2' if failed else P/'gates/s12_done_2'
    save(marker,{'commit':sha,'result':str(dest/'README.md'),'failed':failed,'clips':cohort['clips'],'scenes':cohort['scenes']})


if __name__=='__main__':
    try:main()
    except Exception as error:
        save(P/'runs/s12/FAILED_2',{'error':repr(error),'log':str(RUN/'driver.log')})
        raise
