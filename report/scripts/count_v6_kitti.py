"""Optional read-only count of existing G1 KITTI train feature-cache labels.
No inference or fitting; requires SSH access to the frozen producer artifacts.
"""
import subprocess,shlex,json,hashlib
from pathlib import Path
code="""import json,hashlib,collections,numpy as np
from pathlib import Path
p=Path('/mnt/workspace/users/tianjun/research/cs543'); c=json.loads((p/'runs/g1/cohorts/KITTI_train.json').read_text()); counts=collections.Counter();nonempty=0;h=hashlib.sha256()
for image in c['images']:
 f=p/'root/outputs/g1_1/KITTI/train'/f'{image}.npz'
 with np.load(f) as a: labels=a['label'].tolist()
 counts.update(labels);nonempty+=bool(labels);h.update(image.encode());h.update(json.dumps(labels).encode())
print(json.dumps(dict(producer_commit='7086039',source='root/outputs/g1_1/KITTI/train/*.npz:label',images=len(c['images']),nonempty=nonempty,drives=len(set(c['clusters'])),counts=dict(counts),ordered_labels_sha256=h.hexdigest())))
"""
r=subprocess.run(['ssh','yscdsw','/mnt/workspace/users/tianjun/research/cs543/wt/s10/.venv/bin/python -c '+shlex.quote(code)],capture_output=True)
if r.returncode: print(r.stderr.decode());raise SystemExit(r.returncode)
b=r.stdout;print(json.loads(b));f=Path('report/data/sources/derived/v6/kitti_train_counts.json');f.write_bytes(b)
m=Path('report/data/manifest.json');rows=json.loads(m.read_text());rel='derived/v6/kitti_train_counts.json';rows=[a for a in rows if a['path']!=rel];rows.append(dict(path=rel,commit='7086039',sha256=hashlib.sha256(b).hexdigest(),branch='s/g1',origin='read-only count of existing per-image feature-cache class labels'));m.write_text(json.dumps(rows,indent=2)+'\n')
