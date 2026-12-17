# Localization per frame variant (`center_prior`, rows `s12_val_57e87aa4f1ab_cut3r_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

299 scored objects from 10 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth.unidepth_v2 | 220 | 17 [10, 30] | 5.44 [4.85, 7.27] |  |  |
| car / all | cut3r_n2/mono_depth.unidepth_v2 | 220 | 14 [9, 31] | 6.15 [5.37, 8.17] | -3 [-5, +2] | +0.71 [+0.32, +1.41] |
| car / all | cut3r_n4/mono_depth.unidepth_v2 | 220 | 14 [7, 33] | 6.40 [5.74, 8.59] | -3 [-5, +2] | +0.96 [+0.57, +1.42] |
| car / all | cut3r_n8/mono_depth.unidepth_v2 | 220 | 11 [7, 28] | 6.40 [5.64, 8.64] | -5 [-8, +0] | +0.96 [+0.31, +1.27] |
| car / all | cut3r_s2/mono_depth.unidepth_v2 | 220 | 12 [8, 26] | 6.25 [5.66, 8.11] | -5 [-7, +0] | +0.81 [+0.52, +1.26] |
| car / all | cut3r_s4/mono_depth.unidepth_v2 | 220 | 13 [9, 26] | 6.25 [5.45, 8.13] | -4 [-7, +1] | +0.81 [+0.13, +1.14] |
| car / all | cut3r_shuf/mono_depth.unidepth_v2 | 220 | 14 [9, 36] | 6.25 [5.36, 8.26] | -3 [-6, +6] | +0.80 [+0.10, +1.12] |
| car / moving | cut3r_n1/mono_depth.unidepth_v2 | 31 | 39 [13, 63] | 3.44 [1.46, 7.03] |  |  |
| car / moving | cut3r_n2/mono_depth.unidepth_v2 | 31 | 35 [9, 64] | 3.41 [1.69, 8.13] | -3 [-9, +14] | -0.03 [-0.14, +1.52] |
| car / moving | cut3r_n4/mono_depth.unidepth_v2 | 31 | 39 [9, 70] | 3.28 [1.55, 8.67] | +0 [-7, +14] | -0.16 [-0.20, +2.03] |
| car / moving | cut3r_n8/mono_depth.unidepth_v2 | 31 | 32 [9, 55] | 3.28 [1.83, 8.89] | -6 [-9, +0] | -0.17 [-0.17, +2.21] |
| car / moving | cut3r_s2/mono_depth.unidepth_v2 | 31 | 35 [13, 55] | 3.58 [1.94, 8.19] | -3 [-8, +0] | +0.13 [-0.01, +1.43] |
| car / moving | cut3r_s4/mono_depth.unidepth_v2 | 31 | 35 [13, 55] | 3.65 [1.91, 7.56] | -3 [-8, +0] | +0.21 [-0.12, +0.89] |
| car / moving | cut3r_shuf/mono_depth.unidepth_v2 | 31 | 42 [13, 70] | 3.30 [1.70, 8.40] | +3 [+0, +14] | -0.15 [-0.32, +1.70] |
| car / static | cut3r_n1/mono_depth.unidepth_v2 | 185 | 14 [4, 22] | 5.47 [4.69, 7.59] |  |  |
| car / static | cut3r_n2/mono_depth.unidepth_v2 | 185 | 10 [4, 22] | 6.15 [5.43, 8.57] | -3 [-5, +0] | +0.68 [+0.23, +1.43] |
| car / static | cut3r_n4/mono_depth.unidepth_v2 | 185 | 10 [2, 22] | 6.43 [5.80, 8.69] | -4 [-5, +0] | +0.95 [+0.52, +1.42] |
| car / static | cut3r_n8/mono_depth.unidepth_v2 | 185 | 8 [4, 22] | 6.43 [5.70, 8.64] | -5 [-8, +0] | +0.95 [+0.17, +1.25] |
| car / static | cut3r_s2/mono_depth.unidepth_v2 | 185 | 9 [3, 16] | 6.26 [5.66, 8.57] | -5 [-8, +0] | +0.78 [+0.28, +1.28] |
| car / static | cut3r_s4/mono_depth.unidepth_v2 | 185 | 9 [4, 16] | 6.49 [5.43, 8.32] | -4 [-8, +2] | +1.02 [+0.12, +1.23] |
| car / static | cut3r_shuf/mono_depth.unidepth_v2 | 185 | 10 [4, 28] | 6.26 [5.41, 8.30] | -4 [-6, +5] | +0.79 [-0.01, +1.12] |
| car / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 9 | 78 [47, 100] | 1.22 [0.51, 2.15] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 9 | 78 [47, 100] | 1.18 [0.63, 2.14] | +0 [+0, +0] | -0.05 [-0.05, +0.31] |
| car / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 9 | 78 [47, 100] | 1.02 [0.65, 2.23] | +0 [+0, +0] | -0.20 [-0.20, +0.46] |
| car / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 9 | 78 [47, 100] | 0.95 [0.64, 2.06] | +0 [+0, +0] | -0.27 [-0.27, +0.27] |
| car / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 9 | 89 [73, 100] | 1.00 [0.48, 1.92] | +11 [+0, +27] | -0.22 [-0.23, +0.09] |
| car / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 9 | 89 [73, 100] | 1.08 [0.33, 1.93] | +11 [+0, +27] | -0.14 [-0.39, +0.02] |
| car / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 9 | 89 [73, 100] | 1.04 [0.56, 1.91] | +11 [+0, +27] | -0.18 [-0.25, +0.53] |
| car / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 211 | 14 [5, 22] | 5.55 [4.95, 7.69] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 211 | 11 [4, 22] | 6.31 [5.61, 8.60] | -3 [-5, +3] | +0.76 [+0.47, +1.42] |
| car / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 211 | 11 [3, 23] | 6.62 [5.98, 8.74] | -3 [-5, +3] | +1.07 [+0.68, +1.44] |
| car / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 211 | 9 [4, 19] | 6.53 [5.87, 8.78] | -6 [-8, +0] | +0.98 [+0.44, +1.37] |
| car / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 211 | 9 [2, 17] | 6.51 [6.02, 8.60] | -5 [-8, -1] | +0.96 [+0.65, +1.27] |
| car / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 211 | 9 [4, 17] | 6.56 [5.75, 8.39] | -5 [-8, +1] | +1.01 [+0.21, +1.18] |
| car / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 211 | 11 [5, 26] | 6.36 [5.81, 8.49] | -3 [-6, +5] | +0.80 [+0.28, +1.12] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 72 | 18 [0, 39] | 5.30 [2.14, 9.37] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 72 | 18 [0, 50] | 6.17 [2.11, 9.82] | +0 [-4, +15] | +0.87 [+0.02, +1.84] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 72 | 17 [0, 52] | 6.34 [1.94, 10.19] | -1 [-4, +15] | +1.04 [-0.09, +1.64] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 72 | 11 [0, 36] | 6.49 [2.54, 10.33] | -7 [-9, +0] | +1.19 [+0.40, +1.60] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 72 | 11 [0, 36] | 6.42 [2.95, 10.04] | -7 [-9, +0] | +1.12 [+0.78, +1.60] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 72 | 11 [0, 36] | 6.37 [3.03, 10.28] | -7 [-9, +0] | +1.07 [+0.83, +1.73] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 72 | 15 [0, 52] | 6.40 [1.81, 10.24] | -3 [-7, +15] | +1.10 [-0.19, +1.54] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 81 | 9 [6, 15] | 5.81 [4.22, 7.59] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 81 | 6 [4, 15] | 6.55 [5.01, 8.57] | -2 [-6, +0] | +0.74 [-0.03, +1.18] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 81 | 5 [3, 15] | 6.77 [5.71, 8.69] | -4 [-6, +0] | +0.96 [+0.35, +1.37] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 81 | 5 [1, 15] | 6.79 [5.32, 8.64] | -4 [-9, +0] | +0.98 [-0.32, +1.32] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 81 | 7 [4, 22] | 6.88 [5.65, 8.57] | -1 [-6, +9] | +1.07 [+0.17, +1.33] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 81 | 7 [1, 22] | 6.93 [4.95, 8.32] | -1 [-9, +9] | +1.12 [-0.66, +1.29] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 81 | 9 [4, 31] | 6.31 [5.26, 8.30] | +0 [-5, +15] | +0.50 [-0.48, +1.14] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 67 | 25 [14, 38] | 4.90 [4.41, 10.28] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 67 | 18 [0, 35] | 5.18 [4.34, 12.38] | -7 [-16, +0] | +0.27 [-0.58, +2.10] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 67 | 21 [0, 35] | 5.98 [5.01, 12.18] | -4 [-16, +0] | +1.08 [-0.30, +2.03] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 67 | 19 [0, 35] | 5.51 [4.83, 12.61] | -6 [-16, +0] | +0.61 [-0.60, +2.34] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 67 | 19 [0, 26] | 5.37 [4.61, 11.52] | -6 [-33, -2] | +0.47 [-1.13, +1.56] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 67 | 21 [0, 26] | 5.46 [4.78, 11.03] | -4 [-33, -1] | +0.56 [-0.96, +0.98] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 67 | 19 [0, 35] | 5.06 [4.55, 12.04] | -6 [-16, +0] | +0.16 [-0.61, +1.76] |
| pedestrian / all | cut3r_n1/mono_depth.unidepth_v2 | 79 | 43 [19, 57] | 2.40 [1.69, 7.63] |  |  |
| pedestrian / all | cut3r_n2/mono_depth.unidepth_v2 | 79 | 28 [19, 52] | 2.82 [1.98, 8.71] | -15 [-24, +0] | +0.42 [-0.37, +1.39] |
| pedestrian / all | cut3r_n4/mono_depth.unidepth_v2 | 79 | 28 [19, 52] | 2.65 [2.00, 8.84] | -15 [-24, +0] | +0.25 [-1.12, +1.41] |
| pedestrian / all | cut3r_n8/mono_depth.unidepth_v2 | 79 | 29 [19, 60] | 2.91 [1.38, 8.88] | -14 [-26, +11] | +0.50 [-1.83, +1.41] |
| pedestrian / all | cut3r_s2/mono_depth.unidepth_v2 | 79 | 33 [20, 63] | 2.86 [1.55, 8.94] | -10 [-22, +17] | +0.45 [-1.84, +1.39] |
| pedestrian / all | cut3r_s4/mono_depth.unidepth_v2 | 79 | 30 [20, 57] | 2.94 [1.78, 9.02] | -13 [-22, +6] | +0.54 [-1.17, +1.42] |
| pedestrian / all | cut3r_shuf/mono_depth.unidepth_v2 | 79 | 30 [20, 60] | 2.92 [1.81, 8.97] | -13 [-24, +11] | +0.52 [-1.30, +1.65] |
| pedestrian / moving | cut3r_n1/mono_depth.unidepth_v2 | 19 | 37 [17, 60] | 3.64 [1.24, 25.59] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth.unidepth_v2 | 19 | 32 [6, 57] | 3.53 [1.32, 24.72] | -5 [-20, +0] | -0.11 [-1.34, +1.12] |
| pedestrian / moving | cut3r_n4/mono_depth.unidepth_v2 | 19 | 32 [17, 60] | 3.66 [1.22, 25.55] | -5 [-11, +0] | +0.02 [-1.12, +1.13] |
| pedestrian / moving | cut3r_n8/mono_depth.unidepth_v2 | 19 | 42 [17, 63] | 3.53 [1.15, 19.18] | +5 [+0, +11] | -0.11 [-6.97, +1.82] |
| pedestrian / moving | cut3r_s2/mono_depth.unidepth_v2 | 19 | 42 [17, 63] | 3.69 [1.19, 19.95] | +5 [+0, +11] | +0.05 [-6.13, +1.22] |
| pedestrian / moving | cut3r_s4/mono_depth.unidepth_v2 | 19 | 37 [17, 60] | 3.93 [1.12, 21.61] | +0 [+0, +0] | +0.29 [-4.39, +1.10] |
| pedestrian / moving | cut3r_shuf/mono_depth.unidepth_v2 | 19 | 42 [17, 63] | 3.63 [1.16, 28.00] | +5 [+0, +11] | -0.00 [-1.16, +2.57] |
| pedestrian / static | cut3r_n1/mono_depth.unidepth_v2 | 60 | 45 [9, 100] | 2.15 [0.96, 7.72] |  |  |
| pedestrian / static | cut3r_n2/mono_depth.unidepth_v2 | 60 | 27 [9, 100] | 2.79 [0.98, 8.89] | -18 [-25, +0] | +0.64 [+0.02, +2.58] |
| pedestrian / static | cut3r_n4/mono_depth.unidepth_v2 | 60 | 27 [11, 100] | 2.63 [1.06, 9.09] | -18 [-27, +13] | +0.48 [-1.20, +1.41] |
| pedestrian / static | cut3r_n8/mono_depth.unidepth_v2 | 60 | 25 [11, 100] | 2.81 [0.96, 9.13] | -20 [-29, +13] | +0.66 [-1.98, +1.43] |
| pedestrian / static | cut3r_s2/mono_depth.unidepth_v2 | 60 | 30 [12, 100] | 2.82 [1.02, 9.12] | -15 [-25, +25] | +0.67 [-3.02, +1.48] |
| pedestrian / static | cut3r_s4/mono_depth.unidepth_v2 | 60 | 28 [11, 100] | 2.87 [0.80, 9.13] | -17 [-25, +13] | +0.72 [-1.38, +1.56] |
| pedestrian / static | cut3r_shuf/mono_depth.unidepth_v2 | 60 | 27 [11, 100] | 2.89 [1.07, 9.17] | -18 [-27, +13] | +0.74 [-1.94, +1.54] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 9 | 56 [20, 100] | 1.24 [0.96, 4.41] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 9 | 56 [20, 100] | 1.32 [0.98, 6.99] | +0 [+0, +0] | +0.08 [-0.70, +2.58] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 9 | 67 [40, 100] | 1.26 [1.06, 3.26] | +11 [+0, +20] | +0.02 [-1.63, +0.11] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 9 | 67 [40, 100] | 1.14 [0.96, 2.36] | +11 [+0, +20] | -0.10 [-2.05, +0.00] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 9 | 78 [60, 100] | 1.25 [1.02, 1.73] | +22 [+0, +40] | +0.01 [-2.68, +0.06] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 9 | 67 [40, 100] | 1.12 [0.80, 2.98] | +11 [+0, +20] | -0.12 [-1.43, -0.07] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 9 | 67 [40, 100] | 1.16 [1.05, 2.72] | +11 [+0, +20] | -0.08 [-1.82, +0.12] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 70 | 41 [6, 50] | 2.57 [1.98, 8.00] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 70 | 24 [6, 37] | 2.91 [2.63, 9.27] | -17 [-25, +0] | +0.34 [-1.72, +1.34] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 70 | 23 [6, 27] | 2.84 [2.39, 9.32] | -19 [-25, +0] | +0.28 [-1.35, +1.41] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 70 | 24 [6, 46] | 3.08 [2.58, 9.33] | -17 [-27, +9] | +0.52 [-1.34, +1.41] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 70 | 27 [6, 46] | 2.98 [2.56, 9.30] | -14 [-23, +9] | +0.42 [-1.22, +1.42] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 70 | 26 [6, 37] | 3.10 [2.81, 9.29] | -16 [-23, +0] | +0.53 [-0.63, +1.45] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 70 | 26 [6, 46] | 3.00 [2.60, 9.32] | -16 [-25, +9] | +0.44 [-1.11, +1.85] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 57 | 47 [3, 100] | 2.07 [1.24, 7.78] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 57 | 26 [3, 100] | 2.75 [1.32, 8.94] | -21 [-25, +0] | +0.67 [+0.08, +1.46] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 57 | 25 [0, 80] | 2.65 [1.22, 9.12] | -23 [-60, +0] | +0.58 [-0.02, +1.59] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 57 | 23 [0, 80] | 2.91 [1.15, 9.17] | -25 [-60, +0] | +0.84 [-0.08, +1.63] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 57 | 26 [0, 80] | 2.86 [1.19, 9.16] | -21 [-60, +0] | +0.79 [-0.04, +1.69] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 57 | 26 [0, 80] | 2.90 [1.12, 9.18] | -21 [-60, +0] | +0.83 [-0.12, +1.77] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 57 | 25 [0, 80] | 2.92 [1.16, 9.19] | -23 [-60, +0] | +0.85 [-0.08, +1.72] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 9 | 22 [0, 33] | 3.43 [2.85, 4.60] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 9 | 22 [0, 33] | 3.53 [2.78, 5.20] | +0 [+0, +0] | +0.09 [-0.07, +1.41] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 9 | 22 [0, 33] | 3.66 [2.65, 5.20] | +0 [+0, +0] | +0.23 [-0.20, +0.60] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 9 | 33 [0, 50] | 3.48 [2.54, 5.84] | +11 [+0, +17] | +0.05 [-0.32, +1.24] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 9 | 33 [0, 50] | 3.36 [2.64, 5.58] | +11 [+0, +17] | -0.07 [-0.24, +0.98] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 9 | 33 [0, 50] | 3.24 [2.32, 5.34] | +11 [+0, +17] | -0.19 [-0.54, +0.74] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 9 | 33 [0, 50] | 3.42 [2.67, 6.45] | +11 [+0, +17] | -0.01 [-0.18, +1.85] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 13 | 38 [14, 100] | 4.81 [0.65, 43.55] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 13 | 38 [14, 100] | 4.81 [0.52, 40.79] | +0 [+0, +0] | -0.01 [-2.76, +0.11] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 13 | 46 [18, 100] | 2.39 [0.33, 42.43] | +8 [+0, +12] | -2.42 [-3.21, +0.14] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 13 | 54 [20, 100] | 1.38 [0.19, 29.69] | +15 [+0, +24] | -3.44 [-13.86, +0.05] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 13 | 62 [20, 100] | 1.62 [0.11, 31.33] | +23 [+0, +36] | -3.19 [-12.21, +0.06] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 13 | 46 [18, 100] | 3.93 [0.06, 34.88] | +8 [+0, +12] | -0.89 [-8.66, -0.03] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 13 | 54 [20, 100] | 1.88 [0.20, 47.33] | +15 [+0, +24] | -2.94 [-3.52, +3.78] |
