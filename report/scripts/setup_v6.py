"""Create the v6 skeleton and a temporary, unpolished bridge from accepted prose."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
V=ROOT/"v6";F=V/"floats";F.mkdir(parents=True,exist_ok=True)
def write(path,text):
    (ROOT/path).write_text(text.rstrip()+"\n",encoding="utf-8",newline="\n")

def setup():
    pre=(ROOT/"main.tex").read_text(encoding="utf-8").split(r"\begin{document}")[0]
    pre=pre.replace('\\usepackage{multicol}\n','')
    pre=re.sub(r"(?m)^\\newcommand\{\\vSixCI\}.*\n", "",pre)
    pre=re.sub(r"\\title\{.*?\}\n\\author",lambda _:r"\title{Evaluating Feed-Forward 3D Reconstruction as a LiDAR Replacement for Locating Objects in Driving Scenes}"+"\n"+r"\author",pre,flags=re.S)
    pre=pre.replace(r"\newcommand{\GalleryFigureRoot}{figures/s13}",r"\newcommand{\GalleryFigureRoot}{figures/s13}")
    if r"\input{v6/metadata}" not in pre:
        pre=pre.replace(r"\input{numbers}",r"\input{v6/metadata}"+"\n"+r"\input{numbers}")
    pre=re.sub(r"(?m)^\\author\{.*$",lambda _:r"\author{\ReportAuthors}",pre)
    pre=re.sub(r"(?m)^\\date\{.*$",lambda _:r"\date{CS543 Computer Vision, Group 35, final project report, December 2026}",pre)
    pre=re.sub(r"(?m)^\\newcommand\{\\VideoURL\}.*$",lambda _:r"\newcommand{\VideoURL}{\url{https://youtu.be/3jYsxEvauGY}}",pre)
    pre=re.sub(r"(?m)^\\newcommand\{\\VOnlyMediaRoot\}.*\n", "",pre)
    pre+=r"\newcommand{\VOnlyMediaRoot}{v6/figures/s13}"+"\n"
    pre=pre.replace(r"\input{numbers}",r"\input{numbers}"+"\n"+r"\newcommand{\vSixCI}[3]{#1\,{\fontsize{7.5}{8}\selectfont[#2, #3]}}")
    pre=re.sub(r"% v65b standing layout.*?% end v65b standing layout\n", "",pre,flags=re.S)
    pre+=r"""
% v65b standing layout
\newsavebox{\ReferenceURLBox}
\newcommand{\SlashOnlyURLBreaks}{\def\UrlBreaks{\do\/}\def\UrlBigBreaks{}\def\UrlOrds{\do\:\do\.\do\-\do\_\do\@\do\=\do\?\do\&\do\#\do\~\do\+}}
\newcommand{\ReportReferenceURL}[1]{\begingroup\SlashOnlyURLBreaks\sbox{\ReferenceURLBox}{URL \texttt{\detokenize{#1}}}\ifdim\wd\ReferenceURLBox>\linewidth\newline URL \url{#1}\else\mbox{URL \url{#1}}\fi\endgroup}
\makeatletter
\setlength{\@fptop}{0pt}
\setlength{\@fpsep}{14pt}
\setlength{\@fpbot}{0pt plus 1fil}
\makeatother
% end v65b standing layout
"""
    pre=re.sub(r"% v6 compact title and headings.*?% end v6 compact title and headings\n", "",pre,flags=re.S)
    pre+=r"""
% v6 compact title and headings
\makeatletter
\renewcommand{\maketitle}{\begin{center}
{\LARGE\@title\par}\vspace{8pt}
{\normalsize\ReportAuthors\par}\vspace{4pt}
{\small\@date\par}\end{center}\vspace{-6pt}}
\renewcommand\section{\@startsection{section}{1}{\z@}{-2ex plus -.5ex minus -.2ex}{1.2ex plus .2ex}{\normalfont\Large\bfseries}}
\renewcommand\subsection{\@startsection{subsection}{2}{\z@}{-1.5ex plus -.4ex minus -.2ex}{.8ex plus .2ex}{\normalfont\large\bfseries}}
\renewcommand\paragraph{\@startsection{paragraph}{4}{\z@}{2.3ex plus .4ex minus .2ex}{-1em}{\normalfont\normalsize\bfseries}}
\g@addto@macro\normalsize{\abovedisplayskip8pt plus 2pt minus 2pt\belowdisplayskip8pt plus 2pt minus 2pt}
\g@addto@macro\endabstract{\vspace{-4pt}}
\makeatother
% end v6 compact title and headings
"""
    pre=pre.replace(r"\renewcommand{\floatpagefraction}{0.75}",r"\renewcommand{\floatpagefraction}{0.8}")
    pre=re.sub(r"\\setlength\{\\textfloatsep\}\{\d+pt plus 2pt minus 2pt\}",lambda _:r"\setlength{\textfloatsep}{8pt plus 2pt minus 2pt}",pre)
    pre=re.sub(r"\\setlength\{\\floatsep\}\{\d+pt plus 2pt minus 2pt\}",lambda _:r"\setlength{\floatsep}{14pt plus 2pt minus 2pt}",pre)
    pre=re.sub(r"\\setcounter\{topnumber\}\{\d+\}",lambda _:r"\setcounter{topnumber}{2}",pre)
    pre=re.sub(r"\\setcounter\{totalnumber\}\{\d+\}",lambda _:r"\setcounter{totalnumber}{2}",pre)
    pre=pre.replace(r"\captionsetup{font=small,labelfont=bf}",r"\captionsetup{font=small,labelfont=bf,skip=8pt}")
    pre=pre.replace(r"\renewcommand{\textfraction}{0.12}",r"\renewcommand{\textfraction}{0.1}")
    pre=pre.replace(r"\renewcommand{\topfraction}{0.85}",r"\renewcommand{\topfraction}{0.9}")
    # Replaying the skeleton must not accumulate blank lines around regenerated
    # preamble blocks. This changes whitespace only, never planner sentences.
    pre=re.sub(r"\n{3,}","\n\n",pre)
    # Ordinary top/bottom floats allow the surrounding accepted prose to flow.
    write("main.tex",pre+r"""
\begin{document}
\raggedbottom
\clubpenalty=5000\widowpenalty=5000\displaywidowpenalty=5000
\makeatletter\@clubpenalty=5000\makeatother
\setlength{\LTpre}{0pt}\setlength{\LTpost}{8pt}
\maketitle
\suppressfloats[t]
\IfFileExists{v6/planner_body.tex}{\input{v6/planner_body}}{\input{v6/bridge_body}}
\FloatBarrier
\begingroup\small\raggedright\interlinepenalty=10000\setlength{\bibsep}{-1.6pt}
\bibliographystyle{v6numeric}
\renewcommand{\bibsection}{\section*{References}}
\bibliography{refs}
\endgroup
\par\appendix\fontsize{9}{12}\selectfont
\setlength{\textfloatsep}{14pt plus 2pt minus 2pt}
\makeatletter
\renewcommand\paragraph{\@startsection{paragraph}{4}{\z@}{1.5ex plus .3ex minus .2ex}{-1em}{\normalfont\normalsize\bfseries}}
\makeatother
\input{v6/appendix}
\end{document}
""")
    pipe=(ROOT/"figures/pipeline.tex").read_text()
    pipe=re.sub(r"\\node\[draw,dashed,align=center,inner sep=3pt\] \(lidar\).*?\n\\draw\[train\] \(lidar.north\)--\(depth.south\);", "",pipe,flags=re.S)
    pipe=pipe.replace("[htbp]","[tbp]").replace("-2.5","-1.9")
    pipe=pipe.replace('oracle boxes','oracle masks')
    pipe=re.sub(r"\\caption\{.*?\}\\label",lambda _:r"\caption{Images provide masks and frozen metric depth. The lifting head predicts the box centre; the confidence head ranks it. Solid arrows show inference and dashed arrows show training.}\label",pipe,flags=re.S)
    write("v6/floats/pipeline.tex",pipe)
    figures={
        "temporal":("temporal.pdf","4.5cm",r"Static and moving cars respond differently to history span. Oracle masks and LiDAR-fitted scale; paired partial subset of \vSixTemporalClips{} clips from \vSixTemporalScenes{} validation scenes."),
        "range":("range.pdf","4.5cm","Range-binned oracle-mask recall for both frozen-depth heads and the associated detector outputs. The remaining misses accumulate at greater distances."),
        "pr":("pr.pdf","5cm","Precision--recall curves at the training-selected box threshold. Metric3D v2 gives a small car AP gain over PGD and a larger pedestrian gain."),
        "rings":("rings.pdf","3.5cm","UniDepth V2 depth on the same image, in metres. Sparse supervision creates scan-ring stripes; preserving frozen-model structure removes the conspicuous pattern."),
        "stages":("stage_pipeline.pdf","5.5cm","Metric3D v2 with oracle masks: image, depth and bird's-eye view. Open anchors on visible surfaces move to filled lifting-head centres; the surface is not the box centre."),
        "gallery":("gallery_main.pdf","7cm","Day, rain and night with real masks and Metric3D v2 heads from 150 scenes. PGD shows all outputs above score 0.01; missed masks and incorrect ranges remain distinct failures."),
    }
    for label,(file,height,caption) in figures.items():
        path=r"\VOnlyMediaRoot/"+file if label in ("stages","gallery") else "v6/figures/"+file
        placement="tb" if label=="gallery" else "tbp"
        write("v6/floats/"+label+".tex",r"\begin{figure}["+placement+r"]\centering"+"\n"+
              r"\includegraphics[width=\linewidth,height="+height+r",keepaspectratio]{"+path+"}\n"+
              r"\caption{"+caption+"}"+r"\label{fig:"+label+"}\n"+r"\end{figure}")
    for name in ("data","main","e2e","conditions","surround"):
        write("v6/floats/"+name+".tex",r"\input{v6/tables/"+name+"}")
    write("v6/floats/algorithm.tex",r"""
\begin{algorithm}[t]\caption{Inference and training of the two heads}\label{alg:pipeline}
\begin{algorithmic}[1]\small
\Require images, calibration, vehicle speed, frozen depth and mask models
\State Predict object masks and depth; use native metric scale where available.
\For{each mask}
\State Reject depth outliers and unproject valid mask pixels.
\State Compute the surface anchor and its features.
\State Decode the lifting head to a vehicle-frame centre.
\State Predict correctness probability with the confidence head.
\EndFor
\State Return centres and ranking scores; absent masks remain misses.
\Statex\textbf{Training on the declared training scenes}
\State Cache frozen-depth features, box centres and correctness labels.
\State Select the lifting regressors with scene-grouped folds; refit.
\State Cross-fit confidence on training predictions and select score settings.
\State Freeze both heads and the box threshold before validation.
\end{algorithmic}\end{algorithm}
""")
    bridge()

def strip_floats(s):
    s=re.sub(r"\\begin\{(figure|table|algorithm)\}.*?\\end\{\1\}","",s,flags=re.S)
    s=re.sub(r"\\input\{(?:tables|figures)/[^}]+\}","",s)
    return s

def bridge():
    # Sentences are not polished here. This bridge disappears when planner prose is imported.
    src={k:strip_floats((ROOT/"sections"/(k+".tex")).read_text()) for k in ("abstract","introduction","related","method","results","discussion")}
    def chunks(s):
        return re.split(r"(?=\\subsection\{)",s)
    method=chunks(src["method"])
    results=chunks(src["results"])
    def sub(text,title):
        return re.sub(r"\\subsection\{[^}]+\}",lambda _:r"\subsection{"+title+"}",text,count=1)
    def headless(text):return re.sub(r"^\\subsection\{[^}]+\}(?:\\label\{[^}]+\})*", "",text)
    # Split the old joint head description at the confidence-head paragraph.
    lift=method[2]
    split=lift.index("A second small head")
    lift,confidence=lift[:split],lift[split:]
    body=src["abstract"]+"\n"+src["introduction"]+"\n"+src["related"]+"\n"
    body+=method[0].replace(r"\section{Approach}\label{sec:method}",r"\section{Approach}\label{sec:method}"+"\n"+r"\subsection{Setting and pipeline}")
    body+=sub(method[1],"From masked depth to a surface point")
    body+=sub(lift,"Lifting head")+r"\subsection{Confidence head}"+"\n"+confidence
    body+=results[0]+sub(results[1],"Data, metrics and protocol")
    body+=sub(results[2],"Released multi-frame reconstruction models")
    body+=sub(results[3],"Single-image metric depth and learned lifting")+headless(results[5])
    body+=sub(results[4],"Comparison with trained camera detectors")
    body+=sub(results[6],"Weather, lighting and transfer")+headless(results[7])
    body+=sub(results[8],"Negative results and LiDAR-supervised adaptation")+headless(method[3])+headless(results[9])
    body+=src["discussion"].replace(r"\section{Discussion}",r"\section{Discussion and limitations}")
    mapping={"fig:frames-stride":"fig:temporal","fig:precision-recall":"fig:pr","fig:gallery-main":"fig:gallery",
             "fig:end-to-end":"fig:gallery","fig:adaptation-diagnosis":"fig:rings","tab:tail":"fig:range",
             "tab:confidence":"tab:e2e","tab:shared-depth":"tab:main","tab:data-used":"tab:data",
             "tab:adapt-summary":"tab:adaptation","tab:conditions-pedestrian":"tab:pedestrian-weather",
             "app:method":"app:implementation","app:new-comparison":"app:additional","app:backbones":"app:additional",
             "app:code":"app:assets","alg:head-training":"alg:pipeline"}
    allowed={"fig:"+x for x in ("pipeline","stages","temporal","range","pr","gallery","rings")}|{
        "tab:"+x for x in ("data","main","e2e","conditions","additional-ap","pedestrian-weather","transfer","adaptation","training-data","assets")}
    allowed|={"alg:pipeline","app:implementation","app:additional","app:assets"}
    def refs(match):
        keys=[]
        for key in match[2].split(","):
            # The old depth-ratio figure used the same key as the new recall plot.
            if key=="fig:range":continue
            new=mapping.get(key,key)
            if new in allowed and new not in keys:keys.append(new)
        return "\\"+match[1]+"{"+",".join(keys)+"}" if keys else "the code archive"
    body=re.sub(r"\\([cC]ref)\{([^}]+)\}",refs,body)
    body=body.replace(r"\FloatBarrier","")
    body=insert_floats(body)
    write("v6/bridge_body.tex","% TEMPORARY accepted prose; replaced verbatim by planner_body.tex on delivery.\n"+body)

FLOATS={"fig:pipeline":"pipeline","fig:stages":"stages","alg:pipeline":"algorithm","tab:data":"data","tab:main":"main",
        "fig:temporal":"temporal","fig:range":"range","tab:e2e":"e2e","fig:pr":"pr","fig:gallery":"gallery",
        "tab:conditions":"conditions","tab:surround":"surround","fig:rings":"rings"}

def insert_floats(body):
    used=set();out=[]
    for paragraph in re.split(r"\n\s*\n",body):
        out.append(paragraph)
        for refs in re.findall(r"\\[cC]ref\{([^}]+)\}",paragraph):
            for key in refs.split(","):
                if key in FLOATS and key not in used and key!='alg:pipeline':
                    used.add(key);out.append(r"\input{v6/floats/"+FLOATS[key]+"}")
    for key,file in FLOATS.items():
        if key not in used:
            if key=='alg:pipeline' and r'\subsection{Lifting head}' in body:
                for i,paragraph in enumerate(out):
                    if r'\subsection{Lifting head}' in paragraph:
                        out.insert(i,r'\input{v6/floats/algorithm}');break
                continue
            # This is only the bridge; the planner importer instead reports missing references.
            out.insert(-1,r"\input{v6/floats/"+file+"}")
    placed="\n\n".join(out)
    # Encounter the temporal float before the large table, within its subsection,
    # so both can share pages with prose rather than queue as a float-only page.
    temporal=r'\input{v6/floats/temporal}'
    heading=r'\subsection{Released multi-frame reconstruction models}\label{sec:multiframe}'
    if heading in placed:
        placed=placed.replace(temporal,'').replace(heading,heading+'\n\n'+temporal)
    return placed

if __name__=="__main__":setup()
