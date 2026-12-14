Scale tier: **LiDAR**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`surface_q`, rows `s12_s2_vggt_58870586a67a_lidar`)

Scale tier: **LiDAR (per-clip background scale fit)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/lidar on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/lidar | 5207 | 28 [25, 31] | 4.03 [3.70, 4.44] |  |  |
| car / all | vggt_n2/lidar | 5207 | 27 [24, 31] | 4.05 [3.68, 4.48] | -0 [-1, +0] | +0.01 [-0.09, +0.11] |
| car / all | vggt_n4/lidar | 5207 | 28 [26, 31] | 3.81 [3.46, 4.25] | +0 [-1, +2] | -0.22 [-0.37, -0.11] |
| car / all | vggt_n8/lidar | 5207 | 31 [28, 34] | 3.50 [3.21, 3.87] | +3 [+1, +5] | -0.54 [-0.74, -0.38] |
| car / all | vggt_s2/lidar | 5207 | 34 [31, 37] | 3.25 [2.96, 3.64] | +6 [+4, +8] | -0.78 [-1.02, -0.57] |
| car / all | vggt_s4/lidar | 5207 | 36 [33, 39] | 3.01 [2.71, 3.35] | +8 [+6, +11] | -1.03 [-1.31, -0.78] |
| car / all | vggt_shuf/lidar | 5207 | 31 [28, 34] | 3.50 [3.23, 3.86] | +3 [+2, +5] | -0.53 [-0.73, -0.37] |
| car / moving | vggt_n1/lidar | 2032 | 31 [27, 35] | 3.87 [3.38, 4.32] |  |  |
| car / moving | vggt_n2/lidar | 2032 | 30 [26, 34] | 3.99 [3.38, 4.64] | -2 [-3, -0] | +0.12 [-0.08, +0.36] |
| car / moving | vggt_n4/lidar | 2032 | 30 [26, 33] | 3.97 [3.35, 4.66] | -2 [-3, +0] | +0.10 [-0.18, +0.42] |
| car / moving | vggt_n8/lidar | 2032 | 30 [26, 34] | 3.89 [3.39, 4.50] | -1 [-3, +1] | +0.02 [-0.23, +0.35] |
| car / moving | vggt_s2/lidar | 2032 | 32 [27, 36] | 3.80 [3.29, 4.45] | +1 [-2, +3] | -0.07 [-0.41, +0.40] |
| car / moving | vggt_s4/lidar | 2032 | 33 [29, 38] | 3.72 [3.05, 4.38] | +2 [-1, +5] | -0.15 [-0.63, +0.31] |
| car / moving | vggt_shuf/lidar | 2032 | 30 [26, 34] | 3.90 [3.41, 4.50] | -1 [-3, +1] | +0.03 [-0.24, +0.36] |
| car / static | vggt_n1/lidar | 3162 | 26 [21, 31] | 4.14 [3.67, 4.68] |  |  |
| car / static | vggt_n2/lidar | 3162 | 26 [22, 31] | 4.05 [3.63, 4.60] | +0 [-1, +1] | -0.09 [-0.20, +0.02] |
| car / static | vggt_n4/lidar | 3162 | 28 [24, 32] | 3.73 [3.34, 4.17] | +2 [+0, +3] | -0.41 [-0.63, -0.29] |
| car / static | vggt_n8/lidar | 3162 | 31 [28, 35] | 3.30 [2.97, 3.68] | +6 [+4, +8] | -0.84 [-1.14, -0.63] |
| car / static | vggt_s2/lidar | 3162 | 35 [31, 39] | 3.01 [2.68, 3.36] | +9 [+6, +12] | -1.13 [-1.48, -0.90] |
| car / static | vggt_s4/lidar | 3162 | 38 [34, 42] | 2.74 [2.41, 3.06] | +12 [+9, +16] | -1.40 [-1.79, -1.14] |
| car / static | vggt_shuf/lidar | 3162 | 31 [28, 35] | 3.29 [2.98, 3.68] | +6 [+4, +8] | -0.85 [-1.15, -0.64] |
| car / range 0–20 m | vggt_n1/lidar | 1133 | 71 [64, 77] | 1.55 [1.42, 1.67] |  |  |
| car / range 0–20 m | vggt_n2/lidar | 1133 | 69 [63, 75] | 1.58 [1.49, 1.68] | -2 [-3, +0] | +0.03 [-0.01, +0.09] |
| car / range 0–20 m | vggt_n4/lidar | 1133 | 68 [62, 74] | 1.58 [1.46, 1.69] | -3 [-5, -1] | +0.02 [-0.04, +0.09] |
| car / range 0–20 m | vggt_n8/lidar | 1133 | 70 [64, 76] | 1.54 [1.44, 1.69] | -1 [-3, +2] | -0.01 [-0.08, +0.09] |
| car / range 0–20 m | vggt_s2/lidar | 1133 | 71 [65, 76] | 1.53 [1.41, 1.71] | -0 [-2, +2] | -0.02 [-0.10, +0.10] |
| car / range 0–20 m | vggt_s4/lidar | 1133 | 70 [65, 76] | 1.53 [1.40, 1.67] | -1 [-3, +2] | -0.02 [-0.11, +0.09] |
| car / range 0–20 m | vggt_shuf/lidar | 1133 | 70 [64, 76] | 1.55 [1.43, 1.69] | -1 [-3, +2] | -0.01 [-0.08, +0.09] |
| car / range 20–50 m | vggt_n1/lidar | 4074 | 16 [14, 18] | 5.10 [4.75, 5.60] |  |  |
| car / range 20–50 m | vggt_n2/lidar | 4074 | 16 [13, 18] | 5.16 [4.77, 5.65] | -0 [-1, +1] | +0.06 [-0.07, +0.16] |
| car / range 20–50 m | vggt_n4/lidar | 4074 | 17 [15, 20] | 4.82 [4.46, 5.24] | +1 [+0, +2] | -0.28 [-0.44, -0.16] |
| car / range 20–50 m | vggt_n8/lidar | 4074 | 20 [18, 23] | 4.40 [4.05, 4.86] | +4 [+2, +6] | -0.70 [-0.92, -0.50] |
| car / range 20–50 m | vggt_s2/lidar | 4074 | 23 [20, 26] | 4.11 [3.79, 4.62] | +7 [+5, +10] | -0.99 [-1.23, -0.74] |
| car / range 20–50 m | vggt_s4/lidar | 4074 | 27 [23, 30] | 3.85 [3.40, 4.31] | +11 [+8, +14] | -1.25 [-1.60, -0.99] |
| car / range 20–50 m | vggt_shuf/lidar | 4074 | 20 [18, 23] | 4.41 [4.04, 4.88] | +4 [+2, +6] | -0.69 [-0.92, -0.50] |
| car / ego under 0.5 m/s | vggt_n1/lidar | 894 | 32 [23, 42] | 3.91 [2.57, 5.64] |  |  |
| car / ego under 0.5 m/s | vggt_n2/lidar | 894 | 32 [22, 41] | 3.89 [2.73, 5.44] | -0 [-2, +1] | -0.03 [-0.28, +0.24] |
| car / ego under 0.5 m/s | vggt_n4/lidar | 894 | 31 [23, 41] | 3.92 [2.58, 5.51] | -1 [-3, +1] | +0.00 [-0.33, +0.28] |
| car / ego under 0.5 m/s | vggt_n8/lidar | 894 | 31 [23, 40] | 3.94 [2.55, 5.11] | -1 [-3, +1] | +0.02 [-0.52, +0.22] |
| car / ego under 0.5 m/s | vggt_s2/lidar | 894 | 31 [23, 40] | 3.91 [2.57, 5.40] | -1 [-4, +1] | -0.01 [-0.38, +0.25] |
| car / ego under 0.5 m/s | vggt_s4/lidar | 894 | 31 [22, 40] | 3.96 [2.50, 5.44] | -2 [-4, +0] | +0.05 [-0.36, +0.29] |
| car / ego under 0.5 m/s | vggt_shuf/lidar | 894 | 31 [23, 40] | 3.93 [2.54, 5.12] | -1 [-3, +1] | +0.01 [-0.52, +0.21] |
| car / ego 0.5–5 m/s | vggt_n1/lidar | 1209 | 31 [26, 35] | 3.86 [3.21, 4.43] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/lidar | 1209 | 31 [26, 35] | 3.79 [3.22, 4.39] | -0 [-2, +2] | -0.07 [-0.27, +0.16] |
| car / ego 0.5–5 m/s | vggt_n4/lidar | 1209 | 31 [26, 35] | 3.57 [3.10, 4.21] | -0 [-3, +2] | -0.29 [-0.45, +0.01] |
| car / ego 0.5–5 m/s | vggt_n8/lidar | 1209 | 34 [29, 39] | 3.43 [2.92, 3.88] | +3 [+0, +6] | -0.43 [-0.71, -0.12] |
| car / ego 0.5–5 m/s | vggt_s2/lidar | 1209 | 36 [31, 41] | 3.19 [2.72, 3.65] | +5 [+2, +7] | -0.67 [-0.95, -0.31] |
| car / ego 0.5–5 m/s | vggt_s4/lidar | 1209 | 38 [33, 43] | 3.03 [2.55, 3.48] | +7 [+3, +10] | -0.84 [-1.11, -0.46] |
| car / ego 0.5–5 m/s | vggt_shuf/lidar | 1209 | 34 [29, 38] | 3.42 [2.91, 3.91] | +3 [-0, +5] | -0.45 [-0.72, -0.13] |
| car / ego 5 m/s and more | vggt_n1/lidar | 3104 | 25 [22, 29] | 4.17 [3.77, 4.67] |  |  |
| car / ego 5 m/s and more | vggt_n2/lidar | 3104 | 25 [21, 29] | 4.18 [3.77, 4.68] | -1 [-1, +0] | +0.01 [-0.07, +0.15] |
| car / ego 5 m/s and more | vggt_n4/lidar | 3104 | 27 [23, 30] | 3.89 [3.49, 4.32] | +1 [-0, +3] | -0.28 [-0.47, -0.10] |
| car / ego 5 m/s and more | vggt_n8/lidar | 3104 | 30 [26, 33] | 3.47 [3.15, 3.83] | +4 [+2, +7] | -0.70 [-0.96, -0.45] |
| car / ego 5 m/s and more | vggt_s2/lidar | 3104 | 34 [30, 37] | 3.17 [2.86, 3.57] | +8 [+5, +11] | -1.00 [-1.30, -0.70] |
| car / ego 5 m/s and more | vggt_s4/lidar | 3104 | 37 [33, 41] | 2.83 [2.51, 3.24] | +12 [+8, +15] | -1.34 [-1.67, -0.99] |
| car / ego 5 m/s and more | vggt_shuf/lidar | 3104 | 30 [26, 33] | 3.49 [3.17, 3.82] | +5 [+2, +7] | -0.69 [-0.96, -0.44] |
| pedestrian / all | vggt_n1/lidar | 1833 | 45 [39, 51] | 2.36 [1.95, 2.80] |  |  |
| pedestrian / all | vggt_n2/lidar | 1833 | 46 [40, 51] | 2.30 [1.89, 2.76] | +1 [-1, +2] | -0.06 [-0.17, +0.06] |
| pedestrian / all | vggt_n4/lidar | 1833 | 48 [42, 53] | 2.12 [1.76, 2.50] | +3 [+1, +5] | -0.24 [-0.40, -0.10] |
| pedestrian / all | vggt_n8/lidar | 1833 | 49 [44, 54] | 2.04 [1.73, 2.43] | +4 [+2, +6] | -0.32 [-0.47, -0.15] |
| pedestrian / all | vggt_s2/lidar | 1833 | 50 [45, 55] | 2.01 [1.67, 2.32] | +5 [+3, +7] | -0.35 [-0.56, -0.19] |
| pedestrian / all | vggt_s4/lidar | 1833 | 52 [48, 56] | 1.89 [1.63, 2.13] | +7 [+4, +10] | -0.48 [-0.73, -0.24] |
| pedestrian / all | vggt_shuf/lidar | 1833 | 49 [44, 54] | 2.06 [1.72, 2.45] | +4 [+2, +6] | -0.30 [-0.46, -0.14] |
| pedestrian / moving | vggt_n1/lidar | 1153 | 42 [34, 50] | 2.68 [2.03, 3.22] |  |  |
| pedestrian / moving | vggt_n2/lidar | 1153 | 42 [35, 50] | 2.60 [2.03, 3.30] | +1 [-1, +2] | -0.08 [-0.20, +0.12] |
| pedestrian / moving | vggt_n4/lidar | 1153 | 45 [38, 53] | 2.31 [1.79, 3.02] | +4 [+1, +6] | -0.37 [-0.50, -0.13] |
| pedestrian / moving | vggt_n8/lidar | 1153 | 46 [39, 53] | 2.31 [1.81, 2.93] | +4 [+2, +7] | -0.37 [-0.54, -0.12] |
| pedestrian / moving | vggt_s2/lidar | 1153 | 47 [40, 54] | 2.20 [1.76, 2.71] | +5 [+2, +8] | -0.48 [-0.69, -0.17] |
| pedestrian / moving | vggt_s4/lidar | 1153 | 49 [43, 55] | 2.04 [1.66, 2.48] | +8 [+4, +12] | -0.64 [-0.93, -0.24] |
| pedestrian / moving | vggt_shuf/lidar | 1153 | 46 [39, 53] | 2.30 [1.80, 2.96] | +4 [+2, +7] | -0.38 [-0.56, -0.13] |
| pedestrian / static | vggt_n1/lidar | 679 | 51 [45, 57] | 1.94 [1.55, 2.44] |  |  |
| pedestrian / static | vggt_n2/lidar | 679 | 52 [46, 57] | 1.87 [1.52, 2.36] | +1 [-2, +3] | -0.06 [-0.22, +0.18] |
| pedestrian / static | vggt_n4/lidar | 679 | 53 [47, 59] | 1.84 [1.53, 2.25] | +2 [-1, +5] | -0.10 [-0.30, +0.10] |
| pedestrian / static | vggt_n8/lidar | 679 | 55 [49, 60] | 1.70 [1.39, 2.09] | +4 [+1, +7] | -0.24 [-0.46, -0.01] |
| pedestrian / static | vggt_s2/lidar | 679 | 55 [50, 60] | 1.64 [1.33, 2.01] | +4 [+1, +8] | -0.30 [-0.53, -0.09] |
| pedestrian / static | vggt_s4/lidar | 679 | 57 [52, 62] | 1.61 [1.34, 1.90] | +6 [+2, +10] | -0.33 [-0.60, -0.08] |
| pedestrian / static | vggt_shuf/lidar | 679 | 55 [49, 59] | 1.68 [1.37, 2.04] | +4 [+1, +7] | -0.26 [-0.46, -0.02] |
| pedestrian / range 0–20 m | vggt_n1/lidar | 542 | 79 [73, 84] | 0.92 [0.76, 1.10] |  |  |
| pedestrian / range 0–20 m | vggt_n2/lidar | 542 | 80 [73, 85] | 0.84 [0.73, 1.08] | +0 [-2, +3] | -0.08 [-0.12, +0.03] |
| pedestrian / range 0–20 m | vggt_n4/lidar | 542 | 80 [74, 86] | 0.88 [0.68, 1.11] | +1 [-2, +4] | -0.04 [-0.14, +0.07] |
| pedestrian / range 0–20 m | vggt_n8/lidar | 542 | 81 [75, 86] | 0.78 [0.62, 1.03] | +2 [-1, +5] | -0.14 [-0.21, -0.02] |
| pedestrian / range 0–20 m | vggt_s2/lidar | 542 | 81 [75, 86] | 0.79 [0.62, 1.00] | +1 [-2, +5] | -0.12 [-0.21, -0.01] |
| pedestrian / range 0–20 m | vggt_s4/lidar | 542 | 81 [75, 86] | 0.80 [0.66, 1.06] | +1 [-1, +5] | -0.11 [-0.19, +0.02] |
| pedestrian / range 0–20 m | vggt_shuf/lidar | 542 | 81 [75, 86] | 0.79 [0.62, 1.03] | +2 [-1, +5] | -0.12 [-0.21, -0.01] |
| pedestrian / range 20–50 m | vggt_n1/lidar | 1291 | 31 [26, 36] | 3.59 [3.11, 4.05] |  |  |
| pedestrian / range 20–50 m | vggt_n2/lidar | 1291 | 31 [26, 36] | 3.60 [3.11, 4.18] | +1 [-1, +2] | +0.00 [-0.13, +0.22] |
| pedestrian / range 20–50 m | vggt_n4/lidar | 1291 | 35 [30, 40] | 3.27 [2.81, 3.86] | +4 [+2, +6] | -0.33 [-0.50, -0.07] |
| pedestrian / range 20–50 m | vggt_n8/lidar | 1291 | 36 [31, 41] | 3.14 [2.78, 3.59] | +5 [+2, +8] | -0.46 [-0.68, -0.15] |
| pedestrian / range 20–50 m | vggt_s2/lidar | 1291 | 37 [33, 41] | 2.95 [2.59, 3.33] | +6 [+3, +9] | -0.64 [-0.89, -0.35] |
| pedestrian / range 20–50 m | vggt_s4/lidar | 1291 | 40 [36, 44] | 2.65 [2.40, 3.03] | +9 [+6, +13] | -0.94 [-1.22, -0.54] |
| pedestrian / range 20–50 m | vggt_shuf/lidar | 1291 | 36 [31, 41] | 3.14 [2.76, 3.62] | +5 [+3, +8] | -0.45 [-0.67, -0.15] |
| pedestrian / ego under 0.5 m/s | vggt_n1/lidar | 257 | 56 [35, 75] | 1.65 [1.04, 2.89] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/lidar | 257 | 60 [39, 77] | 1.46 [0.94, 2.92] | +4 [+0, +7] | -0.19 [-0.28, +0.08] |
| pedestrian / ego under 0.5 m/s | vggt_n4/lidar | 257 | 60 [39, 78] | 1.46 [0.98, 2.81] | +4 [+0, +8] | -0.19 [-0.33, +0.07] |
| pedestrian / ego under 0.5 m/s | vggt_n8/lidar | 257 | 61 [41, 77] | 1.43 [0.87, 2.80] | +4 [+0, +9] | -0.22 [-0.39, +0.07] |
| pedestrian / ego under 0.5 m/s | vggt_s2/lidar | 257 | 61 [41, 78] | 1.42 [0.89, 2.56] | +5 [+1, +9] | -0.24 [-0.50, +0.05] |
| pedestrian / ego under 0.5 m/s | vggt_s4/lidar | 257 | 62 [43, 79] | 1.49 [0.95, 2.53] | +5 [+2, +9] | -0.16 [-0.49, +0.06] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/lidar | 257 | 61 [41, 77] | 1.43 [0.85, 2.77] | +4 [+0, +9] | -0.22 [-0.40, +0.07] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/lidar | 613 | 51 [40, 59] | 1.98 [1.48, 2.72] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/lidar | 613 | 49 [39, 57] | 2.08 [1.59, 2.81] | -2 [-4, +0] | +0.10 [-0.07, +0.26] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/lidar | 613 | 51 [40, 59] | 1.91 [1.52, 2.60] | +0 [-3, +3] | -0.07 [-0.30, +0.16] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/lidar | 613 | 53 [44, 61] | 1.83 [1.44, 2.53] | +3 [-0, +6] | -0.14 [-0.41, +0.07] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/lidar | 613 | 53 [44, 61] | 1.76 [1.35, 2.41] | +3 [-1, +7] | -0.22 [-0.53, +0.08] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/lidar | 613 | 56 [48, 63] | 1.63 [1.30, 2.05] | +6 [+1, +10] | -0.35 [-0.75, -0.05] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/lidar | 613 | 53 [44, 61] | 1.82 [1.44, 2.54] | +3 [+0, +6] | -0.16 [-0.42, +0.07] |
| pedestrian / ego 5 m/s and more | vggt_n1/lidar | 963 | 39 [34, 44] | 2.92 [2.52, 3.35] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/lidar | 963 | 40 [35, 45] | 2.82 [2.37, 3.26] | +1 [-1, +3] | -0.10 [-0.25, +0.07] |
| pedestrian / ego 5 m/s and more | vggt_n4/lidar | 963 | 43 [38, 49] | 2.50 [2.07, 2.97] | +5 [+2, +8] | -0.41 [-0.64, -0.17] |
| pedestrian / ego 5 m/s and more | vggt_n8/lidar | 963 | 44 [39, 48] | 2.44 [2.11, 2.79] | +5 [+2, +8] | -0.48 [-0.68, -0.27] |
| pedestrian / ego 5 m/s and more | vggt_s2/lidar | 963 | 45 [41, 49] | 2.39 [2.07, 2.68] | +6 [+3, +10] | -0.53 [-0.76, -0.27] |
| pedestrian / ego 5 m/s and more | vggt_s4/lidar | 963 | 47 [43, 51] | 2.20 [1.95, 2.48] | +8 [+4, +12] | -0.72 [-0.98, -0.43] |
| pedestrian / ego 5 m/s and more | vggt_shuf/lidar | 963 | 44 [39, 49] | 2.45 [2.11, 2.77] | +5 [+2, +8] | -0.47 [-0.68, -0.27] |
