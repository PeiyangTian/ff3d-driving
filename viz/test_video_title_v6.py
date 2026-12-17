"""Title bounds and body/end-frame preservation contract; no scientific inputs."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import imageio_ffmpeg
import matplotlib.pyplot as plt
from PIL import Image

from video_title_v6 import (
    EXPLANATIONS, TITLE, encode_title_replacement, frame_hashes,
    old_title_locations, run, title_card, verify_frames,
)


class TitleTests(unittest.TestCase):
    def test_viewer_text_and_bounds(self):
        fig = title_card()
        text = "\n".join(t.get_text() for t in fig.texts)
        self.assertIn(TITLE, text)
        for line in EXPLANATIONS:
            self.assertIn(line, text)
        for phrase in ("half speed", "12 fps", "odometry upper bound", "no audio", "Camera-based"):
            self.assertNotIn(phrase, text)
        self.assertEqual(len(fig.legends[0].get_texts()), 6)
        plt.close(fig)

    def test_suffix_control_and_count_rejection(self):
        source = ['old','old','body1','body2','end']
        result = verify_frames(source, ['new','new','body1','body2','end'],2,2,1)
        self.assertEqual(result['unchanged_frames'],3)
        with self.assertRaises(ValueError):
            verify_frames(source, ['new','new','bad','body2','end'],2,2,1)
        with self.assertRaises(ValueError):
            verify_frames(source, ['new','body1','body2','end'],2,2,1)

    def test_old_title_must_be_confined_to_removed_intro(self):
        text = "def title_card():\n return 'Camera-based 3D localization in driving scenes'"
        self.assertEqual(old_title_locations(text)['functions'], ['title_card'])
        with self.assertRaises(ValueError):
            old_title_locations(text.replace('title_card', 'body_frame'))

    def test_real_encoder_keeps_twelve_fps_and_frame_count(self):
        exe = imageio_ffmpeg.get_ffmpeg_exe()
        with TemporaryDirectory() as temp:
            p = Path(temp)
            Image.new('RGB',(16,16),'white').save(p/'title.png')
            run(exe,'-f','lavfi','-i','color=c=blue:s=16x16:r=12:d=0.5',
                '-c:v','libx264','-threads',1,'-y',p/'source.mp4')
            encode_title_replacement(exe,p/'source.mp4',p/'title.png',p/'out.mp4',p/'hash.md5',title_frames=2)
            reader=imageio_ffmpeg.read_frames(str(p/'out.mp4'))
            meta=next(reader)
            count=sum(1 for _ in reader)
            reader.close()
            self.assertEqual(meta['fps'],12.)
            self.assertEqual((count,len(frame_hashes(p/'hash.md5'))),(6,6))


if __name__ == '__main__':
    unittest.main()
