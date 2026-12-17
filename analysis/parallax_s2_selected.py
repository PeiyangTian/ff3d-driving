"""S12 localization-only supplement with immutable, official-train S2 choices.

CPU only. Freeze the completed S2 component generations before reading val results;
use each model's original parameters, not the hybrid compatibility centre base.
Run in an isolated checkout so the ongoing core E8 numerical sources stay fixed.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = Path('/mnt/workspace/users/tianjun/research/cs543')
RECORD = P / 'runs/s12/s2_selected'
VARIANTS = ['n1', 'n2', 'n4', 'n8', 's2', 's4', 'shuf']
SCALES = ['lidar', 'mono_depth_focal', 'mono_depth.unidepth_v2']
SOURCES = ['geometry/lift.py', 'geometry/center.py', 'datasets/nuscenes_io.py',
           'eval/localization.py', 'eval/metrics.py', 'analysis/parallax_lift.py',
           'analysis/parallax_bootstrap.py', 'analysis/parallax_s2_selected.py',
           'analysis/parallax_s2_lift.py']


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')
    tmp.replace(path)


def status(message):
    line = f'- {datetime.now().astimezone().isoformat()}: {message}\n'
    print(line, flush=True)
    with (P / 'runs/s12/STATUS.md').open('a') as fh:
        fh.write(line)


def freeze():
    frozen = RECORD / 'frozen.json'
    if frozen.exists():
        manifest = read(frozen)
        for m, spec in manifest['models'].items():
            for name, sha in spec['snapshot_sha256'].items():
                assert digest(RECORD / m / name) == sha
        return manifest
    sys.path.insert(0, str(ROOT))
    from nuscenes.utils.splits import train, val

    from geometry.s2_compat import load_bundle

    bundle, _ = load_bundle(P / 'runs/s2')
    result = {'frozen_at': datetime.now().astimezone().isoformat(),
              'bundle_id': bundle['id'], 'bundle_mode': bundle['mode'],
              'rule': 'first completed train component in pinned bundle; no val metric selection',
              'models': {}}
    save(RECORD / 'compatibility_manifest.json', bundle)
    for m in ['vggt', 'cut3r', 'pi3']:
        component = bundle['models'][m]
        folder = Path(component['folder'])
        assert (folder / 'done_choose').is_file()
        cp = folder / 'cohorts/traincal.json'
        assert digest(cp) == component['clips_sha256']
        clips = read(cp)
        scenes = {c['scene'] for c in clips}
        assert scenes <= set(train) and not scenes.intersection(val)
        params_path = folder / 'params/center_traincal.json'
        assert digest(params_path) == component['params_sha256']['center']
        params = read(params_path)
        choice_path = folder / 'params/best_centers.json'
        choice = read(choice_path)[m]
        assert choice['split'] == 'official train' and choice['clips'] == clips
        assert params['split'] == params['depth_quantile_split'] == 'train'
        assert params['n_scenes_dims'] == 700
        assert params['n_clips'] == params['depth_quantile_n_clips'] == len(clips)
        assert choice['n_clips'] == len(clips) == component['n_clips']
        assert choice['scenes'] == len(scenes) == component['n_scenes']
        assert set(choice['keys']) == {'car', 'pedestrian'}
        assert m in params['depth_quantile']
        dest = RECORD / m
        dest.mkdir(parents=True, exist_ok=True)
        for src, name in [(cp, 'traincal.json'), (params_path, 'center_original.json'),
                          (choice_path, 'best_centers.json')]:
            shutil.copyfile(src, dest / name)
        # Aliases change the lookup name only; each variant uses the same train fit.
        for v in VARIANTS:
            params['depth_quantile'][f'{m}_{v}'] = params['depth_quantile'][m]
        save(dest / 'center_aliased.json', params)
        names = ['traincal.json', 'center_original.json', 'best_centers.json', 'center_aliased.json']
        result['models'][m] = {**component, 'keys': choice['keys'],
                               'selection_criterion': choice['criterion'],
                               'train_objects': {c: next(iter(choice['candidates'][c].values()))['n']
                                                 for c in choice['keys']},
                               'snapshot_sha256': {n: digest(dest / n) for n in names}}
    save(frozen, result)
    status('S2 choices frozen from bundle ' + bundle['id'] + '; all component cohorts verified official train, disjoint val')
    return result


def execute(args, env, log):
    with Path(log).open('w') as fh:
        subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, env=env,
                       stdout=fh, stderr=subprocess.STDOUT, check=True)


def output_env(model, source, clips, manifest, mini=False):
    identity = [manifest['bundle_id'], model, digest(RECORD / model / 'center_aliased.json'),
                clips, {s: digest(ROOT / s) for s in SOURCES}, mini]
    tag = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:12]
    out = P / f"root/outputs/s12_s2_{'smoke_' if mini else ''}{model}_{tag}"
    out.mkdir(parents=True, exist_ok=True)
    for name in ['recon', 'masks', 'cache']:
        if mini and name == 'recon':
            (out / name).mkdir(exist_ok=True)
            for run in source.joinpath(name).iterdir():
                if not (out / name / run.name).exists():
                    (out / name / run.name).symlink_to(run, target_is_directory=True)
            if not (out / name / model).exists():
                (out / name / model).symlink_to(source / name / f'{model}_n8', target_is_directory=True)
            continue
        link = out / name
        if not link.exists():
            link.symlink_to(source / name, target_is_directory=True)
        assert link.resolve() == (source / name).resolve()
    common = out / 's12/clips_common.json'
    if common.exists():
        assert read(common) == clips
    else:
        save(common, clips)
    env = dict(os.environ, FF3D_ROOT=str(P / 'root'), FF3D_OUTPUT_SET=out.name,
               FF3D_CLIPS=str(common), FF3D_NUSC_VERSION='v1.0-mini' if mini else 'v1.0-trainval',
               FF3D_SEED='543', PYTHONHASHSEED='543', CUDA_VISIBLE_DEVICES='',
               FF3D_S12_SELECTED_KEYS=','.join(sorted(set(manifest['models'][model]['keys'].values()))),
               FF3D_CENTER_PARAMS=str(RECORD / model / 'center_aliased.json'))
    for k in ['FF3D_SHARDS', 'FF3D_SHARD', 'FF3D_DEPTH_PARAMS', 'FF3D_FUSION_PARAMS']:
        env.pop(k, None)
    if mini:
        env['FF3D_DATAROOT'] = str(P / 'root/data/nuscenes')
    else:
        env['FF3D_DATAROOT'] = '/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full'
    config = {'timestamp': datetime.now().astimezone().isoformat(), 'identity': identity,
              'git_revision': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
              'git_status': subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT, text=True),
              'python': sys.executable, 'source': str(source), 'output': str(out),
              'clip_sha256': digest(common), 'n_clips': len(clips),
              'n_scenes': len({c['scene'] for c in clips}), 'seed': 543, 'bootstrap_seed': 0,
              'bootstrap_draws': 1000, 'bootstrap_unit': 'scene',
              'versions': {x: importlib.metadata.version(x) for x in ['torch', 'numpy', 'scipy', 'nuscenes-devkit']},
              'environment': {k: v for k, v in env.items() if k.startswith('FF3D_') or k == 'CUDA_VISIBLE_DEVICES'}}
    config_path = out / 's12/configuration.json'
    if not config_path.exists():
        save(config_path, config)
    return out, env, tag


def smoke(manifest):
    import numpy as np

    source = P / 'root/outputs'
    clips = read(source / 's12/clips_common.json')[:5]
    scales = ['lidar']
    for scale, ref in [('mono_depth_focal', 'dav2_metric'), ('mono_depth.unidepth_v2', 'unidepth_v2')]:
        if all((source / f"recon/{ref}/{c['clip_id']}.npz").is_file() for c in clips):
            scales.append(scale)
    for model in manifest['models']:
        previous_smoke = RECORD / model / 'smoke_passed.json'
        stock_smoke = RECORD / model / 'smoke_stock.json'
        if previous_smoke.exists() and not stock_smoke.exists():
            shutil.copyfile(previous_smoke, stock_smoke)
        assert stock_smoke.exists(), 'stock estimator golden mini control required before selective lift'
        golden = read(stock_smoke)
        golden_out = P / f"root/outputs/s12_s2_smoke_{model}_{golden['tag']}"
        out, env, tag = output_env(model, source, clips, manifest, mini=True)
        done = out / 's12/smoke_passed.json'
        if done.exists():
            continue
        execute(['analysis/parallax_s2_lift.py', '--runs', model, f'{model}_n8', '--scales', *scales],
                env, out / 's12/lift.log')
        checked = 0
        selected = 0
        for c in clips:
            for scale in scales:
                a = read(out / f"lifted/oracle_gt/{model}/{scale}/{c['clip_id']}.json")
                b = read(out / f"lifted/oracle_gt/{model}_n8/{scale}/{c['clip_id']}.json")
                a.pop('model'); b.pop('model')
                assert a == b, 'canonical model versus n8 alias changed a lift'
                stock = read(golden_out / f"lifted/oracle_gt/{model}_n8/{scale}/{c['clip_id']}.json")
                assert b['scale'] == stock['scale']
                assert [o['track_id'] for o in b['objects']] == [o['track_id'] for o in stock['objects']]
                for actual, expected in zip(b['objects'], stock['objects']):
                    for key in ['center', 'center_prior', *manifest['models'][model]['keys'].values()]:
                        assert actual[key] == expected[key], f'selective lifting changed {key}'
                checked += 1
                for obj in b['objects']:
                    k = manifest['models'][model]['keys'][obj['label']]
                    assert k in obj and np.isfinite(obj[k]).all()
                    selected += 1
        assert selected
        save(done, {'synthetic': False, 'split': 'mini smoke only; no scientific result',
                    'compared_lift_files': checked, 'selected_object_centres': selected,
                    'all_numeric_values_exact': True, 'tag': tag, 'scales': scales,
                    'selected_and_prior_exact_vs_stock': True, 'stock_tag': golden['tag'],
                    'canonical_input': str((out / f'recon/{model}').resolve())})
        shutil.copyfile(done, RECORD / model / 'smoke_passed.json')
        status(f'S2 mini smoke {model}: {checked} canonical/n8 lift files exact; {selected} selected centres finite')


def summarize(model, out, tag, manifest):
    import csv

    import numpy as np
    sys.path.insert(0, str(ROOT / 'analysis'))
    from parallax_bootstrap import draw_weights, interval, mean_samples, median_samples

    clips = read(out / 's12/clips_common.json')
    scenes = list(dict.fromkeys(c['scene'] for c in clips))
    si = {s: i for i, s in enumerate(scenes)}
    weights = draw_weights(len(scenes), 1000)
    def rows(name, run, key):
        with (out / f'eval/oracle_gt/rows/{name}/{run.replace("/", "_")}__{key}.csv').open() as fh:
            return list(csv.DictReader(fh))
    def triple(point, samples):
        lo, hi = interval(samples)
        return [float(point), float(lo), float(hi)]
    def calc(rr):
        # Stock eval rows keep failed lifts as misses; medians use finite estimates.
        sc = np.array([si[r['scene']] for r in rr])
        err = np.array([float(r['err']) for r in rr])
        hit = np.array([r['hit@2'] == 'True' for r in rr])
        finite = np.isfinite(err)
        eboot = median_samples(err, sc, weights)
        hboot = 100 * mean_samples(hit, sc, weights)
        return {'n': len(rr), 'n_finite': int(finite.sum()),
                'r2_percent': triple(100 * hit.mean(), hboot),
                'median_bev_m': triple(np.median(err[finite]), eboot)}, err, hit, sc, eboot, hboot
    def difference(a, b):
        aa, ae, ah, sc, _, hb = a
        _bb, be, bh, sb, _, bhb = b
        assert np.array_equal(sc, sb)
        common = np.isfinite(ae) & np.isfinite(be)
        # Paired medians use the same finite GT objects in both estimates.
        am = median_samples(ae[common], sc[common], weights)
        bm = median_samples(be[common], sc[common], weights)
        return {'n_gt': aa['n'], 'n_finite_both': int(common.sum()),
                'd_median_bev_m': triple(np.median(ae[common]) - np.median(be[common]), am - bm),
                'd_r2_points': triple(100 * (ah.mean() - bh.mean()), hb - bhb)}
    results = {'model': model, 'split': 'official val; no fitting or selection',
               'n_clips': len(clips), 'n_scenes': len(scenes),
               'training': manifest['models'][model], 'output': str(out),
               'bootstrap': {'unit': 'scene', 'draws': 1000, 'seed': 0}, 'rows': []}
    for scale in SCALES:
        name = f's12_s2_{model}_{tag}_{scale}'
        for label, key in manifest['models'][model]['keys'].items():
            selected = {}
            baseline = {}
            for v in VARIANTS:
                run = f'{model}_{v}/{scale}'
                sr = [r for r in rows(name, run, key) if r['label'] == label]
                br = [r for r in rows(name, run, 'center_prior') if r['label'] == label]
                assert [(r['clip'], r['ann_token']) for r in sr] == [(r['clip'], r['ann_token']) for r in br]
                if v == 'n1':
                    gt_order = [(r['clip'], r['ann_token']) for r in sr]
                assert [(r['clip'], r['ann_token']) for r in sr] == gt_order
                selected[v], baseline[v] = calc(sr), calc(br)
            for v in VARIANTS:
                results['rows'].append({'class': label, 'key': key, 'variant': v, 'scale': scale,
                                        'tier': 'LiDAR' if scale == 'lidar' else 'LiDAR-free',
                                        **selected[v][0],
                                        'selected_minus_n1': difference(selected[v], selected['n1']),
                                        'selected_minus_prior': difference(selected[v], baseline[v])})
    save(out / 's12/selected_report.json', results)
    return results


def run_model(model, source, manifest, jobs):
    clips = read(source / 's12/clips_common.json')
    from nuscenes.utils.splits import val
    assert {c['scene'] for c in clips} == set(val) and len(clips) == 2587
    out, env, tag = output_env(model, source, clips, manifest)
    done = out / 's12/DONE'
    if done.exists():
        return
    while not all((source / f"recon/{model}_{v}/{c['clip_id']}.npz").is_file() for c in clips for v in VARIANTS):
        time.sleep(60)
    while True:
        available = int(next(line.split()[1] for line in Path('/proc/meminfo').read_text().splitlines()
                             if line.startswith('MemAvailable:'))) * 1024
        if available >= 100 * 2**30:
            break
        time.sleep(60)
    status(f'S2 selected-key full val starts {model}: {len(clips)} clips; {jobs} CPU lift workers; CUDA disabled')
    runs = [f'{model}_{v}' for v in VARIANTS]
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = [pool.submit(execute, ['analysis/parallax_s2_lift.py', '--runs', *runs, '--scales', *SCALES,
                                         '--shards', jobs, '--shard', k], env, out / f's12/lift_{k}.log')
                   for k in range(jobs)]
        for f in futures:
            f.result()
    keys = list(dict.fromkeys(['center_prior', *manifest['models'][model]['keys'].values()]))
    for scale in SCALES:
        name = f's12_s2_{model}_{tag}_{scale}'
        execute(['eval/localization.py', 'oracle_gt', *[f'{r}/{scale}' for r in runs],
                 '--name', name, '--unit', 'scene', '--keys', ','.join(keys), '--pairs', 'scale'],
                env, out / f's12/eval_{scale}.log')
    summarize(model, out, tag, manifest)
    save(done, {'configuration_sha256': digest(out / 's12/configuration.json'),
                'report_sha256': digest(out / 's12/selected_report.json')})
    save(RECORD / model / 'completed.json', {'output': str(out), 'tag': tag,
                                            'report_sha256': digest(out / 's12/selected_report.json')})
    status(f'S2 selected-key full val completed {model}: all 2587 clips /150 scenes, seven variants, three scale tiers/sources')


def main():
    import fcntl
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source', required=True, type=Path)
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--freeze-only', action='store_true')
    args = ap.parse_args()
    RECORD.mkdir(parents=True, exist_ok=True)
    with (RECORD / 'worker.lock').open('a+') as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        manifest = freeze()
        if args.freeze_only:
            return
        smoke(manifest)
        for model in ['vggt', 'pi3', 'cut3r']:
            run_model(model, args.source, manifest, args.jobs)
        save(P / 'runs/s12/S2_SELECTED_COMPLETE', {'record': str(RECORD), 'bundle_id': manifest['bundle_id']})


if __name__ == '__main__':
    main()
