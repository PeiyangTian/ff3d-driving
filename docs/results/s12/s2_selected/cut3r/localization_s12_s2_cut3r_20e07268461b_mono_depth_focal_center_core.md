Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_core`, rows `s12_s2_cut3r_20e07268461b_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth_focal | 5207 | 41 [37, 44] | 2.67 [2.37, 3.00] |  |  |
| car / all | cut3r_n2/mono_depth_focal | 5207 | 39 [36, 42] | 2.87 [2.60, 3.14] | -2 [-3, -0] | +0.20 [+0.08, +0.30] |
| car / all | cut3r_n4/mono_depth_focal | 5207 | 38 [34, 41] | 3.01 [2.72, 3.28] | -3 [-5, -2] | +0.34 [+0.16, +0.48] |
| car / all | cut3r_n8/mono_depth_focal | 5207 | 38 [35, 41] | 3.03 [2.74, 3.31] | -3 [-5, -1] | +0.36 [+0.17, +0.55] |
| car / all | cut3r_s2/mono_depth_focal | 5207 | 38 [35, 42] | 2.99 [2.69, 3.31] | -2 [-4, -0] | +0.33 [+0.13, +0.53] |
| car / all | cut3r_s4/mono_depth_focal | 5207 | 39 [36, 42] | 2.91 [2.62, 3.21] | -2 [-4, +0] | +0.24 [+0.04, +0.43] |
| car / all | cut3r_shuf/mono_depth_focal | 5207 | 39 [36, 42] | 2.91 [2.63, 3.19] | -2 [-3, +0] | +0.24 [+0.07, +0.40] |
| car / moving | cut3r_n1/mono_depth_focal | 2032 | 41 [37, 45] | 2.55 [2.23, 2.90] |  |  |
| car / moving | cut3r_n2/mono_depth_focal | 2032 | 39 [36, 43] | 2.70 [2.45, 3.05] | -2 [-4, +0] | +0.15 [-0.02, +0.34] |
| car / moving | cut3r_n4/mono_depth_focal | 2032 | 38 [35, 42] | 2.89 [2.55, 3.20] | -3 [-6, -0] | +0.34 [+0.07, +0.57] |
| car / moving | cut3r_n8/mono_depth_focal | 2032 | 39 [35, 43] | 2.88 [2.53, 3.26] | -3 [-6, +0] | +0.33 [+0.03, +0.66] |
| car / moving | cut3r_s2/mono_depth_focal | 2032 | 40 [36, 43] | 2.86 [2.48, 3.23] | -2 [-5, +1] | +0.31 [+0.01, +0.63] |
| car / moving | cut3r_s4/mono_depth_focal | 2032 | 41 [37, 44] | 2.78 [2.39, 3.10] | -1 [-4, +3] | +0.23 [-0.09, +0.52] |
| car / moving | cut3r_shuf/mono_depth_focal | 2032 | 41 [37, 44] | 2.76 [2.42, 3.09] | -1 [-4, +2] | +0.21 [-0.05, +0.48] |
| car / static | cut3r_n1/mono_depth_focal | 3162 | 41 [36, 45] | 2.74 [2.36, 3.23] |  |  |
| car / static | cut3r_n2/mono_depth_focal | 3162 | 39 [35, 43] | 2.97 [2.59, 3.42] | -2 [-3, -0] | +0.23 [+0.06, +0.34] |
| car / static | cut3r_n4/mono_depth_focal | 3162 | 37 [33, 42] | 3.08 [2.70, 3.47] | -3 [-5, -2] | +0.34 [+0.14, +0.48] |
| car / static | cut3r_n8/mono_depth_focal | 3162 | 37 [33, 41] | 3.09 [2.77, 3.48] | -4 [-6, -2] | +0.35 [+0.11, +0.55] |
| car / static | cut3r_s2/mono_depth_focal | 3162 | 38 [34, 42] | 3.09 [2.65, 3.50] | -3 [-5, -1] | +0.35 [+0.09, +0.53] |
| car / static | cut3r_s4/mono_depth_focal | 3162 | 38 [34, 43] | 2.99 [2.61, 3.40] | -2 [-4, -0] | +0.25 [-0.00, +0.46] |
| car / static | cut3r_shuf/mono_depth_focal | 3162 | 38 [34, 43] | 3.00 [2.61, 3.42] | -2 [-4, -0] | +0.26 [+0.06, +0.40] |
| car / range 0–20 m | cut3r_n1/mono_depth_focal | 1133 | 65 [56, 74] | 1.34 [1.06, 1.73] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth_focal | 1133 | 64 [55, 73] | 1.39 [1.12, 1.77] | -1 [-2, +1] | +0.05 [-0.03, +0.12] |
| car / range 0–20 m | cut3r_n4/mono_depth_focal | 1133 | 64 [55, 74] | 1.39 [1.09, 1.73] | -1 [-2, +1] | +0.05 [-0.04, +0.12] |
| car / range 0–20 m | cut3r_n8/mono_depth_focal | 1133 | 66 [57, 75] | 1.38 [1.09, 1.69] | +1 [-1, +3] | +0.04 [-0.08, +0.12] |
| car / range 0–20 m | cut3r_s2/mono_depth_focal | 1133 | 67 [58, 76] | 1.35 [1.06, 1.70] | +2 [-0, +5] | +0.01 [-0.12, +0.10] |
| car / range 0–20 m | cut3r_s4/mono_depth_focal | 1133 | 68 [59, 76] | 1.38 [1.09, 1.62] | +3 [-0, +6] | +0.04 [-0.13, +0.12] |
| car / range 0–20 m | cut3r_shuf/mono_depth_focal | 1133 | 67 [59, 76] | 1.33 [1.06, 1.68] | +2 [+0, +5] | -0.01 [-0.13, +0.07] |
| car / range 20–50 m | cut3r_n1/mono_depth_focal | 4074 | 34 [31, 37] | 3.35 [2.99, 3.72] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth_focal | 4074 | 32 [29, 35] | 3.59 [3.24, 3.94] | -2 [-4, -0] | +0.25 [+0.08, +0.41] |
| car / range 20–50 m | cut3r_n4/mono_depth_focal | 4074 | 30 [27, 33] | 3.79 [3.39, 4.14] | -4 [-6, -2] | +0.44 [+0.22, +0.65] |
| car / range 20–50 m | cut3r_n8/mono_depth_focal | 4074 | 30 [27, 32] | 3.84 [3.50, 4.24] | -4 [-7, -2] | +0.50 [+0.25, +0.76] |
| car / range 20–50 m | cut3r_s2/mono_depth_focal | 4074 | 30 [28, 33] | 3.88 [3.54, 4.25] | -4 [-6, -1] | +0.54 [+0.27, +0.80] |
| car / range 20–50 m | cut3r_s4/mono_depth_focal | 4074 | 31 [28, 34] | 3.80 [3.42, 4.15] | -3 [-5, -1] | +0.46 [+0.19, +0.70] |
| car / range 20–50 m | cut3r_shuf/mono_depth_focal | 4074 | 31 [29, 34] | 3.73 [3.42, 4.08] | -3 [-5, -1] | +0.38 [+0.17, +0.61] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 894 | 44 [33, 55] | 2.67 [1.61, 4.15] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 894 | 41 [31, 51] | 2.97 [1.83, 4.19] | -3 [-6, +0] | +0.30 [-0.17, +0.59] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 894 | 40 [29, 51] | 3.10 [1.93, 4.24] | -4 [-7, -2] | +0.44 [-0.20, +0.72] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 894 | 39 [28, 51] | 3.08 [1.91, 4.25] | -4 [-8, -2] | +0.41 [-0.30, +0.71] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 894 | 40 [29, 52] | 2.99 [1.88, 4.37] | -4 [-7, -2] | +0.33 [-0.29, +0.71] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 894 | 40 [29, 52] | 3.14 [1.90, 4.29] | -4 [-7, -2] | +0.47 [-0.23, +0.74] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 894 | 40 [30, 51] | 3.02 [1.87, 4.21] | -4 [-6, -1] | +0.35 [-0.24, +0.66] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 1209 | 39 [33, 44] | 2.88 [2.39, 3.31] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 1209 | 38 [32, 44] | 2.98 [2.46, 3.61] | -0 [-3, +1] | +0.10 [-0.05, +0.36] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 1209 | 37 [31, 42] | 3.05 [2.54, 3.64] | -2 [-4, +1] | +0.16 [-0.04, +0.45] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 1209 | 37 [31, 42] | 3.11 [2.57, 3.66] | -2 [-4, +1] | +0.23 [+0.03, +0.53] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 1209 | 37 [32, 43] | 3.00 [2.53, 3.57] | -1 [-4, +1] | +0.12 [-0.07, +0.43] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 1209 | 37 [32, 43] | 2.96 [2.52, 3.54] | -1 [-4, +2] | +0.08 [-0.15, +0.42] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 1209 | 38 [33, 44] | 3.04 [2.50, 3.69] | -0 [-2, +2] | +0.16 [-0.02, +0.50] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 3104 | 41 [37, 45] | 2.61 [2.32, 2.93] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 3104 | 39 [35, 42] | 2.79 [2.53, 3.10] | -2 [-4, -0] | +0.19 [+0.05, +0.33] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 3104 | 37 [34, 41] | 2.97 [2.70, 3.24] | -4 [-6, -2] | +0.36 [+0.14, +0.54] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 3104 | 37 [34, 40] | 2.98 [2.70, 3.28] | -3 [-6, -1] | +0.37 [+0.14, +0.63] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 3104 | 38 [35, 42] | 2.98 [2.66, 3.32] | -2 [-5, +1] | +0.38 [+0.11, +0.67] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 3104 | 39 [36, 43] | 2.84 [2.51, 3.13] | -1 [-4, +2] | +0.23 [-0.05, +0.47] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 3104 | 39 [36, 42] | 2.83 [2.55, 3.09] | -2 [-4, +1] | +0.23 [+0.01, +0.42] |
| pedestrian / all | cut3r_n1/mono_depth_focal | 1833 | 41 [35, 47] | 2.77 [2.18, 3.65] |  |  |
| pedestrian / all | cut3r_n2/mono_depth_focal | 1833 | 42 [36, 49] | 2.71 [2.12, 3.43] | +1 [-1, +3] | -0.05 [-0.29, +0.14] |
| pedestrian / all | cut3r_n4/mono_depth_focal | 1833 | 43 [37, 49] | 2.57 [2.07, 3.38] | +2 [-0, +3] | -0.20 [-0.43, +0.05] |
| pedestrian / all | cut3r_n8/mono_depth_focal | 1833 | 44 [38, 50] | 2.52 [1.98, 3.26] | +3 [+0, +5] | -0.25 [-0.57, +0.00] |
| pedestrian / all | cut3r_s2/mono_depth_focal | 1833 | 43 [37, 50] | 2.56 [1.99, 3.30] | +2 [+0, +5] | -0.20 [-0.49, +0.05] |
| pedestrian / all | cut3r_s4/mono_depth_focal | 1833 | 42 [36, 49] | 2.65 [2.10, 3.33] | +1 [-1, +3] | -0.12 [-0.44, +0.11] |
| pedestrian / all | cut3r_shuf/mono_depth_focal | 1833 | 43 [37, 50] | 2.57 [2.02, 3.27] | +2 [-0, +4] | -0.20 [-0.50, +0.03] |
| pedestrian / moving | cut3r_n1/mono_depth_focal | 1153 | 40 [32, 48] | 2.82 [2.13, 4.03] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth_focal | 1153 | 41 [33, 49] | 2.85 [2.12, 3.80] | +1 [-2, +3] | +0.03 [-0.39, +0.26] |
| pedestrian / moving | cut3r_n4/mono_depth_focal | 1153 | 41 [35, 49] | 2.69 [2.08, 3.63] | +1 [-1, +4] | -0.13 [-0.57, +0.14] |
| pedestrian / moving | cut3r_n8/mono_depth_focal | 1153 | 43 [36, 51] | 2.60 [1.93, 3.49] | +3 [-0, +7] | -0.22 [-0.76, +0.05] |
| pedestrian / moving | cut3r_s2/mono_depth_focal | 1153 | 43 [35, 51] | 2.66 [1.96, 3.54] | +3 [-0, +6] | -0.16 [-0.65, +0.15] |
| pedestrian / moving | cut3r_s4/mono_depth_focal | 1153 | 41 [33, 49] | 2.73 [2.06, 3.55] | +1 [-1, +4] | -0.09 [-0.63, +0.17] |
| pedestrian / moving | cut3r_shuf/mono_depth_focal | 1153 | 43 [35, 51] | 2.67 [1.97, 3.57] | +3 [-0, +5] | -0.15 [-0.65, +0.13] |
| pedestrian / static | cut3r_n1/mono_depth_focal | 679 | 43 [34, 51] | 2.61 [1.99, 3.57] |  |  |
| pedestrian / static | cut3r_n2/mono_depth_focal | 679 | 45 [36, 53] | 2.46 [1.80, 3.42] | +2 [+0, +4] | -0.15 [-0.45, +0.09] |
| pedestrian / static | cut3r_n4/mono_depth_focal | 679 | 45 [36, 53] | 2.48 [1.71, 3.46] | +2 [-1, +4] | -0.13 [-0.51, +0.12] |
| pedestrian / static | cut3r_n8/mono_depth_focal | 679 | 45 [36, 53] | 2.42 [1.79, 3.22] | +2 [-1, +5] | -0.19 [-0.57, +0.06] |
| pedestrian / static | cut3r_s2/mono_depth_focal | 679 | 44 [36, 52] | 2.35 [1.82, 3.31] | +1 [-2, +4] | -0.25 [-0.62, +0.12] |
| pedestrian / static | cut3r_s4/mono_depth_focal | 679 | 44 [35, 52] | 2.50 [1.83, 3.42] | +1 [-3, +4] | -0.11 [-0.55, +0.18] |
| pedestrian / static | cut3r_shuf/mono_depth_focal | 679 | 44 [35, 51] | 2.39 [1.84, 3.29] | +1 [-2, +3] | -0.22 [-0.54, +0.07] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth_focal | 542 | 73 [63, 79] | 1.19 [0.97, 1.44] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth_focal | 542 | 72 [63, 79] | 1.22 [1.09, 1.49] | -0 [-4, +2] | +0.03 [-0.06, +0.12] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth_focal | 542 | 74 [65, 80] | 1.12 [1.00, 1.33] | +2 [-1, +4] | -0.07 [-0.17, +0.06] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth_focal | 542 | 78 [70, 84] | 1.14 [0.98, 1.34] | +5 [+2, +9] | -0.05 [-0.18, +0.04] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth_focal | 542 | 77 [69, 83] | 1.11 [0.99, 1.39] | +5 [+1, +8] | -0.08 [-0.16, +0.07] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth_focal | 542 | 75 [67, 81] | 1.09 [0.97, 1.35] | +3 [-1, +6] | -0.10 [-0.22, +0.04] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth_focal | 542 | 77 [68, 83] | 1.10 [0.96, 1.28] | +4 [+1, +8] | -0.09 [-0.22, +0.01] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth_focal | 1291 | 28 [23, 33] | 4.06 [3.35, 5.15] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth_focal | 1291 | 30 [24, 35] | 3.95 [3.28, 4.89] | +2 [-0, +4] | -0.11 [-0.43, +0.14] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth_focal | 1291 | 29 [25, 34] | 4.11 [3.32, 4.68] | +1 [-1, +4] | +0.04 [-0.53, +0.29] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth_focal | 1291 | 30 [25, 34] | 3.99 [3.26, 4.70] | +2 [-1, +4] | -0.07 [-0.62, +0.23] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth_focal | 1291 | 29 [24, 34] | 3.84 [3.34, 4.50] | +1 [-1, +4] | -0.22 [-0.81, +0.14] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth_focal | 1291 | 28 [24, 33] | 3.82 [3.27, 4.43] | +0 [-2, +3] | -0.25 [-0.88, +0.09] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth_focal | 1291 | 29 [24, 34] | 4.00 [3.33, 4.73] | +1 [-1, +4] | -0.06 [-0.59, +0.22] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 257 | 49 [21, 70] | 2.07 [1.16, 6.82] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 257 | 49 [19, 69] | 2.02 [1.16, 6.19] | -1 [-9, +4] | -0.05 [-0.81, +0.38] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 257 | 50 [20, 71] | 2.05 [1.10, 6.02] | +0 [-5, +4] | -0.01 [-0.89, +0.51] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 257 | 50 [20, 72] | 2.02 [1.09, 6.27] | +0 [-4, +4] | -0.05 [-1.03, +0.38] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 257 | 50 [22, 71] | 2.01 [1.09, 6.24] | +0 [-4, +5] | -0.05 [-1.05, +0.54] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 257 | 50 [21, 72] | 2.01 [1.15, 6.37] | +0 [-5, +5] | -0.05 [-1.00, +0.83] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 257 | 49 [20, 71] | 2.02 [1.10, 6.74] | +0 [-5, +4] | -0.04 [-0.98, +0.34] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 613 | 48 [38, 57] | 2.17 [1.56, 3.35] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 613 | 49 [38, 58] | 2.15 [1.63, 3.16] | +1 [-2, +3] | -0.02 [-0.29, +0.26] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 613 | 48 [37, 58] | 2.16 [1.51, 3.32] | +0 [-3, +3] | -0.01 [-0.25, +0.33] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 613 | 49 [38, 59] | 2.13 [1.52, 3.23] | +1 [-2, +4] | -0.03 [-0.32, +0.32] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 613 | 49 [38, 59] | 2.12 [1.50, 3.28] | +1 [-3, +5] | -0.05 [-0.34, +0.39] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 613 | 47 [37, 57] | 2.22 [1.60, 3.11] | -1 [-4, +3] | +0.05 [-0.27, +0.37] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 613 | 48 [38, 58] | 2.17 [1.53, 3.17] | +1 [-2, +3] | +0.00 [-0.28, +0.29] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 963 | 35 [29, 40] | 3.28 [2.73, 4.29] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 963 | 36 [31, 42] | 3.21 [2.64, 4.04] | +2 [-0, +4] | -0.07 [-0.42, +0.18] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 963 | 37 [32, 42] | 3.04 [2.51, 3.68] | +3 [-0, +5] | -0.24 [-0.74, +0.02] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 963 | 39 [33, 45] | 2.85 [2.37, 3.56] | +4 [+1, +8] | -0.43 [-0.87, -0.06] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 963 | 38 [32, 44] | 3.00 [2.41, 3.59] | +3 [-0, +7] | -0.28 [-0.82, +0.06] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 963 | 37 [31, 43] | 3.01 [2.49, 3.57] | +2 [-2, +7] | -0.27 [-0.84, +0.06] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 963 | 38 [32, 44] | 2.99 [2.42, 3.81] | +3 [-0, +7] | -0.29 [-0.69, +0.04] |
