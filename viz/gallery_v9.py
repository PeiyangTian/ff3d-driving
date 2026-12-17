"""Gallery using official cross-camera-suppressed global PGD results; other artists frozen.

python viz/gallery_v9.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v9"
Only global-to-reference-camera-ego conversion and front-image filtering are new.
"""

import argparse
import json
import os
import subprocess
from pathlib import Path
from unittest.mock import patch

import compact_v6 as v6
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from common import activate, bev_xy, identity, json_write, load_clip, project_ego, provenance
from stage_v8 import line_signature, pixels

PGD_LEGEND='PGD (score > 0.01; darker = higher score)'


def pgd_alpha(score):
    return .25+.75*float(score)


def world_to_ego(points, frame):
    t=frame['T_global_ego']
    return (np.asarray(points,float).reshape(-1,3)-t[:3,3])@t[:3,:3]


def official_front(objects, frame):
    selected=[(i,o) for i,o in enumerate(objects) if o['detection_name'] in ('car','pedestrian')
              and float(o['detection_score'])>.01]
    world=np.array([o['translation'] for _,o in selected],float).reshape(-1,3)
    ego=world_to_ego(world,frame)
    with np.errstate(divide='ignore',invalid='ignore'):
        uv,camera=project_ego(ego,frame)
    w,h=frame['size'];result=[]
    for j,(index,obj) in enumerate(selected):
        if camera[j,2]>0 and np.isfinite(uv[j]).all() and 0<=uv[j,0]<w and 0<=uv[j,1]<h:
            score=float(obj['detection_score']);assert 0<=score<=1
            result.append(dict(center=ego[j].tolist(),label=obj['detection_name'],score=score,
                               source_index=index,global_center=world[j].tolist(),uv=uv[j].tolist(),
                               camera_depth=float(camera[j,2])))
    return result


def eligible(objects):
    return [o for o in objects if o.get('label') in ('car','pedestrian') and float(o.get('score',0))>.01]


def counts(objects):
    selected=eligible(objects)
    visible=[o for o in selected if -30<=-o['center'][1]<=30 and 0<=o['center'][0]<=60]
    return dict(marker_artists=len(selected),within_bev_window=len(visible),
                classes={c:sum(o['label']==c for o in selected) for c in ('car','pedestrian')})


def retained_artists(fig):
    result=[]
    for image,bev in zip(fig.axes[::2],fig.axes[1::2]):
        result.append(dict(
            ours=[line_signature(x) for x in bev.lines if x.get_marker()=='o' and x.get_color()==v6.BLUE],
            gt=[line_signature(x) for x in bev.lines if x.get_color()==v6.GREEN],
            image_bounds=list(image.get_position().bounds),bev_bounds=list(bev.get_position().bounds),
            xlim=list(bev.get_xlim()),ylim=list(bev.get_ylim())))
    return result


def capture_gallery(items, ours, pgd, official=False):
    result={}
    def capture(fig,_stem,_height):result['figure']=fig;return {}
    base=v6.bev
    original_legend=v6.short_legend
    def draw(ax,item,predictions,pgd=(),**kwargs):
        base(ax,item,predictions,pgd=(),**kwargs)
        for line in ax.lines:
            if line.get_marker()=='o' and line.get_color()==v6.BLUE:line.set_zorder(8)
        for obj in pgd:
            ax.plot(*bev_xy(obj['center']),'^',color=v6.GREY,ms=2.7,mew=0,
                    alpha=pgd_alpha(obj['score']),zorder=7)
    def legend(fig,gallery=False):
        result=original_legend(fig,gallery=gallery)
        if gallery:
            for text in result.get_texts():
                if text.get_text().startswith('PGD ('):text.set_text(PGD_LEGEND)
        return result
    with patch.object(v6,'export',capture):
        if official:
            with patch.object(v6,'bev',draw),patch.object(v6,'short_legend',legend):
                v6.gallery(items,ours,pgd,Path('.'))
        else:v6.gallery(items,ours,pgd,Path('.'))
    return result['figure']


def outside_bev_legend(original,modified,baseline,updated):
    changed=np.any(original!=modified,axis=-1);outside=changed.copy();h,w=changed.shape
    def exclude(b,scale=1.):
        x0=max(0,int(np.floor(b.x0*scale))-2);x1=min(w,int(np.ceil(b.x1*scale))+2)
        y0=max(0,h-int(np.ceil(b.y1*scale))-2);y1=min(h,h-int(np.floor(b.y0*scale))+2)
        outside[y0:y1,x0:x1]=False
    for ax in baseline.axes[1::2]:exclude(ax.get_window_extent(),240/baseline.dpi)
    for fig in (baseline,updated):
        # Font hinting changes text widths at export DPI; scaling a 100dpi bbox
        # misses edge glyphs even when the legend is the only changed artist.
        previous_dpi=fig.dpi
        fig.set_dpi(240);fig.canvas.draw()
        for legend in fig.legends:exclude(legend.get_window_extent(fig.canvas.get_renderer()))
        fig.set_dpi(previous_dpi)
    return dict(changed_pixels=int(changed.sum()),changed_pixels_outside_bev_and_legend=int(outside.sum()))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    project=Path(os.environ['FF3D_ROOT']).parent;outputs=project/'root/outputs'
    reference=outputs/'s13_visuals/final_v6';old=json.loads((reference/'manifest.json').read_text())
    predictions_path=reference/'predictions.json'
    assert identity(predictions_path)['sha256']==old['outputs']['predictions.json']['sha256']
    ours=json.loads(predictions_path.read_text())['predictions']
    official_path=outputs/'surround/pgd/results_nusc.json'
    payload=json.loads(official_path.read_text());assert payload['meta']['use_lidar'] is False
    data=activate('val');clips_path=Path(data.OUT)/'clips.json'
    clips={c['clip_id']:c for c in json.loads(clips_path.read_text())}
    inputs=[reference/'manifest.json',reference/'gallery_main.png',predictions_path,official_path,clips_path]
    items=[];raw={};revised={};selection={};summary={};roundtrip=[]
    for cid in v6.CLIPS:
        data.OUT=str(outputs/v6.OUTPUT_SET)
        item=load_clip(data,clips[cid],v6.SOURCE);items.append(item)
        f=item['f'];assert data.nusc().get('sample_data',f['token'])['is_key_frame']
        path=outputs/f'val/lifted/det3d/pgd/native/{cid}.json'
        raw[cid]=json.loads(path.read_text())['objects']
        revised[cid]=official_front(payload['results'][f['sample_token']],f)
        selection[cid]=dict(sample_token=f['sample_token'],frame_token=f['token'],timestamp=f['timestamp'],
                            T_global_ego=f['T_global_ego'].tolist(),T_ego_sensor=f['T_ego_sensor'].tolist(),
                            K=f['K'].tolist(),predictions=revised[cid])
        for obj in revised[cid]:
            reconstructed=np.array(obj['center'])@f['T_global_ego'][:3,:3].T+f['T_global_ego'][:3,3]
            roundtrip.append(float(np.max(np.abs(reconstructed-obj['global_center']))))
        summary[cid]=dict(before=counts(raw[cid]),after=counts(revised[cid]))
        inputs.extend([item['mask_path'],Path(f['path']),path])
    assert max(roundtrip,default=0)<1e-9
    # Styling must preserve the already-reviewed official selections and counts.
    prior='22f329dbfa436307d34afdb0c35d6e470db73e8b'
    def previous(name):
        return json.loads(subprocess.check_output(['git','--git-dir',str(project/'ff3d.git'),
                           'show',prior+':docs/results/s13/gallery_v9/'+name]))
    assert selection==previous('official_selected.json')
    assert summary==previous('pgd_counts.json')
    plt.rcParams.update({'font.size':v6.FONT,'pdf.fonttype':42})
    baseline=capture_gallery(items,ours,raw)
    updated=capture_gallery(items,ours,revised,official=True)
    retained=retained_artists(baseline);assert retained==retained_artists(updated)
    original=np.asarray(Image.open(reference/'gallery_main.png').convert('RGBA'))
    reproduced=pixels(baseline);modified=pixels(updated)
    difference=int(np.any(original!=reproduced,axis=-1).sum());assert difference==0,difference
    region_control=outside_bev_legend(original,modified,baseline,updated)
    assert region_control['changed_pixels_outside_bev_and_legend']==0,'Change outside BEV panels and requested legend'
    for ax in updated.axes[1::2]:
        assert all(x.get_zorder()==8 for x in ax.lines if x.get_marker()=='o')
        assert all(x.get_zorder()==7 for x in ax.lines if x.get_marker()=='^')
        assert all(x.get_zorder()==6 for x in ax.lines if x.get_color()==v6.GREEN)
    assert updated.legends[0].get_texts()[-1].get_text()==PGD_LEGEND
    plt.close(baseline)
    figure=v6.export(updated,args.out/'gallery_main',7)
    control=dict(passed=True,reference_reproduction_changed_pixels=difference,
                 our_centres_gt_and_layout_identical=True,**region_control,
                 official_selection_and_counts_identical_to_initial_v9=True,
                 draw_order=dict(ground_truth=6,pgd=7,ours=8),pgd_alpha='.25+.75*score',
                 global_ego_roundtrip_max_abs_m=max(roundtrip,default=0))
    json_write(args.out/'controls.json',control);json_write(args.out/'pgd_counts.json',summary)
    json_write(args.out/'official_selected.json',selection);json_write(args.out/'retained_artists.json',retained)
    manifest=provenance(args,inputs)
    manifest.update(revision=9,item='Readable official six-camera PGD gallery; video Q controls are recorded separately',figure=figure,controls=control,
                    pgd_counts=summary,frames=list(v6.CLIPS),split='val qualitative partial list:3clips/3scenes',
                    pgd_protocol='Official six-camera result after MMDetection3D suppression; global centres to reference camera-timestamp ego; car/pedestrian, score>0.01, centre in front image, alpha=.25+.75*score; above GT/below ours',
                    coordinate_tier='Official global serialization and this frame conversion use dataset ego poses (odometry upper bound for coordinate conversion); detector has camera inputs/no test LiDAR',
                    outputs={n:identity(args.out/n) for n in ('gallery_main.pdf','gallery_main.png','controls.json','pgd_counts.json','official_selected.json','retained_artists.json')})
    json_write(args.out/'gallery_manifest.json',manifest)
    print(json.dumps(dict(figure=figure,controls=control,counts=summary),indent=2))


if __name__=='__main__':main()
