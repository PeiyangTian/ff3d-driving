Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`surface_core`, rows `s12_s2_pi3_42bb1e225997_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n1/mono_depth.unidepth_v2 | 5207 | 42 [39, 44] | 2.32 [2.20, 2.43] |  |  |
| car / all | pi3_n2/mono_depth.unidepth_v2 | 5207 | 45 [42, 48] | 2.20 [2.08, 2.31] | +3 [+2, +4] | -0.12 [-0.16, -0.07] |
| car / all | pi3_n4/mono_depth.unidepth_v2 | 5207 | 52 [48, 55] | 1.95 [1.84, 2.07] | +10 [+8, +12] | -0.37 [-0.44, -0.28] |
| car / all | pi3_n8/mono_depth.unidepth_v2 | 5207 | 56 [53, 59] | 1.83 [1.71, 1.92] | +14 [+12, +17] | -0.49 [-0.58, -0.40] |
| car / all | pi3_s2/mono_depth.unidepth_v2 | 5207 | 58 [55, 61] | 1.74 [1.63, 1.84] | +17 [+14, +19] | -0.57 [-0.67, -0.47] |
| car / all | pi3_s4/mono_depth.unidepth_v2 | 5207 | 59 [56, 63] | 1.70 [1.58, 1.82] | +18 [+15, +21] | -0.62 [-0.72, -0.51] |
| car / all | pi3_shuf/mono_depth.unidepth_v2 | 5207 | 56 [53, 59] | 1.82 [1.71, 1.91] | +15 [+12, +17] | -0.49 [-0.58, -0.40] |
| car / moving | pi3_n1/mono_depth.unidepth_v2 | 2032 | 49 [45, 53] | 2.06 [1.90, 2.16] |  |  |
| car / moving | pi3_n2/mono_depth.unidepth_v2 | 2032 | 52 [48, 56] | 1.94 [1.84, 2.07] | +3 [+2, +5] | -0.12 [-0.15, -0.04] |
| car / moving | pi3_n4/mono_depth.unidepth_v2 | 2032 | 56 [52, 60] | 1.86 [1.75, 1.95] | +7 [+5, +9] | -0.20 [-0.26, -0.11] |
| car / moving | pi3_n8/mono_depth.unidepth_v2 | 2032 | 58 [54, 62] | 1.80 [1.69, 1.90] | +9 [+7, +12] | -0.26 [-0.33, -0.16] |
| car / moving | pi3_s2/mono_depth.unidepth_v2 | 2032 | 59 [55, 63] | 1.76 [1.64, 1.86] | +11 [+8, +13] | -0.30 [-0.38, -0.18] |
| car / moving | pi3_s4/mono_depth.unidepth_v2 | 2032 | 61 [56, 65] | 1.71 [1.57, 1.82] | +12 [+9, +15] | -0.35 [-0.45, -0.23] |
| car / moving | pi3_shuf/mono_depth.unidepth_v2 | 2032 | 58 [54, 62] | 1.80 [1.69, 1.90] | +9 [+7, +12] | -0.25 [-0.33, -0.16] |
| car / static | pi3_n1/mono_depth.unidepth_v2 | 3162 | 37 [33, 41] | 2.49 [2.36, 2.69] |  |  |
| car / static | pi3_n2/mono_depth.unidepth_v2 | 3162 | 40 [37, 44] | 2.38 [2.22, 2.52] | +3 [+2, +4] | -0.11 [-0.21, -0.05] |
| car / static | pi3_n4/mono_depth.unidepth_v2 | 3162 | 49 [45, 53] | 2.04 [1.87, 2.23] | +12 [+9, +15] | -0.45 [-0.62, -0.29] |
| car / static | pi3_n8/mono_depth.unidepth_v2 | 3162 | 55 [51, 59] | 1.84 [1.68, 1.97] | +18 [+14, +21] | -0.65 [-0.84, -0.52] |
| car / static | pi3_s2/mono_depth.unidepth_v2 | 3162 | 58 [53, 62] | 1.72 [1.57, 1.87] | +20 [+17, +24] | -0.77 [-0.95, -0.61] |
| car / static | pi3_s4/mono_depth.unidepth_v2 | 3162 | 59 [55, 63] | 1.69 [1.55, 1.84] | +22 [+18, +26] | -0.80 [-0.98, -0.64] |
| car / static | pi3_shuf/mono_depth.unidepth_v2 | 3162 | 55 [51, 59] | 1.83 [1.69, 1.97] | +18 [+14, +22] | -0.66 [-0.84, -0.52] |
| car / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 1133 | 54 [48, 61] | 1.91 [1.82, 2.03] |  |  |
| car / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 1133 | 58 [52, 65] | 1.87 [1.77, 1.97] | +4 [+2, +6] | -0.04 [-0.09, -0.01] |
| car / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 1133 | 63 [56, 70] | 1.79 [1.70, 1.87] | +9 [+6, +12] | -0.12 [-0.19, -0.06] |
| car / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 1133 | 66 [59, 73] | 1.76 [1.65, 1.85] | +11 [+8, +15] | -0.15 [-0.23, -0.08] |
| car / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 1133 | 66 [59, 73] | 1.75 [1.64, 1.84] | +12 [+8, +16] | -0.16 [-0.25, -0.09] |
| car / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 1133 | 67 [60, 75] | 1.74 [1.63, 1.82] | +13 [+9, +18] | -0.17 [-0.27, -0.10] |
| car / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 1133 | 66 [59, 73] | 1.77 [1.65, 1.86] | +12 [+8, +16] | -0.14 [-0.23, -0.07] |
| car / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 4074 | 38 [35, 41] | 2.63 [2.45, 2.78] |  |  |
| car / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 4074 | 41 [38, 44] | 2.46 [2.28, 2.62] | +3 [+2, +4] | -0.17 [-0.27, -0.10] |
| car / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 4074 | 48 [45, 52] | 2.08 [1.91, 2.28] | +10 [+8, +13] | -0.55 [-0.67, -0.41] |
| car / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 4074 | 53 [50, 57] | 1.88 [1.71, 2.02] | +15 [+13, +18] | -0.75 [-0.88, -0.62] |
| car / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 4074 | 56 [52, 60] | 1.73 [1.60, 1.89] | +18 [+15, +21] | -0.90 [-1.01, -0.74] |
| car / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 4074 | 57 [53, 61] | 1.67 [1.52, 1.84] | +19 [+16, +22] | -0.96 [-1.08, -0.80] |
| car / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 4074 | 53 [50, 57] | 1.87 [1.72, 2.02] | +15 [+12, +18] | -0.77 [-0.89, -0.63] |
| car / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 894 | 39 [32, 50] | 2.37 [1.98, 2.53] |  |  |
| car / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 894 | 39 [32, 51] | 2.38 [1.97, 2.53] | +0 [-1, +1] | +0.01 [-0.08, +0.04] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 894 | 40 [32, 51] | 2.38 [1.96, 2.53] | +0 [-1, +2] | +0.01 [-0.10, +0.05] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 894 | 41 [34, 52] | 2.38 [1.96, 2.54] | +2 [-0, +3] | +0.02 [-0.09, +0.06] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 894 | 40 [33, 51] | 2.38 [1.95, 2.53] | +1 [-1, +3] | +0.01 [-0.12, +0.06] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 894 | 42 [34, 53] | 2.34 [1.88, 2.51] | +2 [-1, +6] | -0.03 [-0.18, +0.05] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 894 | 41 [33, 52] | 2.38 [1.96, 2.54] | +1 [-0, +3] | +0.01 [-0.09, +0.06] |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 1209 | 45 [40, 51] | 2.15 [1.98, 2.35] |  |  |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 1209 | 47 [41, 52] | 2.11 [1.93, 2.36] | +1 [-0, +3] | -0.03 [-0.09, +0.03] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 1209 | 52 [46, 57] | 1.93 [1.81, 2.19] | +6 [+4, +9] | -0.21 [-0.29, -0.11] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 1209 | 56 [50, 60] | 1.87 [1.71, 1.99] | +10 [+6, +14] | -0.28 [-0.43, -0.19] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 1209 | 60 [56, 65] | 1.70 [1.57, 1.81] | +15 [+11, +19] | -0.45 [-0.62, -0.30] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 1209 | 63 [58, 67] | 1.68 [1.54, 1.78] | +17 [+13, +21] | -0.47 [-0.65, -0.32] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 1209 | 56 [50, 60] | 1.87 [1.71, 1.99] | +10 [+7, +14] | -0.28 [-0.43, -0.19] |
| car / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 3104 | 41 [37, 44] | 2.36 [2.22, 2.47] |  |  |
| car / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 3104 | 46 [42, 49] | 2.16 [2.05, 2.29] | +5 [+3, +7] | -0.19 [-0.26, -0.13] |
| car / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 3104 | 55 [51, 58] | 1.84 [1.75, 1.97] | +14 [+11, +17] | -0.52 [-0.60, -0.42] |
| car / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 3104 | 61 [57, 63] | 1.68 [1.59, 1.77] | +20 [+16, +23] | -0.68 [-0.78, -0.56] |
| car / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 3104 | 62 [59, 65] | 1.61 [1.50, 1.71] | +22 [+18, +25] | -0.75 [-0.86, -0.62] |
| car / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 3104 | 63 [60, 67] | 1.55 [1.46, 1.67] | +23 [+19, +26] | -0.81 [-0.91, -0.67] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 3104 | 61 [58, 64] | 1.68 [1.59, 1.77] | +20 [+17, +23] | -0.68 [-0.78, -0.56] |
| pedestrian / all | pi3_n1/mono_depth.unidepth_v2 | 1833 | 56 [50, 61] | 1.65 [1.34, 1.99] |  |  |
| pedestrian / all | pi3_n2/mono_depth.unidepth_v2 | 1833 | 59 [54, 64] | 1.49 [1.26, 1.73] | +4 [+2, +5] | -0.16 [-0.28, -0.04] |
| pedestrian / all | pi3_n4/mono_depth.unidepth_v2 | 1833 | 63 [58, 67] | 1.38 [1.13, 1.57] | +7 [+5, +10] | -0.27 [-0.46, -0.12] |
| pedestrian / all | pi3_n8/mono_depth.unidepth_v2 | 1833 | 62 [57, 67] | 1.32 [1.10, 1.56] | +6 [+4, +9] | -0.34 [-0.48, -0.18] |
| pedestrian / all | pi3_s2/mono_depth.unidepth_v2 | 1833 | 63 [57, 67] | 1.39 [1.16, 1.62] | +7 [+4, +10] | -0.26 [-0.45, -0.12] |
| pedestrian / all | pi3_s4/mono_depth.unidepth_v2 | 1833 | 61 [56, 66] | 1.38 [1.15, 1.63] | +5 [+3, +8] | -0.27 [-0.46, -0.09] |
| pedestrian / all | pi3_shuf/mono_depth.unidepth_v2 | 1833 | 62 [58, 67] | 1.32 [1.10, 1.57] | +7 [+4, +9] | -0.33 [-0.48, -0.18] |
| pedestrian / moving | pi3_n1/mono_depth.unidepth_v2 | 1153 | 52 [46, 59] | 1.85 [1.40, 2.30] |  |  |
| pedestrian / moving | pi3_n2/mono_depth.unidepth_v2 | 1153 | 56 [51, 63] | 1.62 [1.30, 1.98] | +4 [+2, +6] | -0.24 [-0.38, -0.04] |
| pedestrian / moving | pi3_n4/mono_depth.unidepth_v2 | 1153 | 60 [54, 65] | 1.49 [1.20, 1.79] | +7 [+4, +11] | -0.37 [-0.58, -0.13] |
| pedestrian / moving | pi3_n8/mono_depth.unidepth_v2 | 1153 | 58 [53, 64] | 1.53 [1.20, 1.84] | +6 [+2, +10] | -0.33 [-0.54, -0.13] |
| pedestrian / moving | pi3_s2/mono_depth.unidepth_v2 | 1153 | 59 [54, 65] | 1.55 [1.21, 1.75] | +7 [+3, +11] | -0.30 [-0.58, -0.08] |
| pedestrian / moving | pi3_s4/mono_depth.unidepth_v2 | 1153 | 58 [53, 64] | 1.54 [1.26, 1.82] | +6 [+2, +10] | -0.32 [-0.56, -0.05] |
| pedestrian / moving | pi3_shuf/mono_depth.unidepth_v2 | 1153 | 58 [53, 64] | 1.51 [1.21, 1.85] | +6 [+2, +10] | -0.34 [-0.54, -0.13] |
| pedestrian / static | pi3_n1/mono_depth.unidepth_v2 | 679 | 62 [54, 67] | 1.40 [1.04, 1.79] |  |  |
| pedestrian / static | pi3_n2/mono_depth.unidepth_v2 | 679 | 64 [58, 69] | 1.30 [1.01, 1.63] | +3 [+1, +5] | -0.10 [-0.31, +0.04] |
| pedestrian / static | pi3_n4/mono_depth.unidepth_v2 | 679 | 68 [62, 74] | 1.13 [0.94, 1.42] | +7 [+3, +12] | -0.27 [-0.56, -0.00] |
| pedestrian / static | pi3_n8/mono_depth.unidepth_v2 | 679 | 69 [62, 75] | 1.04 [0.84, 1.25] | +7 [+4, +11] | -0.36 [-0.63, -0.11] |
| pedestrian / static | pi3_s2/mono_depth.unidepth_v2 | 679 | 68 [60, 74] | 1.14 [0.94, 1.41] | +6 [+3, +10] | -0.26 [-0.52, -0.00] |
| pedestrian / static | pi3_s4/mono_depth.unidepth_v2 | 679 | 66 [59, 73] | 1.06 [0.91, 1.43] | +5 [+1, +9] | -0.34 [-0.56, -0.05] |
| pedestrian / static | pi3_shuf/mono_depth.unidepth_v2 | 679 | 69 [63, 75] | 1.03 [0.85, 1.28] | +8 [+4, +12] | -0.37 [-0.65, -0.11] |
| pedestrian / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 542 | 85 [80, 89] | 0.65 [0.47, 0.88] |  |  |
| pedestrian / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 542 | 88 [83, 91] | 0.60 [0.44, 0.78] | +3 [+1, +5] | -0.05 [-0.14, +0.00] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 542 | 88 [83, 91] | 0.54 [0.41, 0.73] | +3 [+1, +5] | -0.10 [-0.20, -0.03] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 542 | 89 [86, 93] | 0.51 [0.37, 0.70] | +4 [+2, +7] | -0.14 [-0.26, -0.06] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 542 | 90 [86, 93] | 0.50 [0.36, 0.69] | +5 [+3, +8] | -0.15 [-0.26, -0.07] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 542 | 89 [85, 92] | 0.49 [0.40, 0.66] | +4 [+1, +6] | -0.15 [-0.26, -0.04] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 542 | 90 [86, 93] | 0.50 [0.37, 0.71] | +5 [+2, +8] | -0.15 [-0.26, -0.06] |
| pedestrian / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 1291 | 43 [39, 48] | 2.42 [2.13, 2.70] |  |  |
| pedestrian / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 1291 | 47 [43, 52] | 2.14 [1.87, 2.39] | +4 [+2, +6] | -0.28 [-0.40, -0.14] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 1291 | 52 [48, 56] | 1.89 [1.67, 2.15] | +9 [+6, +12] | -0.53 [-0.73, -0.33] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 1291 | 51 [47, 54] | 1.95 [1.74, 2.15] | +7 [+4, +11] | -0.47 [-0.68, -0.24] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 1291 | 51 [47, 54] | 1.95 [1.78, 2.18] | +7 [+4, +11] | -0.46 [-0.68, -0.19] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 1291 | 50 [45, 53] | 2.01 [1.81, 2.28] | +6 [+2, +10] | -0.41 [-0.63, -0.14] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 1291 | 51 [47, 55] | 1.95 [1.76, 2.16] | +8 [+4, +11] | -0.46 [-0.68, -0.23] |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 257 | 66 [49, 81] | 1.09 [0.38, 2.03] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 257 | 66 [48, 82] | 1.09 [0.38, 2.04] | +0 [-2, +2] | +0.01 [-0.12, +0.23] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 257 | 68 [51, 83] | 1.09 [0.38, 1.94] | +2 [-1, +4] | -0.00 [-0.21, +0.14] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 257 | 67 [48, 82] | 1.00 [0.35, 2.09] | +0 [-3, +4] | -0.08 [-0.23, +0.16] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 257 | 67 [50, 82] | 1.00 [0.33, 2.08] | +1 [-3, +5] | -0.08 [-0.25, +0.22] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 257 | 65 [48, 81] | 0.93 [0.40, 2.04] | -1 [-4, +3] | -0.15 [-0.32, +0.23] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 257 | 67 [48, 82] | 1.03 [0.34, 2.11] | +0 [-3, +4] | -0.06 [-0.23, +0.18] |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 613 | 62 [55, 68] | 1.39 [1.13, 1.67] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 613 | 64 [58, 70] | 1.28 [1.10, 1.59] | +2 [+1, +4] | -0.11 [-0.22, +0.03] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 613 | 67 [61, 73] | 1.19 [0.94, 1.42] | +5 [+2, +8] | -0.20 [-0.37, -0.03] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 613 | 67 [62, 73] | 1.13 [0.88, 1.31] | +5 [+1, +10] | -0.25 [-0.45, -0.06] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 613 | 68 [62, 74] | 1.15 [0.93, 1.43] | +6 [+2, +11] | -0.24 [-0.41, -0.02] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 613 | 67 [60, 74] | 1.12 [0.86, 1.47] | +5 [+1, +9] | -0.27 [-0.46, +0.00] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 613 | 67 [62, 73] | 1.13 [0.88, 1.32] | +5 [+1, +10] | -0.26 [-0.45, -0.07] |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 963 | 49 [43, 54] | 2.06 [1.73, 2.44] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 963 | 54 [49, 59] | 1.71 [1.51, 2.04] | +6 [+3, +8] | -0.35 [-0.53, -0.17] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 963 | 59 [54, 64] | 1.55 [1.35, 1.78] | +10 [+6, +14] | -0.51 [-0.78, -0.27] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 963 | 58 [53, 63] | 1.54 [1.32, 1.81] | +9 [+5, +13] | -0.51 [-0.75, -0.25] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 963 | 58 [53, 62] | 1.59 [1.39, 1.83] | +9 [+5, +13] | -0.47 [-0.74, -0.24] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 963 | 56 [51, 60] | 1.62 [1.39, 1.93] | +7 [+3, +11] | -0.44 [-0.68, -0.19] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 963 | 58 [53, 63] | 1.56 [1.32, 1.86] | +9 [+6, +13] | -0.50 [-0.78, -0.25] |
