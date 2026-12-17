"""Check the planner's second six-camera run against its frozen records."""
from pathlib import Path
import hashlib,json,subprocess
import pull_numbers as p
from check_prose_numbers import expand

ROOT=Path(__file__).resolve().parents[1]
PIN='829fda3d38d44877ce05c53d804c0df14e0085eb'

def run():
    records={r['path']:r for r in json.loads((ROOT/'data/manifest.json').read_text(encoding='utf8'))}
    evidence=[]
    def load(name):
        path='docs/results/s10/budget/'+name
        record=records[path];raw=(ROOT/'data/sources'/path).read_bytes()
        assert record['commit']==PIN and hashlib.sha256(raw).hexdigest()==record['sha256']
        evidence.append({'source':path,'commit':PIN,'sha256':record['sha256']})
        return json.loads(raw)
    data=load('P_surround.json');choice=load('P2_choice.json')
    expected={'car':[10.7,36.8,62.1,74.7],'pedestrian':[14.9,37.9,58.5,69.2]}
    for cls,values in expected.items():
        actual=[round(100*data['methods']['P2']['AP'][cls][str(t)]['value'],1) for t in (.5,1.,2.,4.)]
        assert values==actual,(cls,actual)
    def paired(reference,cls,distance,expected=None):
        row=next(r for r in data['paired'] if r[:3]==[reference,cls,str(float(distance))])
        values=p.floats(row[3])[:3]
        if expected is not None:assert values==expected,(row,expected)
        evidence.append({'selector':row[:3],'P2_minus_reference_pp':values})
        return values
    paired('P1_150','car',2,[6.3,5.7,7.0]);paired('P1_150','pedestrian',2,[2.1,1.2,3.1])
    pgd=paired('pgd','car',2,[-8.2,-10.2,-6.0]);assert [-pgd[0],-pgd[2],-pgd[1]]==[8.2,6.0,10.2]
    fcos=paired('fcos3d','car',2,[-3.1,-5.0,-1.2]);assert [-fcos[0],-fcos[2],-fcos[1]]==[3.1,1.2,5.0]
    for t in (.5,1,4):assert paired('pgd','car',t)[2]<0
    assert paired('pgd','pedestrian',2,[1.6,-.1,3.9])[1]<0
    for t in (.5,1):assert paired('pgd','pedestrian',t)[1]>0
    assert paired('pgd','pedestrian',4)[2]<0
    p1=data['methods']['P1_150']['AP']['car']['2.0']['value']
    p2=data['methods']['P2']['AP']['car']['2.0']['value']
    reference=data['methods']['pgd']['AP']['car']['2.0']['value']
    assert 0<(p2-p1)/(reference-p1)<.5
    assert round(100*data['methods']['sparse4dv3']['AP']['car']['0.5']['value'],1)==38.7
    assert choice['training_images']==36192 and choice['training_scenes']==150
    same=choice['training_scene_comparison']
    assert same['identical'] and same['p2_scene_list_sha256']==same['default_front_scene_list_sha256']
    assert [r['radius'] for r in choice['candidates']]==[0,.5,1,2]
    selected=max(choice['candidates'],key=lambda r:r['macro']);assert selected['radius']==choice['radius']==2
    zero=next(r for r in choice['candidates'] if r['radius']==0)
    assert [round(100*r['AP2'][c],1) for r in (zero,selected) for c in ('car','pedestrian')]==[55.2,50.1,59.0,53.2]
    evidence.append({'training_scene_membership':same,'training_images':choice['training_images'],'radius':choice['radius'],'training_only_selection':choice['rule']})
    # The new row and its prose must not refresh any previous result or figure.
    base='294ea8d'
    def old(path):return subprocess.check_output(['git','show',base+':report/'+path],cwd=ROOT.parent)
    from check_v66_facts import run as check_protocols
    check_protocols()
    # Reuse the exact macro parser on a temporary accepted source via its pure parser.
    import re
    def defs(text):
        result={}
        for line in text.splitlines():
            m=re.match(r'\\expandafter\\def\\csname (\w+)\\endcsname\{(.*)\}',line) or re.match(r'\\newcommand\{\\(\w+)\}\{(.*)\}',line)
            if m:result[m[1]]=m[2]
        return result
    previous=defs(old('numbers.tex').decode('utf8'));current=defs((ROOT/'numbers.tex').read_text(encoding='utf8'))
    for name in ('data','main','e2e','conditions','ap','scale_controls','transfer','adaptation','training_data','assets'):
        path='v6/tables/'+name+'.tex'
        def content(text):
            if name=='assets':
                # The approved layout-only conversion uses longtable and repeats
                # its header; compare the caption and each complete asset row.
                caption=re.search(r'\\caption\{([^{}\n]*)\}',text)[1]
                rows=[l for l in text.splitlines() if ' & ' in l and l.endswith(r' \\') and not l.startswith('Asset &')]
                return caption,rows
            if name=='ap':
                # The caption was reworded in v6.9; every row must stay the same.
                text=re.sub(r'(?s)\\caption\{.*?(?=\n\\label)','',text)
            text=re.sub(r'(\\begin\{table\})\[[^]]*\]',r'\1',text)
            text=re.sub(r'\\addlinespace\[[^]]*\]','',text)
            return '\n'.join(line for line in text.splitlines() if line.strip())
        assert content(expand(old(path).decode('utf8'),previous))==content(expand((ROOT/path).read_text(encoding='utf8'),current)),name
    for path in (ROOT/'v6/figures').glob('*.pdf'):
        if path.name=='cdf.pdf':continue  # added in v6.8, see summarize_cdf.py
        assert path.read_bytes()==old(path.relative_to(ROOT).as_posix()),path
    assert (ROOT/'v6/figures/s13/gallery_main.pdf').read_bytes()==old('v6/figures/s13/gallery_main.pdf')
    assert (ROOT/'refs.bib').read_bytes()==old('refs.bib')
    (ROOT/'v6/v67_fact_checks.json').write_text(json.dumps({'unconfirmed':[],'other_tables_figures_and_references_unchanged':True,'records':evidence},indent=2)+'\n',encoding='utf8',newline='\n')
    print('v6.7 checks pass: eight new cells, paired signs/intervals, training choice and identical scene membership.')

if __name__=='__main__':run()
