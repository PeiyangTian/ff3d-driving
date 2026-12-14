Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_extent`, rows `s12_s2_cut3r_20e07268461b_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth_focal | 5207 | 40 [37, 43] | 2.79 [2.51, 3.13] |  |  |
| car / all | cut3r_n2/mono_depth_focal | 5207 | 38 [35, 40] | 3.06 [2.77, 3.35] | -3 [-4, -1] | +0.27 [+0.12, +0.38] |
| car / all | cut3r_n4/mono_depth_focal | 5207 | 37 [34, 40] | 3.18 [2.85, 3.54] | -3 [-5, -2] | +0.39 [+0.23, +0.55] |
| car / all | cut3r_n8/mono_depth_focal | 5207 | 37 [34, 40] | 3.25 [2.90, 3.62] | -4 [-5, -2] | +0.46 [+0.28, +0.64] |
| car / all | cut3r_s2/mono_depth_focal | 5207 | 37 [34, 40] | 3.23 [2.88, 3.61] | -3 [-5, -1] | +0.44 [+0.25, +0.63] |
| car / all | cut3r_s4/mono_depth_focal | 5207 | 37 [34, 41] | 3.15 [2.81, 3.52] | -3 [-4, -1] | +0.36 [+0.18, +0.53] |
| car / all | cut3r_shuf/mono_depth_focal | 5207 | 37 [34, 40] | 3.08 [2.76, 3.48] | -3 [-4, -1] | +0.29 [+0.14, +0.47] |
| car / moving | cut3r_n1/mono_depth_focal | 2032 | 42 [39, 46] | 2.54 [2.23, 2.85] |  |  |
| car / moving | cut3r_n2/mono_depth_focal | 2032 | 40 [36, 43] | 2.79 [2.46, 3.17] | -3 [-5, -1] | +0.25 [+0.05, +0.41] |
| car / moving | cut3r_n4/mono_depth_focal | 2032 | 39 [35, 43] | 2.90 [2.53, 3.28] | -3 [-5, -1] | +0.36 [+0.12, +0.57] |
| car / moving | cut3r_n8/mono_depth_focal | 2032 | 39 [35, 43] | 2.95 [2.57, 3.41] | -3 [-6, -1] | +0.41 [+0.12, +0.73] |
| car / moving | cut3r_s2/mono_depth_focal | 2032 | 39 [35, 43] | 3.00 [2.52, 3.48] | -3 [-6, -1] | +0.46 [+0.17, +0.78] |
| car / moving | cut3r_s4/mono_depth_focal | 2032 | 39 [35, 44] | 2.91 [2.46, 3.33] | -3 [-6, -0] | +0.37 [+0.09, +0.65] |
| car / moving | cut3r_shuf/mono_depth_focal | 2032 | 40 [36, 44] | 2.81 [2.41, 3.35] | -3 [-5, +0] | +0.27 [+0.02, +0.57] |
| car / static | cut3r_n1/mono_depth_focal | 3162 | 39 [35, 43] | 3.00 [2.57, 3.47] |  |  |
| car / static | cut3r_n2/mono_depth_focal | 3162 | 36 [32, 41] | 3.23 [2.83, 3.67] | -2 [-4, -1] | +0.23 [+0.09, +0.38] |
| car / static | cut3r_n4/mono_depth_focal | 3162 | 35 [31, 39] | 3.37 [2.91, 3.82] | -4 [-5, -2] | +0.37 [+0.22, +0.54] |
| car / static | cut3r_n8/mono_depth_focal | 3162 | 35 [31, 39] | 3.37 [2.97, 3.95] | -4 [-5, -2] | +0.37 [+0.21, +0.60] |
| car / static | cut3r_s2/mono_depth_focal | 3162 | 36 [32, 40] | 3.33 [2.88, 3.87] | -3 [-5, -1] | +0.33 [+0.13, +0.57] |
| car / static | cut3r_s4/mono_depth_focal | 3162 | 36 [32, 41] | 3.30 [2.81, 3.88] | -3 [-4, -1] | +0.29 [+0.08, +0.53] |
| car / static | cut3r_shuf/mono_depth_focal | 3162 | 36 [32, 40] | 3.24 [2.81, 3.72] | -3 [-5, -1] | +0.24 [+0.08, +0.41] |
| car / range 0–20 m | cut3r_n1/mono_depth_focal | 1133 | 75 [67, 82] | 1.00 [0.78, 1.31] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth_focal | 1133 | 73 [65, 80] | 1.03 [0.81, 1.35] | -2 [-4, -0] | +0.02 [-0.03, +0.09] |
| car / range 0–20 m | cut3r_n4/mono_depth_focal | 1133 | 73 [66, 80] | 1.00 [0.74, 1.32] | -2 [-4, +0] | -0.00 [-0.09, +0.06] |
| car / range 0–20 m | cut3r_n8/mono_depth_focal | 1133 | 74 [66, 81] | 0.96 [0.73, 1.24] | -1 [-4, +2] | -0.04 [-0.14, +0.03] |
| car / range 0–20 m | cut3r_s2/mono_depth_focal | 1133 | 76 [68, 83] | 0.94 [0.73, 1.22] | +1 [-2, +4] | -0.06 [-0.16, +0.01] |
| car / range 0–20 m | cut3r_s4/mono_depth_focal | 1133 | 75 [68, 83] | 0.96 [0.72, 1.22] | +1 [-3, +4] | -0.05 [-0.16, +0.03] |
| car / range 0–20 m | cut3r_shuf/mono_depth_focal | 1133 | 75 [68, 82] | 0.94 [0.72, 1.20] | +0 [-2, +3] | -0.06 [-0.17, +0.01] |
| car / range 20–50 m | cut3r_n1/mono_depth_focal | 4074 | 30 [28, 34] | 3.69 [3.38, 4.08] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth_focal | 4074 | 28 [25, 30] | 4.02 [3.68, 4.47] | -3 [-4, -1] | +0.32 [+0.18, +0.49] |
| car / range 20–50 m | cut3r_n4/mono_depth_focal | 4074 | 27 [24, 29] | 4.33 [3.94, 4.73] | -4 [-5, -2] | +0.64 [+0.45, +0.83] |
| car / range 20–50 m | cut3r_n8/mono_depth_focal | 4074 | 26 [24, 29] | 4.45 [4.08, 4.85] | -4 [-6, -3] | +0.75 [+0.52, +0.97] |
| car / range 20–50 m | cut3r_s2/mono_depth_focal | 4074 | 26 [23, 29] | 4.47 [4.08, 4.95] | -4 [-6, -3] | +0.78 [+0.55, +1.02] |
| car / range 20–50 m | cut3r_s4/mono_depth_focal | 4074 | 27 [24, 30] | 4.39 [3.99, 4.83] | -4 [-6, -2] | +0.69 [+0.47, +0.91] |
| car / range 20–50 m | cut3r_shuf/mono_depth_focal | 4074 | 27 [24, 30] | 4.24 [3.89, 4.66] | -4 [-6, -2] | +0.54 [+0.34, +0.74] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 894 | 42 [32, 52] | 2.87 [1.79, 4.04] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 894 | 40 [30, 49] | 3.11 [2.10, 3.90] | -2 [-5, +0] | +0.24 [-0.19, +0.47] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 894 | 39 [29, 48] | 3.00 [2.14, 4.10] | -3 [-6, -0] | +0.13 [-0.25, +0.47] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 894 | 38 [28, 47] | 3.01 [2.24, 4.12] | -3 [-7, -1] | +0.14 [-0.32, +0.54] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 894 | 39 [29, 49] | 3.02 [2.16, 4.02] | -3 [-6, +0] | +0.15 [-0.37, +0.45] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 894 | 38 [28, 48] | 3.12 [2.21, 4.01] | -4 [-8, -1] | +0.25 [-0.34, +0.51] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 894 | 38 [29, 48] | 2.96 [2.17, 3.97] | -3 [-7, -0] | +0.10 [-0.35, +0.45] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 1209 | 39 [33, 45] | 2.78 [2.35, 3.45] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 1209 | 37 [31, 43] | 3.00 [2.44, 3.71] | -1 [-3, +0] | +0.22 [+0.04, +0.41] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 1209 | 37 [31, 43] | 3.07 [2.52, 3.74] | -2 [-4, -0] | +0.29 [+0.12, +0.45] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 1209 | 37 [31, 43] | 3.11 [2.59, 3.76] | -2 [-4, +0] | +0.34 [+0.10, +0.53] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 1209 | 37 [31, 43] | 3.08 [2.48, 3.78] | -2 [-4, -0] | +0.30 [+0.09, +0.51] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 1209 | 37 [30, 43] | 3.01 [2.47, 3.79] | -2 [-5, -0] | +0.24 [-0.04, +0.48] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 1209 | 37 [31, 43] | 2.92 [2.52, 3.82] | -2 [-4, +0] | +0.14 [-0.01, +0.43] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 3104 | 40 [37, 44] | 2.79 [2.49, 3.10] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 3104 | 37 [34, 40] | 3.06 [2.75, 3.41] | -3 [-5, -2] | +0.27 [+0.07, +0.44] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 3104 | 36 [33, 39] | 3.33 [2.84, 3.69] | -4 [-6, -2] | +0.54 [+0.26, +0.72] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 3104 | 36 [33, 39] | 3.40 [2.96, 3.80] | -4 [-6, -2] | +0.61 [+0.35, +0.86] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 3104 | 37 [33, 40] | 3.41 [2.96, 3.84] | -4 [-6, -1] | +0.62 [+0.32, +0.90] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 3104 | 37 [34, 41] | 3.26 [2.83, 3.75] | -3 [-5, -0] | +0.47 [+0.20, +0.76] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 3104 | 37 [34, 40] | 3.18 [2.81, 3.60] | -3 [-5, -1] | +0.39 [+0.17, +0.65] |
| pedestrian / all | cut3r_n1/mono_depth_focal | 1833 | 42 [36, 49] | 2.64 [2.05, 3.41] |  |  |
| pedestrian / all | cut3r_n2/mono_depth_focal | 1833 | 43 [36, 50] | 2.62 [2.00, 3.37] | +0 [-1, +2] | -0.02 [-0.18, +0.17] |
| pedestrian / all | cut3r_n4/mono_depth_focal | 1833 | 43 [37, 50] | 2.56 [1.99, 3.21] | +1 [-1, +2] | -0.08 [-0.30, +0.11] |
| pedestrian / all | cut3r_n8/mono_depth_focal | 1833 | 43 [37, 50] | 2.60 [2.04, 3.25] | +1 [-2, +3] | -0.04 [-0.28, +0.17] |
| pedestrian / all | cut3r_s2/mono_depth_focal | 1833 | 44 [37, 51] | 2.50 [1.93, 3.21] | +1 [-1, +3] | -0.14 [-0.37, +0.14] |
| pedestrian / all | cut3r_s4/mono_depth_focal | 1833 | 43 [36, 50] | 2.63 [2.02, 3.28] | +0 [-2, +2] | -0.01 [-0.25, +0.24] |
| pedestrian / all | cut3r_shuf/mono_depth_focal | 1833 | 43 [37, 50] | 2.54 [2.01, 3.18] | +1 [-1, +3] | -0.10 [-0.34, +0.09] |
| pedestrian / moving | cut3r_n1/mono_depth_focal | 1153 | 41 [34, 49] | 2.78 [2.04, 3.83] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth_focal | 1153 | 41 [34, 50] | 2.69 [2.03, 3.62] | -0 [-2, +2] | -0.09 [-0.31, +0.15] |
| pedestrian / moving | cut3r_n4/mono_depth_focal | 1153 | 42 [35, 50] | 2.57 [1.98, 3.35] | +1 [-2, +3] | -0.21 [-0.61, +0.08] |
| pedestrian / moving | cut3r_n8/mono_depth_focal | 1153 | 42 [36, 50] | 2.54 [1.96, 3.39] | +1 [-2, +4] | -0.24 [-0.61, +0.11] |
| pedestrian / moving | cut3r_s2/mono_depth_focal | 1153 | 43 [35, 51] | 2.50 [1.90, 3.32] | +2 [-2, +5] | -0.28 [-0.68, +0.08] |
| pedestrian / moving | cut3r_s4/mono_depth_focal | 1153 | 42 [35, 51] | 2.62 [1.96, 3.37] | +1 [-2, +4] | -0.16 [-0.53, +0.15] |
| pedestrian / moving | cut3r_shuf/mono_depth_focal | 1153 | 43 [37, 51] | 2.49 [1.93, 3.33] | +2 [-1, +4] | -0.28 [-0.65, +0.03] |
| pedestrian / static | cut3r_n1/mono_depth_focal | 679 | 44 [35, 53] | 2.43 [1.73, 3.23] |  |  |
| pedestrian / static | cut3r_n2/mono_depth_focal | 679 | 46 [36, 55] | 2.45 [1.59, 3.44] | +2 [-1, +4] | +0.02 [-0.29, +0.36] |
| pedestrian / static | cut3r_n4/mono_depth_focal | 679 | 45 [35, 54] | 2.55 [1.76, 3.34] | +1 [-2, +3] | +0.12 [-0.21, +0.33] |
| pedestrian / static | cut3r_n8/mono_depth_focal | 679 | 44 [35, 53] | 2.64 [1.77, 3.35] | -0 [-3, +3] | +0.21 [-0.17, +0.45] |
| pedestrian / static | cut3r_s2/mono_depth_focal | 679 | 45 [36, 55] | 2.50 [1.68, 3.40] | +0 [-2, +3] | +0.07 [-0.29, +0.50] |
| pedestrian / static | cut3r_s4/mono_depth_focal | 679 | 43 [34, 53] | 2.67 [1.77, 3.37] | -1 [-5, +2] | +0.24 [-0.17, +0.51] |
| pedestrian / static | cut3r_shuf/mono_depth_focal | 679 | 43 [34, 51] | 2.58 [1.87, 3.27] | -1 [-4, +2] | +0.15 [-0.15, +0.34] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth_focal | 542 | 76 [67, 83] | 1.08 [0.94, 1.31] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth_focal | 542 | 77 [67, 84] | 1.09 [0.99, 1.34] | +0 [-3, +3] | +0.01 [-0.05, +0.10] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth_focal | 542 | 77 [69, 83] | 1.06 [0.94, 1.25] | +1 [-2, +4] | -0.02 [-0.11, +0.06] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth_focal | 542 | 81 [73, 86] | 1.04 [0.94, 1.23] | +4 [+1, +8] | -0.05 [-0.14, +0.03] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth_focal | 542 | 80 [71, 86] | 1.03 [0.88, 1.27] | +3 [-1, +7] | -0.05 [-0.11, +0.05] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth_focal | 542 | 79 [70, 85] | 1.01 [0.89, 1.21] | +3 [-1, +6] | -0.07 [-0.17, +0.03] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth_focal | 542 | 80 [71, 85] | 1.03 [0.89, 1.22] | +3 [-0, +7] | -0.05 [-0.15, +0.02] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth_focal | 1291 | 28 [24, 33] | 3.95 [3.31, 4.90] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth_focal | 1291 | 29 [24, 34] | 3.91 [3.40, 4.78] | +0 [-1, +2] | -0.04 [-0.22, +0.31] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth_focal | 1291 | 29 [25, 33] | 3.95 [3.40, 4.58] | +0 [-2, +3] | +0.00 [-0.40, +0.35] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth_focal | 1291 | 27 [24, 31] | 3.97 [3.48, 4.44] | -1 [-4, +2] | +0.03 [-0.53, +0.35] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth_focal | 1291 | 29 [25, 33] | 3.94 [3.48, 4.34] | +0 [-3, +4] | -0.01 [-0.57, +0.37] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth_focal | 1291 | 27 [24, 32] | 3.87 [3.41, 4.43] | -1 [-4, +2] | -0.08 [-0.56, +0.32] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth_focal | 1291 | 28 [24, 33] | 3.88 [3.42, 4.34] | -0 [-3, +3] | -0.07 [-0.64, +0.32] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 257 | 49 [26, 72] | 2.07 [0.98, 5.70] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 257 | 48 [23, 71] | 2.19 [1.09, 5.55] | -1 [-7, +3] | +0.12 [-0.35, +0.59] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 257 | 48 [24, 71] | 2.13 [1.09, 5.36] | -1 [-7, +2] | +0.06 [-0.68, +0.55] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 257 | 48 [23, 72] | 2.16 [1.04, 5.29] | -1 [-6, +3] | +0.09 [-0.61, +0.66] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 257 | 50 [25, 74] | 1.95 [1.02, 5.47] | +1 [-4, +5] | -0.12 [-1.06, +0.48] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 257 | 49 [23, 72] | 2.08 [1.02, 5.54] | -1 [-5, +3] | +0.00 [-1.10, +0.53] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 257 | 49 [23, 74] | 2.13 [1.03, 5.52] | +0 [-5, +5] | +0.05 [-0.76, +0.61] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 613 | 49 [39, 59] | 2.04 [1.48, 2.89] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 613 | 50 [38, 60] | 2.03 [1.55, 2.98] | +0 [-2, +3] | -0.01 [-0.19, +0.25] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 613 | 49 [37, 59] | 2.06 [1.50, 3.24] | -0 [-4, +2] | +0.02 [-0.19, +0.40] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 613 | 49 [38, 60] | 2.09 [1.50, 3.03] | -0 [-4, +3] | +0.05 [-0.24, +0.34] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 613 | 50 [39, 61] | 2.00 [1.45, 3.09] | +1 [-3, +4] | -0.04 [-0.32, +0.40] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 613 | 49 [38, 61] | 2.07 [1.45, 3.26] | +0 [-4, +4] | +0.03 [-0.22, +0.58] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 613 | 49 [38, 60] | 2.05 [1.49, 3.05] | -0 [-4, +2] | +0.01 [-0.21, +0.27] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 963 | 36 [31, 41] | 3.16 [2.65, 4.06] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 963 | 37 [31, 43] | 3.15 [2.57, 3.91] | +1 [-1, +3] | -0.01 [-0.30, +0.20] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 963 | 38 [33, 44] | 2.98 [2.46, 3.55] | +2 [-1, +5] | -0.18 [-0.66, +0.12] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 963 | 38 [32, 43] | 3.02 [2.50, 3.59] | +1 [-2, +5] | -0.14 [-0.59, +0.17] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 963 | 38 [32, 44] | 3.03 [2.43, 3.64] | +2 [-2, +5] | -0.13 [-0.69, +0.21] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 963 | 37 [32, 42] | 3.00 [2.51, 3.55] | +0 [-3, +4] | -0.16 [-0.71, +0.24] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 963 | 38 [33, 43] | 3.03 [2.45, 3.58] | +2 [-2, +5] | -0.13 [-0.66, +0.15] |
