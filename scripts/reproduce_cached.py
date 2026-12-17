"""Replay fixed-threshold Metric3D validation results from trusted frozen caches."""
import argparse
import json
import os
from pathlib import Path
import sys


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('step',choices=('features','heads','tables'))
    ap.add_argument('--output-dir',type=Path,help='Derived table directory, default: external asset root/derived_tables')
    args=ap.parse_args()
    if args.step!='tables' and 'FF3D_PROJECT_ROOT' not in os.environ:
        ap.error('Set FF3D_PROJECT_ROOT to the preserved experiment-asset layout')
    code=Path(__file__).resolve().parents[1]
    if args.step=='tables':
        sys.path.insert(0,str(code/'analysis'))
        from headline_tables import render
        records=code/'docs/results/headline.json'
        if not records.is_file():ap.error('Use a public Git checkout for aggregate result records; the source-only ZIP omits them')
        text=render(json.loads(records.read_text(encoding='utf8')))
        if args.output_dir:
            args.output_dir.mkdir(parents=True,exist_ok=True)
            (args.output_dir/'headline.md').write_text(text,encoding='utf8')
        print(text)
        return
    os.environ.setdefault('FF3D_CODE_ROOT',str(code))
    os.environ.setdefault('FF3D_PYTHON',sys.executable)
    if 'FF3D_DATAROOT' in os.environ:
        os.environ.setdefault('FF3D_CAN_ROOT',os.environ['FF3D_DATAROOT'])
    sys.path[:0]=[str(code/x) for x in ('training','geometry','datasets','eval')]
    import lift_head_metric3d_fast as recipe
    project=Path(os.environ['FF3D_PROJECT_ROOT'])
    if not (project/'runs/s10/budget_10/CHOICE_BEFORE_VAL.json').is_file():
        ap.error('Frozen training choice missing; see docs/REPRODUCTION.md for the required assets')
    run=recipe.configure('threshold')
    choice=json.loads((run/'CHOICE_BEFORE_VAL.json').read_text())
    tag=choice['threshold']
    if tag!='015':
        ap.error('The headline replay expects the frozen 0.15 training choice')
    if args.step=='features':
        required=[project/'runs/s10/budget_8/val_015_lift.done',
                  project/'runs/s10/budget_9/val.json',
                  project/'root/outputs/s10_h_015_val/masks/gdino2_sam2',
                  project/'root/outputs/s10_m_oracle_val/recon']
        missing=[str(p) for p in required if not p.exists()]
        if missing:ap.error('Frozen input layout is incomplete: '+', '.join(missing))
        recipe.detector_features(run,'val',tag)
    elif args.step=='heads':
        for n in (150,700):
            if not (run/f'model_{n}_{tag}.pkl').is_file():
                ap.error(f'Trusted frozen joint model missing for {n} training scenes')
        recipe.apply(run,tag,choice['radius'])
    else:
        output=args.output_dir or project/'derived_tables'
        output.mkdir(parents=True,exist_ok=True)
        recipe.m.D=output
        text=recipe.m.detection_report(prefix='M_H_threshold')
        (output/'headline.md').write_text(text,encoding='utf-8')
        print(output/'headline.md')


if __name__=='__main__':main()
