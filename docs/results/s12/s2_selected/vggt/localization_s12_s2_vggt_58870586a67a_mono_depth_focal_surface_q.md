Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`surface_q`, rows `s12_s2_vggt_58870586a67a_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth_focal | 5207 | 30 [27, 34] | 3.92 [3.50, 4.28] |  |  |
| car / all | vggt_n2/mono_depth_focal | 5207 | 30 [27, 34] | 3.97 [3.54, 4.37] | -0 [-1, +1] | +0.04 [-0.04, +0.14] |
| car / all | vggt_n4/mono_depth_focal | 5207 | 31 [28, 35] | 3.72 [3.38, 4.07] | +1 [-0, +2] | -0.20 [-0.31, -0.06] |
| car / all | vggt_n8/mono_depth_focal | 5207 | 33 [30, 37] | 3.51 [3.19, 3.85] | +3 [+1, +4] | -0.42 [-0.58, -0.22] |
| car / all | vggt_s2/mono_depth_focal | 5207 | 35 [31, 38] | 3.32 [3.00, 3.65] | +5 [+3, +7] | -0.61 [-0.82, -0.37] |
| car / all | vggt_s4/mono_depth_focal | 5207 | 37 [33, 40] | 3.15 [2.79, 3.47] | +6 [+4, +9] | -0.77 [-1.05, -0.50] |
| car / all | vggt_shuf/mono_depth_focal | 5207 | 33 [30, 37] | 3.50 [3.20, 3.86] | +3 [+1, +4] | -0.42 [-0.58, -0.22] |
| car / moving | vggt_n1/mono_depth_focal | 2032 | 34 [30, 37] | 3.68 [3.29, 4.13] |  |  |
| car / moving | vggt_n2/mono_depth_focal | 2032 | 32 [28, 36] | 3.83 [3.35, 4.35] | -2 [-3, -0] | +0.15 [-0.03, +0.30] |
| car / moving | vggt_n4/mono_depth_focal | 2032 | 32 [28, 36] | 3.78 [3.40, 4.22] | -2 [-4, +0] | +0.09 [-0.08, +0.30] |
| car / moving | vggt_n8/mono_depth_focal | 2032 | 32 [28, 36] | 3.80 [3.34, 4.27] | -2 [-4, +1] | +0.12 [-0.14, +0.39] |
| car / moving | vggt_s2/mono_depth_focal | 2032 | 32 [28, 36] | 3.77 [3.29, 4.36] | -1 [-4, +1] | +0.09 [-0.22, +0.41] |
| car / moving | vggt_s4/mono_depth_focal | 2032 | 33 [28, 37] | 3.71 [3.23, 4.35] | -1 [-4, +2] | +0.03 [-0.31, +0.50] |
| car / moving | vggt_shuf/mono_depth_focal | 2032 | 32 [28, 36] | 3.83 [3.33, 4.31] | -2 [-4, +1] | +0.15 [-0.14, +0.40] |
| car / static | vggt_n1/mono_depth_focal | 3162 | 28 [23, 34] | 4.03 [3.48, 4.61] |  |  |
| car / static | vggt_n2/mono_depth_focal | 3162 | 29 [24, 35] | 4.03 [3.48, 4.55] | +1 [-0, +2] | +0.00 [-0.13, +0.09] |
| car / static | vggt_n4/mono_depth_focal | 3162 | 31 [26, 36] | 3.66 [3.19, 4.19] | +3 [+1, +4] | -0.37 [-0.55, -0.20] |
| car / static | vggt_n8/mono_depth_focal | 3162 | 34 [29, 39] | 3.34 [2.92, 3.77] | +6 [+4, +8] | -0.69 [-0.97, -0.43] |
| car / static | vggt_s2/mono_depth_focal | 3162 | 37 [32, 42] | 3.10 [2.68, 3.52] | +8 [+5, +12] | -0.93 [-1.30, -0.62] |
| car / static | vggt_s4/mono_depth_focal | 3162 | 39 [34, 44] | 2.82 [2.40, 3.24] | +11 [+7, +15] | -1.21 [-1.63, -0.84] |
| car / static | vggt_shuf/mono_depth_focal | 3162 | 34 [29, 39] | 3.34 [2.93, 3.77] | +6 [+4, +8] | -0.69 [-0.97, -0.43] |
| car / range 0–20 m | vggt_n1/mono_depth_focal | 1133 | 74 [69, 79] | 1.32 [1.14, 1.51] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth_focal | 1133 | 74 [68, 79] | 1.36 [1.16, 1.54] | -1 [-2, +0] | +0.04 [-0.03, +0.08] |
| car / range 0–20 m | vggt_n4/mono_depth_focal | 1133 | 74 [68, 79] | 1.34 [1.17, 1.52] | -0 [-2, +2] | +0.02 [-0.06, +0.09] |
| car / range 0–20 m | vggt_n8/mono_depth_focal | 1133 | 75 [69, 80] | 1.35 [1.18, 1.50] | +1 [-2, +3] | +0.03 [-0.09, +0.11] |
| car / range 0–20 m | vggt_s2/mono_depth_focal | 1133 | 75 [68, 80] | 1.35 [1.18, 1.48] | +0 [-2, +3] | +0.04 [-0.08, +0.12] |
| car / range 0–20 m | vggt_s4/mono_depth_focal | 1133 | 74 [68, 79] | 1.37 [1.16, 1.49] | -0 [-4, +3] | +0.05 [-0.12, +0.13] |
| car / range 0–20 m | vggt_shuf/mono_depth_focal | 1133 | 75 [69, 80] | 1.34 [1.18, 1.50] | +1 [-2, +3] | +0.03 [-0.08, +0.11] |
| car / range 20–50 m | vggt_n1/mono_depth_focal | 4074 | 18 [15, 21] | 4.97 [4.63, 5.30] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth_focal | 4074 | 18 [15, 21] | 5.02 [4.61, 5.37] | +0 [-1, +1] | +0.06 [-0.07, +0.14] |
| car / range 20–50 m | vggt_n4/mono_depth_focal | 4074 | 19 [17, 22] | 4.72 [4.35, 5.08] | +1 [-0, +3] | -0.24 [-0.42, -0.11] |
| car / range 20–50 m | vggt_n8/mono_depth_focal | 4074 | 21 [19, 25] | 4.36 [4.01, 4.82] | +3 [+2, +5] | -0.60 [-0.81, -0.35] |
| car / range 20–50 m | vggt_s2/mono_depth_focal | 4074 | 24 [21, 27] | 4.21 [3.78, 4.71] | +6 [+3, +8] | -0.76 [-1.08, -0.43] |
| car / range 20–50 m | vggt_s4/mono_depth_focal | 4074 | 26 [23, 30] | 3.93 [3.54, 4.53] | +8 [+5, +11] | -1.03 [-1.34, -0.60] |
| car / range 20–50 m | vggt_shuf/mono_depth_focal | 4074 | 21 [19, 25] | 4.36 [4.00, 4.83] | +3 [+2, +5] | -0.61 [-0.82, -0.35] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 894 | 38 [28, 48] | 3.38 [2.29, 4.56] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 894 | 38 [28, 48] | 3.50 [2.33, 4.60] | +0 [-1, +2] | +0.12 [-0.13, +0.29] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 894 | 39 [29, 49] | 3.47 [2.13, 4.57] | +1 [-0, +3] | +0.09 [-0.24, +0.20] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 894 | 39 [29, 48] | 3.32 [2.07, 4.53] | +1 [-0, +3] | -0.06 [-0.42, +0.09] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 894 | 39 [30, 49] | 3.26 [2.11, 4.63] | +1 [+0, +3] | -0.12 [-0.44, +0.11] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 894 | 39 [29, 48] | 3.27 [2.16, 4.85] | +1 [-1, +3] | -0.11 [-0.43, +0.29] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 894 | 39 [30, 49] | 3.32 [2.07, 4.51] | +1 [+0, +3] | -0.06 [-0.42, +0.11] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 1209 | 31 [26, 36] | 3.95 [3.30, 4.62] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 1209 | 31 [26, 36] | 4.04 [3.26, 4.70] | +0 [-2, +2] | +0.09 [-0.20, +0.32] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 1209 | 31 [26, 36] | 3.83 [3.14, 4.50] | +0 [-2, +2] | -0.12 [-0.33, +0.09] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 1209 | 32 [26, 37] | 3.73 [3.20, 4.18] | +1 [-2, +4] | -0.21 [-0.55, +0.07] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 1209 | 32 [27, 37] | 3.57 [3.13, 4.15] | +1 [-2, +4] | -0.38 [-0.70, -0.03] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 1209 | 34 [29, 39] | 3.47 [2.96, 3.95] | +4 [+0, +7] | -0.47 [-0.87, -0.14] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 1209 | 32 [26, 37] | 3.72 [3.20, 4.19] | +1 [-2, +4] | -0.23 [-0.56, +0.07] |
| car / ego 5 m/s and more | vggt_n1/mono_depth_focal | 3104 | 28 [24, 32] | 4.02 [3.58, 4.47] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth_focal | 3104 | 28 [24, 32] | 4.07 [3.63, 4.50] | -0 [-1, +1] | +0.05 [-0.07, +0.14] |
| car / ego 5 m/s and more | vggt_n4/mono_depth_focal | 3104 | 29 [25, 34] | 3.77 [3.35, 4.15] | +1 [-0, +3] | -0.25 [-0.41, -0.10] |
| car / ego 5 m/s and more | vggt_n8/mono_depth_focal | 3104 | 32 [28, 36] | 3.49 [3.10, 3.92] | +4 [+2, +6] | -0.53 [-0.76, -0.30] |
| car / ego 5 m/s and more | vggt_s2/mono_depth_focal | 3104 | 35 [30, 39] | 3.24 [2.83, 3.68] | +7 [+4, +10] | -0.78 [-1.08, -0.48] |
| car / ego 5 m/s and more | vggt_s4/mono_depth_focal | 3104 | 37 [32, 42] | 3.01 [2.59, 3.42] | +9 [+5, +13] | -1.01 [-1.39, -0.66] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 3104 | 32 [28, 36] | 3.48 [3.08, 3.92] | +4 [+2, +6] | -0.54 [-0.75, -0.30] |
| pedestrian / all | vggt_n1/mono_depth_focal | 1833 | 41 [35, 47] | 2.67 [2.21, 3.05] |  |  |
| pedestrian / all | vggt_n2/mono_depth_focal | 1833 | 40 [35, 46] | 2.64 [2.23, 3.03] | -0 [-2, +1] | -0.02 [-0.12, +0.09] |
| pedestrian / all | vggt_n4/mono_depth_focal | 1833 | 43 [37, 48] | 2.43 [2.09, 2.88] | +2 [+0, +3] | -0.24 [-0.37, -0.08] |
| pedestrian / all | vggt_n8/mono_depth_focal | 1833 | 44 [37, 50] | 2.37 [2.05, 2.86] | +3 [+0, +5] | -0.29 [-0.42, -0.08] |
| pedestrian / all | vggt_s2/mono_depth_focal | 1833 | 45 [39, 50] | 2.29 [1.98, 2.75] | +4 [+1, +6] | -0.38 [-0.50, -0.16] |
| pedestrian / all | vggt_s4/mono_depth_focal | 1833 | 46 [40, 51] | 2.23 [1.93, 2.60] | +5 [+2, +8] | -0.43 [-0.59, -0.21] |
| pedestrian / all | vggt_shuf/mono_depth_focal | 1833 | 44 [38, 50] | 2.38 [2.03, 2.86] | +3 [+1, +5] | -0.29 [-0.42, -0.08] |
| pedestrian / moving | vggt_n1/mono_depth_focal | 1153 | 39 [31, 46] | 2.87 [2.24, 3.59] |  |  |
| pedestrian / moving | vggt_n2/mono_depth_focal | 1153 | 38 [32, 45] | 2.89 [2.28, 3.49] | -0 [-2, +2] | +0.02 [-0.20, +0.17] |
| pedestrian / moving | vggt_n4/mono_depth_focal | 1153 | 41 [34, 48] | 2.56 [2.10, 3.27] | +2 [+0, +5] | -0.30 [-0.53, -0.06] |
| pedestrian / moving | vggt_n8/mono_depth_focal | 1153 | 41 [34, 49] | 2.62 [2.06, 3.20] | +3 [-0, +6] | -0.24 [-0.55, +0.01] |
| pedestrian / moving | vggt_s2/mono_depth_focal | 1153 | 43 [36, 50] | 2.51 [2.01, 3.14] | +4 [+1, +7] | -0.36 [-0.67, -0.12] |
| pedestrian / moving | vggt_s4/mono_depth_focal | 1153 | 44 [37, 50] | 2.39 [1.99, 3.00] | +5 [+2, +9] | -0.47 [-0.83, -0.15] |
| pedestrian / moving | vggt_shuf/mono_depth_focal | 1153 | 41 [34, 49] | 2.62 [2.05, 3.20] | +3 [+0, +6] | -0.24 [-0.55, +0.03] |
| pedestrian / static | vggt_n1/mono_depth_focal | 679 | 45 [38, 51] | 2.38 [1.90, 2.77] |  |  |
| pedestrian / static | vggt_n2/mono_depth_focal | 679 | 44 [36, 50] | 2.32 [1.99, 2.72] | -1 [-3, +1] | -0.05 [-0.23, +0.13] |
| pedestrian / static | vggt_n4/mono_depth_focal | 679 | 46 [38, 52] | 2.23 [1.80, 2.53] | +1 [-2, +4] | -0.15 [-0.38, +0.10] |
| pedestrian / static | vggt_n8/mono_depth_focal | 679 | 48 [40, 55] | 2.15 [1.65, 2.52] | +3 [-1, +6] | -0.22 [-0.46, +0.00] |
| pedestrian / static | vggt_s2/mono_depth_focal | 679 | 47 [40, 54] | 2.16 [1.69, 2.47] | +3 [-1, +6] | -0.22 [-0.47, -0.00] |
| pedestrian / static | vggt_s4/mono_depth_focal | 679 | 49 [42, 56] | 2.02 [1.70, 2.36] | +5 [+1, +8] | -0.36 [-0.55, -0.10] |
| pedestrian / static | vggt_shuf/mono_depth_focal | 679 | 48 [40, 55] | 2.15 [1.64, 2.53] | +3 [-1, +6] | -0.23 [-0.47, -0.00] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth_focal | 542 | 75 [69, 80] | 1.15 [1.04, 1.37] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth_focal | 542 | 76 [69, 81] | 1.11 [0.98, 1.25] | +0 [-2, +3] | -0.05 [-0.18, +0.03] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth_focal | 542 | 77 [72, 82] | 1.08 [0.88, 1.32] | +1 [-1, +4] | -0.07 [-0.21, +0.05] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth_focal | 542 | 77 [70, 83] | 1.02 [0.86, 1.21] | +2 [-2, +5] | -0.13 [-0.29, -0.01] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth_focal | 542 | 77 [70, 82] | 1.00 [0.78, 1.20] | +1 [-2, +4] | -0.16 [-0.30, +0.01] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth_focal | 542 | 76 [71, 81] | 1.03 [0.85, 1.23] | +1 [-2, +5] | -0.13 [-0.27, +0.00] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth_focal | 542 | 77 [71, 83] | 1.01 [0.86, 1.22] | +2 [-2, +5] | -0.14 [-0.30, -0.01] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth_focal | 1291 | 26 [21, 31] | 3.82 [3.37, 4.29] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth_focal | 1291 | 26 [21, 30] | 3.80 [3.27, 4.28] | -1 [-2, +1] | -0.02 [-0.18, +0.13] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth_focal | 1291 | 28 [24, 33] | 3.58 [3.12, 4.15] | +2 [-0, +4] | -0.23 [-0.41, +0.07] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth_focal | 1291 | 30 [24, 36] | 3.56 [3.07, 4.03] | +3 [+0, +6] | -0.26 [-0.52, +0.03] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth_focal | 1291 | 31 [26, 37] | 3.37 [3.00, 3.83] | +5 [+2, +8] | -0.45 [-0.68, -0.21] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth_focal | 1291 | 33 [28, 38] | 3.15 [2.75, 3.63] | +7 [+3, +10] | -0.67 [-0.90, -0.34] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth_focal | 1291 | 30 [24, 36] | 3.59 [3.06, 4.06] | +3 [+0, +6] | -0.23 [-0.53, +0.05] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 257 | 46 [27, 64] | 2.10 [1.40, 2.96] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 257 | 49 [30, 66] | 2.06 [1.35, 2.69] | +2 [-0, +5] | -0.04 [-0.35, +0.00] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 257 | 49 [30, 65] | 2.03 [1.25, 2.58] | +2 [-1, +5] | -0.07 [-0.46, -0.00] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 257 | 51 [32, 68] | 1.98 [1.21, 2.54] | +4 [+1, +8] | -0.12 [-0.48, -0.02] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 257 | 51 [33, 68] | 1.94 [1.19, 2.57] | +5 [+2, +8] | -0.16 [-0.48, -0.05] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 257 | 49 [32, 67] | 2.02 [1.35, 2.64] | +3 [+0, +8] | -0.08 [-0.47, +0.07] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 257 | 51 [32, 68] | 1.97 [1.21, 2.55] | +4 [+1, +8] | -0.13 [-0.50, -0.03] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 613 | 51 [41, 61] | 1.93 [1.43, 2.66] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 613 | 50 [40, 59] | 1.99 [1.47, 2.64] | -1 [-3, +1] | +0.06 [-0.12, +0.18] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 613 | 52 [42, 61] | 1.85 [1.33, 2.50] | +0 [-2, +3] | -0.08 [-0.27, +0.10] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 613 | 54 [43, 63] | 1.76 [1.35, 2.47] | +2 [-2, +7] | -0.16 [-0.41, +0.10] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 613 | 55 [45, 63] | 1.77 [1.28, 2.42] | +3 [-2, +8] | -0.16 [-0.51, +0.13] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 613 | 54 [45, 63] | 1.76 [1.33, 2.29] | +3 [-3, +9] | -0.17 [-0.61, +0.19] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 613 | 54 [43, 63] | 1.76 [1.33, 2.45] | +2 [-2, +7] | -0.16 [-0.42, +0.09] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth_focal | 963 | 33 [28, 37] | 3.28 [2.87, 3.75] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth_focal | 963 | 32 [27, 37] | 3.26 [2.94, 3.77] | -1 [-3, +1] | -0.02 [-0.17, +0.17] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth_focal | 963 | 35 [30, 40] | 3.09 [2.68, 3.55] | +2 [+0, +5] | -0.19 [-0.42, +0.06] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth_focal | 963 | 35 [31, 40] | 3.01 [2.70, 3.59] | +3 [-0, +6] | -0.27 [-0.53, +0.04] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth_focal | 963 | 36 [32, 41] | 2.98 [2.60, 3.30] | +4 [+1, +7] | -0.30 [-0.60, -0.04] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth_focal | 963 | 40 [35, 44] | 2.78 [2.48, 3.16] | +7 [+3, +10] | -0.50 [-0.83, -0.16] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 963 | 36 [31, 40] | 3.02 [2.71, 3.61] | +3 [+0, +6] | -0.26 [-0.51, +0.03] |
