Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`surface_core`, rows `s12_s2_pi3_42bb1e225997_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n1/mono_depth_focal | 5207 | 37 [34, 42] | 2.68 [2.44, 2.90] |  |  |
| car / all | pi3_n2/mono_depth_focal | 5207 | 39 [35, 43] | 2.56 [2.32, 2.78] | +2 [+1, +3] | -0.12 [-0.18, -0.06] |
| car / all | pi3_n4/mono_depth_focal | 5207 | 42 [38, 46] | 2.40 [2.16, 2.59] | +5 [+3, +7] | -0.28 [-0.41, -0.16] |
| car / all | pi3_n8/mono_depth_focal | 5207 | 44 [40, 48] | 2.27 [2.07, 2.51] | +7 [+4, +9] | -0.41 [-0.55, -0.26] |
| car / all | pi3_s2/mono_depth_focal | 5207 | 46 [41, 50] | 2.20 [2.01, 2.45] | +8 [+5, +11] | -0.48 [-0.61, -0.31] |
| car / all | pi3_s4/mono_depth_focal | 5207 | 46 [42, 50] | 2.17 [1.99, 2.44] | +9 [+6, +11] | -0.51 [-0.63, -0.33] |
| car / all | pi3_shuf/mono_depth_focal | 5207 | 44 [40, 48] | 2.27 [2.06, 2.51] | +7 [+4, +9] | -0.41 [-0.55, -0.26] |
| car / moving | pi3_n1/mono_depth_focal | 2032 | 40 [36, 45] | 2.48 [2.21, 2.70] |  |  |
| car / moving | pi3_n2/mono_depth_focal | 2032 | 42 [37, 47] | 2.38 [2.17, 2.63] | +1 [+0, +3] | -0.10 [-0.16, -0.01] |
| car / moving | pi3_n4/mono_depth_focal | 2032 | 43 [39, 48] | 2.37 [2.12, 2.56] | +3 [+1, +5] | -0.11 [-0.22, -0.01] |
| car / moving | pi3_n8/mono_depth_focal | 2032 | 45 [40, 49] | 2.24 [2.02, 2.50] | +5 [+2, +7] | -0.24 [-0.35, -0.11] |
| car / moving | pi3_s2/mono_depth_focal | 2032 | 46 [42, 51] | 2.17 [1.97, 2.40] | +6 [+3, +9] | -0.31 [-0.43, -0.17] |
| car / moving | pi3_s4/mono_depth_focal | 2032 | 47 [43, 52] | 2.12 [1.93, 2.39] | +7 [+5, +10] | -0.35 [-0.48, -0.22] |
| car / moving | pi3_shuf/mono_depth_focal | 2032 | 45 [40, 50] | 2.25 [2.01, 2.49] | +5 [+2, +7] | -0.23 [-0.35, -0.12] |
| car / static | pi3_n1/mono_depth_focal | 3162 | 36 [31, 41] | 2.81 [2.51, 3.16] |  |  |
| car / static | pi3_n2/mono_depth_focal | 3162 | 38 [33, 43] | 2.68 [2.37, 2.98] | +2 [+1, +3] | -0.13 [-0.24, -0.06] |
| car / static | pi3_n4/mono_depth_focal | 3162 | 42 [37, 47] | 2.45 [2.12, 2.69] | +6 [+4, +9] | -0.36 [-0.60, -0.22] |
| car / static | pi3_n8/mono_depth_focal | 3162 | 44 [38, 49] | 2.29 [2.04, 2.58] | +8 [+5, +11] | -0.52 [-0.74, -0.32] |
| car / static | pi3_s2/mono_depth_focal | 3162 | 45 [40, 51] | 2.21 [1.98, 2.55] | +9 [+6, +13] | -0.60 [-0.83, -0.35] |
| car / static | pi3_s4/mono_depth_focal | 3162 | 46 [40, 51] | 2.23 [1.97, 2.54] | +10 [+6, +13] | -0.58 [-0.80, -0.35] |
| car / static | pi3_shuf/mono_depth_focal | 3162 | 44 [38, 49] | 2.29 [2.03, 2.58] | +8 [+5, +12] | -0.52 [-0.74, -0.31] |
| car / range 0–20 m | pi3_n1/mono_depth_focal | 1133 | 52 [43, 61] | 1.97 [1.75, 2.16] |  |  |
| car / range 0–20 m | pi3_n2/mono_depth_focal | 1133 | 53 [45, 62] | 1.90 [1.73, 2.11] | +2 [+0, +3] | -0.08 [-0.11, -0.01] |
| car / range 0–20 m | pi3_n4/mono_depth_focal | 1133 | 56 [48, 65] | 1.84 [1.66, 2.06] | +5 [+2, +7] | -0.13 [-0.18, -0.05] |
| car / range 0–20 m | pi3_n8/mono_depth_focal | 1133 | 57 [49, 66] | 1.83 [1.63, 2.03] | +6 [+3, +9] | -0.14 [-0.23, -0.06] |
| car / range 0–20 m | pi3_s2/mono_depth_focal | 1133 | 58 [50, 67] | 1.81 [1.63, 2.00] | +7 [+4, +10] | -0.16 [-0.26, -0.08] |
| car / range 0–20 m | pi3_s4/mono_depth_focal | 1133 | 58 [49, 67] | 1.80 [1.61, 2.02] | +6 [+3, +10] | -0.17 [-0.26, -0.07] |
| car / range 0–20 m | pi3_shuf/mono_depth_focal | 1133 | 57 [49, 66] | 1.83 [1.63, 2.03] | +6 [+3, +9] | -0.14 [-0.23, -0.06] |
| car / range 20–50 m | pi3_n1/mono_depth_focal | 4074 | 34 [30, 37] | 3.10 [2.81, 3.40] |  |  |
| car / range 20–50 m | pi3_n2/mono_depth_focal | 4074 | 36 [32, 39] | 2.95 [2.68, 3.25] | +2 [+1, +3] | -0.15 [-0.23, -0.08] |
| car / range 20–50 m | pi3_n4/mono_depth_focal | 4074 | 39 [35, 43] | 2.68 [2.45, 2.95] | +5 [+3, +7] | -0.42 [-0.58, -0.27] |
| car / range 20–50 m | pi3_n8/mono_depth_focal | 4074 | 40 [36, 45] | 2.52 [2.28, 2.78] | +7 [+4, +10] | -0.58 [-0.75, -0.39] |
| car / range 20–50 m | pi3_s2/mono_depth_focal | 4074 | 42 [38, 46] | 2.44 [2.20, 2.76] | +9 [+6, +11] | -0.66 [-0.85, -0.45] |
| car / range 20–50 m | pi3_s4/mono_depth_focal | 4074 | 43 [39, 47] | 2.43 [2.17, 2.68] | +9 [+6, +12] | -0.67 [-0.85, -0.49] |
| car / range 20–50 m | pi3_shuf/mono_depth_focal | 4074 | 41 [36, 45] | 2.53 [2.28, 2.80] | +7 [+4, +10] | -0.57 [-0.75, -0.40] |
| car / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 894 | 41 [33, 50] | 2.45 [2.01, 2.62] |  |  |
| car / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 894 | 41 [33, 50] | 2.35 [2.01, 2.59] | -0 [-1, +1] | -0.10 [-0.17, +0.06] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 894 | 42 [34, 50] | 2.34 [2.00, 2.56] | +0 [-1, +2] | -0.10 [-0.19, +0.04] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 894 | 41 [33, 50] | 2.27 [2.01, 2.56] | +0 [-2, +2] | -0.17 [-0.22, +0.05] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 894 | 41 [33, 50] | 2.28 [2.01, 2.57] | +0 [-2, +2] | -0.16 [-0.23, +0.08] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 894 | 41 [33, 49] | 2.33 [2.03, 2.58] | -0 [-3, +2] | -0.12 [-0.26, +0.11] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 894 | 42 [33, 50] | 2.28 [2.00, 2.56] | +0 [-2, +2] | -0.16 [-0.21, +0.06] |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 1209 | 38 [31, 44] | 2.61 [2.22, 2.93] |  |  |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 1209 | 39 [33, 46] | 2.58 [2.20, 2.97] | +2 [+0, +3] | -0.03 [-0.11, +0.07] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 1209 | 40 [33, 48] | 2.49 [2.14, 2.91] | +3 [+0, +5] | -0.12 [-0.25, +0.06] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 1209 | 42 [35, 50] | 2.37 [2.00, 2.79] | +5 [+1, +8] | -0.24 [-0.40, -0.02] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 1209 | 45 [38, 52] | 2.23 [1.91, 2.72] | +7 [+4, +11] | -0.38 [-0.54, -0.11] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 1209 | 45 [38, 52] | 2.28 [1.90, 2.68] | +7 [+4, +11] | -0.33 [-0.52, -0.09] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 1209 | 42 [35, 50] | 2.37 [2.01, 2.79] | +4 [+1, +8] | -0.23 [-0.41, -0.02] |
| car / ego 5 m/s and more | pi3_n1/mono_depth_focal | 3104 | 36 [31, 41] | 2.83 [2.48, 3.20] |  |  |
| car / ego 5 m/s and more | pi3_n2/mono_depth_focal | 3104 | 39 [34, 44] | 2.65 [2.31, 2.98] | +3 [+1, +4] | -0.17 [-0.29, -0.10] |
| car / ego 5 m/s and more | pi3_n4/mono_depth_focal | 3104 | 44 [38, 49] | 2.38 [2.07, 2.66] | +7 [+4, +10] | -0.44 [-0.63, -0.28] |
| car / ego 5 m/s and more | pi3_n8/mono_depth_focal | 3104 | 46 [40, 51] | 2.22 [1.93, 2.51] | +9 [+5, +13] | -0.61 [-0.83, -0.39] |
| car / ego 5 m/s and more | pi3_s2/mono_depth_focal | 3104 | 47 [41, 52] | 2.16 [1.86, 2.47] | +11 [+6, +15] | -0.67 [-0.90, -0.43] |
| car / ego 5 m/s and more | pi3_s4/mono_depth_focal | 3104 | 48 [43, 53] | 2.10 [1.85, 2.45] | +12 [+8, +15] | -0.72 [-0.93, -0.48] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 3104 | 46 [41, 51] | 2.22 [1.94, 2.51] | +10 [+6, +13] | -0.61 [-0.83, -0.39] |
| pedestrian / all | pi3_n1/mono_depth_focal | 1833 | 48 [42, 55] | 2.12 [1.73, 2.52] |  |  |
| pedestrian / all | pi3_n2/mono_depth_focal | 1833 | 51 [45, 57] | 1.93 [1.54, 2.40] | +3 [+1, +4] | -0.19 [-0.29, -0.06] |
| pedestrian / all | pi3_n4/mono_depth_focal | 1833 | 52 [46, 59] | 1.88 [1.50, 2.22] | +4 [+2, +6] | -0.24 [-0.38, -0.13] |
| pedestrian / all | pi3_n8/mono_depth_focal | 1833 | 53 [47, 59] | 1.82 [1.53, 2.24] | +5 [+2, +7] | -0.29 [-0.43, -0.13] |
| pedestrian / all | pi3_s2/mono_depth_focal | 1833 | 52 [46, 58] | 1.86 [1.56, 2.26] | +4 [+2, +7] | -0.26 [-0.41, -0.09] |
| pedestrian / all | pi3_s4/mono_depth_focal | 1833 | 52 [46, 58] | 1.88 [1.53, 2.28] | +4 [+1, +7] | -0.24 [-0.39, -0.06] |
| pedestrian / all | pi3_shuf/mono_depth_focal | 1833 | 53 [46, 59] | 1.83 [1.53, 2.24] | +4 [+2, +7] | -0.29 [-0.42, -0.13] |
| pedestrian / moving | pi3_n1/mono_depth_focal | 1153 | 47 [39, 54] | 2.19 [1.72, 2.69] |  |  |
| pedestrian / moving | pi3_n2/mono_depth_focal | 1153 | 50 [43, 58] | 1.99 [1.50, 2.56] | +4 [+1, +6] | -0.20 [-0.36, -0.05] |
| pedestrian / moving | pi3_n4/mono_depth_focal | 1153 | 51 [43, 59] | 1.92 [1.43, 2.31] | +5 [+2, +7] | -0.27 [-0.48, -0.16] |
| pedestrian / moving | pi3_n8/mono_depth_focal | 1153 | 52 [44, 59] | 1.84 [1.45, 2.40] | +5 [+2, +8] | -0.35 [-0.53, -0.13] |
| pedestrian / moving | pi3_s2/mono_depth_focal | 1153 | 52 [45, 59] | 1.85 [1.40, 2.32] | +6 [+2, +9] | -0.34 [-0.57, -0.13] |
| pedestrian / moving | pi3_s4/mono_depth_focal | 1153 | 52 [45, 58] | 1.89 [1.47, 2.47] | +5 [+2, +9] | -0.30 [-0.51, -0.07] |
| pedestrian / moving | pi3_shuf/mono_depth_focal | 1153 | 52 [44, 59] | 1.84 [1.43, 2.41] | +5 [+2, +8] | -0.35 [-0.53, -0.13] |
| pedestrian / static | pi3_n1/mono_depth_focal | 679 | 51 [42, 60] | 1.94 [1.49, 2.50] |  |  |
| pedestrian / static | pi3_n2/mono_depth_focal | 679 | 52 [43, 60] | 1.87 [1.38, 2.41] | +1 [-1, +3] | -0.07 [-0.28, +0.03] |
| pedestrian / static | pi3_n4/mono_depth_focal | 679 | 53 [43, 63] | 1.86 [1.33, 2.40] | +2 [-2, +6] | -0.08 [-0.35, +0.04] |
| pedestrian / static | pi3_n8/mono_depth_focal | 679 | 54 [45, 63] | 1.82 [1.43, 2.33] | +3 [+0, +7] | -0.13 [-0.37, +0.04] |
| pedestrian / static | pi3_s2/mono_depth_focal | 679 | 53 [42, 61] | 1.86 [1.51, 2.45] | +1 [-3, +5] | -0.08 [-0.30, +0.15] |
| pedestrian / static | pi3_s4/mono_depth_focal | 679 | 53 [43, 61] | 1.87 [1.44, 2.44] | +1 [-3, +5] | -0.07 [-0.31, +0.10] |
| pedestrian / static | pi3_shuf/mono_depth_focal | 679 | 54 [44, 63] | 1.82 [1.43, 2.34] | +3 [-0, +7] | -0.13 [-0.38, +0.05] |
| pedestrian / range 0–20 m | pi3_n1/mono_depth_focal | 542 | 81 [75, 86] | 0.76 [0.60, 0.99] |  |  |
| pedestrian / range 0–20 m | pi3_n2/mono_depth_focal | 542 | 83 [77, 88] | 0.74 [0.60, 1.00] | +2 [+0, +4] | -0.02 [-0.12, +0.04] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth_focal | 542 | 82 [76, 87] | 0.69 [0.57, 0.93] | +1 [-2, +4] | -0.07 [-0.15, +0.01] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth_focal | 542 | 83 [77, 88] | 0.69 [0.58, 0.95] | +2 [-0, +4] | -0.07 [-0.17, +0.02] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth_focal | 542 | 84 [78, 88] | 0.70 [0.54, 0.94] | +3 [+0, +6] | -0.07 [-0.17, +0.01] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth_focal | 542 | 84 [79, 89] | 0.65 [0.55, 0.94] | +3 [+0, +6] | -0.11 [-0.21, +0.00] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth_focal | 542 | 83 [77, 88] | 0.70 [0.59, 0.93] | +2 [-0, +4] | -0.06 [-0.16, +0.03] |
| pedestrian / range 20–50 m | pi3_n1/mono_depth_focal | 1291 | 34 [29, 40] | 3.02 [2.60, 3.35] |  |  |
| pedestrian / range 20–50 m | pi3_n2/mono_depth_focal | 1291 | 37 [32, 43] | 2.81 [2.45, 3.15] | +3 [+1, +5] | -0.21 [-0.33, -0.06] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth_focal | 1291 | 39 [33, 45] | 2.59 [2.24, 3.04] | +5 [+2, +7] | -0.43 [-0.56, -0.20] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth_focal | 1291 | 40 [34, 46] | 2.61 [2.28, 2.95] | +6 [+3, +9] | -0.41 [-0.58, -0.18] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth_focal | 1291 | 39 [34, 44] | 2.65 [2.38, 3.05] | +5 [+1, +8] | -0.37 [-0.55, -0.09] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth_focal | 1291 | 38 [33, 44] | 2.66 [2.33, 3.09] | +4 [+1, +8] | -0.36 [-0.52, -0.11] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth_focal | 1291 | 40 [34, 45] | 2.61 [2.26, 2.95] | +5 [+2, +9] | -0.41 [-0.59, -0.19] |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 257 | 54 [29, 78] | 1.69 [0.48, 3.01] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 257 | 54 [29, 78] | 1.70 [0.52, 3.03] | +0 [-4, +3] | +0.02 [-0.24, +0.24] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 257 | 54 [29, 78] | 1.65 [0.52, 3.04] | +0 [-3, +4] | -0.03 [-0.21, +0.25] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 257 | 54 [28, 79] | 1.59 [0.51, 3.11] | -0 [-5, +5] | -0.10 [-0.32, +0.28] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 257 | 54 [28, 80] | 1.66 [0.52, 2.93] | +0 [-5, +6] | -0.03 [-0.31, +0.27] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 257 | 53 [27, 78] | 1.66 [0.55, 2.95] | -2 [-6, +3] | -0.02 [-0.35, +0.30] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 257 | 54 [28, 79] | 1.60 [0.50, 3.12] | -0 [-5, +5] | -0.09 [-0.32, +0.28] |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 613 | 55 [47, 63] | 1.73 [1.34, 2.17] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 613 | 59 [51, 66] | 1.52 [1.20, 1.96] | +3 [+0, +6] | -0.21 [-0.38, -0.02] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 613 | 58 [50, 66] | 1.49 [1.10, 1.97] | +3 [-1, +7] | -0.24 [-0.47, -0.05] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 613 | 61 [54, 68] | 1.45 [1.11, 1.76] | +6 [+2, +11] | -0.28 [-0.55, -0.05] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 613 | 60 [52, 68] | 1.50 [1.12, 1.81] | +5 [+0, +10] | -0.23 [-0.51, -0.02] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 613 | 61 [53, 69] | 1.47 [1.11, 1.85] | +6 [+1, +10] | -0.26 [-0.49, -0.03] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 613 | 61 [53, 68] | 1.43 [1.13, 1.79] | +6 [+1, +10] | -0.30 [-0.54, -0.05] |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth_focal | 963 | 42 [35, 48] | 2.49 [2.11, 3.14] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth_focal | 963 | 45 [39, 51] | 2.38 [1.92, 2.86] | +3 [+0, +5] | -0.12 [-0.36, -0.03] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth_focal | 963 | 47 [40, 54] | 2.18 [1.82, 2.66] | +5 [+2, +8] | -0.32 [-0.60, -0.15] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth_focal | 963 | 47 [41, 53] | 2.20 [1.85, 2.66] | +5 [+2, +8] | -0.30 [-0.60, -0.11] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth_focal | 963 | 47 [41, 52] | 2.21 [1.91, 2.63] | +5 [+1, +9] | -0.29 [-0.64, -0.06] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth_focal | 963 | 46 [40, 51] | 2.25 [1.92, 2.76] | +4 [-0, +8] | -0.24 [-0.55, +0.00] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 963 | 47 [41, 52] | 2.20 [1.87, 2.67] | +5 [+2, +8] | -0.29 [-0.60, -0.11] |
