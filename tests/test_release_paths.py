"""A relocated checkout must honor explicit asset, code and interpreter roots."""
import os
from pathlib import Path
import sys
import subprocess
import tempfile
from unittest.mock import patch

CODE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(CODE/'training'))
from lift_head_workflow import Workflow


def test_worker_uses_explicit_roots_without_original_checkout():
    with tempfile.TemporaryDirectory() as folder:
        root=Path(folder)
        assets=root/'assets';data=root/'nuscenes';can=root/'can'
        with patch.dict(os.environ,FF3D_CODE_ROOT=str(CODE),FF3D_PYTHON=sys.executable,
                        FF3D_ROOT=str(assets),FF3D_DATAROOT=str(data),FF3D_CAN_ROOT=str(can)):
            flow=Workflow(root/'project','portable_unit')
            assert flow.w==CODE and flow.python==sys.executable
            env=flow.env('s10_portable_unit',root/'clips.json')
            assert env['FF3D_ROOT']==str(assets)
            assert env['FF3D_DATAROOT']==str(data) and env['FF3D_CAN_ROOT']==str(can)
            assert env['FF3D_OUTPUT_SET']=='s10_portable_unit'
            assert env['FF3D_SEED']=='543'


def test_cached_replay_fails_before_work_when_frozen_inputs_are_absent():
    with tempfile.TemporaryDirectory() as folder:
        env=dict(os.environ,FF3D_PROJECT_ROOT=folder,FF3D_CODE_ROOT=str(CODE),
                 FF3D_SCORER_ROOT=str(CODE),FF3D_PYTHON=sys.executable)
        result=subprocess.run([sys.executable,str(CODE/'scripts/reproduce_cached.py'),'heads'],
                              env=env,text=True,capture_output=True,timeout=30)
        assert result.returncode==2
        assert 'Frozen training choice missing' in result.stderr,result.stderr[-800:]


if __name__=='__main__':
    test_worker_uses_explicit_roots_without_original_checkout()
    test_cached_replay_fails_before_work_when_frozen_inputs_are_absent()
    print('Relocated worker roots passed')
