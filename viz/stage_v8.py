"""Remove stage-panel mask IDs only; prove the other panels match delivered revision6.

python viz/stage_v8.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v8"
Reads frozen revision6 inputs; no head application, inference or video access.
"""

import argparse
import functools
import hashlib
import io
import json
import math
import os
from pathlib import Path
from unittest.mock import patch

import compact_v6 as v6
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from common import activate, identity, json_write, load_clip, provenance


def array_signature(value):
    data = np.ascontiguousarray(np.ma.getdata(value))
    mask = np.ascontiguousarray(np.ma.getmaskarray(value))
    return dict(shape=list(data.shape), dtype=data.dtype.str,
                sha256=hashlib.sha256(data.tobytes()).hexdigest(),
                mask_sha256=hashlib.sha256(mask.tobytes()).hexdigest())


def line_signature(line):
    return dict(x=array_signature(line.get_xdata()), y=array_signature(line.get_ydata()),
                color=line.get_color(), marker=line.get_marker(), linestyle=line.get_linestyle(),
                linewidth=line.get_linewidth(), markersize=line.get_markersize(),
                alpha=line.get_alpha(), markerface=line.get_markerfacecolor(),
                markeredge=line.get_markeredgecolor())


def plotted_panels(fig):
    depth, bev = fig.axes[1:3]
    return dict(
        b=dict(images=[dict(array=array_signature(im.get_array()), cmap=im.get_cmap().name,
                            clim=list(im.get_clim())) for im in depth.images]),
        c=dict(lines=[line_signature(line) for line in bev.lines],
               point_sets=[dict(offsets=array_signature(c.get_offsets()), sizes=array_signature(c.get_sizes()),
                                colors=array_signature(c.get_facecolors()), alpha=c.get_alpha())
                           for c in bev.collections],
               xlim=list(bev.get_xlim()), ylim=list(bev.get_ylim()), aspect=bev.get_aspect()))


def outlines(ax):
    return [line_signature(line) for line in ax.lines if line.get_linewidth() in (.9,.48)]


def capture_stage(item, predictions, depth, numbered):
    result = {}
    def capture(fig, _stem, _height):
        result['figure'] = fig
        return {}
    draw = functools.partial(v6.image_panel, numbered=numbered)
    with patch.object(v6, 'export', capture), patch.object(v6, 'image_panel', draw):
        v6.stage(item, predictions, depth, Path('.'))
    return result['figure']


def pixels(fig):
    buf=io.BytesIO()
    fig.savefig(buf,format='png',dpi=240,facecolor='white')
    return np.asarray(Image.open(io.BytesIO(buf.getvalue())).convert('RGBA'))


def outside_panel_a_difference(reference, updated, bbox):
    if reference.shape != updated.shape:
        raise ValueError('Figure pixel size changed')
    h,w=reference.shape[:2]
    x0=max(0,math.floor(bbox.x0*2.4)-2);x1=min(w,math.ceil(bbox.x1*2.4)+2)
    y0=max(0,h-math.ceil(bbox.y1*2.4)-2);y1=min(h,h-math.floor(bbox.y0*2.4)+2)
    changed=np.any(reference!=updated,axis=-1)
    total=int(changed.sum());changed[y0:y1,x0:x1]=False
    return dict(total_changed_pixels=total,changed_pixels_outside_panel_a=int(changed.sum()),
                panel_a_pixel_bounds=[x0,y0,x1,y1])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    project=Path(os.environ['FF3D_ROOT']).parent
    source=project/'root/outputs/s13_visuals/final_v6'
    old=json.loads((source/'manifest.json').read_text())
    predictions_path=source/'predictions.json'
    assert identity(predictions_path)['sha256']==old['outputs']['predictions.json']['sha256']
    predictions=json.loads(predictions_path.read_text())
    assert predictions['control']['passed']
    data=activate('val');outputs=Path(data.OUT).parent
    clips_path=Path(data.OUT)/'clips.json'
    clip=next(c for c in json.loads(clips_path.read_text()) if c['clip_id']==v6.CLIPS[0])
    oracle=predictions['oracle'];data.OUT=str(outputs/oracle['output_set'])
    item=load_clip(data,clip,oracle['source'])
    depth_path=outputs/v6.OUTPUT_SET/'recon/metric3d_v2'/f'{v6.CLIPS[0]}.npz'
    with np.load(depth_path) as cached:depth=cached['depth']
    inputs=[source/'manifest.json',source/'stage_pipeline.png',predictions_path,clips_path,
            item['mask_path'],Path(item['f']['path']),depth_path]
    plt.rcParams.update({'font.size':v6.FONT,'pdf.fonttype':42})
    baseline=capture_stage(item,oracle['predictions'],depth,True)
    updated=capture_stage(item,oracle['predictions'],depth,False)
    bdata,udata=plotted_panels(baseline),plotted_panels(updated)
    assert bdata==udata,'Panel b/c plotted arrays or styles changed'
    assert outlines(baseline.axes[0])==outlines(updated.axes[0]),'Mask outlines changed'
    assert array_signature(baseline.axes[0].images[0].get_array())==array_signature(updated.axes[0].images[0].get_array())
    assert len(updated.axes[0].texts)==0,'Mask digits remain'
    original=np.asarray(Image.open(source/'stage_pipeline.png').convert('RGBA'))
    reproduction=pixels(baseline);new_pixels=pixels(updated)
    baseline_difference=int(np.any(original!=reproduction,axis=-1).sum())
    assert baseline_difference==0,f'Cannot reproduce delivered revision6: {baseline_difference} changed pixels'
    difference=outside_panel_a_difference(original,new_pixels,baseline.axes[0].get_window_extent())
    assert difference['changed_pixels_outside_panel_a']==0,'Pixels outside panel a changed'
    assert difference['total_changed_pixels']>0,'Mask digits were not removed'
    plt.close(baseline)
    figure=v6.export(updated,args.out/'stage_pipeline',5.5)
    actual=np.asarray(Image.open(args.out/'stage_pipeline.png').convert('RGBA'))
    assert np.array_equal(actual,new_pixels),'Export differs from controlled figure'
    controls=dict(passed=True,reference_revision=6,reference_reproduction_changed_pixels=baseline_difference,
                  panels_b_c_data_and_styles_identical=True,mask_outlines_identical=True,
                  image_pixels_identical=True,panel_a_mask_text_count=0,**difference)
    json_write(args.out/'controls.json',controls)
    json_write(args.out/'panel_data.json',bdata)
    manifest=provenance(args,inputs)
    manifest.update(revision=8,edit='Remove only stage panel(a) mask IDs and their label leaders',
                    reference_figure=identity(source/'stage_pipeline.png'),figure=figure,
                    fixed_frame=v6.CLIPS[0],split='val qualitative subset:1clip/1scene, selection unchanged',
                    controls=controls,video='Accepted revision7 untouched; not accessed',
                    outputs={n:identity(args.out/n) for n in ('stage_pipeline.pdf','stage_pipeline.png','controls.json','panel_data.json')})
    json_write(args.out/'manifest.json',manifest)
    print(json.dumps(dict(figure=figure,controls=controls),indent=2))


if __name__=='__main__':main()
