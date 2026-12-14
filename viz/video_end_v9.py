"""Prepare/apply only Q's two end-to-end detector rows; requires supplied numbers.

python viz/video_end_v9.py --numbers /authorised/Q_rows.json --out /own/final_v9
JSON: {"source": {...}, "rows": {"PGD": {"car": "v [l, h]", "pedestrian": "..."},
"FCOS3D": {...}}}. No default/fallback numbers and no automatic input-gate watcher.
"""

import argparse
import copy
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

import imageio_ffmpeg
import matplotlib.pyplot as plt

import video_end_v7 as v7
from common import identity,json_write,provenance
from video_title_v6 import FPS,frame_hashes,preview,run

NEW_BLOCK_B='(b) End to end, without oracle masks: average precision at 2 m'
NEW_FOOTER='No LiDAR at test time. Heads fitted on 150 training scenes. Detectors with their standard duplicate suppression. Brackets: 95% bootstrap intervals over scenes.'
METHODS={'PGD','FCOS3D'}


def updated_cards(baseline,update):
    if not update.get('source') or set(update.get('rows',{}))!=METHODS:
        raise ValueError('Authorised source and exactly PGD/FCOS3D rows are required')
    result=copy.deepcopy(baseline)
    for method in sorted(METHODS):
        cells=update['rows'][method]
        if set(cells)!={'car','pedestrian'}:
            raise ValueError('Both car and pedestrian cells are required')
        rows=[r for r in result['rows'] if r['block']=='b' and r['label']==method]
        if len(rows)!=1:raise ValueError('Baseline detector row missing/ambiguous')
        rows[0]['previous_classes']=copy.deepcopy(rows[0]['classes'])
        rows[0]['classes']={c:dict(v7.printed_cell(cells[c]),source=update['source']) for c in cells}
    for old,new in zip(baseline['rows'],result['rows']):
        if not(old['block']=='b' and old['label'] in METHODS):
            assert old==new,'An unrequested result row changed'
    result['detector_update']=copy.deepcopy(update)
    return result


def card_and_control(baseline,cards):
    before=v7.end_card(baseline)
    with patch.object(v7,'BLOCK_B',NEW_BLOCK_B),patch.object(v7,'FOOTER',NEW_FOOTER):
        after=v7.end_card(cards,footer_fontsize=14.)
    changes=[]
    assert len(before.texts)==len(after.texts)
    for a,b in zip(before.texts,after.texts):
        assert a.get_position()==b.get_position()
        assert a.get_fontsize()==b.get_fontsize() or a.get_text()==v7.FOOTER
        if a.get_text()!=b.get_text():
            x,y=a.get_position()
            allowed=a.get_text() in (v7.BLOCK_B,v7.FOOTER) or (x in (.64,.83) and y in (.20,.12))
            assert allowed,'Text outside heading/two detector rows changed'
            changes.append(dict(position=[x,y],before=a.get_text(),after=b.get_text(),
                                before_fontsize=a.get_fontsize(),after_fontsize=b.get_fontsize()))
    plt.close(before)
    return after,dict(only_requested_text_slots_changed=True,changes=changes,
                      all_other_result_rows_identical=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--numbers',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--card-only',action='store_true')
    args=parser.parse_args()
    # Validate the supplied update before writing or rendering anything.
    update=json.loads(args.numbers.read_text())
    project=Path(os.environ['FF3D_ROOT']).parent
    source=project/'root/outputs/s13_visuals/final_v7'
    baseline=json.loads((source/'end_card_data.json').read_text())
    cards=updated_cards(baseline,update)
    args.out.mkdir(parents=True,exist_ok=True);out=args.out
    if (out/'video_v9_manifest.json').exists() and not args.card_only:
        print('Skip completed video9',out);return
    fig,text_control=card_and_control(baseline,cards)
    fig.savefig(out/'end_card.png',dpi=100,facecolor='white');plt.close(fig)
    json_write(out/'end_card_data.json',cards)
    if args.card_only:
        print(json.dumps(text_control));return
    source_meta=json.loads((source/'video_v7_manifest.json').read_text())
    assert len(source_meta['source_references'])==59 and source_meta['output_frames']==1725
    prefix=1485;ending=240;total=1725;exe=imageio_ffmpeg.get_ffmpeg_exe()
    def encode():
        v7.encode_end_replacement(exe,source/'demo.mp4',out/'end_card.png',out/'demo.partial.mp4',
                                  out/'video_filtered_frames.md5',prefix,ending)
    def source_hashes():
        run(exe,'-threads',2,'-i',source/'demo.mp4','-map','0:v:0','-an','-c:v','rawvideo',
            '-threads',1,'-f','framemd5','-y',out/'video_source_frames.md5')
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs=[pool.submit(encode),pool.submit(source_hashes)]
        for job in jobs:job.result()
    frame_control=v7.verify_prefix(frame_hashes(out/'video_source_frames.md5'),
                                   frame_hashes(out/'video_filtered_frames.md5'),prefix,total)
    (out/'demo.partial.mp4').replace(out/'demo.mp4')
    reader=imageio_ffmpeg.read_frames(str(out/'demo.mp4'),input_params=['-threads','2'])
    meta=next(reader);count=sum(1 for _ in reader);reader.close()
    assert count==total and tuple(meta['size'])==(1920,1080) and abs(meta['fps']-FPS)<1e-6
    frames=dict(preview_title=36,preview_scene=72,preview_end=prefix+ending//2)
    for name,frame in frames.items():preview(exe,out/'demo.mp4',frame,out/(name+'.png'))
    manifest=dict(revision=9,item='Only block(b) PGD/FCOS3D cells, heading and requested one-line footer changed',
                  source_video=identity(source/'demo.mp4'),source_metadata=identity(source/'video_v7_manifest.json'),
                  update_input=identity(args.numbers),cards=cards,text_control=text_control,control=frame_control,
                  source_references=source_meta['source_references'],output_frames=count,
                  width=1920,height=1080,fps=FPS,seconds=count/FPS,output_video=identity(out/'demo.mp4'),
                  preview_frames=frames,visual_review='pending',
                  provenance=provenance(args,[source/'demo.mp4',source/'end_card_data.json',args.numbers]))
    json_write(out/'video_v9_manifest.json',manifest)
    print(json.dumps(dict(control=frame_control,text_control=text_control,bytes=(out/'demo.mp4').stat().st_size)))


if __name__=='__main__':main()
