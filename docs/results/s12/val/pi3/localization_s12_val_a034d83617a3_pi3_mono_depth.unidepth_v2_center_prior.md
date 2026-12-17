Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_a034d83617a3_pi3_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n1/mono_depth.unidepth_v2 | 5207 | 59 [56, 61] | 1.55 [1.44, 1.68] |  |  |
| car / all | pi3_n2/mono_depth.unidepth_v2 | 5207 | 61 [58, 64] | 1.46 [1.36, 1.58] | +2 [+1, +4] | -0.09 [-0.15, -0.04] |
| car / all | pi3_n4/mono_depth.unidepth_v2 | 5207 | 64 [61, 67] | 1.34 [1.24, 1.45] | +5 [+4, +7] | -0.21 [-0.29, -0.13] |
| car / all | pi3_n8/mono_depth.unidepth_v2 | 5207 | 65 [62, 68] | 1.31 [1.22, 1.42] | +6 [+4, +8] | -0.24 [-0.34, -0.14] |
| car / all | pi3_s2/mono_depth.unidepth_v2 | 5207 | 66 [62, 68] | 1.32 [1.22, 1.42] | +7 [+5, +9] | -0.23 [-0.33, -0.13] |
| car / all | pi3_s4/mono_depth.unidepth_v2 | 5207 | 66 [63, 69] | 1.32 [1.21, 1.42] | +7 [+5, +9] | -0.23 [-0.34, -0.13] |
| car / all | pi3_shuf/mono_depth.unidepth_v2 | 5207 | 65 [62, 68] | 1.32 [1.22, 1.42] | +6 [+4, +8] | -0.23 [-0.33, -0.14] |
| car / moving | pi3_n1/mono_depth.unidepth_v2 | 2032 | 64 [60, 68] | 1.33 [1.19, 1.46] |  |  |
| car / moving | pi3_n2/mono_depth.unidepth_v2 | 2032 | 66 [62, 70] | 1.26 [1.12, 1.42] | +2 [+0, +3] | -0.07 [-0.13, -0.01] |
| car / moving | pi3_n4/mono_depth.unidepth_v2 | 2032 | 66 [62, 70] | 1.24 [1.08, 1.38] | +2 [+0, +4] | -0.09 [-0.18, -0.01] |
| car / moving | pi3_n8/mono_depth.unidepth_v2 | 2032 | 65 [61, 69] | 1.24 [1.11, 1.40] | +1 [-2, +3] | -0.09 [-0.20, +0.01] |
| car / moving | pi3_s2/mono_depth.unidepth_v2 | 2032 | 66 [61, 70] | 1.24 [1.11, 1.39] | +1 [-2, +4] | -0.10 [-0.21, +0.01] |
| car / moving | pi3_s4/mono_depth.unidepth_v2 | 2032 | 66 [62, 71] | 1.24 [1.12, 1.43] | +2 [-1, +5] | -0.09 [-0.20, +0.05] |
| car / moving | pi3_shuf/mono_depth.unidepth_v2 | 2032 | 65 [61, 69] | 1.24 [1.10, 1.40] | +1 [-2, +3] | -0.10 [-0.21, +0.01] |
| car / static | pi3_n1/mono_depth.unidepth_v2 | 3162 | 55 [51, 59] | 1.74 [1.56, 1.92] |  |  |
| car / static | pi3_n2/mono_depth.unidepth_v2 | 3162 | 58 [55, 61] | 1.57 [1.45, 1.76] | +3 [+1, +5] | -0.16 [-0.23, -0.07] |
| car / static | pi3_n4/mono_depth.unidepth_v2 | 3162 | 63 [59, 66] | 1.40 [1.29, 1.54] | +8 [+5, +10] | -0.34 [-0.46, -0.19] |
| car / static | pi3_n8/mono_depth.unidepth_v2 | 3162 | 65 [61, 68] | 1.36 [1.25, 1.47] | +10 [+7, +13] | -0.38 [-0.53, -0.22] |
| car / static | pi3_s2/mono_depth.unidepth_v2 | 3162 | 66 [62, 69] | 1.36 [1.27, 1.47] | +10 [+8, +13] | -0.37 [-0.52, -0.22] |
| car / static | pi3_s4/mono_depth.unidepth_v2 | 3162 | 66 [62, 69] | 1.35 [1.23, 1.44] | +11 [+8, +13] | -0.39 [-0.54, -0.22] |
| car / static | pi3_shuf/mono_depth.unidepth_v2 | 3162 | 65 [61, 68] | 1.36 [1.25, 1.47] | +10 [+7, +13] | -0.38 [-0.53, -0.22] |
| car / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 1133 | 91 [87, 95] | 0.82 [0.77, 0.89] |  |  |
| car / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 1133 | 91 [87, 95] | 0.78 [0.73, 0.85] | +0 [-0, +1] | -0.04 [-0.07, -0.01] |
| car / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.76 [0.70, 0.83] | +1 [-1, +2] | -0.06 [-0.10, -0.02] |
| car / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.75 [0.68, 0.81] | +1 [-1, +2] | -0.07 [-0.12, -0.02] |
| car / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.75 [0.68, 0.82] | +1 [-0, +3] | -0.07 [-0.12, -0.02] |
| car / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.75 [0.68, 0.80] | +1 [-0, +3] | -0.07 [-0.13, -0.03] |
| car / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 1133 | 92 [88, 96] | 0.75 [0.68, 0.81] | +1 [-1, +2] | -0.07 [-0.12, -0.03] |
| car / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 4074 | 50 [47, 53] | 2.02 [1.87, 2.16] |  |  |
| car / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 4074 | 53 [50, 56] | 1.86 [1.73, 2.02] | +3 [+2, +4] | -0.16 [-0.21, -0.08] |
| car / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 4074 | 56 [53, 60] | 1.69 [1.54, 1.85] | +7 [+5, +9] | -0.33 [-0.41, -0.23] |
| car / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 4074 | 57 [54, 61] | 1.64 [1.49, 1.80] | +8 [+5, +10] | -0.38 [-0.49, -0.26] |
| car / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 4074 | 58 [54, 62] | 1.63 [1.49, 1.78] | +8 [+6, +11] | -0.38 [-0.49, -0.26] |
| car / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 4074 | 59 [55, 62] | 1.62 [1.48, 1.79] | +9 [+6, +11] | -0.39 [-0.51, -0.26] |
| car / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 4074 | 57 [54, 61] | 1.64 [1.49, 1.80] | +8 [+5, +10] | -0.38 [-0.49, -0.25] |
| car / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 894 | 57 [50, 66] | 1.55 [1.37, 1.94] |  |  |
| car / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 894 | 59 [52, 67] | 1.53 [1.35, 1.88] | +1 [-0, +3] | -0.02 [-0.12, +0.02] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 894 | 58 [51, 67] | 1.54 [1.36, 1.93] | +0 [-1, +3] | -0.00 [-0.14, +0.05] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 894 | 57 [50, 66] | 1.56 [1.36, 1.94] | +0 [-2, +2] | +0.01 [-0.10, +0.09] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 894 | 59 [52, 68] | 1.55 [1.34, 1.92] | +2 [-1, +4] | -0.00 [-0.12, +0.12] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 894 | 59 [52, 69] | 1.54 [1.36, 1.87] | +2 [-1, +4] | -0.01 [-0.15, +0.08] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 894 | 58 [51, 66] | 1.56 [1.36, 1.96] | +0 [-2, +2] | +0.01 [-0.09, +0.08] |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 1209 | 61 [55, 66] | 1.43 [1.21, 1.74] |  |  |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 1209 | 61 [55, 67] | 1.38 [1.13, 1.67] | +0 [-1, +2] | -0.05 [-0.13, +0.03] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 1209 | 64 [58, 70] | 1.32 [1.13, 1.62] | +4 [+1, +6] | -0.11 [-0.22, +0.02] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 1209 | 66 [61, 71] | 1.29 [1.12, 1.46] | +5 [+2, +9] | -0.15 [-0.34, -0.01] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 1209 | 66 [61, 71] | 1.25 [1.09, 1.45] | +5 [+1, +8] | -0.19 [-0.38, -0.04] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 1209 | 65 [61, 70] | 1.28 [1.08, 1.45] | +5 [+2, +8] | -0.16 [-0.38, -0.01] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 1209 | 66 [61, 71] | 1.28 [1.11, 1.44] | +5 [+2, +9] | -0.16 [-0.35, -0.01] |
| car / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 3104 | 58 [55, 61] | 1.58 [1.45, 1.75] |  |  |
| car / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 3104 | 62 [59, 65] | 1.45 [1.33, 1.59] | +4 [+2, +5] | -0.13 [-0.22, -0.06] |
| car / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 3104 | 66 [63, 69] | 1.26 [1.16, 1.36] | +7 [+5, +10] | -0.32 [-0.44, -0.21] |
| car / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 3104 | 67 [63, 70] | 1.23 [1.11, 1.34] | +8 [+5, +12] | -0.35 [-0.49, -0.23] |
| car / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 3104 | 67 [64, 71] | 1.26 [1.15, 1.38] | +9 [+6, +12] | -0.32 [-0.46, -0.20] |
| car / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 3104 | 68 [65, 71] | 1.23 [1.11, 1.36] | +10 [+7, +13] | -0.35 [-0.49, -0.22] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 3104 | 67 [63, 70] | 1.24 [1.11, 1.34] | +8 [+5, +12] | -0.34 [-0.49, -0.23] |
| pedestrian / all | pi3_n1/mono_depth.unidepth_v2 | 1833 | 58 [53, 64] | 1.54 [1.28, 1.89] |  |  |
| pedestrian / all | pi3_n2/mono_depth.unidepth_v2 | 1833 | 61 [55, 66] | 1.44 [1.19, 1.73] | +3 [+1, +4] | -0.10 [-0.22, +0.02] |
| pedestrian / all | pi3_n4/mono_depth.unidepth_v2 | 1833 | 62 [57, 68] | 1.30 [1.08, 1.58] | +4 [+1, +6] | -0.24 [-0.37, -0.11] |
| pedestrian / all | pi3_n8/mono_depth.unidepth_v2 | 1833 | 63 [58, 68] | 1.35 [1.13, 1.59] | +5 [+2, +7] | -0.20 [-0.34, -0.07] |
| pedestrian / all | pi3_s2/mono_depth.unidepth_v2 | 1833 | 61 [55, 65] | 1.44 [1.22, 1.66] | +2 [-1, +5] | -0.11 [-0.27, +0.03] |
| pedestrian / all | pi3_s4/mono_depth.unidepth_v2 | 1833 | 61 [56, 66] | 1.38 [1.19, 1.63] | +3 [-0, +6] | -0.16 [-0.32, +0.00] |
| pedestrian / all | pi3_shuf/mono_depth.unidepth_v2 | 1833 | 63 [58, 68] | 1.35 [1.11, 1.60] | +5 [+2, +7] | -0.19 [-0.34, -0.07] |
| pedestrian / moving | pi3_n1/mono_depth.unidepth_v2 | 1153 | 56 [50, 61] | 1.68 [1.34, 2.00] |  |  |
| pedestrian / moving | pi3_n2/mono_depth.unidepth_v2 | 1153 | 59 [54, 65] | 1.49 [1.19, 1.84] | +4 [+2, +6] | -0.19 [-0.33, -0.02] |
| pedestrian / moving | pi3_n4/mono_depth.unidepth_v2 | 1153 | 60 [54, 65] | 1.45 [1.15, 1.78] | +4 [+1, +7] | -0.23 [-0.40, -0.03] |
| pedestrian / moving | pi3_n8/mono_depth.unidepth_v2 | 1153 | 60 [54, 66] | 1.49 [1.21, 1.80] | +4 [+1, +7] | -0.19 [-0.37, -0.01] |
| pedestrian / moving | pi3_s2/mono_depth.unidepth_v2 | 1153 | 57 [52, 63] | 1.55 [1.21, 1.86] | +2 [-2, +6] | -0.12 [-0.34, +0.09] |
| pedestrian / moving | pi3_s4/mono_depth.unidepth_v2 | 1153 | 58 [52, 64] | 1.52 [1.20, 1.83] | +3 [-2, +7] | -0.16 [-0.39, +0.07] |
| pedestrian / moving | pi3_shuf/mono_depth.unidepth_v2 | 1153 | 59 [54, 65] | 1.49 [1.23, 1.76] | +4 [+0, +7] | -0.19 [-0.37, +0.00] |
| pedestrian / static | pi3_n1/mono_depth.unidepth_v2 | 679 | 63 [54, 71] | 1.32 [1.01, 1.83] |  |  |
| pedestrian / static | pi3_n2/mono_depth.unidepth_v2 | 679 | 64 [55, 71] | 1.32 [1.06, 1.74] | +1 [-1, +3] | +0.01 [-0.12, +0.15] |
| pedestrian / static | pi3_n4/mono_depth.unidepth_v2 | 679 | 67 [59, 74] | 1.09 [0.89, 1.43] | +4 [-1, +8] | -0.22 [-0.52, -0.01] |
| pedestrian / static | pi3_n8/mono_depth.unidepth_v2 | 679 | 69 [62, 75] | 1.13 [0.94, 1.38] | +6 [+2, +11] | -0.19 [-0.52, -0.02] |
| pedestrian / static | pi3_s2/mono_depth.unidepth_v2 | 679 | 66 [58, 73] | 1.32 [1.11, 1.58] | +3 [-0, +8] | +0.00 [-0.30, +0.18] |
| pedestrian / static | pi3_s4/mono_depth.unidepth_v2 | 679 | 66 [59, 72] | 1.24 [1.07, 1.52] | +3 [-1, +10] | -0.08 [-0.37, +0.12] |
| pedestrian / static | pi3_shuf/mono_depth.unidepth_v2 | 679 | 69 [62, 75] | 1.12 [0.93, 1.39] | +6 [+2, +11] | -0.20 [-0.52, -0.02] |
| pedestrian / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 542 | 87 [82, 91] | 0.59 [0.53, 0.75] |  |  |
| pedestrian / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 542 | 89 [84, 92] | 0.58 [0.52, 0.75] | +1 [-1, +3] | -0.01 [-0.06, +0.02] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 542 | 88 [82, 91] | 0.59 [0.53, 0.72] | +0 [-2, +3] | -0.00 [-0.08, +0.03] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 542 | 90 [85, 93] | 0.60 [0.55, 0.74] | +3 [+0, +5] | +0.01 [-0.06, +0.06] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 542 | 89 [84, 92] | 0.64 [0.58, 0.79] | +2 [-1, +5] | +0.05 [-0.05, +0.12] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 542 | 89 [84, 92] | 0.64 [0.58, 0.80] | +1 [-1, +4] | +0.05 [-0.06, +0.14] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 542 | 90 [85, 93] | 0.61 [0.55, 0.75] | +3 [+0, +5] | +0.02 [-0.06, +0.06] |
| pedestrian / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 1291 | 46 [42, 50] | 2.22 [1.99, 2.53] |  |  |
| pedestrian / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 1291 | 49 [45, 53] | 2.04 [1.88, 2.28] | +3 [+1, +6] | -0.19 [-0.34, -0.05] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 1291 | 52 [47, 56] | 1.91 [1.67, 2.14] | +5 [+2, +9] | -0.31 [-0.53, -0.09] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 1291 | 52 [47, 56] | 1.91 [1.70, 2.15] | +6 [+2, +9] | -0.31 [-0.52, -0.11] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 1291 | 49 [44, 52] | 2.04 [1.89, 2.27] | +3 [-1, +6] | -0.18 [-0.41, +0.03] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 1291 | 50 [45, 54] | 2.02 [1.80, 2.32] | +4 [-1, +8] | -0.20 [-0.47, +0.06] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 1291 | 52 [47, 56] | 1.93 [1.69, 2.13] | +5 [+2, +9] | -0.29 [-0.52, -0.10] |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 257 | 69 [53, 83] | 0.91 [0.55, 1.89] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 257 | 71 [55, 84] | 0.91 [0.54, 1.77] | +2 [+0, +5] | -0.00 [-0.17, +0.12] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 257 | 70 [53, 84] | 0.80 [0.53, 1.68] | +2 [-2, +5] | -0.11 [-0.29, +0.04] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 257 | 72 [55, 85] | 0.80 [0.56, 1.65] | +3 [-0, +7] | -0.11 [-0.29, +0.04] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 257 | 71 [55, 85] | 0.85 [0.56, 1.74] | +2 [-1, +7] | -0.06 [-0.34, +0.05] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 257 | 70 [53, 84] | 0.93 [0.55, 1.76] | +2 [-3, +7] | +0.03 [-0.20, +0.12] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 257 | 71 [55, 85] | 0.79 [0.55, 1.68] | +2 [-1, +6] | -0.12 [-0.28, +0.04] |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 613 | 65 [58, 72] | 1.27 [1.01, 1.64] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 613 | 69 [62, 75] | 1.18 [0.95, 1.47] | +4 [+1, +6] | -0.09 [-0.21, +0.04] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 613 | 70 [63, 76] | 1.08 [0.91, 1.40] | +5 [+1, +9] | -0.19 [-0.35, -0.01] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 613 | 71 [64, 78] | 1.10 [0.88, 1.39] | +6 [+2, +10] | -0.18 [-0.37, +0.01] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 613 | 67 [60, 75] | 1.18 [0.96, 1.46] | +2 [-2, +7] | -0.10 [-0.28, +0.09] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 613 | 67 [59, 75] | 1.16 [0.97, 1.50] | +2 [-3, +7] | -0.11 [-0.27, +0.09] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 613 | 70 [63, 77] | 1.10 [0.88, 1.41] | +5 [+1, +10] | -0.17 [-0.36, +0.02] |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 963 | 51 [46, 56] | 1.96 [1.62, 2.32] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 963 | 54 [48, 58] | 1.86 [1.61, 2.13] | +2 [-0, +5] | -0.10 [-0.26, +0.07] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 963 | 55 [50, 61] | 1.66 [1.39, 2.03] | +4 [+0, +8] | -0.30 [-0.51, -0.05] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 963 | 56 [51, 61] | 1.68 [1.44, 1.95] | +5 [+2, +8] | -0.28 [-0.51, -0.08] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 963 | 54 [49, 58] | 1.77 [1.64, 2.03] | +2 [-1, +6] | -0.19 [-0.41, +0.12] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 963 | 55 [50, 59] | 1.70 [1.55, 2.01] | +4 [-1, +8] | -0.26 [-0.51, +0.08] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 963 | 56 [51, 61] | 1.67 [1.46, 1.94] | +5 [+1, +8] | -0.29 [-0.51, -0.08] |
