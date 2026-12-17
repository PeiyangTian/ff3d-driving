"""Read the authorised nms_front AP@2 cells from pinned S10 item Q, not official/raw.

python viz/q_rows_v9.py --out /own/final_v9/Q_verified_rows.json [--revision s/s10]
The four planner-supplied cells must match the printed Q headline table before use.
"""
import argparse
import hashlib
import re
import subprocess
from pathlib import Path

from common import json_write
from video_end_v7 import printed_cell

EXPECTED={
    'PGD':dict(car='72.7 [69.5, 75.6]',pedestrian='57.7 [51.9, 62.6]'),
    'FCOS3D':dict(car='68.2 [64.6, 71.3]',pedestrian='54.2 [47.6, 60.1]'),
}


def parse_q(text):
    headline=text.split('## All fixed distances',1)[0]
    rows={};checks=[];denominators={}
    for label,method in (('PGD','pgd'),('FCOS3D','fcos3d')):
        rows[label]={}
        for cls in ('car','pedestrian'):
            matches=[line for line in headline.splitlines() if line.startswith(f'| {method}/nms_front | {cls} |')]
            if len(matches)!=1:raise ValueError(f'Missing/ambiguous Q nms_front row: {method}/{cls}')
            cells=[s.strip() for s in matches[0].strip('|').split('|')]
            value=cells[3].rstrip('%').strip()
            match=printed_cell(value)==printed_cell(EXPECTED[label][cls])
            if not match:raise ValueError(f'Planner/Q disagreement: {label}/{cls}: {value}')
            rows[label][cls]=value
            n=int(cells[2]);assert cls not in denominators or denominators[cls]==n
            denominators[cls]=n
            checks.append(dict(method=label,label=cls,printed=value,matched_planner=True,n_gt=n))
    cohort=re.search(r'protocol:\s*(\d+)\s+frames/(\d+)\s+scenes',text)
    if cohort is None:raise ValueError('Q cohort declaration absent')
    assert (int(cohort[1]),int(cohort[2]))==(2887,150)
    return dict(rows=rows,checks=checks,frames=2887,scenes=150,n_gt=denominators,variant='nms_front')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--revision',default='s/s10')
    parser.add_argument('--project',type=Path,default=Path('/mnt/workspace/users/tianjun/research/cs543'))
    args=parser.parse_args();repo=args.project/'ff3d.git'
    commit=subprocess.check_output(['git','--git-dir',str(repo),'rev-parse',args.revision+'^{commit}'],text=True).strip()
    path='docs/results/s10/budget/Q_front_reference.md'
    raw=subprocess.check_output(['git','--git-dir',str(repo),'show',commit+':'+path])
    result=parse_q(raw.decode())
    result['source']=dict(commit=commit,path=path,sha256=hashlib.sha256(raw).hexdigest(),
                          variant='nms_front',frames=result['frames'],scenes=result['scenes'],
                          n_gt=result['n_gt'],interval='95% scene bootstrap,1000 draws,seed0',
                          checks=result['checks'])
    json_write(args.out,result)
    print('Verified all4 nms_front cells at',commit,'frames2887/scenes150; rows:',result['rows'])


if __name__=='__main__':main()
