Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_extent`, rows `s12_s2_cut3r_20e07268461b_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth.unidepth_v2 | 5207 | 44 [41, 48] | 2.44 [2.15, 2.76] |  |  |
| car / all | cut3r_n2/mono_depth.unidepth_v2 | 5207 | 42 [39, 45] | 2.73 [2.39, 3.06] | -3 [-4, -1] | +0.29 [+0.19, +0.43] |
| car / all | cut3r_n4/mono_depth.unidepth_v2 | 5207 | 41 [38, 44] | 2.87 [2.49, 3.22] | -4 [-5, -2] | +0.43 [+0.28, +0.58] |
| car / all | cut3r_n8/mono_depth.unidepth_v2 | 5207 | 41 [38, 44] | 2.93 [2.54, 3.31] | -4 [-5, -2] | +0.49 [+0.33, +0.69] |
| car / all | cut3r_s2/mono_depth.unidepth_v2 | 5207 | 41 [38, 44] | 2.86 [2.54, 3.17] | -4 [-5, -2] | +0.42 [+0.29, +0.61] |
| car / all | cut3r_s4/mono_depth.unidepth_v2 | 5207 | 41 [38, 44] | 2.82 [2.47, 3.18] | -4 [-5, -2] | +0.38 [+0.24, +0.55] |
| car / all | cut3r_shuf/mono_depth.unidepth_v2 | 5207 | 42 [39, 45] | 2.76 [2.45, 3.12] | -2 [-4, -1] | +0.32 [+0.20, +0.49] |
| car / moving | cut3r_n1/mono_depth.unidepth_v2 | 2032 | 48 [43, 52] | 2.17 [1.92, 2.50] |  |  |
| car / moving | cut3r_n2/mono_depth.unidepth_v2 | 2032 | 44 [39, 48] | 2.54 [2.21, 2.97] | -4 [-6, -2] | +0.37 [+0.19, +0.55] |
| car / moving | cut3r_n4/mono_depth.unidepth_v2 | 2032 | 42 [38, 46] | 2.62 [2.28, 3.03] | -6 [-8, -3] | +0.44 [+0.26, +0.68] |
| car / moving | cut3r_n8/mono_depth.unidepth_v2 | 2032 | 42 [38, 46] | 2.74 [2.23, 3.11] | -5 [-8, -3] | +0.57 [+0.28, +0.80] |
| car / moving | cut3r_s2/mono_depth.unidepth_v2 | 2032 | 42 [38, 46] | 2.68 [2.29, 3.11] | -6 [-8, -3] | +0.51 [+0.29, +0.76] |
| car / moving | cut3r_s4/mono_depth.unidepth_v2 | 2032 | 42 [38, 46] | 2.68 [2.24, 3.02] | -6 [-8, -4] | +0.51 [+0.25, +0.70] |
| car / moving | cut3r_shuf/mono_depth.unidepth_v2 | 2032 | 43 [39, 48] | 2.59 [2.16, 2.97] | -4 [-7, -2] | +0.42 [+0.18, +0.61] |
| car / static | cut3r_n1/mono_depth.unidepth_v2 | 3162 | 42 [38, 47] | 2.60 [2.19, 3.01] |  |  |
| car / static | cut3r_n2/mono_depth.unidepth_v2 | 3162 | 41 [37, 45] | 2.87 [2.38, 3.37] | -2 [-3, -0] | +0.27 [+0.13, +0.42] |
| car / static | cut3r_n4/mono_depth.unidepth_v2 | 3162 | 40 [36, 45] | 3.01 [2.51, 3.52] | -2 [-4, -0] | +0.41 [+0.23, +0.57] |
| car / static | cut3r_n8/mono_depth.unidepth_v2 | 3162 | 40 [36, 44] | 3.06 [2.50, 3.60] | -2 [-4, -1] | +0.46 [+0.23, +0.69] |
| car / static | cut3r_s2/mono_depth.unidepth_v2 | 3162 | 40 [36, 44] | 2.99 [2.52, 3.42] | -2 [-4, -0] | +0.39 [+0.19, +0.54] |
| car / static | cut3r_s4/mono_depth.unidepth_v2 | 3162 | 40 [36, 45] | 2.92 [2.42, 3.44] | -2 [-4, -0] | +0.32 [+0.15, +0.52] |
| car / static | cut3r_shuf/mono_depth.unidepth_v2 | 3162 | 41 [37, 45] | 2.91 [2.43, 3.40] | -1 [-3, +0] | +0.31 [+0.14, +0.46] |
| car / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 1133 | 78 [72, 84] | 1.03 [0.86, 1.22] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 1133 | 77 [71, 83] | 1.04 [0.89, 1.20] | -1 [-3, +1] | +0.01 [-0.04, +0.05] |
| car / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 1133 | 78 [72, 84] | 1.03 [0.84, 1.19] | -0 [-3, +3] | -0.00 [-0.06, +0.02] |
| car / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 1133 | 79 [73, 84] | 1.03 [0.82, 1.15] | +1 [-2, +3] | -0.00 [-0.09, +0.03] |
| car / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 1133 | 80 [75, 85] | 1.03 [0.82, 1.15] | +2 [-1, +5] | -0.00 [-0.09, +0.03] |
| car / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 1133 | 80 [74, 85] | 1.01 [0.81, 1.15] | +2 [-1, +4] | -0.03 [-0.11, +0.02] |
| car / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 1133 | 80 [75, 86] | 0.98 [0.81, 1.13] | +2 [-1, +5] | -0.05 [-0.12, -0.00] |
| car / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 4074 | 35 [32, 39] | 3.27 [2.91, 3.67] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 4074 | 32 [29, 35] | 3.70 [3.36, 4.16] | -3 [-4, -2] | +0.43 [+0.32, +0.60] |
| car / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 4074 | 31 [28, 34] | 4.01 [3.63, 4.38] | -4 [-6, -3] | +0.73 [+0.58, +0.88] |
| car / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 4074 | 30 [27, 33] | 4.04 [3.70, 4.49] | -5 [-7, -3] | +0.76 [+0.60, +0.97] |
| car / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 4074 | 30 [27, 33] | 3.96 [3.58, 4.41] | -5 [-7, -3] | +0.69 [+0.48, +0.89] |
| car / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 4074 | 30 [27, 33] | 3.85 [3.51, 4.35] | -5 [-7, -3] | +0.58 [+0.39, +0.79] |
| car / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 4074 | 31 [28, 34] | 3.84 [3.49, 4.23] | -4 [-5, -2] | +0.57 [+0.43, +0.72] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 894 | 50 [41, 62] | 1.95 [1.16, 3.47] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 894 | 47 [39, 58] | 2.36 [1.34, 3.65] | -3 [-6, -0] | +0.41 [-0.10, +0.66] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 894 | 47 [39, 58] | 2.43 [1.33, 3.91] | -3 [-6, +0] | +0.48 [-0.10, +0.67] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 894 | 46 [37, 58] | 2.40 [1.44, 3.93] | -4 [-7, -1] | +0.45 [-0.14, +0.73] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 894 | 47 [39, 59] | 2.36 [1.42, 3.94] | -3 [-6, +0] | +0.41 [-0.15, +0.63] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 894 | 47 [38, 58] | 2.35 [1.45, 3.87] | -4 [-7, -1] | +0.40 [-0.03, +0.70] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 894 | 47 [38, 58] | 2.38 [1.45, 3.84] | -4 [-7, -1] | +0.43 [-0.19, +0.66] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 1209 | 44 [39, 50] | 2.39 [1.96, 3.09] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 1209 | 42 [36, 47] | 2.68 [2.19, 3.47] | -3 [-5, -1] | +0.29 [+0.09, +0.48] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 1209 | 42 [36, 47] | 2.81 [2.17, 3.45] | -3 [-5, -0] | +0.41 [+0.10, +0.60] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 1209 | 43 [37, 49] | 2.77 [2.09, 3.52] | -2 [-4, +1] | +0.38 [+0.05, +0.65] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 1209 | 41 [35, 48] | 2.71 [2.17, 3.36] | -3 [-5, -1] | +0.32 [+0.08, +0.53] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 1209 | 42 [36, 48] | 2.58 [2.12, 3.33] | -2 [-5, +0] | +0.18 [-0.07, +0.44] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 1209 | 43 [37, 49] | 2.72 [2.08, 3.33] | -1 [-4, +1] | +0.32 [+0.04, +0.53] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 3104 | 43 [39, 46] | 2.48 [2.27, 2.75] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 3104 | 40 [37, 44] | 2.80 [2.48, 3.16] | -2 [-4, -1] | +0.32 [+0.17, +0.49] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 3104 | 39 [35, 42] | 2.99 [2.65, 3.40] | -4 [-6, -2] | +0.50 [+0.33, +0.72] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 3104 | 38 [35, 42] | 3.09 [2.75, 3.49] | -4 [-6, -2] | +0.60 [+0.41, +0.85] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 3104 | 39 [35, 41] | 3.06 [2.70, 3.40] | -4 [-6, -2] | +0.58 [+0.35, +0.76] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 3104 | 39 [35, 42] | 2.97 [2.67, 3.34] | -4 [-6, -2] | +0.49 [+0.30, +0.70] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 3104 | 40 [37, 44] | 2.89 [2.55, 3.28] | -2 [-4, -0] | +0.40 [+0.21, +0.60] |
| pedestrian / all | cut3r_n1/mono_depth.unidepth_v2 | 1833 | 46 [40, 53] | 2.25 [1.80, 2.80] |  |  |
| pedestrian / all | cut3r_n2/mono_depth.unidepth_v2 | 1833 | 46 [39, 53] | 2.27 [1.80, 2.82] | -1 [-3, +2] | +0.02 [-0.14, +0.23] |
| pedestrian / all | cut3r_n4/mono_depth.unidepth_v2 | 1833 | 47 [41, 54] | 2.23 [1.83, 2.68] | +0 [-2, +3] | -0.01 [-0.24, +0.17] |
| pedestrian / all | cut3r_n8/mono_depth.unidepth_v2 | 1833 | 47 [41, 53] | 2.21 [1.77, 2.59] | +0 [-3, +3] | -0.04 [-0.30, +0.19] |
| pedestrian / all | cut3r_s2/mono_depth.unidepth_v2 | 1833 | 48 [42, 55] | 2.14 [1.65, 2.58] | +1 [-2, +4] | -0.11 [-0.36, +0.13] |
| pedestrian / all | cut3r_s4/mono_depth.unidepth_v2 | 1833 | 48 [42, 55] | 2.07 [1.70, 2.56] | +2 [-1, +5] | -0.18 [-0.42, +0.09] |
| pedestrian / all | cut3r_shuf/mono_depth.unidepth_v2 | 1833 | 47 [41, 53] | 2.22 [1.77, 2.62] | +0 [-3, +3] | -0.03 [-0.30, +0.19] |
| pedestrian / moving | cut3r_n1/mono_depth.unidepth_v2 | 1153 | 44 [36, 52] | 2.48 [1.85, 3.22] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth.unidepth_v2 | 1153 | 44 [36, 53] | 2.49 [1.80, 3.10] | +0 [-2, +3] | +0.01 [-0.22, +0.19] |
| pedestrian / moving | cut3r_n4/mono_depth.unidepth_v2 | 1153 | 46 [39, 54] | 2.35 [1.85, 2.90] | +2 [-1, +5] | -0.13 [-0.46, +0.13] |
| pedestrian / moving | cut3r_n8/mono_depth.unidepth_v2 | 1153 | 45 [39, 53] | 2.33 [1.83, 2.77] | +1 [-2, +5] | -0.14 [-0.54, +0.11] |
| pedestrian / moving | cut3r_s2/mono_depth.unidepth_v2 | 1153 | 47 [40, 54] | 2.23 [1.67, 2.78] | +3 [-1, +6] | -0.25 [-0.58, +0.04] |
| pedestrian / moving | cut3r_s4/mono_depth.unidepth_v2 | 1153 | 47 [41, 54] | 2.13 [1.68, 2.81] | +3 [-0, +6] | -0.34 [-0.62, -0.03] |
| pedestrian / moving | cut3r_shuf/mono_depth.unidepth_v2 | 1153 | 45 [39, 53] | 2.30 [1.79, 2.80] | +1 [-2, +5] | -0.17 [-0.55, +0.11] |
| pedestrian / static | cut3r_n1/mono_depth.unidepth_v2 | 679 | 51 [43, 58] | 1.89 [1.59, 2.48] |  |  |
| pedestrian / static | cut3r_n2/mono_depth.unidepth_v2 | 679 | 49 [39, 58] | 2.03 [1.59, 2.64] | -2 [-6, +3] | +0.13 [-0.10, +0.38] |
| pedestrian / static | cut3r_n4/mono_depth.unidepth_v2 | 679 | 49 [40, 57] | 2.05 [1.61, 2.60] | -2 [-7, +2] | +0.16 [-0.11, +0.40] |
| pedestrian / static | cut3r_n8/mono_depth.unidepth_v2 | 679 | 49 [41, 57] | 2.02 [1.57, 2.55] | -2 [-7, +3] | +0.12 [-0.27, +0.44] |
| pedestrian / static | cut3r_s2/mono_depth.unidepth_v2 | 679 | 50 [41, 59] | 1.98 [1.54, 2.56] | -1 [-6, +5] | +0.08 [-0.26, +0.36] |
| pedestrian / static | cut3r_s4/mono_depth.unidepth_v2 | 679 | 51 [41, 59] | 1.95 [1.57, 2.60] | -1 [-6, +5] | +0.06 [-0.23, +0.40] |
| pedestrian / static | cut3r_shuf/mono_depth.unidepth_v2 | 679 | 50 [41, 57] | 2.01 [1.58, 2.65] | -1 [-6, +3] | +0.12 [-0.21, +0.43] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 542 | 75 [66, 82] | 1.09 [0.87, 1.39] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 542 | 77 [67, 85] | 1.09 [0.89, 1.43] | +2 [-2, +5] | -0.00 [-0.08, +0.08] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 542 | 79 [70, 86] | 1.06 [0.88, 1.35] | +3 [-1, +7] | -0.02 [-0.12, +0.07] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 542 | 78 [69, 85] | 0.99 [0.83, 1.33] | +3 [-1, +7] | -0.09 [-0.18, +0.02] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 542 | 79 [70, 85] | 0.98 [0.80, 1.29] | +4 [-1, +7] | -0.11 [-0.21, -0.01] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 542 | 78 [69, 85] | 0.98 [0.84, 1.36] | +3 [-2, +6] | -0.11 [-0.20, +0.03] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 542 | 79 [70, 85] | 1.02 [0.84, 1.25] | +3 [-0, +7] | -0.07 [-0.21, +0.02] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 1291 | 34 [29, 40] | 3.17 [2.66, 3.98] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 1291 | 33 [28, 38] | 3.21 [2.76, 3.75] | -2 [-5, +2] | +0.04 [-0.31, +0.26] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 1291 | 34 [29, 38] | 3.18 [2.75, 3.63] | -1 [-4, +3] | +0.00 [-0.52, +0.35] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 1291 | 33 [30, 38] | 3.15 [2.74, 3.59] | -1 [-5, +3] | -0.02 [-0.55, +0.33] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 1291 | 35 [31, 39] | 2.97 [2.70, 3.52] | +1 [-4, +5] | -0.20 [-0.70, +0.22] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 1291 | 36 [32, 40] | 3.07 [2.73, 3.46] | +2 [-2, +6] | -0.11 [-0.60, +0.27] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 1291 | 33 [29, 38] | 3.11 [2.78, 3.61] | -1 [-5, +3] | -0.06 [-0.57, +0.31] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 257 | 57 [34, 75] | 1.48 [0.84, 3.87] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 257 | 55 [32, 76] | 1.70 [0.93, 3.18] | -2 [-12, +6] | +0.22 [-0.47, +0.52] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 257 | 56 [33, 77] | 1.70 [0.89, 3.31] | -1 [-10, +8] | +0.22 [-0.52, +0.50] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 257 | 55 [32, 77] | 1.58 [0.84, 3.95] | -2 [-13, +6] | +0.10 [-0.45, +0.74] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 257 | 56 [32, 77] | 1.58 [0.87, 3.31] | -2 [-10, +6] | +0.10 [-0.46, +0.64] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 257 | 55 [31, 76] | 1.71 [0.89, 4.05] | -2 [-11, +6] | +0.23 [-0.37, +0.70] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 257 | 57 [34, 78] | 1.59 [0.84, 3.84] | -0 [-10, +9] | +0.11 [-0.58, +0.65] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 613 | 51 [42, 61] | 1.94 [1.44, 2.67] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 613 | 50 [40, 61] | 2.02 [1.43, 2.72] | -1 [-3, +1] | +0.08 [-0.14, +0.25] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 613 | 49 [39, 60] | 2.08 [1.41, 2.82] | -2 [-5, +2] | +0.14 [-0.14, +0.39] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 613 | 50 [40, 61] | 1.98 [1.46, 2.65] | -1 [-5, +4] | +0.04 [-0.27, +0.27] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 613 | 52 [42, 62] | 1.89 [1.39, 2.61] | +1 [-4, +5] | -0.05 [-0.40, +0.22] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 613 | 51 [41, 61] | 1.94 [1.46, 2.66] | -0 [-4, +4] | -0.00 [-0.28, +0.28] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 2.00 [1.42, 2.58] | -1 [-4, +3] | +0.06 [-0.25, +0.24] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 963 | 41 [34, 47] | 2.63 [2.11, 3.45] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 963 | 41 [34, 47] | 2.71 [2.17, 3.29] | +0 [-3, +4] | +0.07 [-0.23, +0.31] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 963 | 43 [37, 49] | 2.52 [2.13, 2.99] | +2 [-1, +6] | -0.11 [-0.52, +0.20] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 963 | 42 [37, 47] | 2.47 [2.15, 2.87] | +1 [-2, +5] | -0.16 [-0.67, +0.18] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 963 | 43 [38, 48] | 2.41 [2.10, 2.89] | +2 [-2, +7] | -0.23 [-0.68, +0.18] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 963 | 45 [40, 50] | 2.33 [2.01, 2.85] | +4 [-1, +10] | -0.30 [-0.83, +0.15] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 963 | 42 [37, 47] | 2.58 [2.21, 2.92] | +1 [-3, +5] | -0.05 [-0.60, +0.25] |
