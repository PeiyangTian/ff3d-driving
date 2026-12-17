Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_q`, rows `s12_s2_pi3_42bb1e225997_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n1/mono_depth.unidepth_v2 | 5207 | 59 [56, 62] | 1.45 [1.30, 1.60] |  |  |
| car / all | pi3_n2/mono_depth.unidepth_v2 | 5207 | 61 [58, 63] | 1.36 [1.23, 1.50] | +1 [+0, +2] | -0.08 [-0.13, -0.04] |
| car / all | pi3_n4/mono_depth.unidepth_v2 | 5207 | 62 [59, 65] | 1.32 [1.20, 1.45] | +3 [+1, +4] | -0.13 [-0.21, -0.05] |
| car / all | pi3_n8/mono_depth.unidepth_v2 | 5207 | 62 [59, 65] | 1.34 [1.22, 1.47] | +3 [+1, +5] | -0.11 [-0.20, -0.02] |
| car / all | pi3_s2/mono_depth.unidepth_v2 | 5207 | 62 [60, 65] | 1.37 [1.26, 1.51] | +3 [+1, +5] | -0.08 [-0.18, +0.03] |
| car / all | pi3_s4/mono_depth.unidepth_v2 | 5207 | 62 [59, 65] | 1.37 [1.25, 1.50] | +3 [+1, +5] | -0.08 [-0.18, +0.02] |
| car / all | pi3_shuf/mono_depth.unidepth_v2 | 5207 | 62 [59, 65] | 1.33 [1.22, 1.48] | +3 [+1, +5] | -0.11 [-0.21, -0.03] |
| car / moving | pi3_n1/mono_depth.unidepth_v2 | 2032 | 64 [59, 67] | 1.27 [1.14, 1.42] |  |  |
| car / moving | pi3_n2/mono_depth.unidepth_v2 | 2032 | 64 [60, 68] | 1.22 [1.08, 1.43] | +0 [-1, +2] | -0.05 [-0.10, +0.03] |
| car / moving | pi3_n4/mono_depth.unidepth_v2 | 2032 | 63 [59, 67] | 1.29 [1.16, 1.46] | -1 [-3, +1] | +0.02 [-0.05, +0.11] |
| car / moving | pi3_n8/mono_depth.unidepth_v2 | 2032 | 62 [57, 66] | 1.37 [1.22, 1.56] | -2 [-5, +1] | +0.10 [+0.01, +0.21] |
| car / moving | pi3_s2/mono_depth.unidepth_v2 | 2032 | 61 [57, 65] | 1.41 [1.26, 1.60] | -3 [-6, +1] | +0.15 [+0.03, +0.26] |
| car / moving | pi3_s4/mono_depth.unidepth_v2 | 2032 | 61 [56, 65] | 1.41 [1.25, 1.60] | -3 [-6, +0] | +0.15 [+0.02, +0.26] |
| car / moving | pi3_shuf/mono_depth.unidepth_v2 | 2032 | 61 [57, 65] | 1.37 [1.21, 1.57] | -2 [-5, +1] | +0.10 [+0.00, +0.21] |
| car / static | pi3_n1/mono_depth.unidepth_v2 | 3162 | 56 [53, 60] | 1.59 [1.39, 1.84] |  |  |
| car / static | pi3_n2/mono_depth.unidepth_v2 | 3162 | 59 [55, 62] | 1.45 [1.26, 1.65] | +2 [+1, +4] | -0.14 [-0.23, -0.08] |
| car / static | pi3_n4/mono_depth.unidepth_v2 | 3162 | 62 [58, 65] | 1.32 [1.15, 1.51] | +5 [+3, +7] | -0.27 [-0.41, -0.16] |
| car / static | pi3_n8/mono_depth.unidepth_v2 | 3162 | 63 [60, 66] | 1.30 [1.17, 1.47] | +6 [+4, +9] | -0.30 [-0.45, -0.14] |
| car / static | pi3_s2/mono_depth.unidepth_v2 | 3162 | 63 [60, 67] | 1.33 [1.18, 1.51] | +7 [+4, +10] | -0.26 [-0.41, -0.11] |
| car / static | pi3_s4/mono_depth.unidepth_v2 | 3162 | 63 [59, 66] | 1.32 [1.17, 1.51] | +6 [+4, +9] | -0.27 [-0.42, -0.12] |
| car / static | pi3_shuf/mono_depth.unidepth_v2 | 3162 | 63 [59, 66] | 1.29 [1.15, 1.48] | +6 [+4, +9] | -0.30 [-0.45, -0.15] |
| car / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 1133 | 92 [87, 95] | 0.60 [0.54, 0.66] |  |  |
| car / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 1133 | 91 [87, 95] | 0.58 [0.53, 0.65] | -0 [-1, +0] | -0.02 [-0.04, +0.00] |
| car / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.61 [0.54, 0.68] | +1 [-0, +2] | +0.01 [-0.02, +0.04] |
| car / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.61 [0.55, 0.69] | +1 [-0, +2] | +0.01 [-0.02, +0.06] |
| car / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.61 [0.55, 0.68] | +1 [-0, +2] | +0.01 [-0.02, +0.05] |
| car / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 1133 | 92 [89, 96] | 0.61 [0.55, 0.68] | +1 [+0, +2] | +0.01 [-0.03, +0.05] |
| car / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.61 [0.55, 0.69] | +1 [-0, +2] | +0.01 [-0.01, +0.06] |
| car / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 4074 | 50 [47, 53] | 1.99 [1.82, 2.19] |  |  |
| car / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 4074 | 52 [49, 55] | 1.88 [1.71, 2.07] | +2 [+1, +3] | -0.10 [-0.18, -0.04] |
| car / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 4074 | 54 [50, 56] | 1.79 [1.62, 1.97] | +3 [+2, +5] | -0.20 [-0.31, -0.09] |
| car / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 4074 | 54 [51, 57] | 1.81 [1.66, 1.97] | +4 [+1, +6] | -0.18 [-0.31, -0.05] |
| car / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 4074 | 54 [51, 57] | 1.79 [1.67, 1.96] | +4 [+2, +7] | -0.20 [-0.34, -0.06] |
| car / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 4074 | 53 [50, 56] | 1.83 [1.67, 1.98] | +3 [+1, +6] | -0.16 [-0.30, -0.03] |
| car / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 4074 | 54 [51, 57] | 1.81 [1.67, 1.98] | +4 [+1, +6] | -0.17 [-0.31, -0.04] |
| car / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 894 | 60 [52, 67] | 1.20 [0.93, 1.77] |  |  |
| car / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 894 | 59 [51, 67] | 1.18 [0.88, 1.88] | -1 [-2, +1] | -0.02 [-0.12, +0.09] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 894 | 59 [52, 68] | 1.19 [0.90, 1.75] | -0 [-2, +1] | -0.01 [-0.16, +0.07] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 894 | 61 [53, 69] | 1.24 [0.91, 1.81] | +1 [-1, +3] | +0.04 [-0.12, +0.15] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 894 | 61 [52, 70] | 1.22 [0.89, 1.79] | +1 [-2, +3] | +0.01 [-0.13, +0.14] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 894 | 61 [53, 70] | 1.18 [0.84, 1.74] | +1 [-1, +3] | -0.02 [-0.20, +0.12] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 894 | 61 [53, 69] | 1.23 [0.91, 1.81] | +1 [-1, +3] | +0.03 [-0.13, +0.15] |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 1209 | 62 [57, 67] | 1.28 [1.08, 1.54] |  |  |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 1209 | 63 [57, 69] | 1.21 [1.02, 1.50] | +1 [-1, +2] | -0.07 [-0.13, +0.01] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 1209 | 64 [59, 69] | 1.22 [0.99, 1.47] | +2 [-1, +4] | -0.06 [-0.16, +0.04] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 1209 | 64 [60, 68] | 1.22 [1.05, 1.43] | +2 [-1, +5] | -0.05 [-0.22, +0.09] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 1209 | 65 [61, 69] | 1.32 [1.10, 1.51] | +3 [-1, +6] | +0.04 [-0.15, +0.18] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 1209 | 64 [59, 68] | 1.31 [1.10, 1.54] | +1 [-2, +5] | +0.03 [-0.13, +0.19] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 1209 | 64 [60, 68] | 1.21 [1.04, 1.42] | +2 [-1, +5] | -0.07 [-0.23, +0.08] |
| car / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 3104 | 58 [54, 61] | 1.56 [1.42, 1.76] |  |  |
| car / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 3104 | 60 [57, 63] | 1.46 [1.31, 1.61] | +2 [+1, +4] | -0.10 [-0.19, -0.04] |
| car / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 3104 | 62 [59, 65] | 1.37 [1.24, 1.52] | +4 [+2, +6] | -0.19 [-0.31, -0.08] |
| car / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 3104 | 62 [58, 65] | 1.39 [1.25, 1.57] | +4 [+1, +7] | -0.17 [-0.30, -0.03] |
| car / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 3104 | 62 [59, 65] | 1.43 [1.29, 1.57] | +4 [+1, +7] | -0.13 [-0.28, +0.00] |
| car / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 3104 | 62 [58, 65] | 1.42 [1.28, 1.57] | +4 [+1, +7] | -0.14 [-0.29, -0.01] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 3104 | 62 [58, 65] | 1.39 [1.25, 1.58] | +4 [+1, +7] | -0.17 [-0.30, -0.03] |
| pedestrian / all | pi3_n1/mono_depth.unidepth_v2 | 1833 | 57 [50, 62] | 1.59 [1.28, 1.95] |  |  |
| pedestrian / all | pi3_n2/mono_depth.unidepth_v2 | 1833 | 60 [55, 65] | 1.47 [1.19, 1.73] | +4 [+2, +5] | -0.12 [-0.28, -0.00] |
| pedestrian / all | pi3_n4/mono_depth.unidepth_v2 | 1833 | 64 [58, 68] | 1.30 [1.12, 1.59] | +7 [+5, +10] | -0.29 [-0.46, -0.12] |
| pedestrian / all | pi3_n8/mono_depth.unidepth_v2 | 1833 | 63 [57, 68] | 1.35 [1.11, 1.55] | +6 [+4, +9] | -0.24 [-0.44, -0.09] |
| pedestrian / all | pi3_s2/mono_depth.unidepth_v2 | 1833 | 62 [57, 67] | 1.42 [1.18, 1.60] | +6 [+3, +9] | -0.17 [-0.40, -0.01] |
| pedestrian / all | pi3_s4/mono_depth.unidepth_v2 | 1833 | 62 [57, 66] | 1.38 [1.14, 1.58] | +5 [+3, +9] | -0.21 [-0.43, -0.05] |
| pedestrian / all | pi3_shuf/mono_depth.unidepth_v2 | 1833 | 63 [58, 68] | 1.33 [1.10, 1.55] | +6 [+4, +9] | -0.26 [-0.44, -0.09] |
| pedestrian / moving | pi3_n1/mono_depth.unidepth_v2 | 1153 | 53 [46, 60] | 1.80 [1.33, 2.23] |  |  |
| pedestrian / moving | pi3_n2/mono_depth.unidepth_v2 | 1153 | 57 [51, 63] | 1.58 [1.26, 1.89] | +4 [+2, +6] | -0.23 [-0.39, -0.02] |
| pedestrian / moving | pi3_n4/mono_depth.unidepth_v2 | 1153 | 60 [54, 66] | 1.46 [1.13, 1.80] | +7 [+4, +10] | -0.34 [-0.55, -0.14] |
| pedestrian / moving | pi3_n8/mono_depth.unidepth_v2 | 1153 | 59 [53, 65] | 1.51 [1.17, 1.77] | +6 [+2, +9] | -0.29 [-0.53, -0.10] |
| pedestrian / moving | pi3_s2/mono_depth.unidepth_v2 | 1153 | 59 [54, 65] | 1.54 [1.22, 1.77] | +6 [+2, +11] | -0.27 [-0.55, -0.02] |
| pedestrian / moving | pi3_s4/mono_depth.unidepth_v2 | 1153 | 58 [53, 64] | 1.51 [1.18, 1.82] | +5 [+1, +10] | -0.29 [-0.57, -0.04] |
| pedestrian / moving | pi3_shuf/mono_depth.unidepth_v2 | 1153 | 59 [53, 65] | 1.50 [1.18, 1.77] | +6 [+2, +9] | -0.31 [-0.54, -0.10] |
| pedestrian / static | pi3_n1/mono_depth.unidepth_v2 | 679 | 63 [54, 69] | 1.31 [1.03, 1.69] |  |  |
| pedestrian / static | pi3_n2/mono_depth.unidepth_v2 | 679 | 66 [59, 71] | 1.26 [0.99, 1.56] | +3 [+1, +7] | -0.05 [-0.21, +0.07] |
| pedestrian / static | pi3_n4/mono_depth.unidepth_v2 | 679 | 70 [63, 75] | 1.15 [0.95, 1.38] | +7 [+4, +12] | -0.16 [-0.40, +0.03] |
| pedestrian / static | pi3_n8/mono_depth.unidepth_v2 | 679 | 70 [63, 76] | 1.10 [0.88, 1.35] | +7 [+4, +11] | -0.21 [-0.45, -0.03] |
| pedestrian / static | pi3_s2/mono_depth.unidepth_v2 | 679 | 68 [61, 74] | 1.24 [1.06, 1.47] | +5 [+2, +10] | -0.07 [-0.33, +0.11] |
| pedestrian / static | pi3_s4/mono_depth.unidepth_v2 | 679 | 68 [61, 74] | 1.19 [0.98, 1.41] | +6 [+2, +11] | -0.12 [-0.35, +0.04] |
| pedestrian / static | pi3_shuf/mono_depth.unidepth_v2 | 679 | 70 [63, 76] | 1.09 [0.87, 1.33] | +7 [+4, +12] | -0.22 [-0.47, -0.03] |
| pedestrian / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 542 | 86 [80, 90] | 0.59 [0.47, 0.80] |  |  |
| pedestrian / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 542 | 87 [82, 91] | 0.57 [0.46, 0.73] | +1 [+0, +3] | -0.02 [-0.10, +0.04] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 542 | 89 [84, 92] | 0.55 [0.45, 0.68] | +3 [+0, +6] | -0.04 [-0.14, +0.02] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 542 | 88 [84, 92] | 0.55 [0.47, 0.70] | +3 [+0, +5] | -0.04 [-0.15, +0.04] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 542 | 89 [85, 93] | 0.56 [0.49, 0.69] | +3 [+1, +6] | -0.02 [-0.15, +0.06] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 542 | 89 [85, 92] | 0.58 [0.47, 0.71] | +4 [+1, +7] | -0.01 [-0.14, +0.08] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 542 | 88 [84, 92] | 0.55 [0.48, 0.69] | +3 [+0, +5] | -0.04 [-0.15, +0.04] |
| pedestrian / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 1291 | 44 [40, 49] | 2.35 [2.09, 2.65] |  |  |
| pedestrian / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 1291 | 49 [45, 53] | 2.04 [1.83, 2.25] | +5 [+3, +7] | -0.31 [-0.48, -0.18] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 1291 | 53 [48, 57] | 1.85 [1.62, 2.12] | +9 [+6, +12] | -0.50 [-0.72, -0.31] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 1291 | 52 [48, 56] | 1.87 [1.70, 2.14] | +8 [+4, +11] | -0.48 [-0.70, -0.25] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 1291 | 51 [47, 55] | 1.94 [1.77, 2.16] | +7 [+3, +11] | -0.40 [-0.65, -0.18] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 1291 | 51 [46, 54] | 1.98 [1.76, 2.24] | +6 [+3, +10] | -0.36 [-0.65, -0.15] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 1291 | 52 [48, 56] | 1.87 [1.71, 2.13] | +8 [+4, +11] | -0.47 [-0.70, -0.26] |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 257 | 69 [52, 83] | 0.90 [0.46, 1.74] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 257 | 69 [53, 84] | 0.95 [0.44, 1.88] | +0 [-2, +4] | +0.05 [-0.10, +0.21] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 257 | 71 [55, 85] | 0.86 [0.43, 1.77] | +2 [-1, +7] | -0.04 [-0.18, +0.14] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 257 | 69 [52, 84] | 0.81 [0.46, 1.85] | +0 [-4, +6] | -0.08 [-0.24, +0.20] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 257 | 70 [53, 84] | 0.87 [0.45, 1.86] | +1 [-3, +6] | -0.03 [-0.24, +0.22] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 257 | 69 [53, 83] | 0.84 [0.46, 1.78] | +0 [-4, +5] | -0.05 [-0.25, +0.17] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 257 | 69 [52, 84] | 0.84 [0.47, 1.88] | +0 [-4, +6] | -0.06 [-0.25, +0.20] |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 613 | 63 [55, 69] | 1.31 [1.06, 1.67] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 613 | 65 [58, 71] | 1.23 [0.97, 1.53] | +2 [+1, +4] | -0.08 [-0.22, +0.05] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 613 | 68 [62, 74] | 1.11 [0.92, 1.34] | +5 [+2, +9] | -0.20 [-0.39, -0.05] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 613 | 68 [62, 74] | 1.12 [0.86, 1.34] | +5 [+2, +9] | -0.19 [-0.44, -0.03] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 613 | 68 [61, 74] | 1.21 [0.92, 1.45] | +5 [+1, +9] | -0.10 [-0.37, +0.09] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 613 | 67 [60, 74] | 1.11 [0.87, 1.45] | +4 [+0, +9] | -0.20 [-0.40, +0.04] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 613 | 68 [61, 74] | 1.11 [0.87, 1.34] | +5 [+2, +9] | -0.20 [-0.44, -0.03] |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 963 | 49 [43, 55] | 2.06 [1.70, 2.42] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 963 | 55 [50, 59] | 1.74 [1.51, 2.03] | +6 [+3, +8] | -0.32 [-0.48, -0.14] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 963 | 59 [53, 64] | 1.57 [1.28, 1.85] | +9 [+6, +13] | -0.49 [-0.75, -0.27] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 963 | 58 [52, 62] | 1.59 [1.39, 1.82] | +8 [+5, +12] | -0.47 [-0.72, -0.22] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 963 | 57 [52, 61] | 1.66 [1.49, 1.86] | +8 [+4, +12] | -0.40 [-0.65, -0.14] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 963 | 57 [52, 61] | 1.61 [1.44, 1.85] | +8 [+4, +12] | -0.45 [-0.70, -0.16] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 963 | 58 [52, 62] | 1.58 [1.37, 1.82] | +9 [+5, +12] | -0.48 [-0.72, -0.22] |
