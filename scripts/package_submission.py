"""Package tracked project source from HEAD; no worktree or asset files are inputs."""
import argparse
import datetime
import hashlib
import io
import os
from pathlib import Path, PurePosixPath
import subprocess
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ROOTS = {'analysis','datasets','eval','geometry','perception','scripts','setup','tests','training','viz','variants'}
SUFFIXES = {'.py','.sh','.ps1','.bat','.json','.txt','.yml','.yaml','.toml','.ini','.cfg','.c','.cpp','.h','.md'}
TOP = {'README.md','environment.yml','.gitignore'}
EXTRA = {'report/scripts/cdf_error.py'}  # written for the report, included when tracked
SUBMISSION_TEXT = '''# CS543 Group 35: project source code

This archive contains the source written for the project, synthetic tests and
environment.yml. External model implementations, checkpoints, datasets, cached
predictions, fitted model files, bulk result records and report media are separate.
MANIFEST.txt records the exported commit and the size and hash of every file.

To run the unit tests:

```bash
conda env create -f environment.yml
conda activate ff3d
python scripts/run_tests.py
```

They need no dataset, weights or GPU and no FF3D_* variables; 48 tests pass and one is
skipped. Run the code and the tests on Linux or macOS, or on Windows inside WSL: several
drivers use fcntl file locks, which Python does not provide on Windows.

Where to look first:

| File | What it does | Report |
|---|---|---|
| perception/export_masks.py | Object masks from Grounding DINO and SAM 2.1, or from annotated boxes | Section 3.1 |
| geometry/lift.py | Metric scale; from the depth inside a mask to a point in the vehicle frame | Section 3.2 |
| geometry/lift_head.py, training/lift_head_train.py | Features, targets and fitting of the lifting head | Section 3.3 |
| training/lift_head_confidence.py | Confidence head | Section 3.4 |
| eval/localization.py, eval/metrics.py | Matching, recall, average precision and scene bootstrap | Section 4.1 |
| geometry/recon_*.py | Adapters that run the external depth and reconstruction models | Sections 4.2, 4.3 |
| analysis/parallax_*.py | Recall against the time span of the input frames | Figure 3 |
| training/lift_head_metric3d.py | Comparison of the Metric3D v2 pipeline with the detectors | Tables 2, 3 |
| training/surround_driver.py, surround_worker.py, surround_train.py | Six cameras, official protocol | Section 4.6 |
| training/train.py, training/s14_train.py | Fine-tuning of VGGT and UniDepth V2 with LiDAR depth | Section 4.8 |

The models themselves are external code and are not included; Table 11 of the report lists
their sources.

| Directory | Purpose |
|---|---|
| datasets | Dataset readers and clip construction; camera-time frame alignment. |
| perception | Detector/segmenter connections and mask export. |
| geometry | Depth adapters and metric scale; mask lifting and center fusion. |
| training | Learned center correction and confidence ranking; train-scene fitting. |
| eval | Object matching, BEV metrics and scene-bootstrap intervals. |
| analysis | Range, motion, frame-budget, transfer and other controlled comparisons. |
| viz | Plotting, galleries and video-rendering code. |
| setup | Fetch/version instructions and external-library compatibility helpers. |
| scripts | Cached reproduction helpers, test runner and this archive builder. |
| tests | Synthetic geometry, statistics and driver controls. |
| report/scripts | Script of the error-distribution figure (Figure 8 of the report). |
| variants | Experiment-specific alternative implementations; outside the tested root pipeline. |

Pipeline order: masks → depth cache → metric scale → lifting → center head →
confidence head → matching/scoring. Use the public README for the asset layout and
ordered commands. The commands of the cached replay, which needs the external assets, are:

```bash
export FF3D_PROJECT_ROOT=/path/to/experiment-assets
export FF3D_CODE_ROOT="$PWD"
export FF3D_ROOT="$FF3D_PROJECT_ROOT/root"
export FF3D_DATAROOT="$FF3D_PROJECT_ROOT/data/nuscenes"
export FF3D_NUSC_VERSION=v1.0-trainval
python scripts/reproduce_cached.py features
python scripts/reproduce_cached.py heads
python scripts/reproduce_cached.py tables
```

The cached replay requires the frozen 0.15-threshold masks, Metric3D v2 depth,
training-fitted joint models, the declared clip/scene lists and detector references.
The current front-camera detector reference uses nms_front, including the standard
nuScenes camera formatter's additional duplicate suppression. Raw/native detector
AP in historical records is not the current headline. The official six-camera
comparison is a separate protocol. The tables command renders checked aggregate
records from the public checkout, not a new scoring or bootstrap run.
Run the full cached recipe from a Git checkout: some provenance helpers require
Git metadata, which this source-only ZIP omits. The unpacked ZIP supports the
synthetic tests directly. Both head budgets use a threshold selected on 700
training scenes; the pretrained backbone has its own external training data.
Training and selection use official training scenes; validation is reporting only.
The optional preprocessing test needs the external Depth Anything 3 code through
FF3D_DA3_SRC; without it the test is skipped.
Many scripts in analysis/, viz/, setup/ and training/ assume the directory layout of our
GPU server (/mnt/workspace/...). Set FF3D_PROJECT_ROOT where a script reads it, and edit
the path at the top of the script otherwise.

In the public repository, docs/results/headline.json and its source Markdown table
contain the headline records. The report tables are generated from the compact
records and frozen inputs described in report/ and docs/REPRODUCTION.md. Those bulk
records and report files are intentionally outside this source-only ZIP; source
replay does not create the missing assets. External assets and licenses are listed
in the public README and docs/EXTERNAL_ASSETS.md.

The variants folders retain experiment-authored changes and exclude inherited older
shared copies. The same variant table follows this guide in the archive.
'''
DENIED = {'data','weights','checkpoints','cache','caches','outputs','figures','results','vendor','vendored','third_party','third-party','repos','external','node_modules','__pycache__'}


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output-dir',type=Path,default=ROOT.parent/(ROOT.name+'_course_archive'))
    args=ap.parse_args(argv)
    out=args.output_dir.resolve()
    if out==ROOT.resolve() or ROOT.resolve() in out.parents:
        raise ValueError('Write the course archive outside the public checkout')
    def git(*args):
        return subprocess.check_output(['git',*args],cwd=ROOT)
    revision = git('rev-parse','HEAD').decode().strip()
    stamp = int(git('show','-s','--format=%ct',revision))
    selected, modes = [], {}
    for row in git('ls-tree','-rlz',revision).split(b'\0'):
        if not row: continue
        metadata, raw = row.split(b'\t',1)
        mode, kind, oid, size = metadata.decode().split()
        name = raw.decode(); p = PurePosixPath(name)
        original = PurePosixPath('/'.join(p.parts[2:])) if p.parts[0]=='variants' and len(p.parts)>2 else p
        if p.parts[0] not in ROOTS and name not in TOP and name not in EXTRA: continue
        if kind!='blob' or mode=='120000' or int(size)>1_000_000: continue
        if any(x.lower() in DENIED for x in original.parts[:-1]): continue
        if str(original).startswith(('setup/patches/','geometry/params/')): continue
        if p.suffix.lower() not in SUFFIXES and name not in TOP: continue
        selected.append(name); modes[name] = int(mode,8)
    for name in TOP:
        if name not in selected: raise RuntimeError('Required tracked file missing: '+name)
    content = git('archive','--format=tar',revision,'--',*selected)
    variants=git('show',revision+':variants/README.md').decode('utf8')
    submission=(SUBMISSION_TEXT.rstrip()+'\n\n'+variants).encode('utf8')
    out.mkdir(parents=True,exist_ok=True)
    temporary = out/'ff3d_code.zip.tmp'
    manifest, total = [], 0
    with tarfile.open(fileobj=io.BytesIO(content)) as source, zipfile.ZipFile(temporary,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as target:
        info=zipfile.ZipInfo('SUBMISSION_README.md',datetime.datetime.fromtimestamp(max(stamp,315532800),datetime.timezone.utc).timetuple()[:6])
        info.create_system=3;info.external_attr=0o100644<<16;info.compress_type=zipfile.ZIP_DEFLATED
        target.writestr(info,submission,compresslevel=9)
        manifest.append(('SUBMISSION_README.md',len(submission),hashlib.sha256(submission).hexdigest()));total+=len(submission)
        for member in source:
            if not member.isfile(): continue
            assert member.name in modes
            data = source.extractfile(member).read()
            info = zipfile.ZipInfo(member.name,datetime.datetime.fromtimestamp(max(stamp,315532800),datetime.timezone.utc).timetuple()[:6])
            info.create_system=3; info.external_attr=modes[member.name]<<16; info.compress_type=zipfile.ZIP_DEFLATED
            target.writestr(info,data,compresslevel=9)
            manifest.append((member.name,len(data),hashlib.sha256(data).hexdigest()));total+=len(data)
        rows=[f'Commit: {revision}',f'Files: {len(manifest)} (without this list)',f'Source bytes: {total}','','bytes\tsha256\tpath']
        rows+=[f'{length}\t{digest}\t{name}' for name,length,digest in sorted(manifest)]
        info=zipfile.ZipInfo('MANIFEST.txt',datetime.datetime.fromtimestamp(max(stamp,315532800),datetime.timezone.utc).timetuple()[:6])
        info.create_system=3;info.external_attr=0o100644<<16;info.compress_type=zipfile.ZIP_DEFLATED
        target.writestr(info,('\n'.join(rows)+'\n').encode('utf8'),compresslevel=9)
    size=temporary.stat().st_size
    if size>=5_000_000:
        temporary.unlink();raise RuntimeError('Source ZIP exceeds 5 MB')
    destination=out/'ff3d_code.zip';os.replace(temporary,destination)
    rows[3:3]=[f'ZIP bytes: {size}','ZIP SHA256: '+hashlib.sha256(destination.read_bytes()).hexdigest()]
    (out/'MANIFEST.txt').write_text('\n'.join(rows)+'\n',encoding='utf-8',newline='\n')
    with zipfile.ZipFile(destination) as archive:
        assert archive.testzip() is None
        (out/'SUBMISSION_README.md').write_bytes(archive.read('SUBMISSION_README.md'))
    print(f'{revision}: {len(manifest)} files, {total} source bytes, {size} ZIP bytes')


if __name__=='__main__': main()
