"""Check the v6.5 planner's new claims against frozen records, without editing prose."""
from pathlib import Path
from decimal import Decimal
import hashlib,json,re

ROOT=Path(__file__).resolve().parents[1]
SOURCES=ROOT/'data/sources'

def run():
    manifest={r['path']:r for r in json.loads((ROOT/'data/manifest.json').read_text())}
    records=[]
    def row(path,prefix,expected):
        raw=(SOURCES/path).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==manifest[path]['sha256']
        rows=[(i,l) for i,l in enumerate(raw.decode('utf-8').splitlines(),1) if l.startswith(prefix) and expected in l]
        assert len(rows)==1,(path,prefix,rows)
        records.append({'source':path,'commit':manifest[path]['commit'],'line':rows[0][0],'evidence':rows[0][1]})
        return rows[0][1]
    metric='docs/results/s10/budget/M_metric3d_backbone.md'
    for prefix,value in [
        ('| Metric3D_primary150 | head150 | car | all |','5.1 [3.8, 6.4]'),
        ('| Metric3D_primary150 | head150 | pedestrian | all |','5.3 [3.5, 7.0]'),
        ('| Metric3D_primary150 | pgd_R1 | pedestrian | all |','11.6 [9.0, 14.6]'),
        ('| Metric3D_700 | pgd | car |','4.1 [2.1, 6.3]')]:row(metric,prefix,value)
    weather='docs/results/s10/budget/N_conditions.md'
    for condition,value in [('day_clear','9.7 [7.6, 11.6]'),('rain','12.9 [8.4, 17.4]'),('night','9.2 [4.8, 14.4]')]:
        row(weather,'| '+condition+' | car | Metric3D head150 primary |',value)
    first=row('docs/results/s10/budget/C_unidepth_ft.md','| all | car |','65.7 [63.7, 67.8]% | 76.5 [74.3, 78.6]% | -10.803 [-12.958, -8.807]')
    static='docs/results/s12/s8/vggt/README.md'
    line=next((i,l) for i,l in enumerate((SOURCES/static).read_text(encoding='utf-8').splitlines(),1) if 'Static speed' in l)
    assert '0.5m/s' in line[1]
    records.append({'source':static,'commit':manifest[static]['commit'],'line':line[0],'evidence':line[1]})
    missed=[]
    for band in ['all','20-30','30-40']:
        line=row(metric,'| pedestrian | '+band+' |', '| 428 |' if band=='all' else '| 139 |' if band=='20-30' else '| 261 |')
        missed.append(int(line.split('|')[4].strip()))
    assert missed==[428,139,261]
    records.append({'calculation':'pedestrian misses beyond 20 m','numerator':sum(missed[1:]),'denominator':missed[0],'share':sum(missed[1:])/missed[0]})
    row('docs/results/s14/variants.md','| v5 | center_head | pedestrian | overall |','78.3 [73.8, 82.1]')
    row('docs/results/s14/variants_item3.md','| zero | center_head | pedestrian | overall |','74.8 [71.0, 78.3]')
    assert Decimal('78.3')-Decimal('74.8')==Decimal('3.5')
    path='docs/results/s10/priority/unidepth_v2/center_traincal.json'
    data=json.loads((SOURCES/path).read_text())
    offsets={c:data['offsets'][c]['center_prior_fit'] for c in ('car','pedestrian')}
    assert data['split']=='train' and round(offsets['car'],2)==1.68 and round(offsets['pedestrian'],2)==.06
    records.append({'source':path,'commit':manifest[path]['commit'],'selector':'offsets.<class>.center_prior_fit','split':data['split'],'values':offsets,'rounded_2dp':{c:round(v,2) for c,v in offsets.items()}})
    (ROOT/'v6/v65_fact_checks.json').write_text(json.dumps({'unconfirmed':[],'records':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('v6.5 source-specific checks pass; no unconfirmed new numerical claim.')

if __name__=='__main__':run()
