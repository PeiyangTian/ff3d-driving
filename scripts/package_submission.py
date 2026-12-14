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
SUBMISSION_TEXT = '# CS543 Group 35: project source code\n\nThis archive contains the source written for the project, synthetic tests and\nenvironment.yml. External model implementations, checkpoints, datasets, cached\npredictions, fitted model files, bulk result records and report media are separate.\nThe adjacent MANIFEST.txt records the exported commit, paths, sizes and hashes.\n\n| Directory | Purpose |\n|---|---|\n| datasets | Dataset readers and clip construction; camera-time frame alignment. |\n| perception | Detector/segmenter connections and mask export. |\n| geometry | Depth adapters and metric scale; mask lifting and center fusion. |\n| training | Learned center correction and confidence ranking; train-scene fitting. |\n| eval | Object matching, BEV metrics and scene-bootstrap intervals. |\n| analysis | Range, motion, frame-budget, transfer and other controlled comparisons. |\n| viz | Plotting, galleries and video-rendering code. |\n| setup | Fetch/version instructions and external-library compatibility helpers. |\n| scripts | Cached reproduction helpers, test runner and this archive builder. |\n| tests | Synthetic geometry, statistics and driver controls. |\n| variants | Experiment-specific alternative implementations; outside the tested root pipeline. |\n\nPipeline order: masks → depth cache → metric scale → lifting → center head →\nconfidence head → matching/scoring. Use the public README for the asset layout and\nordered commands. The main cached commands are:\n\n```bash\nexport FF3D_PROJECT_ROOT=/path/to/experiment-assets\nexport FF3D_CODE_ROOT="$PWD"\nexport FF3D_ROOT="$FF3D_PROJECT_ROOT/root"\nexport FF3D_DATAROOT="$FF3D_PROJECT_ROOT/data/nuscenes"\nexport FF3D_NUSC_VERSION=v1.0-trainval\npython scripts/reproduce_cached.py features\npython scripts/reproduce_cached.py heads\npython scripts/reproduce_cached.py tables\npython scripts/run_tests.py\n```\n\nThe cached replay requires the frozen 0.15-threshold masks, Metric3D v2 depth,\ntraining-fitted joint models, the declared clip/scene lists and detector references.\nThe current front-camera detector reference uses nms_front, including the standard\nnuScenes camera formatter\'s additional duplicate suppression. Raw/native detector\nAP in historical records is not the current headline. The official six-camera\ncomparison is a separate protocol. The tables command renders checked aggregate\nrecords from the public checkout, not a new scoring or bootstrap run.\nRun the full cached recipe from a Git checkout: some provenance helpers require\nGit metadata, which this source-only ZIP omits. The unpacked ZIP supports the\nsynthetic tests directly. Both head budgets use a threshold selected on 700\ntraining scenes; the pretrained backbone has its own external training data.\nTraining and selection use official training scenes; validation is reporting only.\nThe optional preprocessing test needs the external Depth Anything 3 code through\nFF3D_DA3_SRC. Other synthetic checks need no dataset, weights or GPU.\n\nIn the public repository, docs/results/headline.json and its source Markdown table\ncontain the headline records. The report tables are generated from the compact\nrecords and frozen inputs described in report/ and docs/REPRODUCTION.md. Those bulk\nrecords and report files are intentionally outside this source-only ZIP; source\nreplay does not create the missing assets. External assets and licenses are listed\nin the public README and docs/EXTERNAL_ASSETS.md.\n\nThe variants folders retain experiment-authored changes and exclude inherited older\nshared copies. The same variant table follows this guide in the archive.\n'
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
        if p.parts[0] not in ROOTS and name not in TOP: continue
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
    size=temporary.stat().st_size
    if size>=5_000_000:
        temporary.unlink();raise RuntimeError('Source ZIP exceeds 5 MB')
    destination=out/'ff3d_code.zip';os.replace(temporary,destination)
    rows=[f'Commit: {revision}',f'Files: {len(manifest)}',f'Source bytes: {total}',f'ZIP bytes: {size}',
          'ZIP SHA256: '+hashlib.sha256(destination.read_bytes()).hexdigest(),'','bytes\tsha256\tpath']
    rows += [f'{size}\t{digest}\t{name}' for name,size,digest in sorted(manifest)]
    (out/'MANIFEST.txt').write_text('\n'.join(rows)+'\n',encoding='utf-8',newline='\n')
    with zipfile.ZipFile(destination) as archive:
        assert archive.testzip() is None
        (out/'SUBMISSION_README.md').write_bytes(archive.read('SUBMISSION_README.md'))
    print(f'{revision}: {len(manifest)} files, {total} source bytes, {size} ZIP bytes')


if __name__=='__main__': main()
