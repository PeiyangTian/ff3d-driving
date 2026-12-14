"""Direct paired order-control contrasts on E8's frozen caches; CPU only.

Usage: python analysis/parallax_order.py val_a034d83617a3
Reuses the verified reporters, point support, thresholds, 1000 scene draws/seed0.
Chronological n8 is the reference; no image inference, fit, or variant selection.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from parallax_frames import localization_table
from parallax_report import depth_table, load, moving_table

ROOT = Path(__file__).resolve().parents[1]
P = Path('/mnt/workspace/users/tianjun/research/cs543')
OUT = P / 'root/outputs' / os.environ['FF3D_OUTPUT_SET']


def read(path):
    return json.loads(Path(path).read_text())


def triple(v):
    spec = '+.3e' if max(abs(x) for x in v) < 1e-4 else '+.4f'
    return f'{v[0]:{spec}} [{v[1]:{spec}}, {v[2]:{spec}}]'


def main():
    prefix = sys.argv[1]
    dest = ROOT / 'docs/results/s12/order'
    dest.mkdir(parents=True, exist_ok=True)
    provenance = {'created': datetime.now().astimezone().isoformat(),
                  'git_revision': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                  'git_status': subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT, text=True),
                  'source_sha256': {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in [
                      'analysis/parallax_order.py', 'analysis/parallax_report.py',
                      'analysis/parallax_frames.py', 'analysis/parallax_bootstrap.py']},
                  'clip_sha256': hashlib.sha256((OUT / 's12/clips_common.json').read_bytes()).hexdigest(),
                  'bootstrap': {'unit': 'scene', 'draws': 1000, 'seed': 0}, 'models': {}}
    lines = ['# E8 paired order control', '',
             'Shuffled minus chronological eight frames; same frame set, reference, clips and objects.',
             '2587 paired clips /150 official-val scenes; 95% scene intervals (1000 draws, seed0).',
             'Shuffle is the mini-frozen nonidentity SHA256(seed543, clip-id) permutation.',
             'No preferred order is selected on val. This supplements the existing seven-variant tables.', '',
             'Scale tier: **LiDAR** for depth and motion. Predictor/ego-speed metadata: **odometry upper bound**.',
             'Depth uses the original joint support of all seven variants and both image-only references.', '',
             '| model | background points | Δ mean absolute log error | object pixels | Δ object error | moving observations /scenes | Δ motion slope |',
             '|---|---|---|---|---|---|---|']
    loc_lines = ['', 'Localization uses `center_prior`. Each paired median conditions on finite lifts;',
                 'recall counts failed estimates as misses. Both GT and finite supports match in these data.', '',
                 '| model | class | GT observations | scale tier/source | Δ median BEV m | Δ R@2 points |',
                 '|---|---|---|---|---|---|']
    for model in ['vggt', 'cut3r', 'pi3']:
        source = f'{prefix}_{model}'
        tag = f'order_{source}'
        cols, clips, objects, scenes = load(source)
        baseline = f'{model}_n8'
        shuffle = f'{model}_shuf'
        # All original runs remain in the common-valid-point intersection.
        runs = [baseline, *[f'{model}_{v}' for v in ['n1', 'n2', 'n4', 's2', 's4', 'shuf']],
                'dav2_metric', 'unidepth_v2']
        depth_table(tag, cols, clips, scenes, runs, 'depth_order')
        moving_table(tag, cols, clips, scenes, objects, [baseline, shuffle], 1, 'moving_order')
        folder = OUT / f's12/report/{tag}'
        moving_md = folder / 'moving_order.md'
        text = moving_md.read_text().replace(
            'a multi-frame run and the first run (the single-frame control), which removes the object\'s appearance error.',
            'the shuffled run and the chronological eight-frame run, holding the frame set and reference fixed.')
        moving_md.write_text(text)
        d = read(folder / 'depth_order.json')
        motion = read(folder / 'moving_order.json')['groups']['moving, all'][f'diff:{shuffle}']
        bg, fg = d[f'{shuffle}/diff_background'], d[f'{shuffle}/diff_on_object']
        lines.append(f"| {model} | {bg['n']} | {triple(bg['diff'])} | {fg['n']} | {triple(fg['diff'])} | "
                     f"{motion['n']} /{motion['scenes']} | {triple(motion['slope'])} |")
        for scale in ['lidar', 'mono_depth_focal', 'mono_depth.unidepth_v2']:
            name = f's12_{source}_{scale}'
            base = f'{baseline}/{scale}'
            others = [f'{model}_{v}/{scale}' for v in ['n1', 'n2', 'n4', 's2', 's4', 'shuf']]
            localization_table(tag, name, 'center_prior', base, others)
            a = read(folder / f'localization_{name}_center_prior.json')
            for cls in ['car', 'pedestrian']:
                row = a[f'{cls}/all/{shuffle}/{scale}']
                tier = 'LiDAR' if scale == 'lidar' else 'LiDAR-free'
                loc_lines.append(f"| {model} | {cls} | {row['n']} | {tier}/{scale} | "
                                 f"{triple(row['d_err'])} | {triple(row['d_r2'])} |")
        target = dest / model
        target.mkdir(exist_ok=True)
        for f in folder.glob('*'):
            if f.suffix == '.md':
                tier = 'LiDAR-free' if 'mono_depth' in f.name else 'LiDAR'
                note = f'Scale tier: **{tier}**; ego-pose metadata: **odometry upper bound**. Baseline is chronological n8.\n\n'
                (target / f.name).write_text(note + f.read_text())
            elif f.suffix == '.json':
                shutil.copyfile(f, target / f.name)
        provenance['models'][model] = {'collect_source': str(OUT / f's12/collect/{source}'),
                                       'reports': str(folder), 'baseline': baseline, 'shuffle': shuffle}
        print(model, 'order contrasts complete', flush=True)
    lines += loc_lines + ['', 'These contrasts quantify sensitivity to one fixed permutation, not a search over orders.',
                         'Small effects are displayed in scientific notation; use their intervals to assess whether a gain is resolved.',
                         'All class/range/motion/ego-speed tables and unrounded JSONs are in the model subfolders.']
    (dest / 'README.md').write_text('\n'.join(lines) + '\n')
    (dest / 'manifest.json').write_text(json.dumps(provenance, indent=2) + '\n')


if __name__ == '__main__':
    main()
