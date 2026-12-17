"""Run every direct synthetic test in a fresh process with temporary output roots."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--scratch',type=Path)
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    if args.scratch:args.scratch=args.scratch.resolve()  # tests run with another working directory
    code=Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory(prefix='ff3d_tests_',dir=args.scratch) as folder:
        temporary=Path(folder);assets=temporary/'assets';(assets/'outputs').mkdir(parents=True)
        project=temporary/'project';project.mkdir()
        da3=os.environ.get('FF3D_DA3_SRC')
        if da3:
            destination=assets/'repos/s5_da3';destination.mkdir(parents=True)
            (destination/'src').symlink_to(Path(da3).resolve(),target_is_directory=True)
        available=bool(da3) or importlib.util.find_spec('depth_anything_3') is not None
        env=os.environ.copy()
        for key in list(env):
            if key.startswith(('FF3D_','S2_','S5_','S10_')) and key not in ('FF3D_DA3_SRC','FF3D_TEST_GUARD'):
                del env[key]
        env.update(FF3D_ROOT=str(assets),FF3D_PROJECT_ROOT=str(project),FF3D_CODE_ROOT=str(code),
                   FF3D_SCORER_ROOT=str(code),FF3D_DATAROOT=str(assets/'nuscenes'),FF3D_NUSC_VERSION='v1.0-mini',
                   FF3D_SEED='543',PYTHONHASHSEED='543',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',
                   MKL_NUM_THREADS='1',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',WANDB_MODE='disabled',DO_NOT_TRACK='1',
                   PYTHONPATH=os.pathsep.join(str(code/x) for x in ('','geometry','datasets','eval','training','setup','analysis')))
        records=[]
        for test in sorted((code/'tests').glob('test_*.py')):
            if test.name=='test_s5_da3.py' and not available:
                records.append(dict(file=test.name,status='SKIP',reason='External Depth Anything 3 preprocessing package unavailable'))
                continue
            guard=env.get('FF3D_TEST_GUARD')
            command=[sys.executable]+([guard] if guard else [])+[str(test)]
            started=time.monotonic()
            try:
                result=subprocess.run(command,cwd=code,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=180)
                rc,body=result.returncode,result.stdout
            except subprocess.TimeoutExpired:
                rc,body=124,'Timed out after 180 seconds'
            records.append(dict(file=test.name,status='PASS' if rc==0 else 'FAIL',returncode=rc,
                                seconds=round(time.monotonic()-started,3),tail=body.splitlines()[-10:]))
        summary={state:sum(x['status']==state for x in records) for state in ('PASS','SKIP','FAIL')}
        report=dict(summary=summary,tests=records,python=sys.executable,seed=543,
                    purpose='Synthetic/unit checks; not scientific results',assets='No weights or dataset; optional DA3 code only')
        if args.output:
            args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(summary))
        for record in records:
            if record['status']!='PASS':print(record['file'],record['status'],record.get('reason',record.get('tail')))
        return bool(summary['FAIL'])


if __name__=='__main__':sys.exit(main())
