"""Check that ID removal preserves contours and the b/c data control detects changes."""
import unittest

import matplotlib.pyplot as plt
import numpy as np

from stage_v8 import capture_stage, outlines, plotted_panels


class StageTests(unittest.TestCase):
    def test_ids_removed_without_outline_or_data_change(self):
        masks=np.zeros((2,90,160),bool);masks[0,35:55,70:90]=True;masks[1,35:55,91:111]=True
        item=dict(image=np.zeros((90,160,3),np.uint8),gt=[],
                  f=dict(size=(160,90),K=np.array([[100,0,80],[0,100,45],[0,0,1]]),T_ego_sensor=np.eye(4)),
                  masks=dict(masks=masks,labels=['car','car'],track_ids=[0,5]))
        depth=np.full((90,160),20.)
        a=capture_stage(item,[],depth,True);b=capture_stage(item,[],depth,False)
        self.assertEqual(len(a.axes[0].texts),2);self.assertEqual(len(b.axes[0].texts),0)
        self.assertEqual(outlines(a.axes[0]),outlines(b.axes[0]))
        self.assertEqual(plotted_panels(a),plotted_panels(b))
        changed=depth.copy();changed[40,80]=21.;b.axes[1].images[0].set_data(changed)
        self.assertNotEqual(plotted_panels(a),plotted_panels(b))
        plt.close(a);plt.close(b)


if __name__=='__main__':unittest.main()
