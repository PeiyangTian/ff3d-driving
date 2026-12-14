Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_core`, rows `s12_s2_vggt_58870586a67a_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth.unidepth_v2 | 5207 | 42 [39, 45] | 2.67 [2.36, 2.98] |  |  |
| car / all | vggt_n2/mono_depth.unidepth_v2 | 5207 | 42 [39, 45] | 2.65 [2.36, 2.96] | +0 [-1, +1] | -0.02 [-0.10, +0.07] |
| car / all | vggt_n4/mono_depth.unidepth_v2 | 5207 | 45 [42, 48] | 2.42 [2.16, 2.71] | +3 [+2, +4] | -0.25 [-0.35, -0.11] |
| car / all | vggt_n8/mono_depth.unidepth_v2 | 5207 | 48 [45, 51] | 2.18 [1.93, 2.47] | +6 [+4, +8] | -0.49 [-0.64, -0.30] |
| car / all | vggt_s2/mono_depth.unidepth_v2 | 5207 | 50 [46, 53] | 2.03 [1.83, 2.35] | +8 [+6, +10] | -0.64 [-0.80, -0.41] |
| car / all | vggt_s4/mono_depth.unidepth_v2 | 5207 | 49 [46, 53] | 2.04 [1.77, 2.30] | +8 [+5, +10] | -0.62 [-0.84, -0.41] |
| car / all | vggt_shuf/mono_depth.unidepth_v2 | 5207 | 48 [45, 51] | 2.19 [1.93, 2.47] | +6 [+4, +8] | -0.48 [-0.64, -0.30] |
| car / moving | vggt_n1/mono_depth.unidepth_v2 | 2032 | 38 [34, 41] | 3.06 [2.68, 3.48] |  |  |
| car / moving | vggt_n2/mono_depth.unidepth_v2 | 2032 | 37 [33, 40] | 3.05 [2.72, 3.57] | -1 [-2, +0] | -0.01 [-0.13, +0.17] |
| car / moving | vggt_n4/mono_depth.unidepth_v2 | 2032 | 39 [35, 42] | 2.98 [2.61, 3.47] | +1 [-1, +3] | -0.08 [-0.30, +0.14] |
| car / moving | vggt_n8/mono_depth.unidepth_v2 | 2032 | 39 [36, 43] | 3.08 [2.53, 3.56] | +2 [-1, +4] | +0.02 [-0.31, +0.31] |
| car / moving | vggt_s2/mono_depth.unidepth_v2 | 2032 | 40 [36, 44] | 3.01 [2.55, 3.65] | +2 [-1, +5] | -0.05 [-0.37, +0.32] |
| car / moving | vggt_s4/mono_depth.unidepth_v2 | 2032 | 39 [35, 43] | 3.22 [2.62, 3.91] | +1 [-2, +4] | +0.16 [-0.23, +0.57] |
| car / moving | vggt_shuf/mono_depth.unidepth_v2 | 2032 | 39 [36, 43] | 3.09 [2.54, 3.58] | +2 [-1, +4] | +0.03 [-0.32, +0.32] |
| car / static | vggt_n1/mono_depth.unidepth_v2 | 3162 | 45 [40, 49] | 2.39 [2.07, 2.82] |  |  |
| car / static | vggt_n2/mono_depth.unidepth_v2 | 3162 | 45 [41, 50] | 2.35 [2.01, 2.79] | +1 [-1, +2] | -0.04 [-0.14, +0.04] |
| car / static | vggt_n4/mono_depth.unidepth_v2 | 3162 | 49 [45, 53] | 2.09 [1.78, 2.54] | +4 [+3, +6] | -0.29 [-0.44, -0.17] |
| car / static | vggt_n8/mono_depth.unidepth_v2 | 3162 | 53 [48, 57] | 1.76 [1.57, 2.13] | +8 [+6, +11] | -0.62 [-0.84, -0.45] |
| car / static | vggt_s2/mono_depth.unidepth_v2 | 3162 | 56 [51, 60] | 1.64 [1.45, 1.92] | +11 [+9, +14] | -0.75 [-1.02, -0.55] |
| car / static | vggt_s4/mono_depth.unidepth_v2 | 3162 | 56 [52, 61] | 1.58 [1.34, 1.85] | +12 [+9, +15] | -0.81 [-1.11, -0.61] |
| car / static | vggt_shuf/mono_depth.unidepth_v2 | 3162 | 53 [48, 57] | 1.77 [1.56, 2.16] | +8 [+6, +11] | -0.62 [-0.84, -0.45] |
| car / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 1133 | 73 [67, 78] | 1.17 [0.97, 1.39] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 1133 | 73 [68, 79] | 1.12 [0.91, 1.32] | +1 [-1, +2] | -0.05 [-0.13, -0.01] |
| car / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 1133 | 76 [70, 81] | 1.07 [0.84, 1.21] | +3 [+0, +6] | -0.10 [-0.22, -0.03] |
| car / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 1133 | 77 [71, 81] | 1.05 [0.82, 1.21] | +4 [+1, +7] | -0.13 [-0.26, -0.04] |
| car / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 1133 | 78 [72, 82] | 1.05 [0.80, 1.19] | +5 [+2, +8] | -0.12 [-0.26, -0.04] |
| car / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 1133 | 77 [71, 82] | 1.06 [0.82, 1.20] | +4 [+1, +8] | -0.12 [-0.27, -0.03] |
| car / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 1133 | 77 [71, 81] | 1.04 [0.82, 1.22] | +4 [+1, +7] | -0.13 [-0.26, -0.03] |
| car / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 4074 | 33 [30, 36] | 3.43 [3.09, 3.78] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 4074 | 33 [30, 36] | 3.40 [3.07, 3.77] | -0 [-1, +1] | -0.03 [-0.10, +0.10] |
| car / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 4074 | 36 [33, 39] | 3.20 [2.85, 3.56] | +3 [+1, +4] | -0.23 [-0.38, -0.07] |
| car / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 4074 | 39 [36, 43] | 2.96 [2.55, 3.30] | +6 [+4, +8] | -0.47 [-0.68, -0.28] |
| car / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 4074 | 42 [38, 45] | 2.72 [2.39, 3.22] | +9 [+6, +11] | -0.71 [-0.93, -0.44] |
| car / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 4074 | 42 [38, 46] | 2.64 [2.28, 3.14] | +9 [+6, +11] | -0.79 [-1.03, -0.51] |
| car / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 4074 | 40 [36, 43] | 2.96 [2.56, 3.31] | +6 [+4, +8] | -0.47 [-0.68, -0.28] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 894 | 48 [38, 57] | 2.26 [1.49, 3.78] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 894 | 47 [37, 56] | 2.38 [1.56, 3.86] | -1 [-3, -0] | +0.12 [-0.13, +0.28] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 894 | 46 [36, 57] | 2.32 [1.51, 3.75] | -2 [-4, -0] | +0.06 [-0.27, +0.25] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 894 | 48 [38, 58] | 2.19 [1.51, 3.56] | -0 [-2, +1] | -0.07 [-0.38, +0.13] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 894 | 47 [37, 58] | 2.28 [1.45, 3.56] | -1 [-3, +1] | +0.02 [-0.37, +0.17] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 894 | 47 [38, 57] | 2.31 [1.33, 3.70] | -1 [-2, +1] | +0.05 [-0.37, +0.20] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 894 | 48 [38, 58] | 2.19 [1.52, 3.55] | -0 [-2, +1] | -0.07 [-0.39, +0.12] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 1209 | 42 [38, 46] | 2.64 [2.23, 2.96] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 1209 | 42 [37, 46] | 2.65 [2.22, 3.03] | -0 [-2, +2] | +0.01 [-0.16, +0.20] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 1209 | 44 [39, 49] | 2.46 [2.06, 2.87] | +2 [-1, +5] | -0.18 [-0.38, +0.09] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 1209 | 46 [41, 51] | 2.27 [1.96, 2.76] | +4 [+1, +7] | -0.36 [-0.57, -0.01] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 1209 | 47 [42, 52] | 2.22 [1.86, 2.69] | +5 [+2, +8] | -0.42 [-0.61, -0.08] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 1209 | 48 [43, 53] | 2.11 [1.79, 2.47] | +6 [+3, +9] | -0.53 [-0.71, -0.27] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 1209 | 46 [41, 51] | 2.28 [1.91, 2.78] | +4 [+1, +7] | -0.36 [-0.57, -0.00] |
| car / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 3104 | 40 [37, 43] | 2.74 [2.45, 3.09] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 3104 | 41 [37, 44] | 2.71 [2.42, 3.04] | +1 [-0, +2] | -0.03 [-0.15, +0.05] |
| car / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 3104 | 45 [41, 48] | 2.44 [2.14, 2.79] | +5 [+3, +6] | -0.30 [-0.47, -0.15] |
| car / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 3104 | 48 [44, 52] | 2.13 [1.84, 2.53] | +8 [+6, +10] | -0.61 [-0.82, -0.40] |
| car / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 3104 | 51 [47, 55] | 1.95 [1.76, 2.31] | +11 [+9, +14] | -0.79 [-1.05, -0.56] |
| car / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 3104 | 51 [46, 55] | 1.96 [1.70, 2.29] | +11 [+8, +14] | -0.78 [-1.06, -0.55] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 3104 | 48 [44, 52] | 2.15 [1.85, 2.53] | +8 [+6, +10] | -0.58 [-0.82, -0.40] |
| pedestrian / all | vggt_n1/mono_depth.unidepth_v2 | 1833 | 43 [39, 47] | 2.37 [2.15, 2.69] |  |  |
| pedestrian / all | vggt_n2/mono_depth.unidepth_v2 | 1833 | 45 [41, 49] | 2.30 [2.06, 2.62] | +2 [+0, +4] | -0.07 [-0.17, +0.02] |
| pedestrian / all | vggt_n4/mono_depth.unidepth_v2 | 1833 | 47 [42, 51] | 2.19 [1.93, 2.55] | +3 [+1, +6] | -0.18 [-0.31, -0.04] |
| pedestrian / all | vggt_n8/mono_depth.unidepth_v2 | 1833 | 49 [43, 53] | 2.10 [1.82, 2.48] | +5 [+2, +8] | -0.26 [-0.43, -0.06] |
| pedestrian / all | vggt_s2/mono_depth.unidepth_v2 | 1833 | 48 [43, 53] | 2.10 [1.84, 2.56] | +5 [+2, +8] | -0.27 [-0.42, -0.02] |
| pedestrian / all | vggt_s4/mono_depth.unidepth_v2 | 1833 | 48 [43, 53] | 2.08 [1.83, 2.46] | +5 [+2, +8] | -0.29 [-0.46, -0.08] |
| pedestrian / all | vggt_shuf/mono_depth.unidepth_v2 | 1833 | 48 [43, 53] | 2.10 [1.83, 2.50] | +5 [+2, +8] | -0.26 [-0.43, -0.07] |
| pedestrian / moving | vggt_n1/mono_depth.unidepth_v2 | 1153 | 37 [32, 42] | 2.81 [2.41, 3.39] |  |  |
| pedestrian / moving | vggt_n2/mono_depth.unidepth_v2 | 1153 | 40 [35, 46] | 2.68 [2.23, 3.29] | +3 [+1, +5] | -0.13 [-0.27, +0.11] |
| pedestrian / moving | vggt_n4/mono_depth.unidepth_v2 | 1153 | 42 [35, 48] | 2.61 [2.14, 3.18] | +5 [+2, +7] | -0.20 [-0.41, -0.04] |
| pedestrian / moving | vggt_n8/mono_depth.unidepth_v2 | 1153 | 42 [36, 48] | 2.67 [2.15, 3.27] | +5 [+2, +8] | -0.14 [-0.40, +0.07] |
| pedestrian / moving | vggt_s2/mono_depth.unidepth_v2 | 1153 | 42 [36, 48] | 2.65 [2.16, 3.19] | +5 [+1, +9] | -0.16 [-0.44, +0.06] |
| pedestrian / moving | vggt_s4/mono_depth.unidepth_v2 | 1153 | 43 [36, 48] | 2.56 [2.10, 3.03] | +6 [+1, +9] | -0.25 [-0.62, +0.02] |
| pedestrian / moving | vggt_shuf/mono_depth.unidepth_v2 | 1153 | 42 [36, 49] | 2.69 [2.15, 3.26] | +5 [+2, +9] | -0.12 [-0.40, +0.06] |
| pedestrian / static | vggt_n1/mono_depth.unidepth_v2 | 679 | 54 [48, 60] | 1.86 [1.45, 2.15] |  |  |
| pedestrian / static | vggt_n2/mono_depth.unidepth_v2 | 679 | 53 [47, 59] | 1.86 [1.58, 2.18] | -0 [-4, +3] | +0.00 [-0.15, +0.20] |
| pedestrian / static | vggt_n4/mono_depth.unidepth_v2 | 679 | 55 [49, 60] | 1.78 [1.44, 2.01] | +1 [-4, +7] | -0.08 [-0.28, +0.19] |
| pedestrian / static | vggt_n8/mono_depth.unidepth_v2 | 679 | 59 [53, 65] | 1.59 [1.40, 1.87] | +5 [-1, +11] | -0.26 [-0.41, +0.03] |
| pedestrian / static | vggt_s2/mono_depth.unidepth_v2 | 679 | 59 [53, 64] | 1.62 [1.35, 1.85] | +5 [-1, +10] | -0.24 [-0.44, +0.05] |
| pedestrian / static | vggt_s4/mono_depth.unidepth_v2 | 679 | 58 [53, 64] | 1.63 [1.34, 1.91] | +5 [-0, +9] | -0.23 [-0.44, +0.07] |
| pedestrian / static | vggt_shuf/mono_depth.unidepth_v2 | 679 | 59 [53, 64] | 1.62 [1.39, 1.85] | +5 [-1, +10] | -0.24 [-0.41, +0.04] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 542 | 61 [51, 69] | 1.46 [1.22, 1.96] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 542 | 66 [58, 73] | 1.35 [1.13, 1.71] | +6 [+3, +9] | -0.11 [-0.26, -0.00] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 542 | 68 [59, 75] | 1.23 [1.06, 1.59] | +7 [+2, +12] | -0.23 [-0.42, -0.08] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 542 | 70 [61, 76] | 1.13 [0.95, 1.40] | +9 [+3, +15] | -0.34 [-0.60, -0.13] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 542 | 69 [60, 77] | 1.14 [0.95, 1.41] | +9 [+3, +14] | -0.32 [-0.59, -0.12] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 542 | 67 [58, 75] | 1.18 [0.95, 1.49] | +6 [+1, +13] | -0.28 [-0.56, -0.06] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 542 | 70 [61, 76] | 1.12 [0.95, 1.41] | +9 [+3, +15] | -0.34 [-0.59, -0.14] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 1291 | 36 [31, 40] | 2.98 [2.59, 3.54] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 1291 | 36 [31, 41] | 3.05 [2.56, 3.47] | +0 [-2, +2] | +0.06 [-0.14, +0.20] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 1291 | 38 [33, 42] | 2.83 [2.43, 3.32] | +2 [-1, +4] | -0.15 [-0.37, +0.00] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 1291 | 40 [34, 44] | 2.83 [2.42, 3.33] | +4 [+0, +7] | -0.16 [-0.41, +0.09] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 1291 | 40 [34, 44] | 2.71 [2.41, 3.25] | +4 [+0, +7] | -0.27 [-0.57, +0.03] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 1291 | 41 [36, 45] | 2.62 [2.27, 3.05] | +5 [+1, +9] | -0.37 [-0.77, -0.02] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 1291 | 39 [34, 44] | 2.83 [2.42, 3.33] | +3 [+0, +7] | -0.15 [-0.41, +0.07] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 257 | 49 [35, 60] | 2.02 [1.35, 3.32] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 257 | 51 [37, 61] | 1.84 [1.29, 2.98] | +2 [-0, +5] | -0.18 [-0.40, +0.07] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 257 | 51 [38, 61] | 1.93 [1.28, 3.14] | +2 [-2, +7] | -0.09 [-0.43, +0.23] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 257 | 55 [42, 65] | 1.68 [1.19, 2.86] | +6 [+1, +12] | -0.35 [-0.73, +0.19] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 257 | 52 [40, 61] | 1.76 [1.28, 2.99] | +3 [-1, +8] | -0.26 [-0.48, +0.18] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 257 | 51 [40, 61] | 1.87 [1.39, 3.10] | +2 [-2, +9] | -0.15 [-0.44, +0.54] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 257 | 55 [42, 65] | 1.71 [1.18, 2.85] | +6 [+1, +12] | -0.31 [-0.74, +0.18] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 613 | 47 [37, 56] | 2.13 [1.61, 2.81] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 613 | 50 [40, 59] | 1.99 [1.63, 2.85] | +3 [-0, +6] | -0.14 [-0.27, +0.14] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 613 | 51 [40, 60] | 1.94 [1.47, 2.73] | +4 [-0, +8] | -0.19 [-0.37, +0.09] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 613 | 51 [40, 61] | 1.95 [1.40, 2.87] | +4 [-1, +9] | -0.18 [-0.44, +0.14] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 613 | 53 [41, 63] | 1.86 [1.35, 2.66] | +5 [+1, +10] | -0.27 [-0.53, +0.12] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 613 | 53 [43, 62] | 1.83 [1.38, 2.61] | +6 [-0, +11] | -0.29 [-0.57, +0.05] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 613 | 52 [40, 61] | 1.90 [1.39, 2.80] | +4 [-0, +9] | -0.23 [-0.42, +0.12] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 963 | 39 [33, 45] | 2.64 [2.23, 3.22] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 963 | 40 [34, 46] | 2.55 [2.26, 3.15] | +1 [-1, +3] | -0.08 [-0.28, +0.09] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 963 | 43 [37, 48] | 2.41 [2.12, 2.91] | +4 [-1, +8] | -0.22 [-0.50, -0.02] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 963 | 45 [40, 50] | 2.37 [2.04, 2.78] | +6 [+2, +10] | -0.27 [-0.61, -0.04] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 963 | 45 [39, 50] | 2.40 [2.03, 2.71] | +6 [+1, +10] | -0.24 [-0.61, -0.01] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 963 | 45 [40, 49] | 2.29 [2.06, 2.59] | +6 [+1, +10] | -0.35 [-0.79, -0.06] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 963 | 45 [39, 49] | 2.35 [2.04, 2.78] | +5 [+1, +10] | -0.29 [-0.60, -0.05] |
