Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_core`, rows `s12_s2_vggt_58870586a67a_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth_focal | 5207 | 38 [35, 42] | 2.99 [2.66, 3.26] |  |  |
| car / all | vggt_n2/mono_depth_focal | 5207 | 39 [36, 42] | 3.01 [2.66, 3.29] | +1 [-0, +2] | +0.02 [-0.08, +0.07] |
| car / all | vggt_n4/mono_depth_focal | 5207 | 41 [38, 44] | 2.76 [2.44, 3.07] | +3 [+1, +4] | -0.23 [-0.34, -0.12] |
| car / all | vggt_n8/mono_depth_focal | 5207 | 42 [39, 45] | 2.56 [2.28, 2.85] | +4 [+2, +6] | -0.43 [-0.58, -0.27] |
| car / all | vggt_s2/mono_depth_focal | 5207 | 43 [40, 47] | 2.50 [2.23, 2.82] | +5 [+3, +8] | -0.49 [-0.68, -0.29] |
| car / all | vggt_s4/mono_depth_focal | 5207 | 44 [40, 47] | 2.47 [2.18, 2.78] | +5 [+3, +8] | -0.52 [-0.75, -0.29] |
| car / all | vggt_shuf/mono_depth_focal | 5207 | 42 [39, 45] | 2.56 [2.27, 2.84] | +4 [+2, +6] | -0.43 [-0.58, -0.27] |
| car / moving | vggt_n1/mono_depth_focal | 2032 | 36 [32, 40] | 3.14 [2.73, 3.58] |  |  |
| car / moving | vggt_n2/mono_depth_focal | 2032 | 37 [33, 41] | 3.24 [2.80, 3.68] | +1 [-1, +2] | +0.10 [-0.06, +0.24] |
| car / moving | vggt_n4/mono_depth_focal | 2032 | 37 [33, 41] | 3.16 [2.73, 3.72] | +1 [-2, +3] | +0.03 [-0.15, +0.32] |
| car / moving | vggt_n8/mono_depth_focal | 2032 | 37 [33, 41] | 3.27 [2.68, 3.82] | +1 [-2, +3] | +0.13 [-0.16, +0.42] |
| car / moving | vggt_s2/mono_depth_focal | 2032 | 37 [33, 42] | 3.28 [2.79, 3.94] | +1 [-1, +4] | +0.14 [-0.12, +0.53] |
| car / moving | vggt_s4/mono_depth_focal | 2032 | 36 [31, 41] | 3.41 [2.78, 4.15] | -0 [-3, +2] | +0.27 [-0.08, +0.76] |
| car / moving | vggt_shuf/mono_depth_focal | 2032 | 37 [33, 41] | 3.28 [2.70, 3.81] | +0 [-2, +3] | +0.15 [-0.17, +0.42] |
| car / static | vggt_n1/mono_depth_focal | 3162 | 40 [35, 44] | 2.88 [2.38, 3.30] |  |  |
| car / static | vggt_n2/mono_depth_focal | 3162 | 40 [36, 45] | 2.86 [2.39, 3.22] | +1 [-1, +2] | -0.02 [-0.13, +0.05] |
| car / static | vggt_n4/mono_depth_focal | 3162 | 43 [39, 48] | 2.52 [2.14, 2.90] | +4 [+2, +5] | -0.36 [-0.49, -0.21] |
| car / static | vggt_n8/mono_depth_focal | 3162 | 46 [41, 50] | 2.26 [2.00, 2.60] | +6 [+3, +8] | -0.62 [-0.83, -0.35] |
| car / static | vggt_s2/mono_depth_focal | 3162 | 47 [43, 52] | 2.17 [1.87, 2.50] | +8 [+4, +11] | -0.71 [-0.98, -0.40] |
| car / static | vggt_s4/mono_depth_focal | 3162 | 49 [44, 53] | 2.08 [1.81, 2.37] | +9 [+6, +12] | -0.80 [-1.09, -0.47] |
| car / static | vggt_shuf/mono_depth_focal | 3162 | 46 [41, 50] | 2.27 [2.00, 2.59] | +6 [+3, +9] | -0.61 [-0.84, -0.34] |
| car / range 0–20 m | vggt_n1/mono_depth_focal | 1133 | 73 [67, 79] | 1.16 [0.99, 1.41] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth_focal | 1133 | 75 [68, 80] | 1.14 [0.95, 1.34] | +2 [-0, +3] | -0.03 [-0.11, +0.01] |
| car / range 0–20 m | vggt_n4/mono_depth_focal | 1133 | 74 [68, 80] | 1.13 [0.90, 1.35] | +1 [-1, +4] | -0.04 [-0.12, +0.02] |
| car / range 0–20 m | vggt_n8/mono_depth_focal | 1133 | 73 [66, 79] | 1.16 [0.89, 1.39] | -0 [-4, +3] | -0.01 [-0.12, +0.05] |
| car / range 0–20 m | vggt_s2/mono_depth_focal | 1133 | 73 [66, 79] | 1.15 [0.92, 1.38] | -0 [-4, +3] | -0.02 [-0.12, +0.05] |
| car / range 0–20 m | vggt_s4/mono_depth_focal | 1133 | 72 [65, 78] | 1.17 [0.90, 1.38] | -1 [-5, +2] | +0.01 [-0.12, +0.09] |
| car / range 0–20 m | vggt_shuf/mono_depth_focal | 1133 | 73 [66, 79] | 1.16 [0.89, 1.38] | -1 [-4, +3] | -0.01 [-0.12, +0.06] |
| car / range 20–50 m | vggt_n1/mono_depth_focal | 4074 | 29 [26, 31] | 3.81 [3.50, 4.15] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth_focal | 4074 | 29 [26, 32] | 3.81 [3.48, 4.13] | +0 [-1, +1] | +0.00 [-0.09, +0.10] |
| car / range 20–50 m | vggt_n4/mono_depth_focal | 4074 | 31 [28, 34] | 3.58 [3.25, 3.88] | +3 [+1, +4] | -0.23 [-0.40, -0.08] |
| car / range 20–50 m | vggt_n8/mono_depth_focal | 4074 | 34 [31, 37] | 3.36 [2.98, 3.77] | +5 [+3, +7] | -0.45 [-0.68, -0.20] |
| car / range 20–50 m | vggt_s2/mono_depth_focal | 4074 | 35 [31, 38] | 3.26 [2.89, 3.65] | +6 [+4, +9] | -0.55 [-0.83, -0.29] |
| car / range 20–50 m | vggt_s4/mono_depth_focal | 4074 | 36 [32, 39] | 3.22 [2.80, 3.63] | +7 [+4, +10] | -0.59 [-0.92, -0.29] |
| car / range 20–50 m | vggt_shuf/mono_depth_focal | 4074 | 34 [30, 37] | 3.36 [2.99, 3.76] | +5 [+3, +7] | -0.45 [-0.68, -0.20] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 894 | 45 [33, 55] | 2.56 [1.78, 3.60] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 894 | 42 [32, 53] | 2.64 [1.88, 3.76] | -2 [-5, +0] | +0.08 [-0.12, +0.26] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 894 | 42 [31, 53] | 2.67 [1.88, 3.71] | -2 [-6, +0] | +0.10 [-0.09, +0.30] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 894 | 43 [31, 54] | 2.62 [1.83, 3.54] | -2 [-7, +1] | +0.05 [-0.23, +0.24] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 894 | 43 [32, 54] | 2.63 [1.82, 3.65] | -2 [-6, +1] | +0.07 [-0.20, +0.28] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 894 | 42 [31, 54] | 2.59 [1.78, 3.65] | -2 [-7, +1] | +0.03 [-0.26, +0.35] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 894 | 42 [31, 54] | 2.63 [1.82, 3.53] | -2 [-7, +1] | +0.06 [-0.22, +0.25] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 1209 | 37 [32, 42] | 3.11 [2.64, 3.56] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 1209 | 38 [33, 44] | 3.16 [2.62, 3.58] | +1 [-1, +3] | +0.05 [-0.13, +0.21] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 1209 | 39 [34, 44] | 3.00 [2.55, 3.50] | +2 [-0, +4] | -0.11 [-0.33, +0.15] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 1209 | 39 [36, 43] | 2.80 [2.45, 3.23] | +2 [-1, +5] | -0.32 [-0.57, -0.01] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 1209 | 41 [37, 44] | 2.68 [2.41, 3.18] | +3 [+0, +7] | -0.44 [-0.70, -0.09] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 1209 | 43 [38, 47] | 2.59 [2.19, 3.02] | +6 [+3, +8] | -0.53 [-0.82, -0.17] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 1209 | 39 [35, 43] | 2.77 [2.42, 3.23] | +2 [-1, +5] | -0.35 [-0.57, -0.02] |
| car / ego 5 m/s and more | vggt_n1/mono_depth_focal | 3104 | 37 [34, 40] | 3.06 [2.75, 3.39] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth_focal | 3104 | 38 [34, 41] | 3.05 [2.67, 3.41] | +1 [+0, +2] | -0.02 [-0.13, +0.07] |
| car / ego 5 m/s and more | vggt_n4/mono_depth_focal | 3104 | 41 [37, 45] | 2.72 [2.37, 3.08] | +4 [+2, +6] | -0.35 [-0.48, -0.21] |
| car / ego 5 m/s and more | vggt_n8/mono_depth_focal | 3104 | 43 [39, 47] | 2.46 [2.20, 2.85] | +6 [+4, +9] | -0.60 [-0.79, -0.38] |
| car / ego 5 m/s and more | vggt_s2/mono_depth_focal | 3104 | 45 [40, 48] | 2.39 [2.10, 2.82] | +8 [+4, +11] | -0.68 [-0.91, -0.38] |
| car / ego 5 m/s and more | vggt_s4/mono_depth_focal | 3104 | 44 [40, 48] | 2.39 [2.10, 2.81] | +7 [+4, +11] | -0.68 [-0.94, -0.32] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 3104 | 43 [39, 47] | 2.46 [2.19, 2.85] | +6 [+4, +8] | -0.61 [-0.79, -0.38] |
| pedestrian / all | vggt_n1/mono_depth_focal | 1833 | 39 [34, 44] | 2.74 [2.39, 3.14] |  |  |
| pedestrian / all | vggt_n2/mono_depth_focal | 1833 | 41 [36, 45] | 2.69 [2.36, 3.08] | +2 [+0, +3] | -0.05 [-0.18, +0.06] |
| pedestrian / all | vggt_n4/mono_depth_focal | 1833 | 42 [37, 47] | 2.53 [2.15, 2.95] | +4 [+2, +5] | -0.20 [-0.38, -0.08] |
| pedestrian / all | vggt_n8/mono_depth_focal | 1833 | 43 [37, 49] | 2.52 [2.05, 2.97] | +5 [+2, +7] | -0.22 [-0.44, -0.03] |
| pedestrian / all | vggt_s2/mono_depth_focal | 1833 | 44 [39, 49] | 2.44 [2.07, 2.89] | +5 [+3, +8] | -0.30 [-0.48, -0.09] |
| pedestrian / all | vggt_s4/mono_depth_focal | 1833 | 44 [39, 50] | 2.39 [2.02, 2.85] | +6 [+3, +8] | -0.35 [-0.56, -0.14] |
| pedestrian / all | vggt_shuf/mono_depth_focal | 1833 | 43 [37, 49] | 2.51 [2.07, 2.98] | +5 [+2, +7] | -0.23 [-0.44, -0.03] |
| pedestrian / moving | vggt_n1/mono_depth_focal | 1153 | 35 [29, 41] | 3.16 [2.60, 3.74] |  |  |
| pedestrian / moving | vggt_n2/mono_depth_focal | 1153 | 37 [31, 44] | 3.06 [2.53, 3.66] | +2 [+1, +4] | -0.10 [-0.26, +0.03] |
| pedestrian / moving | vggt_n4/mono_depth_focal | 1153 | 39 [32, 45] | 2.89 [2.35, 3.55] | +4 [+2, +6] | -0.27 [-0.49, +0.00] |
| pedestrian / moving | vggt_n8/mono_depth_focal | 1153 | 39 [32, 46] | 2.89 [2.35, 3.44] | +4 [+2, +7] | -0.27 [-0.54, +0.01] |
| pedestrian / moving | vggt_s2/mono_depth_focal | 1153 | 40 [34, 46] | 2.93 [2.37, 3.39] | +5 [+2, +8] | -0.23 [-0.55, +0.02] |
| pedestrian / moving | vggt_s4/mono_depth_focal | 1153 | 40 [33, 46] | 2.86 [2.27, 3.39] | +5 [+1, +8] | -0.30 [-0.63, +0.01] |
| pedestrian / moving | vggt_shuf/mono_depth_focal | 1153 | 39 [32, 46] | 2.90 [2.35, 3.49] | +4 [+1, +7] | -0.26 [-0.54, +0.02] |
| pedestrian / static | vggt_n1/mono_depth_focal | 679 | 45 [39, 51] | 2.25 [1.83, 2.60] |  |  |
| pedestrian / static | vggt_n2/mono_depth_focal | 679 | 46 [40, 52] | 2.22 [1.85, 2.62] | +1 [-1, +4] | -0.03 [-0.21, +0.13] |
| pedestrian / static | vggt_n4/mono_depth_focal | 679 | 48 [42, 53] | 2.09 [1.82, 2.40] | +3 [-1, +7] | -0.16 [-0.38, +0.08] |
| pedestrian / static | vggt_n8/mono_depth_focal | 679 | 50 [43, 56] | 2.00 [1.72, 2.32] | +5 [+1, +8] | -0.25 [-0.47, +0.02] |
| pedestrian / static | vggt_s2/mono_depth_focal | 679 | 51 [45, 57] | 1.97 [1.72, 2.32] | +6 [+1, +10] | -0.28 [-0.52, -0.00] |
| pedestrian / static | vggt_s4/mono_depth_focal | 679 | 53 [46, 58] | 1.87 [1.59, 2.18] | +8 [+4, +11] | -0.38 [-0.59, -0.14] |
| pedestrian / static | vggt_shuf/mono_depth_focal | 679 | 50 [44, 56] | 1.99 [1.72, 2.34] | +5 [+1, +8] | -0.26 [-0.47, +0.02] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth_focal | 542 | 63 [54, 71] | 1.43 [1.17, 1.75] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth_focal | 542 | 69 [61, 77] | 1.29 [1.10, 1.54] | +6 [+3, +10] | -0.14 [-0.28, -0.01] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth_focal | 542 | 68 [59, 75] | 1.19 [1.03, 1.52] | +5 [+2, +9] | -0.23 [-0.39, -0.05] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth_focal | 542 | 69 [59, 77] | 1.15 [0.95, 1.44] | +6 [+1, +11] | -0.28 [-0.44, -0.05] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth_focal | 542 | 69 [59, 77] | 1.16 [0.88, 1.61] | +6 [+1, +10] | -0.27 [-0.41, +0.00] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth_focal | 542 | 67 [57, 76] | 1.20 [0.95, 1.58] | +4 [-0, +9] | -0.22 [-0.38, -0.02] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth_focal | 542 | 70 [60, 78] | 1.15 [0.94, 1.43] | +7 [+2, +11] | -0.28 [-0.44, -0.06] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth_focal | 1291 | 29 [23, 33] | 3.62 [3.15, 4.00] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth_focal | 1291 | 29 [24, 33] | 3.57 [3.16, 4.10] | +0 [-2, +2] | -0.05 [-0.17, +0.11] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth_focal | 1291 | 31 [27, 36] | 3.46 [2.97, 3.90] | +3 [+1, +5] | -0.17 [-0.37, +0.03] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth_focal | 1291 | 32 [27, 38] | 3.35 [2.97, 3.82] | +4 [+1, +7] | -0.28 [-0.48, +0.02] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth_focal | 1291 | 34 [29, 39] | 3.22 [2.85, 3.61] | +5 [+2, +8] | -0.40 [-0.61, -0.17] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth_focal | 1291 | 35 [30, 40] | 3.12 [2.75, 3.47] | +7 [+3, +10] | -0.51 [-0.74, -0.21] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth_focal | 1291 | 32 [27, 38] | 3.33 [2.98, 3.84] | +4 [+1, +7] | -0.30 [-0.48, +0.02] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 257 | 44 [31, 57] | 2.40 [1.60, 3.22] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 257 | 47 [34, 60] | 2.15 [1.39, 2.89] | +3 [+1, +6] | -0.26 [-0.47, +0.00] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 257 | 51 [38, 61] | 1.97 [1.30, 2.99] | +6 [+2, +9] | -0.44 [-0.65, -0.09] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 257 | 52 [38, 63] | 1.86 [1.20, 2.81] | +7 [+1, +12] | -0.55 [-0.91, -0.06] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 257 | 51 [37, 62] | 1.97 [1.41, 2.77] | +6 [+1, +11] | -0.43 [-0.67, -0.05] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 257 | 47 [35, 61] | 2.11 [1.40, 3.08] | +3 [-3, +10] | -0.30 [-0.60, +0.19] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 257 | 52 [38, 63] | 1.84 [1.23, 2.79] | +7 [+1, +12] | -0.57 [-0.89, -0.06] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 613 | 48 [37, 58] | 2.17 [1.54, 3.07] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 613 | 50 [39, 60] | 2.02 [1.52, 2.96] | +2 [+1, +4] | -0.14 [-0.25, +0.13] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 613 | 51 [39, 61] | 1.97 [1.45, 2.82] | +3 [-0, +6] | -0.20 [-0.39, +0.05] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 613 | 52 [41, 62] | 1.83 [1.40, 2.90] | +5 [+1, +9] | -0.34 [-0.48, +0.12] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 613 | 52 [42, 63] | 1.87 [1.39, 2.80] | +5 [-0, +10] | -0.29 [-0.59, +0.07] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 613 | 52 [41, 62] | 1.85 [1.40, 2.63] | +5 [-1, +10] | -0.32 [-0.69, +0.08] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 613 | 52 [41, 62] | 1.82 [1.39, 2.80] | +4 [+1, +9] | -0.35 [-0.49, +0.12] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth_focal | 963 | 31 [27, 36] | 3.16 [2.79, 3.67] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth_focal | 963 | 33 [28, 38] | 3.18 [2.86, 3.63] | +2 [-1, +4] | +0.02 [-0.14, +0.13] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth_focal | 963 | 35 [30, 39] | 2.98 [2.65, 3.47] | +3 [+1, +6] | -0.18 [-0.47, +0.08] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth_focal | 963 | 35 [31, 40] | 3.03 [2.68, 3.39] | +4 [+0, +7] | -0.13 [-0.42, +0.12] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth_focal | 963 | 37 [33, 41] | 2.89 [2.74, 3.27] | +6 [+2, +9] | -0.26 [-0.55, +0.02] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth_focal | 963 | 39 [34, 43] | 2.86 [2.51, 3.19] | +7 [+3, +11] | -0.30 [-0.67, -0.00] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 963 | 36 [31, 40] | 3.04 [2.68, 3.35] | +4 [+1, +7] | -0.12 [-0.41, +0.14] |
