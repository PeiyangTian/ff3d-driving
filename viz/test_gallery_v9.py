"""Global/camera timestamp coordinate control and exact centre FOV/score filtering."""
import unittest

import numpy as np

import matplotlib.pyplot as plt

from gallery_v9 import PGD_LEGEND,capture_gallery,official_front,outside_bev_legend,pgd_alpha,world_to_ego
from compact_v6 import CLIPS
from stage_v8 import pixels


class ProjectionTests(unittest.TestCase):
    def test_global_roundtrip_and_front_filter(self):
        a=.6;r=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
        tg=np.eye(4);tg[:3,:3]=r;tg[:3,3]=[100.,200.,3.]
        tc=np.array([[0.,0,1,1],[-1,0,0,.3],[0,-1,0,1.5],[0,0,0,1]])
        f=dict(T_global_ego=tg,T_ego_sensor=tc,K=np.array([[300.,0,320],[0,280,240],[0,0,1]]),size=(640,480))
        camera=np.array([[1.,-.5,20],[0.,0,10],[100.,0,10],[0.,0,-5]])
        ego=camera@tc[:3,:3].T+tc[:3,3];world=ego@r.T+tg[:3,3]
        np.testing.assert_allclose(world_to_ego(world,f),ego,atol=1e-12)
        objects=[dict(translation=p.tolist(),detection_name='car',detection_score=.3) for p in world]
        objects.append(dict(objects[0],detection_name='pedestrian',detection_score=.01))
        objects.append(dict(objects[0],detection_name='truck',detection_score=.9))
        found=official_front(objects,f);self.assertEqual(len(found),2)
        np.testing.assert_allclose(found[0]['center'],ego[0],atol=1e-12)
        np.testing.assert_allclose(found[0]['uv'],[335.,233.],atol=1e-10)

    def test_readable_opacity_and_requested_draw_order(self):
        self.assertEqual(pgd_alpha(.2),.4);self.assertEqual(pgd_alpha(1.),1.)
        item=dict(image=np.zeros((90,160,3),np.uint8),
                  masks=dict(masks=[],labels=[],track_ids=[]),f=dict(size=(160,90)),
                  gt=[dict(wlh=[2.,4.,1.5],yaw=0.,center=[20.,0,0],label='car')])
        items=[dict(item,clip=dict(clip_id=c)) for c in CLIPS]
        ours={c:[dict(center=[20.,0,0],eligible=True)] for c in CLIPS}
        pgd={c:[dict(center=[20.,0,0],score=.2,label='car')] for c in CLIPS}
        f=capture_gallery(items,ours,pgd,official=True)
        before=capture_gallery(items,ours,pgd)
        region=outside_bev_legend(pixels(before),pixels(f),before,f)
        self.assertEqual(region['changed_pixels_outside_bev_and_legend'],0)
        for ax in f.axes[1::2]:
            triangle=next(x for x in ax.lines if x.get_marker()=='^')
            centre=next(x for x in ax.lines if x.get_marker()=='o')
            gt=next(x for x in ax.lines if x.get_marker()=='None')
            self.assertEqual(triangle.get_alpha(),.4)
            self.assertLess(gt.get_zorder(),triangle.get_zorder())
            self.assertLess(triangle.get_zorder(),centre.get_zorder())
        self.assertEqual(f.legends[0].get_texts()[-1].get_text(),PGD_LEGEND);plt.close(f);plt.close(before)


if __name__=='__main__':unittest.main()
