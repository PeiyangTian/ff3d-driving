Scale tier: **LiDAR**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_core`, rows `s12_s2_vggt_58870586a67a_lidar`)

Scale tier: **LiDAR (per-clip background scale fit)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/lidar on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/lidar | 5207 | 41 [38, 44] | 2.86 [2.46, 3.23] |  |  |
| car / all | vggt_n2/lidar | 5207 | 41 [38, 44] | 2.86 [2.49, 3.25] | +0 [-1, +1] | +0.00 [-0.06, +0.11] |
| car / all | vggt_n4/lidar | 5207 | 44 [40, 47] | 2.65 [2.32, 3.02] | +3 [+1, +4] | -0.21 [-0.34, -0.07] |
| car / all | vggt_n8/lidar | 5207 | 46 [43, 49] | 2.36 [2.09, 2.66] | +5 [+3, +7] | -0.49 [-0.68, -0.27] |
| car / all | vggt_s2/lidar | 5207 | 48 [44, 51] | 2.18 [1.94, 2.49] | +7 [+5, +9] | -0.68 [-0.89, -0.43] |
| car / all | vggt_s4/lidar | 5207 | 49 [46, 52] | 2.09 [1.83, 2.35] | +8 [+6, +11] | -0.77 [-1.03, -0.52] |
| car / all | vggt_shuf/lidar | 5207 | 46 [43, 49] | 2.36 [2.08, 2.66] | +5 [+3, +7] | -0.50 [-0.68, -0.28] |
| car / moving | vggt_n1/lidar | 2032 | 41 [36, 44] | 2.93 [2.49, 3.48] |  |  |
| car / moving | vggt_n2/lidar | 2032 | 39 [35, 43] | 3.12 [2.58, 3.65] | -1 [-2, -0] | +0.18 [+0.00, +0.34] |
| car / moving | vggt_n4/lidar | 2032 | 39 [35, 43] | 3.10 [2.60, 3.64] | -1 [-3, +0] | +0.17 [-0.06, +0.38] |
| car / moving | vggt_n8/lidar | 2032 | 38 [34, 43] | 3.18 [2.60, 3.76] | -2 [-4, +0] | +0.25 [-0.08, +0.55] |
| car / moving | vggt_s2/lidar | 2032 | 39 [34, 43] | 3.10 [2.53, 3.72] | -2 [-5, +1] | +0.17 [-0.18, +0.54] |
| car / moving | vggt_s4/lidar | 2032 | 39 [34, 43] | 3.11 [2.56, 3.89] | -2 [-5, +1] | +0.18 [-0.20, +0.63] |
| car / moving | vggt_shuf/lidar | 2032 | 39 [34, 43] | 3.21 [2.61, 3.77] | -2 [-4, +1] | +0.27 [-0.09, +0.54] |
| car / static | vggt_n1/lidar | 3162 | 41 [37, 46] | 2.78 [2.34, 3.24] |  |  |
| car / static | vggt_n2/lidar | 3162 | 42 [38, 47] | 2.71 [2.24, 3.19] | +1 [+0, +2] | -0.07 [-0.17, +0.05] |
| car / static | vggt_n4/lidar | 3162 | 46 [42, 51] | 2.39 [1.94, 2.81] | +5 [+4, +7] | -0.39 [-0.57, -0.25] |
| car / static | vggt_n8/lidar | 3162 | 51 [46, 55] | 1.96 [1.67, 2.36] | +9 [+7, +12] | -0.81 [-1.07, -0.58] |
| car / static | vggt_s2/lidar | 3162 | 53 [49, 57] | 1.76 [1.49, 2.10] | +12 [+9, +15] | -1.02 [-1.30, -0.73] |
| car / static | vggt_s4/lidar | 3162 | 56 [52, 60] | 1.62 [1.39, 1.88] | +15 [+12, +18] | -1.16 [-1.47, -0.84] |
| car / static | vggt_shuf/lidar | 3162 | 51 [46, 55] | 1.95 [1.67, 2.35] | +10 [+7, +12] | -0.83 [-1.07, -0.58] |
| car / range 0–20 m | vggt_n1/lidar | 1133 | 79 [75, 84] | 0.86 [0.70, 1.04] |  |  |
| car / range 0–20 m | vggt_n2/lidar | 1133 | 79 [74, 84] | 0.80 [0.66, 0.98] | -0 [-1, +1] | -0.06 [-0.10, -0.02] |
| car / range 0–20 m | vggt_n4/lidar | 1133 | 79 [74, 84] | 0.79 [0.65, 0.96] | -0 [-2, +1] | -0.07 [-0.12, -0.02] |
| car / range 0–20 m | vggt_n8/lidar | 1133 | 79 [73, 83] | 0.79 [0.65, 0.94] | -1 [-3, +1] | -0.07 [-0.13, -0.01] |
| car / range 0–20 m | vggt_s2/lidar | 1133 | 79 [74, 83] | 0.79 [0.65, 0.95] | -0 [-3, +2] | -0.07 [-0.14, +0.01] |
| car / range 0–20 m | vggt_s4/lidar | 1133 | 78 [72, 83] | 0.82 [0.66, 0.97] | -1 [-4, +1] | -0.04 [-0.11, +0.04] |
| car / range 0–20 m | vggt_shuf/lidar | 1133 | 79 [73, 83] | 0.79 [0.65, 0.94] | -1 [-3, +1] | -0.07 [-0.13, -0.01] |
| car / range 20–50 m | vggt_n1/lidar | 4074 | 30 [27, 33] | 3.77 [3.43, 4.24] |  |  |
| car / range 20–50 m | vggt_n2/lidar | 4074 | 30 [27, 33] | 3.79 [3.44, 4.23] | +0 [-1, +1] | +0.02 [-0.09, +0.11] |
| car / range 20–50 m | vggt_n4/lidar | 4074 | 34 [30, 37] | 3.47 [3.17, 3.91] | +3 [+2, +5] | -0.30 [-0.44, -0.17] |
| car / range 20–50 m | vggt_n8/lidar | 4074 | 37 [33, 40] | 3.24 [2.81, 3.65] | +6 [+4, +8] | -0.53 [-0.76, -0.37] |
| car / range 20–50 m | vggt_s2/lidar | 4074 | 39 [35, 42] | 2.95 [2.53, 3.44] | +9 [+6, +11] | -0.82 [-1.07, -0.61] |
| car / range 20–50 m | vggt_s4/lidar | 4074 | 41 [37, 45] | 2.72 [2.40, 3.14] | +11 [+8, +14] | -1.05 [-1.30, -0.82] |
| car / range 20–50 m | vggt_shuf/lidar | 4074 | 37 [33, 40] | 3.24 [2.80, 3.64] | +7 [+5, +9] | -0.53 [-0.76, -0.37] |
| car / ego under 0.5 m/s | vggt_n1/lidar | 894 | 45 [36, 56] | 2.47 [1.45, 4.39] |  |  |
| car / ego under 0.5 m/s | vggt_n2/lidar | 894 | 45 [35, 56] | 2.60 [1.47, 4.51] | -0 [-1, +1] | +0.12 [-0.21, +0.26] |
| car / ego under 0.5 m/s | vggt_n4/lidar | 894 | 46 [37, 57] | 2.53 [1.41, 4.44] | +1 [-1, +2] | +0.06 [-0.39, +0.26] |
| car / ego under 0.5 m/s | vggt_n8/lidar | 894 | 45 [35, 56] | 2.51 [1.40, 4.10] | -0 [-2, +2] | +0.04 [-0.48, +0.19] |
| car / ego under 0.5 m/s | vggt_s2/lidar | 894 | 46 [36, 57] | 2.50 [1.35, 4.22] | +1 [-1, +3] | +0.03 [-0.46, +0.15] |
| car / ego under 0.5 m/s | vggt_s4/lidar | 894 | 45 [36, 55] | 2.53 [1.31, 4.16] | -0 [-2, +1] | +0.05 [-0.43, +0.25] |
| car / ego under 0.5 m/s | vggt_shuf/lidar | 894 | 45 [35, 56] | 2.51 [1.40, 4.10] | -0 [-2, +2] | +0.04 [-0.50, +0.19] |
| car / ego 0.5–5 m/s | vggt_n1/lidar | 1209 | 42 [37, 46] | 2.83 [2.35, 3.35] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/lidar | 1209 | 42 [37, 47] | 2.85 [2.28, 3.41] | +0 [-1, +2] | +0.02 [-0.15, +0.20] |
| car / ego 0.5–5 m/s | vggt_n4/lidar | 1209 | 43 [39, 48] | 2.66 [2.15, 3.12] | +2 [-1, +4] | -0.18 [-0.40, +0.08] |
| car / ego 0.5–5 m/s | vggt_n8/lidar | 1209 | 44 [40, 49] | 2.49 [2.11, 2.84] | +3 [-0, +6] | -0.34 [-0.64, -0.03] |
| car / ego 0.5–5 m/s | vggt_s2/lidar | 1209 | 45 [41, 50] | 2.29 [2.00, 2.73] | +4 [+0, +7] | -0.54 [-0.81, -0.18] |
| car / ego 0.5–5 m/s | vggt_s4/lidar | 1209 | 48 [43, 52] | 2.21 [1.82, 2.55] | +6 [+3, +9] | -0.63 [-0.97, -0.30] |
| car / ego 0.5–5 m/s | vggt_shuf/lidar | 1209 | 44 [40, 49] | 2.48 [2.10, 2.80] | +3 [-0, +6] | -0.35 [-0.64, -0.04] |
| car / ego 5 m/s and more | vggt_n1/lidar | 3104 | 39 [36, 43] | 2.92 [2.52, 3.33] |  |  |
| car / ego 5 m/s and more | vggt_n2/lidar | 3104 | 39 [36, 43] | 2.91 [2.51, 3.30] | +0 [-1, +1] | -0.01 [-0.09, +0.12] |
| car / ego 5 m/s and more | vggt_n4/lidar | 3104 | 43 [39, 46] | 2.68 [2.35, 3.06] | +3 [+2, +5] | -0.25 [-0.41, -0.08] |
| car / ego 5 m/s and more | vggt_n8/lidar | 3104 | 47 [43, 50] | 2.27 [2.00, 2.66] | +7 [+5, +9] | -0.65 [-0.88, -0.37] |
| car / ego 5 m/s and more | vggt_s2/lidar | 3104 | 49 [45, 52] | 2.10 [1.82, 2.39] | +9 [+7, +12] | -0.82 [-1.09, -0.55] |
| car / ego 5 m/s and more | vggt_s4/lidar | 3104 | 51 [47, 55] | 1.94 [1.72, 2.24] | +11 [+8, +15] | -0.98 [-1.26, -0.67] |
| car / ego 5 m/s and more | vggt_shuf/lidar | 3104 | 47 [43, 50] | 2.27 [1.99, 2.66] | +7 [+5, +10] | -0.65 [-0.88, -0.37] |
| pedestrian / all | vggt_n1/lidar | 1833 | 44 [39, 48] | 2.48 [2.16, 2.83] |  |  |
| pedestrian / all | vggt_n2/lidar | 1833 | 45 [40, 50] | 2.39 [2.04, 2.77] | +1 [-0, +3] | -0.09 [-0.18, +0.03] |
| pedestrian / all | vggt_n4/lidar | 1833 | 47 [42, 52] | 2.19 [1.86, 2.68] | +3 [+1, +5] | -0.29 [-0.42, -0.08] |
| pedestrian / all | vggt_n8/lidar | 1833 | 49 [44, 53] | 2.08 [1.81, 2.61] | +5 [+3, +7] | -0.40 [-0.52, -0.15] |
| pedestrian / all | vggt_s2/lidar | 1833 | 48 [43, 53] | 2.15 [1.84, 2.50] | +4 [+2, +7] | -0.33 [-0.50, -0.17] |
| pedestrian / all | vggt_s4/lidar | 1833 | 49 [45, 54] | 2.07 [1.82, 2.34] | +5 [+3, +8] | -0.41 [-0.61, -0.22] |
| pedestrian / all | vggt_shuf/lidar | 1833 | 49 [44, 53] | 2.10 [1.81, 2.61] | +5 [+3, +7] | -0.38 [-0.51, -0.16] |
| pedestrian / moving | vggt_n1/lidar | 1153 | 39 [33, 44] | 2.92 [2.48, 3.36] |  |  |
| pedestrian / moving | vggt_n2/lidar | 1153 | 40 [33, 46] | 2.87 [2.36, 3.49] | +1 [-1, +3] | -0.05 [-0.23, +0.14] |
| pedestrian / moving | vggt_n4/lidar | 1153 | 42 [36, 48] | 2.68 [2.13, 3.18] | +4 [+1, +6] | -0.24 [-0.48, -0.05] |
| pedestrian / moving | vggt_n8/lidar | 1153 | 44 [38, 49] | 2.66 [2.10, 3.17] | +5 [+2, +8] | -0.26 [-0.53, -0.05] |
| pedestrian / moving | vggt_s2/lidar | 1153 | 43 [37, 48] | 2.56 [2.13, 3.00] | +5 [+1, +8] | -0.36 [-0.59, -0.11] |
| pedestrian / moving | vggt_s4/lidar | 1153 | 44 [38, 49] | 2.38 [2.08, 2.85] | +5 [+1, +9] | -0.54 [-0.85, -0.18] |
| pedestrian / moving | vggt_shuf/lidar | 1153 | 44 [37, 49] | 2.66 [2.12, 3.18] | +5 [+2, +8] | -0.26 [-0.53, -0.05] |
| pedestrian / static | vggt_n1/lidar | 679 | 53 [47, 59] | 1.74 [1.45, 2.22] |  |  |
| pedestrian / static | vggt_n2/lidar | 679 | 55 [48, 60] | 1.72 [1.47, 2.17] | +1 [-1, +3] | -0.02 [-0.18, +0.15] |
| pedestrian / static | vggt_n4/lidar | 679 | 56 [50, 62] | 1.69 [1.39, 2.01] | +2 [-1, +5] | -0.06 [-0.31, +0.09] |
| pedestrian / static | vggt_n8/lidar | 679 | 58 [52, 63] | 1.62 [1.30, 1.84] | +4 [+2, +7] | -0.12 [-0.41, +0.03] |
| pedestrian / static | vggt_s2/lidar | 679 | 57 [52, 63] | 1.50 [1.26, 1.83] | +4 [+1, +7] | -0.24 [-0.48, -0.02] |
| pedestrian / static | vggt_s4/lidar | 679 | 59 [53, 64] | 1.53 [1.26, 1.80] | +5 [+2, +9] | -0.21 [-0.51, +0.02] |
| pedestrian / static | vggt_shuf/lidar | 679 | 58 [52, 63] | 1.59 [1.29, 1.84] | +4 [+2, +7] | -0.15 [-0.43, +0.02] |
| pedestrian / range 0–20 m | vggt_n1/lidar | 542 | 70 [61, 77] | 1.13 [0.93, 1.41] |  |  |
| pedestrian / range 0–20 m | vggt_n2/lidar | 542 | 72 [64, 79] | 0.99 [0.82, 1.33] | +3 [+1, +5] | -0.14 [-0.24, -0.02] |
| pedestrian / range 0–20 m | vggt_n4/lidar | 542 | 72 [63, 79] | 0.98 [0.84, 1.30] | +2 [-1, +6] | -0.15 [-0.25, +0.02] |
| pedestrian / range 0–20 m | vggt_n8/lidar | 542 | 74 [65, 81] | 0.94 [0.77, 1.21] | +5 [+1, +8] | -0.19 [-0.36, +0.00] |
| pedestrian / range 0–20 m | vggt_s2/lidar | 542 | 71 [62, 79] | 0.94 [0.74, 1.28] | +1 [-2, +5] | -0.19 [-0.33, +0.02] |
| pedestrian / range 0–20 m | vggt_s4/lidar | 542 | 70 [60, 78] | 1.01 [0.77, 1.34] | +0 [-4, +4] | -0.12 [-0.29, +0.07] |
| pedestrian / range 0–20 m | vggt_shuf/lidar | 542 | 74 [65, 81] | 0.95 [0.76, 1.20] | +5 [+1, +8] | -0.18 [-0.36, +0.01] |
| pedestrian / range 20–50 m | vggt_n1/lidar | 1291 | 33 [28, 38] | 3.28 [2.86, 3.83] |  |  |
| pedestrian / range 20–50 m | vggt_n2/lidar | 1291 | 34 [29, 38] | 3.38 [2.92, 3.97] | +0 [-2, +3] | +0.10 [-0.06, +0.29] |
| pedestrian / range 20–50 m | vggt_n4/lidar | 1291 | 37 [32, 42] | 3.11 [2.65, 3.69] | +4 [+2, +6] | -0.17 [-0.42, +0.06] |
| pedestrian / range 20–50 m | vggt_n8/lidar | 1291 | 38 [34, 43] | 2.97 [2.62, 3.56] | +5 [+2, +8] | -0.31 [-0.55, -0.05] |
| pedestrian / range 20–50 m | vggt_s2/lidar | 1291 | 39 [34, 43] | 2.80 [2.50, 3.17] | +6 [+3, +9] | -0.48 [-0.78, -0.20] |
| pedestrian / range 20–50 m | vggt_s4/lidar | 1291 | 41 [37, 44] | 2.57 [2.31, 2.96] | +8 [+4, +11] | -0.70 [-1.05, -0.35] |
| pedestrian / range 20–50 m | vggt_shuf/lidar | 1291 | 38 [33, 43] | 2.96 [2.62, 3.54] | +5 [+2, +8] | -0.32 [-0.55, -0.03] |
| pedestrian / ego under 0.5 m/s | vggt_n1/lidar | 257 | 49 [34, 61] | 2.03 [1.26, 3.16] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/lidar | 257 | 53 [37, 63] | 1.77 [1.17, 3.02] | +4 [+1, +5] | -0.27 [-0.49, +0.13] |
| pedestrian / ego under 0.5 m/s | vggt_n4/lidar | 257 | 53 [39, 63] | 1.77 [1.08, 3.10] | +4 [+1, +8] | -0.26 [-0.54, +0.17] |
| pedestrian / ego under 0.5 m/s | vggt_n8/lidar | 257 | 55 [40, 65] | 1.55 [0.88, 2.85] | +6 [+1, +10] | -0.48 [-0.86, +0.10] |
| pedestrian / ego under 0.5 m/s | vggt_s2/lidar | 257 | 53 [40, 63] | 1.65 [1.11, 2.78] | +4 [+2, +8] | -0.38 [-0.64, -0.01] |
| pedestrian / ego under 0.5 m/s | vggt_s4/lidar | 257 | 51 [39, 61] | 1.75 [1.04, 3.10] | +2 [-3, +8] | -0.28 [-0.60, +0.35] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/lidar | 257 | 55 [40, 65] | 1.53 [0.89, 2.83] | +6 [+1, +10] | -0.50 [-0.85, +0.09] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/lidar | 613 | 49 [39, 59] | 2.13 [1.54, 3.03] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/lidar | 613 | 47 [37, 57] | 2.17 [1.57, 3.18] | -2 [-4, +0] | +0.04 [-0.16, +0.28] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/lidar | 613 | 50 [40, 60] | 2.00 [1.42, 3.13] | +1 [-3, +4] | -0.13 [-0.35, +0.19] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/lidar | 613 | 52 [42, 61] | 1.92 [1.38, 2.89] | +3 [-0, +6] | -0.21 [-0.42, +0.12] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/lidar | 613 | 52 [41, 61] | 1.93 [1.33, 2.64] | +2 [-2, +6] | -0.19 [-0.53, +0.10] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/lidar | 613 | 53 [44, 61] | 1.73 [1.29, 2.44] | +4 [-1, +8] | -0.40 [-0.76, -0.02] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/lidar | 613 | 52 [42, 61] | 1.91 [1.36, 2.91] | +3 [-0, +6] | -0.21 [-0.42, +0.12] |
| pedestrian / ego 5 m/s and more | vggt_n1/lidar | 963 | 39 [34, 45] | 2.71 [2.43, 3.21] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/lidar | 963 | 42 [37, 46] | 2.63 [2.36, 3.18] | +2 [+0, +5] | -0.08 [-0.22, +0.09] |
| pedestrian / ego 5 m/s and more | vggt_n4/lidar | 963 | 44 [39, 49] | 2.46 [2.05, 2.84] | +5 [+2, +8] | -0.24 [-0.56, -0.07] |
| pedestrian / ego 5 m/s and more | vggt_n8/lidar | 963 | 45 [41, 50] | 2.35 [2.01, 2.83] | +6 [+3, +9] | -0.35 [-0.61, -0.14] |
| pedestrian / ego 5 m/s and more | vggt_s2/lidar | 963 | 45 [40, 50] | 2.40 [2.01, 2.75] | +6 [+2, +9] | -0.31 [-0.63, -0.15] |
| pedestrian / ego 5 m/s and more | vggt_s4/lidar | 963 | 46 [42, 51] | 2.21 [1.98, 2.45] | +7 [+3, +11] | -0.49 [-0.89, -0.31] |
| pedestrian / ego 5 m/s and more | vggt_shuf/lidar | 963 | 45 [41, 50] | 2.39 [2.03, 2.82] | +6 [+3, +9] | -0.31 [-0.61, -0.12] |
