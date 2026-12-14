"""Publish completed train-selected S12 localization supplements; no fitting or inference.

Usage: python analysis/parallax_s2_publish.py [vggt pi3 cut3r]
Reads immutable run records from runs/s12/s2_selected, writes docs/results/s12/s2_selected.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = Path('/mnt/workspace/users/tianjun/research/cs543')
RECORD = P / 'runs/s12/s2_selected'
DEST = ROOT / 'docs/results/s12/s2_selected'


def read(path):
    return json.loads(Path(path).read_text())


def triple(v):
    return f'{v[0]:.4f} [{v[1]:.4f}, {v[2]:.4f}]'


def main():
    models = sys.argv[1:] or [m for m in ['vggt', 'pi3', 'cut3r'] if (RECORD / m / 'completed.json').exists()]
    frozen = read(RECORD / 'frozen.json')
    DEST.mkdir(parents=True, exist_ok=True)
    summary = ['# S12 train-selected localization supplement', '',
               'Official val, 2587 paired clips /150 scenes. These are separate fitted-centre re-lifts of the',
               'frozen reconstructions; no new model inference, fitting or choice on val. The main A/B/C baseline is preserved.', '',
               'S2 keys maximize official-train R@1 at LiDAR scale, with its recorded ties. We freeze the first completed',
               f'per-model train component in bundle `{frozen["bundle_id"]}` and use each generation\'s original centre base.',
               'The same constants and class key apply to every frame variant and every reported scale.',
               'VGGt/CUT3R use 1182 train clips /62 scenes; Pi3 uses 2898 traincal clips /150 official-train scenes.',
               'Class dimensions use all 700 official-train scenes. These traincal scenes are disjoint from val.', '',
               'Scale tiers: **LiDAR**; **LiDAR-free** DAV2 Metric and UniDepth V2. S2 centre constants/selection use train',
               'LiDAR supervision; LiDAR-free here describes the test-time scale source. Oracle masks are GT-prompted.',
               'Range/motion/ego-speed stratification uses **odometry upper bound** metadata from dataset poses.', '',
               'All intervals: 95% scene percentile bootstrap, 1000 draws, seed0. Recall@2 counts missing predictions as misses.',
               'Error medians condition on finite estimates; each paired difference uses the intersection of finite GT objects.',
               'A difference of medians is reported, not the median per-object error difference.', '',
               '| model | class | train key | train objects | val GT /finite | scale tier /source | n8 median BEV m | n8−n1 m | selected−prior at n8 m |',
               '|---|---|---|---|---|---|---|---|---|']
    provenance = {'frozen': frozen, 'models': {}, 'inference_provenance': '../val/manifest.json',
                  'publication_git_revision': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                  'reporting_source_sha256': {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                                              for name in ['analysis/parallax_frames.py', 'analysis/parallax_s2_publish.py']},
                  'note': 'All original S2 snapshot bytes and train cohorts remain on NAS; hashes pinned here.'}
    for model in models:
        complete = read(RECORD / model / 'completed.json')
        out = Path(complete['output'])
        report = out / 's12/selected_report.json'
        assert hashlib.sha256(report.read_bytes()).hexdigest() == complete['report_sha256']
        data = read(report)
        dest = DEST / model
        dest.mkdir(exist_ok=True)
        shutil.copyfile(report, dest / 'metrics.json')
        shutil.copyfile(RECORD / model / 'smoke_passed.json', dest / 'mini_alias_smoke.json')
        configuration = read(out / 's12/configuration.json')
        compact = dict(configuration)
        compact['identity'] = list(configuration['identity'])
        compact['identity'][3] = {'path': str(out / 's12/clips_common.json'),
                                  'sha256': configuration['clip_sha256'], 'n': configuration['n_clips']}
        compact['full_configuration_path'] = str(out / 's12/configuration.json')
        compact['full_configuration_sha256'] = hashlib.sha256((out / 's12/configuration.json').read_bytes()).hexdigest()
        (dest / 'configuration.json').write_text(json.dumps(compact, indent=2) + '\n')
        recipe = out / 's12/evaluation_recipe.json'
        if recipe.exists():
            shutil.copyfile(recipe, dest / recipe.name)
        audit = RECORD / model / 'baseline_invariance.json'
        if audit.exists():
            shutil.copyfile(audit, dest / audit.name)
        env = dict(os.environ, **configuration['environment'])
        env['CUDA_VISIBLE_DEVICES'] = ''
        keys = list(dict.fromkeys(data['training']['keys'].values()))
        tables = []
        for scale in ['lidar', 'mono_depth_focal', 'mono_depth.unidepth_v2']:
            name = f's12_s2_{model}_{complete["tag"]}_{scale}'
            spec = [f'{model}_{v}/{scale}' for v in ['n1', 'n2', 'n4', 'n8', 's2', 's4', 'shuf']]
            for key in keys:
                # Existing core reporter provides the same fixed range/motion/ego-speed strata.
                subprocess.run([sys.executable, 'analysis/parallax_frames.py', 'localization',
                                f's2_{model}', name, key, *spec], cwd=ROOT, env=env,
                               stdout=subprocess.DEVNULL, check=True)
            srcs = list((out / f's12/report/s2_{model}').glob(f'localization_{name}_*.md'))
            srcs += [out / f'eval/oracle_gt/{name}.md']
            for src in srcs:
                tier = 'LiDAR' if scale == 'lidar' else 'LiDAR-free'
                text = (f'Scale tier: **{tier}**. Ego-pose-derived metadata: **odometry upper bound**.\n\n'
                        'Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; '
                        'other class/key combinations in these scorer tables are supplemental.\n\n')
                (dest / src.name).write_text(text + src.read_text())
                tables.append(src.name)
                if src.name.startswith('localization_') and src.with_suffix('.json').exists():
                    shutil.copyfile(src.with_suffix('.json'), dest / src.with_suffix('.json').name)
        lines = [f'# {model}: fixed S2 class keys', '', '[Selection and source provenance](../manifest.json).', '',
                 'Every scale/source and every frozen frame variant is reported. Intervals are 95% scene bootstrap (1000, seed0).',
                 'GT/finite counts are explicit; paired finite support is in metrics.json.', '',
                 '| class | key | tier/source | variant | GT /finite | R@2 % | median BEV m | Δ vs n1 m | Δ vs prior m |',
                 '|---|---|---|---|---|---|---|---|---|']
        for r in data['rows']:
            lines.append(f"| {r['class']} | {r['key']} | {r['tier']} /{r['scale']} | {r['variant']} | "
                         f"{r['n']} /{r['n_finite']} | {triple(r['r2_percent'])} | {triple(r['median_bev_m'])} | "
                         f"{triple(r['selected_minus_n1']['d_median_bev_m'])} | {triple(r['selected_minus_prior']['d_median_bev_m'])} |")
            if r['variant'] == 'n8':
                summary.append(f"| {model} | {r['class']} | {r['key']} | {data['training']['train_objects'][r['class']]} | "
                               f"{r['n']} /{r['n_finite']} | {r['tier']} /{r['scale']} | {triple(r['median_bev_m'])} | "
                               f"{triple(r['selected_minus_n1']['d_median_bev_m'])} | "
                               f"{triple(r['selected_minus_prior']['d_median_bev_m'])} |")
        lines += ['', 'Fixed class/range/motion/ego-speed strata and full stock scorer:', '']
        lines += [f'- [{name}]({name})' for name in sorted(tables)]
        if audit.exists():
            lines += ['', '[Baseline invariance](baseline_invariance.json): every original center_prior raw row is preserved.']
        (dest / 'README.md').write_text('\n'.join(lines) + '\n')
        provenance['models'][model] = {'completion': complete, 'configuration': compact,
                                        'mini_smoke': read(dest / 'mini_alias_smoke.json')}
    summary += ['', 'Current model tables: ' + ', '.join(f'[{m}]({m}/README.md)' for m in models) + '.', '',
                'This supplement changes centre estimators only. The core depth, pose, parallax and moving-point diagnostics are unchanged.',
                'Interpret mixed or unresolved intervals as measured; the train-selected key is retained even when it is worse on val.', '',
                'D7: S2 successor per-model completed train generations replace the obsolete prototype gate. We preserve their original',
                'centre bases rather than the hybrid compatibility export. VGGt/CUT3R fit/choice cohorts are staged (62 scenes),',
                'so these results test the frozen available train fits, not a fit to all 700 train scenes. No fit is updated using val.']
    summary += ['', 'D8: unrequested L-shape work/output is omitted; all reported centres/prior match full stock mini lifting exactly.',
                'D9: remaining model scoring may use the existing E8 scene-multiplicity bootstrap through a process-local adapter.',
                'Matching, rows, thresholds, scene draws and statistics are unchanged; per-model evaluation recipes identify its use.',
                'The stock/adapter mini scorer Markdown and 504 GT rows match byte for byte, with 17 synthetic interval controls.',
                'VGGt completed with the original stock scorer. [Controls](../verification/s2_controls.md).']
    (DEST / 'README.md').write_text('\n'.join(summary) + '\n')
    (DEST / 'manifest.json').write_text(json.dumps(provenance, indent=2) + '\n')
    print('Published S2 supplement:', ', '.join(models))


if __name__ == '__main__':
    main()
