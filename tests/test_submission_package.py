"""The course README is generated only in the archive; worktree files cannot leak."""
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import zipfile

CODE=Path(__file__).resolve().parents[1]


def test_archive_uses_tracked_source_and_external_output():
    spec=importlib.util.spec_from_file_location('course_package',CODE/'scripts/package_submission.py')
    package=importlib.util.module_from_spec(spec);spec.loader.exec_module(package)
    with tempfile.TemporaryDirectory() as folder:
        root=Path(folder);repo=root/'repo';repo.mkdir();output=root/'course'
        def git(*args):subprocess.run(['git',*args],cwd=repo,check=True,capture_output=True)
        git('init','-q');git('config','user.name','Test client');git('config','user.email','ff3d-test-client')
        table='| Folder | What the code does | Report section, table or figure |\n|---|---|---|\n| `example/` | Synthetic example | |\n'
        files={'README.md':'Project source\n','environment.yml':'name: test\n','.gitignore':'__pycache__/\n',
               'geometry/example.py':'value = 1\n','variants/README.md':'# Experimental variants\n\n'+table,
               'variants/example/geometry/example.py':'value = 2\n','docs/results/bulk.json':'{}\n'}
        for name,text in files.items():
            path=repo/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text)
        git('add','.');git('commit','-q','-m','Create packaging fixture')
        (repo/'analysis').mkdir();(repo/'analysis/untracked_canary.py').write_text('must_not_export = True\n')
        package.ROOT=repo
        package.main(['--output-dir',str(output)])
        before=hashlib.sha256((output/'ff3d_code.zip').read_bytes()).hexdigest()
        with zipfile.ZipFile(output/'ff3d_code.zip') as archive:
            assert archive.testzip() is None
            assert archive.read('geometry/example.py')==b'value = 1\n'
            assert archive.read('variants/example/geometry/example.py')==b'value = 2\n'
            assert table.encode() in archive.read('SUBMISSION_README.md')
            assert 'docs/results/bulk.json' not in archive.namelist()
            assert hashlib.sha256(b'value = 1\n').hexdigest() in archive.read('MANIFEST.txt').decode()
            assert 'analysis/untracked_canary.py' not in archive.namelist()
        assert not (repo/'SUBMISSION_README.md').exists() and not (repo/'submission').exists()
        package.main(['--output-dir',str(output)])
        assert hashlib.sha256((output/'ff3d_code.zip').read_bytes()).hexdigest()==before
        try:package.main(['--output-dir',str(repo/'submission')])
        except ValueError:pass
        else:raise AssertionError('Archive output inside public checkout was accepted')


if __name__=='__main__':
    test_archive_uses_tracked_source_and_external_output()
    print('Course-only README, tracked source and external archive output passed')
