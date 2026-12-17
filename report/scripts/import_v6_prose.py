"""Import planner prose verbatim, mapping citation aliases and placing planned floats."""
from pathlib import Path
import argparse
import hashlib
import json
import re
from setup_v6 import ROOT, FLOATS, insert_floats

REVIEW=ROOT.parents[2]/"reports/v6"
REFERENCE_ALIASES={"app:impl":"app:implementation","tab:scale":"tab:scale-controls",
                   "tab:ap-all":"tab:additional-ap","tab:finetune":"tab:adaptation",
                   "tab:traindata":"tab:training-data"}
ALIASES={
    "vggt":"vggt","cut3r":"cut3r","dust3r":"dust3r","mast3r":"mast3r","monst3r":"monst3r","pi3":"pi3",
    "unidepth":"unidepthv2","unidepthv2":"unidepthv2","metric3dv2":"metric3dv2","metric3d":"metric3dv2",
    "unik3d":"unik3d","depthpro":"depthpro","moge2":"moge2","depthanythingv2":"depthanythingv2",
    "depthanything3":"depthanything3","groundingdino":"groundingdino","sam2":"sam2","sam21":"sam2",
    "nuscenes":"nuscenes","kitti":"kitti","semantickitti":"semantickitti","pgd":"pgd","fcos3d":"fcos3d",
    "solofusion":"park2022solofusion","bevdepth":"li2023bevdepth","vidar":"yang2023vidar","preworld":"zhao2024preworld",
    "dvgtt":"drivevggt","dvg gt":"drivevggt","drivevggt":"drivevggt","mapanything":"mapanything","vggtomega":"vggt_omega",
    "pseudolidar":"pseudolidar","pseudolidarpp":"pseudolidarpp",
    "ovmono3d":"yao2026ovmono3d","3dmood":"yang2025mood",
}
def normalized(s):return re.sub(r"[^a-z0-9]","",s.lower())

def main(path=None):
    path=path or REVIEW/"main_text_v6.tex"
    if not path.exists():
        print("Planner prose is not present; the accepted-prose bridge remains active.");return
    raw=path.read_bytes();original=raw.decode("utf-8")
    (ROOT/"v6/planner_source.tex").write_bytes(raw)
    keys=set(re.findall(r"@\w+\{([^,]+),",(ROOT/"refs.bib").read_text(encoding="utf-8")))
    normalized_keys={normalized(k):k for k in keys}
    mapped={};unknown=[]
    def citations(match):
        resolved=[]
        for name in match[1].split(","):
            name=name.strip();key="pseudolidarpp" if "++" in name else normalized_keys.get(normalized(name),ALIASES.get(normalized(name)))
            if key not in keys:unknown.append(name);continue
            mapped[name]=key;resolved.append(key)
        return r"\cite{"+",".join(resolved)+"}"
    # The supplied body is abstract through conclusion. Unconfirmed contribution
    # drafts are metadata, owned by the existing common placeholder until approval.
    body=original
    deferred_metadata=False
    # The planner now explicitly supplies the contribution paragraph. Its CDF
    # parenthesis alone is deferred until the promised figure exists.
    cdf_deferred=not (ROOT/'v6/figures/cdf.pdf').exists()
    if cdf_deferred:body=body.replace(r" (\cref{fig:cdf})","")
    text="\n".join(line if line.lstrip().startswith("%") else re.sub(r"\\cite(?:NEED)?\{([^}]+)\}",citations,line) for line in body.splitlines())+"\n"
    if unknown:raise ValueError("Unmapped citation aliases: "+", ".join(unknown))
    text=re.sub(r"\\([cC]ref|ref)\{([^}]+)\}",lambda m:"\\"+m[1]+"{"+",".join(REFERENCE_ALIASES.get(k,k) for k in m[2].split(","))+"}",text)
    text=re.sub(r"\\videourl\b",lambda _:r"\VideoURL{}",text)
    amendments_path=ROOT/"v6/verified_amendments.json"
    # The current order supersedes earlier report-authored clause amendments.
    amendments=[]
    applied=[]
    for amendment in amendments:
        if amendment["before"] in text:
            if text.count(amendment["before"])!=1:raise ValueError("Ambiguous verified clause amendment")
            text=text.replace(amendment["before"],amendment["after"]);applied.append(amendment)
    refs={key for group in re.findall(r"\\[cC]ref\{([^}]+)\}",text) for key in group.split(",")}
    missing=set(FLOATS)-refs
    if missing:raise ValueError("Planned floats not referenced in prose: "+", ".join(sorted(missing)))
    annotations=[];omitted=[]
    decisions_path=ROOT/"v6/verification_decisions.json"
    decisions=json.loads(decisions_path.read_text(encoding="utf-8")) if decisions_path.exists() else {}
    # Verification is explicit: unreviewed tags stop import; unsupported tagged
    # sentences are omitted verbatim and recorded, never silently rewritten.
    cursor=0
    while True:
        start=text.find("[VERIFY",cursor)
        if start<0:break
        prefix=text[text.rfind("\n",0,start)+1:start]
        if prefix.lstrip().startswith("%"):
            cursor=start+7;continue
        depth=1;end=start+1
        while depth and end<len(text):
            if text[end]=="[":depth+=1
            elif text[end]=="]":depth-=1
            end+=1
        tag=text[start:end];decision=decisions.get(tag)
        if not decision or not decision.get("evidence"):
            raise ValueError("VERIFY needs a source-backed decision in v6/verification_decisions.json: "+tag)
        annotations.append({"tag":tag,**decision})
        if decision.get("supported"):
            text=text[:start].rstrip()+text[end:];cursor=0
        else:
            sentence=decision["sentence"]
            if sentence.count(tag)!=1 or text.count(sentence)!=1:raise ValueError("Omission must identify one exact tagged sentence")
            text=text.replace(sentence,"");omitted.append(decision);cursor=0
    text=re.sub(r"\[If Section 4\.6 is included, add:.*?\]", "",text,flags=re.S)
    text=re.sub(r"(?m)^\\title\{[^\n]+\}\s*", "",text)
    # The common skeleton owns the unchanged contributions metadata placeholder.
    text=re.sub(r"\\section\*\{Individual contributions\}\s*(?:%[^\n]*\n?\s*)*\Z", "",text)
    # Use the existing paragraph boundaries; do not rewrite or normalize any sentence.
    placed=insert_floats(text)
    (ROOT/"v6/planner_body.tex").write_text(placed,encoding="utf-8",newline="\n")
    (ROOT/"data/v6_prose_manifest.json").write_text(json.dumps({"source":str(path),"sha256":hashlib.sha256(raw).hexdigest(),
       "citation_map":mapped,"reference_map":REFERENCE_ALIASES,"editorial_annotations":annotations,"omitted_sentences":omitted,
       "deferred_contribution_metadata":deferred_metadata,"transformations":["citation and cross-reference alias substitution","video URL macro alias","float input insertion at existing paragraph boundaries","duplicate title moved to preamble","verified tags removed; unsupported tagged sentences recorded and omitted","contribution draft deferred to common placeholder; abstract through conclusion retained verbatim"]},indent=2)+"\n",encoding="utf-8",newline="\n")
    manifest=json.loads((ROOT/"data/v6_prose_manifest.json").read_text(encoding="utf-8"))
    manifest["verified_clause_amendments"]=applied
    manifest["cdf_parenthesis_deferred"]=cdf_deferred
    manifest["transformations"][-1]="planner contribution paragraph included; unavailable CDF parenthesis omitted as instructed"
    (ROOT/"data/v6_prose_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(f"Imported planner prose; {len(applied)} explicitly authorized verified clause amendments recorded.")
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--source",type=Path)
    main(parser.parse_args().source)
