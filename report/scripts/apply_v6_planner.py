"""Apply the planner's frozen captions, appendix, algorithm and table layouts.

Run after pull_numbers/setup/import. Numeric cells are reused from generated
tables; point-only display and thousands separators are derived, never typed.
The three raw planner inputs and every CHECK disposition remain reviewable.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
V=ROOT/'v6'
ALIASES={'app:impl':'app:implementation','tab:ap-all':'tab:additional-ap',
         'tab:scale':'tab:scale-controls','tab:finetune':'tab:adaptation',
         'tab:traindata':'tab:training-data'}

def mapped(text):
    return re.sub(r'\\([cC]ref|ref|label)\{([^}]+)\}',lambda m:'\\'+m[1]+'{'+','.join(ALIASES.get(k,k) for k in m[2].split(','))+'}',text)

def uncomment(text):
    return re.sub(r'(?m)(?<!\\)%.*$','',text)

def braced(text,start):
    depth=1;i=start
    while depth:
        depth+=(text[i]=='{')-(text[i]=='}');i+=1
    return text[start:i-1],i

def checks(text,decisions,records):
    for m in list(re.finditer(r'\[CHECK:.*?\]',text,re.S))[::-1]:
        tag=m[0];decision=decisions.get(tag)
        if not decision:raise ValueError('Unchecked planner fact: '+tag)
        records.append({'tag':tag,**decision})
        if decision['supported']:text=text[:m.start()]+text[m.end():]
    return text

def apply():
    decisions=json.loads((V/'check_decisions.json').read_text(encoding='utf-8'))
    records=[];source=(V/'planner_captions.tex').read_text(encoding='utf-8')
    blocks={m[1]:source[m.end():n.start() if n else len(source)]
            for m,n in zip(list(re.finditer(r'(?m)^% -+ ((?:fig|tab|alg):[\w-]+).*$',source)),
                           list(re.finditer(r'(?m)^% -+ ((?:fig|tab|alg):[\w-]+).*$',source))[1:]+[None])}
    captions={}
    for key,block in blocks.items():
        active=uncomment(block);match=re.search(r'\\caption\{',active)
        if match:captions[ALIASES.get(key,key)]=mapped(checks(braced(active,match.end())[0],decisions,records)).strip()
    numbers=(ROOT/'numbers.tex').read_text(encoding='utf-8').split('% BEGIN planner-layout derived display')[0].rstrip()+'\n'
    defs={};provenance={};last=''
    for line in numbers.splitlines():
        if line.startswith('% Source:'):last=line[10:]
        m=re.match(r'\\expandafter\\def\\csname (\w+)\\endcsname\{(.*)\}',line)
        if not m:m=re.match(r'\\newcommand\{\\(\w+)\}\{(.*)\}',line)
        if m:defs[m[1]]=m[2];provenance[m[1]]=last
    derived=[]
    def display(token,kind='point'):
        keys=re.findall(r'\\csname (\w+)\\endcsname',token)
        if not keys:keys=re.findall(r'\\(\w+)\{\}',token)
        assert len(keys)==1,token
        key=keys[0];value=defs[key]
        if kind=='count':result=f'{int(value.replace(",","")):,}'
        else:result=f'{float(re.search(r"[-+]?\d+(?:\.\d+)?",value)[0]):.1f}'
        name='pl'+kind.title()+key
        derived.extend(['% Source: '+provenance[key]+'; derived '+kind+' display',r'\expandafter\def\csname '+name+r'\endcsname{'+result+'}'])
        return r'\csname '+name+r'\endcsname'
    def read(name):return (V/'tables'/f'{name}.tex').read_text(encoding='utf-8')
    def write(name,text):
        # Caption text is always the verbatim planner string after checked tags
        # and reference aliases, independent of how a source table was generated.
        text=text.replace(r'\begin{table}[t]',r'\begin{table}[tbp]')
        key=re.search(r'\\label\{([^}]+)\}',text)[1]
        if key in ('tab:additional-ap','tab:scale-controls','tab:transfer','tab:adaptation','tab:training-data','tab:assets'):
            text=text.replace(r'\begin{table}[tbp]',r'\begin{table}[tb]')
        match=re.search(r'\\caption\{',text);_,end=braced(text,match.end())
        text=text[:match.end()]+captions[key]+text[end-1:]
        (V/'tables'/f'{name}.tex').write_text(text,encoding='utf-8',newline='\n')
    def table(name,key,header,rows,spec,spacing=3):
        text='\n'.join([r'\begin{table}[tbp]\centering\small\setlength{\tabcolsep}{'+str(spacing)+'pt}',
                       r'\caption{'+captions[key]+'}',r'\label{'+key+'}',
                       r'\begin{tabular}{@{}'+spec+r'@{}}\toprule',*header,r'\midrule',
                       *[' & '.join(row)+r' \\' if isinstance(row,list) else row for row in rows],
                       r'\bottomrule\end{tabular}',r'\end{table}',''])
        write(name,text)
    def cells(name):
        return [line.removesuffix(r' \\').split(' & ') for line in read(name).splitlines()
                if line.endswith(r' \\') and ' & ' in line and not line.startswith(('Method','Model','Class','Recipe','Depth recipe','Scenes',' &','Condition','Asset','Target'))]
    # Main Table 1: the explicit full reference-image pools, no parenthesized subset.
    old=cells('data');uses=['training, heads (default)','training, heads (larger budget)','validation, all reported results','training, head fitted on KITTI','validation, transfer test']
    data=[]
    for i,row in enumerate(old):
        references=row[1].split('~')[0]
        data.append(['nuScenes' if i<3 else 'KITTI',uses[i],display(row[0],'count'),display(references,'count'),display(row[2],'count'),display(row[3],'count')])
    table('data','tab:data',[r'Dataset & Split and use & Scenes & Frames & Cars & Pedestrians \\'],data,'llrrrr',spacing=3)
    # Main Table 2: one decimal from the exact frozen-row summaries; only primary bold.
    text=read('main').replace('VGGT-Omega',r'VGGT-$\Omega$')
    text=text[:text.index(r'\par\smallskip')]+r'\end{table}'+'\n'
    text=text.replace('Median C / P (m)','Median error, cars / ped. (m)').replace('Frozen metric depth and lifting head (150 scenes)','Frozen metric depth and lifting head')
    # Empty braces preserve the ordinary space after the numeric control word.
    text=text.replace(r'\endcsname / ',r'\endcsname{} / ')
    lines=text.splitlines();large=next(x for x in lines if x.startswith(r'\textbf{Metric3D'))
    lines=[x.replace(r' (\nTraincalScenes{} scenes)','') if '(c)' in x else x for x in lines]
    lines.remove(large)
    while (bold:=re.search(r'\\textbf\{',large)):
        content,end=braced(large,bold.end());large=large[:bold.start()]+content+large[end:]
    large=large.replace('Metric3D v2 (','Metric3D v2, ').replace(' scenes)',' scenes')
    primary=next(i for i,x in enumerate(lines) if x.startswith('Metric3D v2~') and i>next(j for j,x in enumerate(lines) if '(c)' in x))
    row=lines[primary].removesuffix(r' \\').split(' & ')
    lines[primary]=' & '.join(r'\textbf{'+x+'}' for x in row)+r' \\'
    lines.insert(primary+1,large);write('main','\n'.join(lines)+'\n')
    text=read('e2e').replace('AP at \\adRecallTolerance{} m','AP@2m').replace('$R/P_{\\cgPrecisionHigh}$','R@P0.7')
    text=text.replace(r'\tabcolsep}{2.5pt}',r'\tabcolsep}{4pt}')
    text=re.sub(r'(?m)^(Metric3D|UniDepth)',r'Ours, \1',text).replace('PGD &',r'PGD~\cite{pgd} &').replace('FCOS3D &',r'FCOS3D~\cite{fcos3d} &');write('e2e',text)
    text=read('conditions').replace('Oracle-mask R@2 (\\%)','R@2 with oracle masks (\\%)').replace('End-to-end AP2 (\\%)','End-to-end AP@2m (\\%)')
    text=text.replace(r'\tabcolsep}{2.5pt}',r'\tabcolsep}{2.3pt}')
    for row in cells('conditions'):
        text=text.replace(' & '.join(row), ' & '.join(row[:2]+[display(row[2],'count')]+row[3:]))
    write('conditions',text)
    text=read('surround').replace('FCOS3D~',r'\midrule'+'\n'+'FCOS3D~',1)
    write('surround',text)
    # Appendix: paired class groups, compact, with no duplicated intervals in AP.
    ap=cells('ap');aprows=[]
    for i in range(0,len(ap),2):
        a,b=ap[i:i+2];name='Ours, '+a[0] if i<6 else a[0]+r'~\cite{'+('pgd' if a[0]=='PGD' else 'fcos3d')+'}'
        aprows.append([name,*[display(v) for v in a[2:]],*[display(v) for v in b[2:]]])
    table('ap','tab:additional-ap',[r' & \multicolumn{4}{c}{Cars} & \multicolumn{4}{c}{Pedestrians} \\',r'\cmidrule(lr){2-5}\cmidrule(lr){6-9}',r'Method & AP@0.5m & AP@1m & AP@2m & AP@4m & AP@0.5m & AP@1m & AP@2m & AP@4m \\'],aprows,'lrrrrrrrr',spacing=2.5)
    scale=cells('scale_controls');scale_rows=[]
    for i in range(0,len(scale),2):
        a,b=scale[i:i+2];scale_rows.append([a[0],*a[2:],*b[2:]])
    table('scale_controls','tab:scale-controls',[r' & \multicolumn{2}{c}{Cars} & \multicolumn{2}{c}{Pedestrians} \\',r'\cmidrule(lr){2-3}\cmidrule(lr){4-5}',r'Model & LiDAR-fitted & LiDAR-free & LiDAR-fitted & LiDAR-free \\'],scale_rows,'lrrrr',spacing=3)
    names={'Surface centre':'Surface point','Fitted source offset':'Fitted offset','Source lifting head':'Source head','Target lifting head':'Target head','Metric3D v2 source head':'Source head, Metric3D v2'}
    targets={'Front':'nuScenes front','Rear':'nuScenes rear','Front-left':'nuScenes front-left','KITTI':'KITTI'}
    transfer=[];prior=None
    for target,estimator,car,ped in cells('transfer'):
        if target!=prior:
            if prior is not None:transfer.append(r'\midrule')
            transfer.append(r'\multicolumn{3}{l}{\textit{'+targets[target]+r'}} \\');prior=target
        transfer.append([names[estimator],car,ped])
    table('transfer','tab:transfer',[r'Estimator & Car R@2 & Pedestrian R@2 \\'],transfer,'lrr',spacing=4)
    first,second=read('adaptation').split(r'\par\medskip')
    pixels=[line.removesuffix(r' \\').split(' & ') for line in first.splitlines() if line.endswith(r' \\') and ' & ' in line][1:]
    local=[line.removesuffix(r' \\').split(' & ') for line in second.splitlines() if line.endswith(r' \\') and ' & ' in line][1:]
    loc={x[0]:x[1:] for x in local}
    recipe_names=['Frozen model','First recipe','Adapters only','Structure term','Structure term + box-rendered depth','Structure term + augmentation','Augmentation only']
    adaptation=[[label,*row[1:3],*loc.get(row[0],['--','--'])] for label,row in zip(recipe_names,pixels)]
    table('adaptation','tab:adaptation',[r'Recipe & AbsRel & AbsRel, shifted crop & Car R@2 (\%) & Ped. R@2 (\%) \\'],adaptation,'lrrrr',spacing=2)
    text=read('training_data').replace('Depth model & Declared training context & nuScenes / real KITTI','Model & Declared training data & nuScenes or KITTI declared')
    for a,b in [('VGGT-Omega',r'VGGT-$\Omega$'),('Neither declared','no'),('KITTI excluded','KITTI held out'),('Incomplete disclosure','not fully disclosed'),('Broad overlap undocumented','not documented')]:text=text.replace(a,b)
    text=text.replace('multiview','multi-view').replace(' & KITTI held out', ' & no (KITTI held out)')
    text=text.replace('Depth Anything 3~','Depth Anything 3 Metric~').replace('Depth Anything V2~','Depth Anything V2 Metric~')
    text=text.replace('p{7.4cm}','p{9cm}').replace('p{5.2cm}','p{3.6cm}')
    # Keep normal row spacing; never stretch a table to fill a page.
    write('training_data',text)
    # Merge each model's code and checkpoint URLs, retaining printed URLs.
    assets=[]
    external=(ROOT/'sections/appendix_external.tex').read_text(encoding='utf-8')
    groups={}
    def group(name):
        for prefix in ['nuScenes','KITTI','SemanticKITTI','VGGT Omega','VGGT','CUT3R','DUSt3R','MASt3R','MonST3R','Pi3','MapAnything','UniDepth V2','Depth Anything V2','Depth Anything 3','SAM 2.1','Grounding DINO','MMDetection3D','PGD / FCOS3D','Transformers','PyTorch','scikit-learn','MoGe-2','Metric3D v2','UniK3D','Depth Pro']:
            if name.startswith(prefix):return 'MMDetection3D' if prefix=='PGD / FCOS3D' else prefix
        raise ValueError(name)
    uses={'nuScenes':'Images, LiDAR, boxes and vehicle speed','KITTI':'Transfer test','DUSt3R':'Code base of MASt3R and MonST3R','SAM 2.1':'Masks','Grounding DINO':'2D boxes','MMDetection3D':'PGD and FCOS3D checkpoints','Transformers':'Model adapters','PyTorch':'Inference / training','scikit-learn':'Boosted heads'}
    for line in external.splitlines():
        if not line.endswith(r' \\') or ' & ' not in line:continue
        row=line.removesuffix(r' \\').split(' & ')
        if len(row)!=5 or row[0]=='name':continue
        key=group(row[0]);urls=re.findall(r'\\url\{([^}]+)\}',row[1]);groups.setdefault(key,[])
        for url in urls:
            if url not in groups[key]:groups[key].append(url)
    row_order=['nuScenes','KITTI','DUSt3R','MASt3R','MonST3R','CUT3R','VGGT','Pi3','VGGT Omega','MapAnything','UniDepth V2','Metric3D v2','UniK3D','Depth Pro','MoGe-2','Depth Anything 3','Depth Anything V2','Grounding DINO','SAM 2.1','MMDetection3D','Transformers','PyTorch','scikit-learn']
    source=(ROOT/'data/sources/docs/results/s4/R_surround_references.md').read_text(encoding='utf-8')
    groups['Sparse4Dv3']=[re.search(r'https://github.com/HorizonRobotics/Sparse4D/tree/v3\.0',source)[0]]
    uses['Sparse4Dv3']='Multi-view detector reference'
    row_order.insert(row_order.index('MMDetection3D')+1,'Sparse4Dv3')
    multi=set(row_order[2:10]);single=set(row_order[10:17])
    for key in row_order:
        name=key;urls=groups[key]
        use=uses.get(key,'Multi-frame model' if key in multi else 'Single-image depth' if key in single else '')
        if name=='VGGT Omega':name=r'VGGT-$\Omega$'
        if name in ('Depth Anything 3','Depth Anything V2'):name+=' Metric'
        assets.append([name,use,r'\newline '.join(r'\url{'+url+'}' for url in urls)])
    table('assets','tab:assets',[r'Asset & Used for & URL \\'],assets,r'>{\raggedright\arraybackslash}p{2.8cm}>{\raggedright\arraybackslash}p{3.2cm}>{\raggedright\arraybackslash}p{9.9cm}',spacing=2.5)
    text=read('assets').replace(r'\centering\small',r'\centering\footnotesize')
    text=text.replace(r'\begin{tabular}',r'\def\UrlBreaks{\do\/}\def\UrlBigBreaks{}\def\UrlOrds{\do\:\do\.\do\-\do\_\do\@\do\=\do\?\do\&\do\#\do\~\do\+}'+'\n'+r'\begin{tabular}')
    # Assets flow directly after Appendix C prose, with repeated column headers.
    # Longtable may break only between complete rows; no float padding is used.
    caption=r'\caption{'+captions['tab:assets']+r'}\label{tab:assets}\\'
    text=text.replace(r'\begin{table}[tb]\centering\footnotesize',r'\begingroup\footnotesize\setlength{\LTpre}{10pt}')
    text=re.sub(r'\\caption\{.*?\}\n\\label\{tab:assets\}\n','',text,flags=re.S)
    text=text.replace(r'\begin{tabular}',r'\begin{longtable}')
    spec_end=text.index(r'\toprule')
    text=text[:spec_end]+caption+'\n'+text[spec_end:]
    header=r'Asset & Used for & URL \\'+'\n'+r'\midrule'
    text=text.replace(header,header+r'\endfirsthead'+'\n'+r'\toprule'+'\n'+header+r'\endhead'+'\n'+r'\bottomrule\endfoot'+'\n'+r'\bottomrule\endlastfoot',1)
    text=text.replace(r'\bottomrule\end{tabular}',r'\end{longtable}').replace(r'\end{table}',r'\endgroup')
    (V/'tables/assets.tex').write_text(text,encoding='utf-8',newline='\n')
    # Every main caption, including the algorithm, comes from the planner snapshot.
    for label in ('pipeline','stages','temporal','range','pr','gallery','rings','cdf'):
        path=V/'floats'/f'{label}.tex';text=path.read_text(encoding='utf-8');m=re.search(r'\\caption\{',text);_,end=braced(text,m.end())
        text=text[:m.end()]+captions['fig:'+label]+text[end-1:];path.write_text(text,encoding='utf-8',newline='\n')
    algorithm=blocks['alg:pipeline'];algorithm='\n'.join(line[2:] if line.startswith('% ') else line for line in algorithm.splitlines())
    algorithm=algorithm[algorithm.index(r'\begin{algorithm}'):algorithm.index(r'\end{algorithm}')+len(r'\end{algorithm}')]
    algorithm=algorithm.replace(r'\begin{algorithmic}',r'\label{alg:pipeline}'+'\n'+r'\begin{algorithmic}').replace(r'\begin{algorithmic}[1]',r'\begin{algorithmic}[1]\footnotesize')
    algorithm=algorithm.replace(r'\begin{algorithm}[t]',r'\begin{algorithm}[tbp]')
    (V/'floats/algorithm.tex').write_text(algorithm+'\n',encoding='utf-8',newline='\n')
    appendix=checks(uncomment((V/'planner_appendix.tex').read_text(encoding='utf-8')),decisions,records)
    appendix=mapped(appendix).replace(r'\appendix','',1)
    appendix=appendix.replace(r'\url{https://github.com/PeiyangTian/ff3d-driving}.',r'\mbox{\url{https://github.com/PeiyangTian/ff3d-driving}}.')
    order=[('tab:additional-ap','ap'),('tab:scale-controls','scale_controls'),('tab:transfer','transfer'),('tab:adaptation','adaptation'),('tab:training-data','training_data'),('tab:assets','assets')]
    used=set();out=[]
    for paragraph in re.split(r'\n\s*\n',appendix):
        out.append(paragraph)
        for key,name in order:
            if key in paragraph and key not in used:
                used.add(key);out.append(r'\input{v6/tables/'+name+'}')
        if 'fig:cdf' in paragraph and 'fig:cdf' not in used:
            used.add('fig:cdf');out.append(r'\input{v6/floats/cdf}')
    assert len(used)==len(order)+1,used
    placed='\n\n'.join(out)+'\n'
    # Encounter the first appendix table early enough to share the implementation
    # page; this changes float placement only, without a paragraph edit.
    ap_input=r'\input{v6/tables/ap}'
    placed=placed.replace(ap_input,'').replace(r'\paragraph{Detector references.}',ap_input+'\n\n'+r'\paragraph{Detector references.}')
    # Flush preceding floats before C; normal appendix float-to-text separation
    # leaves the same heading space used above B, without added padding.
    placed=placed.replace(r'\section{External code, models and data}',r'\FloatBarrier'+'\n\n'+r'\section{External code, models and data}')
    (V/'appendix.tex').write_text(placed,encoding='utf-8',newline='\n')
    (ROOT/'numbers.tex').write_text(numbers+'% BEGIN planner-layout derived display\n'+'\n'.join(dict.fromkeys(derived))+'\n',encoding='utf-8',newline='\n')
    manifest={'inputs':{name:hashlib.sha256((V/name).read_bytes()).hexdigest() for name in ('planner_source.tex','planner_captions.tex','planner_appendix.tex')},'checks':records,'historical_check_answers':decisions,'checkpoint_source_confirmed':True,'main_captions_verbatim':True}
    (ROOT/'data/v6_planner_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('Applied planner captions, algorithm, appendix and six appendix tables.')

if __name__=='__main__':apply()
