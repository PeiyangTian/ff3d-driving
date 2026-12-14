# E8 — full paired official-val results

2587 paired clips across all 150 official validation scenes test frozen frame, stride and order variants. The complete 2887-clip inputs yield 300 early-history exclusions. Intervals are 95% scene bootstrap, 1000 draws, seed 0; mini is smoke only.

Eight-minus-one-frame background absolute log error changes are VGGt −0.0254 [−0.0278, −0.0230], Pi3 −0.0215 [−0.0237, −0.0191], and CUT3R +0.0046 [+0.0031, +0.0060], on 6,794,461 points. Foreground gain is resolved for Pi3 (−0.0063 [−0.0083, −0.0043], n=202,926), but unresolved for VGGt/CUT3R.

With center_prior, VGGt/Pi3 improve both classes under all three scale sources (5207 car/1833 pedestrian observations). CUT3R worsens car median error: LiDAR scale +0.7128 [+0.5401, +0.9671] m; pedestrian changes remain unresolved. Static cars also worsen (+0.5817 [+0.3613, +0.8638] m, n=3162), so object motion alone cannot explain the loss.

Parallax trends are negative in 4/4 depth strata for VGGt/Pi3 and 3/4 for CUT3R. CUT3R mainly narrows an existing loss; these associations do not establish triangulation.

Added motion-bias slopes on 1935 observations/120 scenes are VGGt +0.0063 [−0.0030, +0.0155], Pi3 +0.0017 [−0.0033, +0.0081], and CUT3R +0.0179 [+0.0116, +0.0246]. Pi3 has opposite oncoming/crossing associations despite its pooled null.

Fixed shuffling reduces CUT3R background error (−0.0049 [−0.0054, −0.0044]); VGGt/Pi3 changes are unresolved. Train-selected centering improves VGGt/CUT3R car medians versus the prior; pedestrian/Pi3 median changes remain unresolved.

GT-prompted masks, LiDAR alignment and map-localized poses make these upper-bound diagnostics; LiDAR-free scale tables are separate. 710 object predictions sit at ratio bounds. Unverified visibility, box interpolation and sensor timing limit motion interpretation. These results do not establish LiDAR replacement.

[Core tables, three figures and provenance](README.md) · [Fixed train-selected centres](../s2_selected/README.md) · [Paired order control](../order/README.md).
