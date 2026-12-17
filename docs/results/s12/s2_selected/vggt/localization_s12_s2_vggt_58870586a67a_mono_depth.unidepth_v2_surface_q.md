Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`surface_q`, rows `s12_s2_vggt_58870586a67a_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth.unidepth_v2 | 5207 | 33 [29, 36] | 3.54 [3.17, 4.00] |  |  |
| car / all | vggt_n2/mono_depth.unidepth_v2 | 5207 | 32 [29, 36] | 3.55 [3.24, 3.94] | -0 [-1, +1] | +0.01 [-0.09, +0.10] |
| car / all | vggt_n4/mono_depth.unidepth_v2 | 5207 | 33 [30, 37] | 3.40 [3.04, 3.78] | +1 [-1, +2] | -0.14 [-0.29, -0.03] |
| car / all | vggt_n8/mono_depth.unidepth_v2 | 5207 | 36 [32, 39] | 3.21 [2.90, 3.53] | +3 [+1, +5] | -0.33 [-0.56, -0.18] |
| car / all | vggt_s2/mono_depth.unidepth_v2 | 5207 | 38 [35, 42] | 2.96 [2.64, 3.31] | +6 [+3, +8] | -0.58 [-0.84, -0.40] |
| car / all | vggt_s4/mono_depth.unidepth_v2 | 5207 | 41 [37, 44] | 2.71 [2.40, 3.10] | +8 [+5, +11] | -0.83 [-1.13, -0.58] |
| car / all | vggt_shuf/mono_depth.unidepth_v2 | 5207 | 36 [32, 39] | 3.21 [2.89, 3.52] | +3 [+1, +5] | -0.33 [-0.55, -0.18] |
| car / moving | vggt_n1/mono_depth.unidepth_v2 | 2032 | 34 [30, 38] | 3.57 [3.09, 4.08] |  |  |
| car / moving | vggt_n2/mono_depth.unidepth_v2 | 2032 | 33 [28, 37] | 3.69 [3.25, 4.29] | -1 [-2, +0] | +0.11 [-0.08, +0.34] |
| car / moving | vggt_n4/mono_depth.unidepth_v2 | 2032 | 32 [28, 36] | 3.68 [3.20, 4.29] | -2 [-4, +1] | +0.11 [-0.12, +0.44] |
| car / moving | vggt_n8/mono_depth.unidepth_v2 | 2032 | 33 [29, 38] | 3.69 [3.25, 4.29] | -1 [-3, +2] | +0.11 [-0.19, +0.46] |
| car / moving | vggt_s2/mono_depth.unidepth_v2 | 2032 | 34 [30, 39] | 3.64 [3.10, 4.17] | +0 [-2, +3] | +0.06 [-0.30, +0.42] |
| car / moving | vggt_s4/mono_depth.unidepth_v2 | 2032 | 36 [31, 41] | 3.47 [2.90, 4.16] | +2 [-1, +6] | -0.11 [-0.49, +0.38] |
| car / moving | vggt_shuf/mono_depth.unidepth_v2 | 2032 | 33 [29, 38] | 3.70 [3.24, 4.29] | -0 [-3, +2] | +0.13 [-0.20, +0.47] |
| car / static | vggt_n1/mono_depth.unidepth_v2 | 3162 | 32 [27, 37] | 3.50 [3.06, 4.10] |  |  |
| car / static | vggt_n2/mono_depth.unidepth_v2 | 3162 | 32 [27, 38] | 3.46 [3.03, 3.94] | +0 [-1, +1] | -0.04 [-0.17, +0.04] |
| car / static | vggt_n4/mono_depth.unidepth_v2 | 3162 | 34 [29, 39] | 3.22 [2.84, 3.72] | +2 [+1, +4] | -0.28 [-0.46, -0.16] |
| car / static | vggt_n8/mono_depth.unidepth_v2 | 3162 | 37 [33, 42] | 2.95 [2.58, 3.36] | +5 [+3, +7] | -0.55 [-0.81, -0.39] |
| car / static | vggt_s2/mono_depth.unidepth_v2 | 3162 | 41 [36, 45] | 2.64 [2.28, 3.04] | +9 [+6, +11] | -0.86 [-1.18, -0.64] |
| car / static | vggt_s4/mono_depth.unidepth_v2 | 3162 | 44 [39, 48] | 2.37 [2.12, 2.76] | +12 [+8, +15] | -1.13 [-1.49, -0.84] |
| car / static | vggt_shuf/mono_depth.unidepth_v2 | 3162 | 37 [33, 42] | 2.95 [2.58, 3.35] | +5 [+3, +7] | -0.55 [-0.81, -0.39] |
| car / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 1133 | 75 [70, 81] | 1.26 [1.12, 1.42] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 1133 | 75 [69, 80] | 1.25 [1.13, 1.46] | -1 [-2, +1] | -0.01 [-0.06, +0.06] |
| car / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 1133 | 74 [69, 80] | 1.29 [1.14, 1.47] | -1 [-3, +1] | +0.03 [-0.06, +0.11] |
| car / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 1133 | 75 [70, 80] | 1.31 [1.16, 1.45] | -0 [-3, +2] | +0.04 [-0.06, +0.13] |
| car / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 1133 | 76 [70, 81] | 1.31 [1.14, 1.46] | +0 [-2, +3] | +0.05 [-0.05, +0.14] |
| car / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 1133 | 75 [70, 81] | 1.31 [1.14, 1.48] | +0 [-2, +2] | +0.04 [-0.08, +0.15] |
| car / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 1133 | 75 [70, 80] | 1.31 [1.16, 1.45] | -0 [-3, +2] | +0.04 [-0.06, +0.13] |
| car / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 4074 | 21 [18, 24] | 4.48 [4.16, 4.92] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 4074 | 21 [18, 24] | 4.53 [4.12, 4.93] | -0 [-1, +1] | +0.05 [-0.09, +0.17] |
| car / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 4074 | 22 [19, 25] | 4.29 [3.97, 4.71] | +1 [-0, +3] | -0.19 [-0.35, -0.04] |
| car / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 4074 | 25 [22, 28] | 4.04 [3.68, 4.52] | +4 [+2, +6] | -0.44 [-0.69, -0.23] |
| car / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 4074 | 28 [24, 31] | 3.80 [3.43, 4.26] | +7 [+4, +9] | -0.68 [-1.00, -0.44] |
| car / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 4074 | 31 [27, 35] | 3.51 [3.12, 3.99] | +10 [+7, +13] | -0.97 [-1.33, -0.68] |
| car / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 4074 | 25 [22, 28] | 4.03 [3.69, 4.52] | +4 [+2, +6] | -0.45 [-0.69, -0.23] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 894 | 37 [28, 47] | 3.44 [2.28, 4.83] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 894 | 36 [27, 45] | 3.53 [2.38, 4.77] | -1 [-3, +1] | +0.09 [-0.13, +0.24] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 894 | 37 [28, 45] | 3.47 [2.30, 4.74] | -0 [-2, +2] | +0.04 [-0.35, +0.21] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 894 | 36 [27, 45] | 3.45 [2.23, 4.69] | -1 [-2, +1] | +0.01 [-0.37, +0.17] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 894 | 37 [28, 46] | 3.39 [2.22, 4.77] | +0 [-2, +2] | -0.04 [-0.33, +0.16] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 894 | 37 [28, 46] | 3.43 [2.22, 4.93] | -0 [-2, +2] | -0.01 [-0.35, +0.26] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 894 | 36 [27, 45] | 3.45 [2.24, 4.72] | -1 [-2, +1] | +0.01 [-0.37, +0.17] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 1209 | 35 [31, 40] | 3.26 [2.80, 3.78] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 1209 | 35 [30, 40] | 3.22 [2.75, 3.73] | +0 [-2, +2] | -0.04 [-0.20, +0.10] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 1209 | 35 [30, 40] | 3.12 [2.60, 3.72] | +0 [-3, +3] | -0.14 [-0.38, +0.08] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 1209 | 37 [32, 42] | 3.09 [2.59, 3.54] | +2 [-1, +6] | -0.17 [-0.44, +0.10] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 1209 | 38 [34, 44] | 2.82 [2.47, 3.36] | +3 [-0, +7] | -0.45 [-0.69, -0.13] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 1209 | 40 [35, 45] | 2.71 [2.30, 3.30] | +5 [+1, +9] | -0.55 [-0.80, -0.24] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 1209 | 37 [32, 42] | 3.10 [2.61, 3.55] | +2 [-2, +6] | -0.17 [-0.45, +0.10] |
| car / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 3104 | 31 [26, 35] | 3.69 [3.24, 4.18] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 3104 | 31 [26, 35] | 3.71 [3.29, 4.13] | -0 [-1, +1] | +0.02 [-0.13, +0.14] |
| car / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 3104 | 32 [28, 36] | 3.51 [3.12, 3.95] | +1 [-0, +3] | -0.18 [-0.38, -0.02] |
| car / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 3104 | 35 [31, 39] | 3.22 [2.86, 3.58] | +4 [+2, +7] | -0.47 [-0.76, -0.25] |
| car / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 3104 | 39 [34, 43] | 2.93 [2.57, 3.31] | +8 [+5, +11] | -0.76 [-1.10, -0.47] |
| car / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 3104 | 42 [37, 46] | 2.58 [2.27, 3.04] | +11 [+8, +15] | -1.11 [-1.50, -0.75] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 3104 | 35 [31, 39] | 3.22 [2.86, 3.58] | +4 [+2, +7] | -0.47 [-0.76, -0.25] |
| pedestrian / all | vggt_n1/mono_depth.unidepth_v2 | 1833 | 46 [41, 52] | 2.21 [1.90, 2.58] |  |  |
| pedestrian / all | vggt_n2/mono_depth.unidepth_v2 | 1833 | 46 [41, 52] | 2.19 [1.92, 2.53] | +0 [-1, +2] | -0.02 [-0.12, +0.06] |
| pedestrian / all | vggt_n4/mono_depth.unidepth_v2 | 1833 | 49 [44, 55] | 2.06 [1.76, 2.39] | +3 [+1, +5] | -0.15 [-0.29, -0.04] |
| pedestrian / all | vggt_n8/mono_depth.unidepth_v2 | 1833 | 50 [44, 55] | 2.01 [1.71, 2.38] | +4 [+1, +6] | -0.20 [-0.34, -0.06] |
| pedestrian / all | vggt_s2/mono_depth.unidepth_v2 | 1833 | 50 [45, 56] | 1.98 [1.68, 2.33] | +4 [+2, +6] | -0.23 [-0.35, -0.07] |
| pedestrian / all | vggt_s4/mono_depth.unidepth_v2 | 1833 | 52 [46, 57] | 1.89 [1.65, 2.25] | +5 [+3, +8] | -0.31 [-0.46, -0.15] |
| pedestrian / all | vggt_shuf/mono_depth.unidepth_v2 | 1833 | 50 [44, 55] | 2.01 [1.71, 2.37] | +4 [+1, +6] | -0.20 [-0.34, -0.05] |
| pedestrian / moving | vggt_n1/mono_depth.unidepth_v2 | 1153 | 43 [35, 51] | 2.50 [1.97, 3.15] |  |  |
| pedestrian / moving | vggt_n2/mono_depth.unidepth_v2 | 1153 | 43 [36, 51] | 2.37 [1.95, 3.05] | +1 [-1, +3] | -0.14 [-0.23, +0.04] |
| pedestrian / moving | vggt_n4/mono_depth.unidepth_v2 | 1153 | 46 [39, 54] | 2.24 [1.78, 2.94] | +4 [+2, +6] | -0.26 [-0.43, -0.11] |
| pedestrian / moving | vggt_n8/mono_depth.unidepth_v2 | 1153 | 46 [38, 53] | 2.28 [1.81, 3.02] | +3 [-0, +6] | -0.23 [-0.41, +0.01] |
| pedestrian / moving | vggt_s2/mono_depth.unidepth_v2 | 1153 | 46 [38, 54] | 2.26 [1.82, 2.89] | +4 [+0, +6] | -0.24 [-0.50, -0.03] |
| pedestrian / moving | vggt_s4/mono_depth.unidepth_v2 | 1153 | 49 [41, 56] | 2.10 [1.71, 2.61] | +6 [+2, +9] | -0.41 [-0.72, -0.13] |
| pedestrian / moving | vggt_shuf/mono_depth.unidepth_v2 | 1153 | 46 [38, 53] | 2.29 [1.81, 3.01] | +3 [-0, +6] | -0.21 [-0.40, +0.01] |
| pedestrian / static | vggt_n1/mono_depth.unidepth_v2 | 679 | 52 [47, 59] | 1.85 [1.55, 2.17] |  |  |
| pedestrian / static | vggt_n2/mono_depth.unidepth_v2 | 679 | 52 [45, 58] | 1.92 [1.64, 2.24] | -1 [-4, +2] | +0.06 [-0.11, +0.25] |
| pedestrian / static | vggt_n4/mono_depth.unidepth_v2 | 679 | 54 [47, 60] | 1.80 [1.52, 2.19] | +2 [-2, +6] | -0.06 [-0.27, +0.19] |
| pedestrian / static | vggt_n8/mono_depth.unidepth_v2 | 679 | 57 [51, 63] | 1.65 [1.39, 1.93] | +5 [+1, +8] | -0.20 [-0.40, -0.01] |
| pedestrian / static | vggt_s2/mono_depth.unidepth_v2 | 679 | 57 [51, 63] | 1.64 [1.31, 1.97] | +5 [+1, +8] | -0.21 [-0.44, -0.01] |
| pedestrian / static | vggt_s4/mono_depth.unidepth_v2 | 679 | 57 [50, 63] | 1.69 [1.35, 1.98] | +5 [+0, +8] | -0.16 [-0.37, +0.01] |
| pedestrian / static | vggt_shuf/mono_depth.unidepth_v2 | 679 | 57 [51, 63] | 1.66 [1.38, 1.92] | +5 [+0, +8] | -0.20 [-0.39, -0.02] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 542 | 75 [68, 81] | 1.25 [1.04, 1.46] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 542 | 76 [70, 82] | 1.12 [0.95, 1.34] | +1 [-1, +4] | -0.13 [-0.21, -0.05] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 542 | 80 [73, 85] | 1.04 [0.88, 1.27] | +5 [+1, +8] | -0.21 [-0.33, -0.07] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 542 | 80 [73, 85] | 0.91 [0.78, 1.12] | +5 [+0, +9] | -0.34 [-0.47, -0.16] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 542 | 80 [75, 85] | 0.89 [0.75, 1.13] | +6 [+1, +10] | -0.35 [-0.51, -0.15] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 542 | 80 [75, 85] | 0.94 [0.79, 1.15] | +5 [+1, +10] | -0.31 [-0.46, -0.11] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 542 | 80 [73, 85] | 0.92 [0.78, 1.13] | +5 [+0, +9] | -0.33 [-0.47, -0.16] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 1291 | 34 [29, 40] | 3.12 [2.65, 3.78] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 1291 | 34 [29, 39] | 3.06 [2.69, 3.77] | -0 [-2, +1] | -0.06 [-0.16, +0.14] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 1291 | 36 [31, 42] | 2.96 [2.47, 3.47] | +2 [+0, +4] | -0.16 [-0.39, +0.01] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 1291 | 37 [32, 43] | 2.98 [2.47, 3.50] | +3 [+0, +6] | -0.14 [-0.42, +0.10] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 1291 | 38 [32, 43] | 2.85 [2.48, 3.31] | +3 [+1, +6] | -0.27 [-0.56, +0.04] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 1291 | 40 [35, 44] | 2.69 [2.34, 3.12] | +5 [+2, +9] | -0.44 [-0.83, -0.08] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 1291 | 38 [32, 43] | 2.97 [2.50, 3.50] | +3 [+0, +7] | -0.15 [-0.42, +0.10] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 257 | 57 [36, 75] | 1.73 [1.18, 2.60] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 257 | 60 [40, 76] | 1.64 [1.10, 2.71] | +3 [+0, +5] | -0.09 [-0.19, +0.08] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 257 | 58 [39, 76] | 1.71 [1.14, 2.47] | +2 [-1, +4] | -0.02 [-0.20, +0.14] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 257 | 60 [40, 77] | 1.65 [1.08, 2.54] | +3 [-2, +6] | -0.08 [-0.32, +0.13] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 257 | 61 [42, 77] | 1.65 [1.11, 2.51] | +4 [-1, +8] | -0.08 [-0.35, +0.11] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 257 | 60 [40, 77] | 1.69 [1.25, 2.45] | +3 [-2, +7] | -0.04 [-0.31, +0.17] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 257 | 60 [40, 77] | 1.65 [1.05, 2.54] | +3 [-2, +6] | -0.08 [-0.31, +0.12] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 613 | 53 [43, 62] | 1.86 [1.53, 2.62] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 613 | 51 [41, 60] | 1.88 [1.61, 2.61] | -2 [-4, -0] | +0.02 [-0.11, +0.22] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 613 | 54 [44, 63] | 1.77 [1.46, 2.41] | +1 [-2, +4] | -0.09 [-0.28, +0.06] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 613 | 55 [45, 63] | 1.73 [1.36, 2.45] | +2 [-2, +6] | -0.14 [-0.38, +0.10] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 613 | 56 [46, 64] | 1.63 [1.25, 2.32] | +2 [-2, +6] | -0.24 [-0.47, +0.07] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 613 | 57 [48, 65] | 1.58 [1.27, 2.17] | +4 [-1, +9] | -0.29 [-0.60, -0.01] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 613 | 55 [45, 64] | 1.71 [1.36, 2.41] | +2 [-2, +5] | -0.16 [-0.36, +0.10] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 963 | 39 [33, 44] | 2.62 [2.26, 3.25] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 963 | 40 [34, 45] | 2.60 [2.22, 3.06] | +1 [-2, +3] | -0.03 [-0.26, +0.09] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 963 | 43 [38, 49] | 2.43 [2.08, 2.84] | +4 [+2, +7] | -0.19 [-0.49, +0.03] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 963 | 44 [38, 49] | 2.35 [2.06, 2.81] | +5 [+2, +8] | -0.28 [-0.55, -0.01] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 963 | 44 [39, 49] | 2.36 [2.04, 2.82] | +5 [+2, +8] | -0.27 [-0.55, -0.00] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 963 | 46 [42, 50] | 2.26 [1.97, 2.53] | +7 [+3, +11] | -0.36 [-0.78, -0.09] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 963 | 44 [38, 49] | 2.37 [2.04, 2.80] | +5 [+2, +8] | -0.25 [-0.54, -0.00] |
