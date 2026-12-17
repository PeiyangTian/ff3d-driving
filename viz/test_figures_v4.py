"""New score-display and actual Matplotlib spacing controls; synthetic only."""

import itertools
import unittest

import matplotlib.pyplot as plt
from figures_v4 import FONT, gallery_axes, legend, pgd_opacity, v2


class FigureRevision4Tests(unittest.TestCase):
    def test_pgd_display_uses_strict_cutoff_and_score_with_visible_floor(self):
        self.assertIsNone(pgd_opacity(0.01))
        self.assertIsNone(pgd_opacity(float("nan")))
        self.assertEqual(pgd_opacity(0.02), 0.12)
        self.assertEqual(pgd_opacity(0.7), 0.7)
        self.assertEqual(pgd_opacity(1.2), 1.0)

    def test_worst_caption_rows_and_legend_do_not_touch_axis_labels(self):
        plt.rcParams.update(
            {
                "font.size": FONT,
                "axes.labelsize": FONT,
                "xtick.labelsize": FONT,
                "ytick.labelsize": FONT,
            }
        )
        fig, axes = gallery_axes(3)
        for image_ax, _ in axes:
            image_ax.set_title(
                "Scene 0519, day\nWorst far; worst occluded (30.64 m)\nWorst moving (30.64 m)\nWorst pedestrian group (30.64 m)\nImage mask IDs only (see caption)",
                loc="left",
                fontsize=FONT,
            )
            image_ax.axis("off")
        cfg = v2.plain_config(
            {
                "selected": {"model": "unidepth_v2", "scale": "native"},
                "vggt_scale": "fused_weighted_can.unidepth_v2",
            }
        )
        lg = legend(fig, [(cfg["detector"], "gdino2_sam2"), (cfg["pgd"], "det3d")])
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        self.assertLess(
            lg.get_window_extent(renderer).y1,
            axes[-1][1].xaxis.label.get_window_extent(renderer).y0 - 0.15 * fig.dpi,
        )
        for (_, previous), (next_image, _) in itertools.pairwise(axes):
            self.assertGreater(
                previous.xaxis.label.get_window_extent(renderer).y0,
                next_image._left_title.get_window_extent(renderer).y1 + 0.04 * fig.dpi,
            )
        plt.close(fig)


if __name__ == "__main__":
    unittest.main()
