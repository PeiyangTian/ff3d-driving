"""Synthetic updates prove only four detector cells and the requested heading can change."""
import unittest

import matplotlib.pyplot as plt

from video_end_v9 import NEW_BLOCK_B,NEW_FOOTER,card_and_control,updated_cards
from video_end_v7 import ROWS,printed_cell


class EndUpdateTests(unittest.TestCase):
    def baseline(self):
        return dict(rows=[dict(block=b,label=label,classes=dict(car=printed_cell(c),pedestrian=printed_cell(p)))
                          for b,label,_,c,p in ROWS])

    def update(self):
        return dict(source=dict(kind='synthetic test only'),rows={
            'PGD':dict(car='1.0 [0.0, 2.0]',pedestrian='3.0 [2.0, 4.0]'),
            'FCOS3D':dict(car='5.0 [4.0, 6.0]',pedestrian='7.0 [6.0, 8.0]')})

    def test_only_requested_rows_and_heading(self):
        original=self.baseline();cards=updated_cards(original,self.update())
        self.assertEqual(original['rows'][:5],cards['rows'][:5])
        fig,control=card_and_control(original,cards)
        self.assertEqual(len(control['changes']),6)
        texts=[t.get_text() for t in fig.texts]
        self.assertIn(NEW_BLOCK_B,texts);self.assertIn(NEW_FOOTER,texts)
        self.assertNotIn('\n',NEW_FOOTER);plt.close(fig)

    def test_reject_missing_or_extra_rows(self):
        update=self.update();del update['rows']['FCOS3D']
        with self.assertRaises(ValueError):updated_cards(self.baseline(),update)
        update=self.update();update['rows']['Ours']={}
        with self.assertRaises(ValueError):updated_cards(self.baseline(),update)


if __name__=='__main__':unittest.main()
