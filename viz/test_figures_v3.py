"""New colour-role/export controls; synthetic only, no result audit."""

import os
import tempfile
import unittest
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from figures_v3 import FONT, export, style
from presentation_v2 import plain_config


class ColourFigureTests(unittest.TestCase):
    def test_roles_keep_distinct_shapes_across_the_report_methods(self):
        cfg = plain_config(
            {
                "selected": {"model": "unidepth_v2", "scale": "native"},
                "vggt_scale": "fused_weighted_can.unidepth_v2",
            }
        )
        self.assertEqual(
            len({style(cfg[k])[1] for k in ["ceiling", "zero", "free", "head", "pgd"]}),
            5,
        )
        self.assertEqual(style(cfg["free"])[1], "D")
        self.assertEqual(style(cfg["head"])[1:], ("o", True))

    def test_vector_export_meets_pdf_delivery_bounds(self):
        base = Path(os.environ["FF3D_ROOT"]) / "outputs/s13_visuals/colour_export_tests"
        base.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=base) as t:
            plt.rcParams.update(
                {"font.size": FONT, "xtick.labelsize": FONT, "ytick.labelsize": FONT}
            )
            fig, ax = plt.subplots(figsize=(6.5, 2))
            ax.imshow(np.ones((8, 8, 3)) * 0.5)
            ax.plot([0, 7], [1, 6], color="#1769C2")
            ax.set_title("Synthetic export", fontsize=FONT)
            bounds = export(fig, Path(t) / "control")
            self.assertLessEqual(bounds["bytes"], 600000)
            self.assertGreaterEqual(bounds["minimum_font_pt"], 7)
            self.assertEqual(bounds["width_pt"], 468.0)


if __name__ == "__main__":
    unittest.main()
