"""Check numeric presence and interval tuples without changing planner prose.

python scripts/check_prose_numbers.py [--prose path] [--output path]
The ledger is evidence for review, not a semantic assertion about a metric or cohort.
"""
from pathlib import Path
from decimal import Decimal, InvalidOperation
import argparse
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
REVIEW=ROOT.parents[2]/"reports/v6"
NUMBER=re.compile(r"(?<![A-Za-z0-9])[-+]?\d+(?:[.,]\d+)*(?:[eE][-+]?\d+)?(?![A-Za-z0-9])")

def canon(token):
    try:
        value=Decimal(token.replace(",","").lstrip("+"))
        return str(value.normalize()) if value else "0"
    except InvalidOperation:return None

def definitions():
    s=(ROOT/"numbers.tex").read_text(encoding="utf-8")
    defs={};index={};provenance={};source="protocol constant"
    for line in s.splitlines():
        if line.startswith("% Source:"):source=line[9:].strip()
        m=re.match(r"\\expandafter\\def\\csname (\w+)\\endcsname\{(.*)\}$",line)
        if not m:m=re.match(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}",line)
        if not m:continue
        name,value=m.groups();defs[name]=value;provenance[name]=source
        for match in NUMBER.finditer(value):
            key=canon(match[0])
            if key:index.setdefault(key,[]).append(("numbers.tex/"+name,source,value))
    return defs,index,provenance

def expand(text,defs):
    for _ in range(5):
        old=text
        text=re.sub(r"\\csname\s+(\w+)\\endcsname",lambda m:defs.get(m[1],m[0]),text)
        text=re.sub(r"\\([A-Za-z]+)(?:\{\})?",lambda m:defs.get(m[1],m[0]),text)
        if text==old:break
    return text

def clean(text):
    text=re.sub(r"(?m)(?<!\\)%.*$","",text)
    text=re.sub(r"\\(?:[cC]ref|ref|label|cite\w*|url|path|input|includegraphics)\*?(?:\[[^]]*\])?\{[^}]*\}","",text)
    text=re.sub(r"\\(?:fontsize|setlength)\{[^}]*\}\{[^}]*\}","",text)
    text=re.sub(r"\\addlinespace\[[^]]*\]","",text)
    text=re.sub(r"\{[^{}]*(?:cm|pt|mm|in)\}","",text)
    text=re.sub(r"\b(?:v?\d+(?:\.\d+){2,}|[0-9a-f]{7,40})\b","",text)
    return text

def included(path,seen=None):
    if seen is None:seen=set()
    if path in seen:return []
    seen.add(path);out=[path]
    for relative in re.findall(r"\\input\{([^}]+)\}",path.read_text(encoding="utf-8")):
        p=ROOT/(relative+".tex")
        if p.is_file():out.extend(included(p,seen))
    return out

def run(prose,output):
    defs,index,provenance=definitions()
    manifest=json.loads((ROOT/"data/manifest.json").read_text())
    # First verify every pinned reporting artifact; no numbers are accepted from changed snapshots.
    for record in manifest:
        raw=(ROOT/"data/sources"/record["path"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==record["sha256"],record["path"]
    for record in json.loads((ROOT/"data/v6_media_manifest.json").read_text()):
        assert hashlib.sha256((ROOT/record["file"]).read_bytes()).hexdigest()==record["sha256"],record["file"]
    planner_manifest=json.loads((ROOT/'data/v6_planner_manifest.json').read_text(encoding='utf-8'))
    for name,digest in planner_manifest['inputs'].items():
        assert hashlib.sha256((ROOT/'v6'/name).read_bytes()).hexdigest()==digest,name
    files=included(ROOT/"v6/bridge_body.tex") if not prose.exists() else [prose]
    # Check the imported body as well as the unmodified planner snapshots.
    selected_tables=['data','main','e2e','conditions','surround','ap','scale_controls','transfer','adaptation','training_data','assets']
    files += [ROOT/'v6'/name for name in ('planner_body.tex','planner_captions.tex','planner_appendix.tex','appendix.tex')]
    files += [ROOT/'v6/tables'/(name+'.tex') for name in selected_tables]+list((ROOT/'v6/floats').glob('*.tex'))
    pending=[];ledger=[];tuples=[]
    for path in dict.fromkeys(files):
        for line_no,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
            prepared=clean(expand(line,defs))
            for m in NUMBER.finditer(prepared):
                key=canon(m[0])
                if not key:continue
                row={"file":str(path),"line":line_no,"number":m[0],"key":key,"context":prepared.strip(),"sources":index.get(key,[])[:5]}
                ledger.append(row)
                if not row["sources"]:pending.append(row)
            for m in re.finditer(r"([-+]?\d+(?:\.\d+)?)\s*\[\s*([-+]?\d+(?:\.\d+)?)\s*,\s*([-+]?\d+(?:\.\d+)?)\s*\]",prepared):
                keys=[canon(x) for x in m.groups()]
                candidates=index.get(keys[0],[])
                matched=any(all(k in {canon(t[0]) for t in NUMBER.finditer(v)} for k in keys) for _,_,v in candidates)
                tuples.append({"file":str(path),"line":line_no,"interval":m[0],"joint_macro_match":matched})
    # Look up still unmatched literals in source records, retaining the exact line as evidence.
    for row in pending:
        raw=row["number"].replace(",","")
        if re.search(r"\b(?:about|approximately|roughly)\b",row["context"],re.I) and raw.isdigit() and raw.endswith("00"):
            unit=10**(len(raw)-len(raw.rstrip("0")))
            match=next((values for key,values in index.items() if Decimal(key)==Decimal(key).to_integral_value()
                        and abs(Decimal(key)-Decimal(raw))<Decimal(unit)/2),None)
            if match:row["sources"]=[(s,c,v+"; rounded to nearest "+str(unit)) for s,c,v in match[:3]]
    pending=[row for row in pending if not row["sources"]]
    for record in manifest:
        if not pending:break
        if not record["path"].endswith((".md",".csv",".json",".py")):continue
        text=(ROOT/"data/sources"/record["path"]).read_text(encoding="utf-8",errors="replace")
        wanted={row["key"] for row in pending}
        hits={}
        for i,line in enumerate(text.splitlines(),1):
            for token in NUMBER.finditer(line):
                key=canon(token[0])
                if key in wanted and key not in hits:hits[key]=(record["path"]+":"+str(i),record["commit"],line[:240])
        if hits:
            for row in pending:
                if row["key"] in hits:row["sources"]=[hits[row["key"]]]
            pending=[row for row in pending if not row["sources"]]
    output.parent.mkdir(parents=True,exist_ok=True)
    notes=ROOT/"v6/review_notes.md"
    lines=["# v6 number and statement check","",f"Planner prose present: **{'yes' if prose.exists() else 'no; temporary accepted prose checked'}**.",
           "Prose SHA-256: `"+hashlib.sha256(prose.read_bytes()).hexdigest()+"`.",
           f"Checked {len(ledger)} numeric occurrences in {len(set(files))} files against {len(manifest)} hash-verified source records and numbers.tex.",
           "This checks numeric presence and joint interval values; it does not automatically prove the model, cohort, unit, comparison or causal claim. The checker does not edit prose.",
           "","## Unconfirmed numbers",""]
    if pending:
        for row in pending:lines.append(f"- `{row['file']}:{row['line']}`: **{row['number']}** — {row['context']}")
    else:lines.append("None found by numeric-presence matching.")
    unmatched=[r for r in tuples if not r["joint_macro_match"]]
    lines += ["","## Interval groups requiring source-row review",""]
    lines += [f"- `{r['file']}:{r['line']}`: {r['interval']}" for r in unmatched] or ["All literal interval groups jointly match a generated macro value."]
    lines += ["","## Statement checks and qualifications",""]
    prose_manifest=json.loads((ROOT/"data/v6_prose_manifest.json").read_text(encoding="utf-8"))
    for omitted in prose_manifest.get("omitted_sentences",[]):
        lines += ["**Unsupported tagged sentence omitted:** "+omitted["sentence"],
                  "Correct fact / evidence: "+omitted["evidence"],""]
    for amendment in prose_manifest.get("verified_clause_amendments",[]):
        lines += ["**Explicitly authorized source-backed clause:** "+amendment["after"],
                  "Evidence: "+amendment["evidence"], "Authorization: "+amendment["authorization"], ""]
    if prose.exists():
        original=prose.read_text(encoding="utf-8")
        words={"eleven":11,"twelve":12,"thirteen":13,"fourteen":14}
        match=re.search(r"evaluation of (eleven|twelve|thirteen|fourteen|\d+) released geometry models",original,re.I)
        if match:
            count=words.get(match[1].lower(),int(match[1]) if match[1].isdigit() else None)
            expected=int(defs["rdModels"])
            if count!=expected:lines.append(f"**Model-count mismatch:** prose says {count}; the selected model families and `rdModels` give {expected}. This wording was not changed.")
    lines.append(notes.read_text(encoding="utf-8") if notes.exists() else "No manual statement assessment supplied yet.")
    lines += ['', '## Planner CHECK answers', '']
    for i,(tag,decision) in enumerate(planner_manifest.get('historical_check_answers',{}).items(),1):
        lines += [f'### CHECK {i}',tag,'',decision['evidence'],'']
    output.write_text("\n".join(lines)+"\n",encoding="utf-8",newline="\n")
    (ROOT/"v6/number_ledger.json").write_text(json.dumps({"numbers":ledger,"intervals":tuples},indent=2)+"\n",encoding="utf-8",newline="\n")
    print(f"Numeric occurrences: {len(ledger)}; unmatched: {len(pending)}; interval groups for review: {len(unmatched)}")
    return len(pending)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prose",type=Path,default=REVIEW/"main_text_v6.tex")
    parser.add_argument("--output",type=Path,default=REVIEW/"number_check.md")
    args=parser.parse_args();run(args.prose,args.output)
