"""Copy the final compact S13 figures and record exact identities; no recomputation."""
import json,hashlib,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sync():
 src=ROOT.parents[2]/'media/s13_final_v6';dest=ROOT/'v6/figures/s13';dest.mkdir(parents=True,exist_ok=True)
 names=['stage_pipeline.pdf','gallery_main.pdf','manifest.json','predictions.json','controls.json','VISUAL_REVIEW.json','captions.txt','HANDBACK_6.md']
 previous=json.loads((ROOT/'data/v6_media_manifest.json').read_text()) if (ROOT/'data/v6_media_manifest.json').exists() else []
 records=[]
 for name in names:
  a=src/name;b=dest/name
  if name=='HANDBACK_6.md':
   # Later video revisions reused this live filename; retain the already-pinned
   # figure hand-back instead of replacing its independent historical record.
   old=next((r for r in previous if r['file']==str(b.relative_to(ROOT)).replace('\\','/')),None)
   if old and b.exists():
    assert hashlib.sha256(b.read_bytes()).hexdigest()==old['sha256']
    records.append(old);continue
  shutil.copyfile(a,b)
  records.append(dict(file=str(b.relative_to(ROOT)).replace('\\','/'),sha256=hashlib.sha256(b.read_bytes()).hexdigest(),source=str(a),commit='57406fda976f85c2f2f2af7d49afe391980cb1c5'))
 # Revision 8 changes only mask-ID labels in the stages illustration.
 stage=ROOT.parents[2]/'media/s13_final_v8'
 for name in ['stage_pipeline.pdf','manifest.json','controls.json','panel_data.json','VISUAL_REVIEW.json','HANDBACK_8.md']:
  a=stage/name;b=dest/name if name=='stage_pipeline.pdf' else dest/'v8'/name
  b.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(a,b)
  records=[r for r in records if r['file']!=str(b.relative_to(ROOT)).replace('\\','/')]
  records.append(dict(file=str(b.relative_to(ROOT)).replace('\\','/'),sha256=hashlib.sha256(b.read_bytes()).hexdigest(),source=str(a),commit='4c836187ff495de04bf0f93d2e8cda2850fa6037'))
 # Revision 9 replaces only the gallery: official suppression and readable PGD markers.
 gallery=ROOT.parents[2]/'media/s13_final_v9'
 for name in ['gallery_main.pdf','gallery_manifest.json','official_selected.json','pgd_counts.json','Q_verified_rows.json','retained_artists.json','controls.json','VISUAL_REVIEW.json','HANDBACK_9.md']:
  a=gallery/name;b=dest/name if name=='gallery_main.pdf' else dest/'v9'/name
  b.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(a,b)
  records=[r for r in records if r['file']!=str(b.relative_to(ROOT)).replace('\\','/')]
  records.append(dict(file=str(b.relative_to(ROOT)).replace('\\','/'),sha256=hashlib.sha256(b.read_bytes()).hexdigest(),source=str(a),commit='b640824cb081b41320715b81066b3137dc5b7ce3'))
 (ROOT/'data/v6_media_manifest.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
 print('Copied final Metric3D v2 illustrations:',len(records),'files')
if __name__=='__main__':sync()
