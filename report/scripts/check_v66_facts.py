"""Check the corrected detector protocol and official six-camera cells at their pins."""
from pathlib import Path
import hashlib,json,re,subprocess
import pull_numbers as p
from check_prose_numbers import expand

ROOT=Path(__file__).resolve().parents[1]

def run():
    sources=ROOT/'data/sources'
    manifest={r['path']:r for r in json.loads((ROOT/'data/manifest.json').read_text(encoding='utf8'))}
    records=[]
    def load(path):
        raw=(sources/path).read_bytes();assert hashlib.sha256(raw).hexdigest()==manifest[path]['sha256']
        records.append({'source':path,'commit':manifest[path]['commit'],'sha256':manifest[path]['sha256']})
        return json.loads(raw)
    qpath='docs/results/s10/budget/Q_front_reference.json'
    ppath='docs/results/s10/budget/P_surround.json'
    q=load(qpath);surround=load(ppath)
    assert q['complete'] and q['primary_detector_reference']=='nms_front' and not q['our_pipeline_changed']
    config=q['installed_postprocessing']['config']
    assert config['nms_thr']==.05 and config['score_thr']==.01 and config['max_per_frame']==500
    fixed=next(rs for _,rs in p.tables(qpath.replace('.json','.md')) if rs and 'outputs before range/frame' in rs[0])
    for method in ('pgd','fcos3d'):
        for cls in ('car','pedestrian'):
            row=next(r for r in fixed if r['method']==method+'/nms_front' and r['class']==cls)
            for heading,key in [('AP.5','0.5'),('AP1','1.0'),('AP2','2.0'),('AP4','4.0'),('R/P.7','R_P07')]:
                values=q['metrics'][method+'/nms_front'][cls]['AP'][key]
                assert p.floats(row[heading])[:3]==[round(100*values[k],1) for k in ('value','low','high')]
    paired=[]
    for cls,expected in [('car',(-1.4,-4.2,1.3)),('pedestrian',(5.5,1.1,9.8))]:
        row=next(r for r in q['paired'] if r['head']==150 and r['reference']=='pgd/nms_front' and r['label']==cls and r['threshold']==2)
        actual=tuple(round(100*row['delta'][k],1) for k in ('value','low','high'));assert actual==expected
        paired.append({'comparison':'Metric3D150 minus PGD nms_front AP2','class':cls,'point_interval_pp':actual})
    for row in q['weather']:
        if row['reference']=='pgd/nms_front':assert row['delta']['low']<0<row['delta']['high']
    for distance in (0.5,1,4):
        row=next(r for r in q['paired'] if r['head']==150 and r['reference']=='pgd/nms_front' and r['label']=='car' and r['threshold']==distance)
        assert row['delta']['value']<0
        if distance!=1:assert row['delta']['high']<0
    for distance in (.5,1,2,4):
        row=next(r for r in q['paired'] if r['head']==150 and r['reference']=='pgd/nms_front' and r['label']=='pedestrian' and r['threshold']==distance)
        assert row['delta']['low']>0 if distance!=4 else row['delta']['low']<0<row['delta']['high']
    official=p.tables(ppath.replace('.json','.md'))[0][1]
    for row in official:
        method=surround['methods'][row['method']];assert method['samples']==6019 and len(method['scenes'])==150
        for heading,key in [('AP.5','0.5'),('AP1','1.0'),('AP2','2.0'),('AP4','4.0')]:
            assert p.floats(row[heading])[0]==round(100*method['AP'][row['class']][key]['value'],1)
    # The accepted oracle-mask table and range plot must stay independent of Q.
    def definitions(text):
        out={}
        for line in text.splitlines():
            m=re.match(r'\\expandafter\\def\\csname (\w+)\\endcsname\{(.*)\}',line) or re.match(r'\\newcommand\{\\(\w+)\}\{(.*)\}',line)
            if m:out[m[1]]=m[2]
        return out
    base='06c89ce'
    def git(path):return subprocess.check_output(['git','show',base+':report/'+path],cwd=ROOT.parent)
    before=expand(git('v6/tables/main.tex').decode('utf8'),definitions(git('numbers.tex').decode('utf8')))
    after=expand((ROOT/'v6/tables/main.tex').read_text(encoding='utf8'),definitions((ROOT/'numbers.tex').read_text(encoding='utf8')))
    assert before==after,'Oracle-mask main table changed'
    old_defs=definitions(git('numbers.tex').decode('utf8'))
    new_defs=definitions((ROOT/'numbers.tex').read_text(encoding='utf8'))
    for name in ('e2e','ap','conditions'):
        old_table=expand(git('v6/tables/'+name+'.tex').decode('utf8'),old_defs)
        new_table=expand((ROOT/'v6/tables'/f'{name}.tex').read_text(encoding='utf8'),new_defs)
        def rows(text):return [l for l in text.splitlines() if l.startswith(('Ours,','Day clear &','Rain &','Night &'))]
        left,right=rows(old_table),rows(new_table)
        if name=='conditions':
            left=[' & '.join(l.split(' & ')[:-1]) for l in left]
            right=[' & '.join(l.split(' & ')[:-1]) for l in right]
        assert left==right,(name,'pipeline or oracle-mask cells changed')
    assert git('v6/figures/range.pdf')==(ROOT/'v6/figures/range.pdf').read_bytes(),'Range figure changed'
    records+=paired
    (ROOT/'v6/v66_fact_checks.json').write_text(json.dumps({'unconfirmed':[],'raw_oracle_table_and_range_unchanged':True,'records':records},indent=2)+'\n',encoding='utf8',newline='\n')
    print(f'Protocol checks pass: Q, paired claims, weather, all {len(official)*4} surround cells; oracle table/range unchanged.')

if __name__=='__main__':run()
