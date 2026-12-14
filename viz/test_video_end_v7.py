"""Report-cell parsing, card layout and real encoder prefix/count controls."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import imageio_ffmpeg
import matplotlib.pyplot as plt
from PIL import Image

from video_end_v7 import ROWS, encode_end_replacement, end_card, printed_cell, table_rows, verify_prefix
from video_title_v6 import frame_hashes, run


class EndTests(unittest.TestCase):
    def cards(self):
        return dict(rows=[dict(block=b,label=l,classes=dict(car=printed_cell(c),pedestrian=printed_cell(p)))
                          for b,l,_,c,p in ROWS])

    def test_layout_and_two_line_cells(self):
        fig=end_card(self.cards())
        text='\n'.join(t.get_text() for t in fig.texts)
        self.assertNotIn('N=',text);self.assertNotIn('CI',text)
        self.assertIn('65.0\n[61.4, 68.3]',text)
        plt.close(fig)

    def test_report_overrides_requested_value(self):
        tables=dict(a='',b='');numbers=[]
        for i,(b,_,selector,c,p) in enumerate(ROWS):
            cn,pn=f'c{i}',f'p{i}'
            cars='81.2 [79.0, 83.1]' if i==0 else c
            numbers.extend([f'\\expandafter\\def\\csname {cn}\\endcsname{{{cars}}}',
                            f'\\expandafter\\def\\csname {pn}\\endcsname{{{p}}}'])
            cells=[selector,f'\\csname {cn}\\endcsname']
            if b=='b':cells.append('unused')
            cells.append(f'\\csname {pn}\\endcsname')
            # Selectors PGD/FCOS3D contain their delimiter already.
            tables[b]+=' & '.join(cells).replace('& &','&')+'\n'
        tables['a']='Metric3D v2~ baseline & wrong & wrong\n(c) Frozen metric depth and lifting head\n'+tables['a']
        rows,diff=table_rows(tables,'\n'.join(numbers))
        self.assertEqual(rows[0]['classes']['car']['value'],'81.2')
        self.assertEqual(len(diff),1)

    def test_prefix_and_frame_count_control(self):
        self.assertTrue(verify_prefix(['a','b','old'],['a','b','new'],2,3)['title_and_body_input_hashes_equal'])
        with self.assertRaises(ValueError):verify_prefix(['a','b','old'],['a','x','new'],2,3)

    def test_real_end_replacement_smoke(self):
        exe=imageio_ffmpeg.get_ffmpeg_exe()
        with TemporaryDirectory() as tmp:
            p=Path(tmp);Image.new('RGB',(16,16),'white').save(p/'end.png')
            run(exe,'-f','lavfi','-i','color=c=blue:s=16x16:r=12:d=0.5',
                '-c:v','libx264','-threads',1,'-y',p/'source.mp4')
            encode_end_replacement(exe,p/'source.mp4',p/'end.png',p/'out.mp4',p/'hash.md5',4,2)
            r=imageio_ffmpeg.read_frames(str(p/'out.mp4'));m=next(r);n=sum(1 for _ in r);r.close()
            self.assertEqual((m['fps'],n,len(frame_hashes(p/'hash.md5'))),(12.,6,6))


if __name__=='__main__':unittest.main()
