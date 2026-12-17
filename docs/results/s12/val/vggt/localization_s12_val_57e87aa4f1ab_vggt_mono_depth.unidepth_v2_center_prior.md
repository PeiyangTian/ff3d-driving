# Localization per frame variant (`center_prior`, rows `s12_val_57e87aa4f1ab_vggt_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

299 scored objects from 10 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth.unidepth_v2 | 220 | 15 [9, 24] | 5.05 [4.07, 7.04] |  |  |
| car / all | vggt_n2/mono_depth.unidepth_v2 | 220 | 16 [11, 26] | 4.98 [4.54, 7.47] | +1 [+0, +5] | -0.07 [-0.33, +0.86] |
| car / all | vggt_n4/mono_depth.unidepth_v2 | 220 | 18 [12, 29] | 4.66 [4.34, 6.78] | +3 [+0, +9] | -0.39 [-0.73, +0.75] |
| car / all | vggt_n8/mono_depth.unidepth_v2 | 220 | 23 [15, 34] | 4.17 [3.66, 7.04] | +8 [+3, +14] | -0.88 [-1.27, +0.33] |
| car / all | vggt_s2/mono_depth.unidepth_v2 | 220 | 28 [18, 39] | 3.88 [3.21, 9.72] | +13 [+6, +22] | -1.17 [-1.67, +1.84] |
| car / all | vggt_s4/mono_depth.unidepth_v2 | 220 | 30 [20, 45] | 3.78 [2.61, 8.74] | +15 [+8, +28] | -1.27 [-2.02, +1.45] |
| car / all | vggt_shuf/mono_depth.unidepth_v2 | 220 | 23 [15, 34] | 4.17 [3.66, 7.03] | +8 [+3, +14] | -0.88 [-1.25, +0.38] |
| car / moving | vggt_n1/mono_depth.unidepth_v2 | 31 | 10 [0, 36] | 4.94 [3.34, 9.45] |  |  |
| car / moving | vggt_n2/mono_depth.unidepth_v2 | 31 | 16 [5, 44] | 4.73 [2.83, 7.42] | +6 [+0, +19] | -0.21 [-2.01, +0.72] |
| car / moving | vggt_n4/mono_depth.unidepth_v2 | 31 | 19 [5, 57] | 4.60 [1.59, 6.65] | +10 [+2, +27] | -0.34 [-2.85, +0.56] |
| car / moving | vggt_n8/mono_depth.unidepth_v2 | 31 | 19 [5, 57] | 4.38 [1.39, 7.32] | +10 [+2, +27] | -0.56 [-2.27, +0.36] |
| car / moving | vggt_s2/mono_depth.unidepth_v2 | 31 | 23 [5, 64] | 4.12 [0.98, 11.21] | +13 [+4, +33] | -0.82 [-2.83, +2.68] |
| car / moving | vggt_s4/mono_depth.unidepth_v2 | 31 | 29 [9, 83] | 3.77 [1.05, 11.98] | +19 [+7, +56] | -1.17 [-3.65, +3.93] |
| car / moving | vggt_shuf/mono_depth.unidepth_v2 | 31 | 19 [5, 57] | 4.41 [1.38, 7.23] | +10 [+2, +27] | -0.53 [-2.27, +0.34] |
| car / static | vggt_n1/mono_depth.unidepth_v2 | 185 | 16 [11, 26] | 4.97 [4.19, 9.38] |  |  |
| car / static | vggt_n2/mono_depth.unidepth_v2 | 185 | 16 [11, 26] | 4.97 [4.47, 9.87] | +0 [+0, +0] | +0.00 [-0.16, +3.03] |
| car / static | vggt_n4/mono_depth.unidepth_v2 | 185 | 18 [13, 25] | 4.64 [4.29, 14.44] | +2 [-3, +5] | -0.33 [-0.54, +7.90] |
| car / static | vggt_n8/mono_depth.unidepth_v2 | 185 | 24 [16, 30] | 4.07 [3.57, 15.77] | +8 [+0, +12] | -0.89 [-1.31, +7.78] |
| car / static | vggt_s2/mono_depth.unidepth_v2 | 185 | 29 [22, 42] | 3.78 [3.21, 19.02] | +13 [+3, +24] | -1.18 [-1.86, +9.90] |
| car / static | vggt_s4/mono_depth.unidepth_v2 | 185 | 31 [22, 42] | 3.69 [2.94, 20.03] | +15 [+4, +25] | -1.28 [-2.05, +10.93] |
| car / static | vggt_shuf/mono_depth.unidepth_v2 | 185 | 24 [16, 30] | 4.01 [3.65, 15.74] | +8 [+0, +12] | -0.95 [-1.33, +7.64] |
| car / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 9 | 44 [0, 100] | 2.14 [0.56, 7.04] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 9 | 44 [0, 100] | 2.23 [0.63, 4.73] | +0 [+0, +0] | +0.09 [-2.32, +0.13] |
| car / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 9 | 44 [0, 100] | 2.09 [1.19, 5.47] | +0 [+0, +0] | -0.06 [-1.57, +0.63] |
| car / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 9 | 56 [29, 100] | 1.74 [1.39, 5.07] | +11 [+0, +27] | -0.40 [-1.97, +1.18] |
| car / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 9 | 56 [0, 100] | 1.60 [0.88, 5.31] | +11 [+0, +33] | -0.54 [-5.73, +0.76] |
| car / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 9 | 56 [0, 100] | 1.92 [0.73, 5.85] | +11 [+0, +33] | -0.23 [-5.98, +0.80] |
| car / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 9 | 56 [29, 100] | 1.76 [1.38, 5.16] | +11 [+0, +27] | -0.39 [-1.88, +1.20] |
| car / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 211 | 14 [6, 19] | 5.06 [4.19, 8.16] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 211 | 15 [9, 22] | 5.13 [4.60, 8.35] | +1 [+0, +5] | +0.07 [-0.25, +1.07] |
| car / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 211 | 17 [11, 23] | 4.69 [4.37, 8.06] | +3 [+0, +10] | -0.37 [-0.65, +0.86] |
| car / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 211 | 22 [12, 27] | 4.20 [3.75, 10.02] | +8 [+1, +14] | -0.86 [-1.28, +1.45] |
| car / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 211 | 27 [15, 35] | 3.96 [3.25, 11.21] | +13 [+5, +23] | -1.10 [-1.70, +4.44] |
| car / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 211 | 29 [17, 41] | 3.82 [2.88, 11.98] | +15 [+7, +29] | -1.24 [-2.03, +3.66] |
| car / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 211 | 22 [12, 27] | 4.28 [3.76, 9.84] | +8 [+1, +14] | -0.78 [-1.35, +1.48] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 72 | 4 [0, 30] | 6.69 [4.68, 13.95] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 72 | 3 [0, 30] | 6.33 [4.36, 16.34] | -1 [-2, +0] | -0.36 [-1.74, +2.40] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 72 | 4 [0, 44] | 6.42 [4.29, 18.21] | +0 [-2, +15] | -0.27 [-1.82, +4.26] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 72 | 4 [0, 44] | 6.68 [3.82, 20.14] | +0 [-2, +15] | -0.01 [-1.56, +5.48] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 72 | 4 [0, 44] | 6.54 [3.18, 19.91] | +0 [-2, +15] | -0.15 [-1.27, +5.87] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 72 | 6 [0, 50] | 6.72 [2.82, 20.02] | +1 [-2, +21] | +0.03 [-3.08, +6.57] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 72 | 4 [0, 44] | 6.66 [3.81, 20.48] | +0 [-2, +15] | -0.03 [-1.56, +5.73] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 81 | 16 [10, 21] | 4.46 [3.10, 5.48] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 81 | 17 [11, 25] | 5.27 [3.43, 6.44] | +1 [+0, +12] | +0.82 [+0.05, +1.81] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 81 | 16 [8, 22] | 4.78 [3.21, 5.91] | +0 [-8, +6] | +0.33 [-0.38, +1.97] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 81 | 22 [12, 31] | 4.37 [3.01, 5.83] | +6 [-4, +13] | -0.09 [-1.02, +2.56] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 81 | 26 [14, 33] | 3.90 [3.20, 5.97] | +10 [+0, +21] | -0.55 [-1.28, +2.82] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 81 | 30 [20, 41] | 4.09 [3.03, 5.61] | +14 [+3, +29] | -0.36 [-1.23, +2.34] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 81 | 22 [12, 31] | 4.28 [3.03, 5.78] | +6 [-4, +13] | -0.18 [-0.95, +2.55] |
| car / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 67 | 25 [0, 35] | 3.63 [3.39, 5.81] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 67 | 28 [6, 38] | 3.71 [2.86, 5.45] | +3 [+0, +16] | +0.08 [-0.60, +0.93] |
| car / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 67 | 34 [14, 44] | 3.17 [2.91, 5.64] | +9 [+2, +33] | -0.46 [-1.30, +1.20] |
| car / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 67 | 45 [17, 50] | 2.85 [2.07, 4.15] | +19 [+0, +31] | -0.78 [-1.95, +0.52] |
| car / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 67 | 55 [26, 67] | 1.59 [1.46, 3.56] | +30 [+9, +62] | -2.04 [-4.36, -0.07] |
| car / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 67 | 57 [36, 75] | 1.52 [0.80, 2.10] | +31 [+16, +69] | -2.12 [-5.18, -1.53] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 67 | 45 [17, 50] | 2.92 [2.07, 4.18] | +19 [+0, +31] | -0.72 [-2.04, +0.54] |
| pedestrian / all | vggt_n1/mono_depth.unidepth_v2 | 79 | 30 [11, 40] | 3.81 [2.90, 6.67] |  |  |
| pedestrian / all | vggt_n2/mono_depth.unidepth_v2 | 79 | 29 [9, 40] | 4.03 [2.50, 5.39] | -1 [-6, +0] | +0.22 [-1.61, +0.43] |
| pedestrian / all | vggt_n4/mono_depth.unidepth_v2 | 79 | 34 [12, 44] | 3.65 [2.28, 5.06] | +4 [+0, +6] | -0.16 [-2.91, +0.23] |
| pedestrian / all | vggt_n8/mono_depth.unidepth_v2 | 79 | 37 [12, 47] | 3.85 [2.44, 4.84] | +6 [+0, +8] | +0.03 [-2.74, +0.57] |
| pedestrian / all | vggt_s2/mono_depth.unidepth_v2 | 79 | 34 [5, 46] | 3.60 [2.43, 4.82] | +4 [-7, +6] | -0.22 [-2.93, +0.42] |
| pedestrian / all | vggt_s4/mono_depth.unidepth_v2 | 79 | 41 [17, 50] | 3.73 [2.16, 4.98] | +10 [+0, +12] | -0.08 [-2.96, +0.58] |
| pedestrian / all | vggt_shuf/mono_depth.unidepth_v2 | 79 | 37 [12, 47] | 3.89 [2.41, 4.84] | +6 [+0, +8] | +0.08 [-2.68, +0.61] |
| pedestrian / moving | vggt_n1/mono_depth.unidepth_v2 | 19 | 21 [0, 28] | 3.97 [2.71, 11.55] |  |  |
| pedestrian / moving | vggt_n2/mono_depth.unidepth_v2 | 19 | 21 [0, 45] | 4.50 [2.78, 11.19] | +0 [-11, +20] | +0.53 [-1.14, +1.23] |
| pedestrian / moving | vggt_n4/mono_depth.unidepth_v2 | 19 | 11 [0, 26] | 3.81 [3.67, 12.37] | -11 [-21, +0] | -0.16 [-2.87, +2.17] |
| pedestrian / moving | vggt_n8/mono_depth.unidepth_v2 | 19 | 16 [0, 26] | 4.50 [3.85, 12.21] | -5 [-11, +0] | +0.53 [-1.45, +1.80] |
| pedestrian / moving | vggt_s2/mono_depth.unidepth_v2 | 19 | 11 [0, 21] | 4.22 [3.60, 7.77] | -11 [-19, +0] | +0.25 [-1.88, +2.71] |
| pedestrian / moving | vggt_s4/mono_depth.unidepth_v2 | 19 | 26 [0, 40] | 4.32 [3.85, 9.62] | +5 [+0, +18] | +0.35 [-2.14, +2.24] |
| pedestrian / moving | vggt_shuf/mono_depth.unidepth_v2 | 19 | 16 [0, 26] | 4.42 [3.89, 12.26] | -5 [-11, +0] | +0.45 [-1.54, +1.81] |
| pedestrian / static | vggt_n1/mono_depth.unidepth_v2 | 60 | 33 [5, 100] | 3.79 [0.71, 6.53] |  |  |
| pedestrian / static | vggt_n2/mono_depth.unidepth_v2 | 60 | 32 [5, 100] | 3.42 [0.58, 5.33] | -2 [-2, +0] | -0.37 [-2.55, +0.09] |
| pedestrian / static | vggt_n4/mono_depth.unidepth_v2 | 60 | 42 [12, 100] | 2.42 [0.64, 5.13] | +8 [+0, +38] | -1.37 [-5.03, +0.17] |
| pedestrian / static | vggt_n8/mono_depth.unidepth_v2 | 60 | 43 [11, 100] | 2.80 [0.59, 4.77] | +10 [+0, +25] | -0.99 [-4.44, -0.11] |
| pedestrian / static | vggt_s2/mono_depth.unidepth_v2 | 60 | 42 [11, 100] | 2.58 [1.14, 4.81] | +8 [+0, +25] | -1.20 [-4.66, +0.44] |
| pedestrian / static | vggt_s4/mono_depth.unidepth_v2 | 60 | 45 [11, 100] | 2.57 [1.04, 4.92] | +12 [+0, +25] | -1.22 [-4.55, +0.34] |
| pedestrian / static | vggt_shuf/mono_depth.unidepth_v2 | 60 | 43 [11, 100] | 2.75 [0.61, 4.77] | +10 [+0, +25] | -1.04 [-4.46, -0.04] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 9 | 22 [0, 100] | 6.69 [0.71, 7.64] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 9 | 22 [0, 100] | 5.18 [0.58, 6.11] | +0 [+0, +0] | -1.52 [-4.13, -0.11] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 9 | 56 [0, 100] | 1.28 [0.64, 6.26] | +33 [+0, +60] | -5.41 [-6.35, +0.05] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 9 | 56 [0, 100] | 1.21 [0.59, 7.07] | +33 [+0, +60] | -5.48 [-6.43, +1.45] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 9 | 44 [0, 100] | 2.25 [1.14, 7.19] | +22 [+0, +40] | -4.45 [-5.39, +1.72] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 9 | 56 [0, 100] | 1.19 [1.04, 7.37] | +33 [+0, +60] | -5.50 [-6.44, +2.24] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 9 | 56 [0, 100] | 1.40 [0.61, 7.04] | +33 [+0, +60] | -5.29 [-6.23, +1.40] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 70 | 31 [6, 38] | 3.79 [3.12, 7.50] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 70 | 30 [6, 38] | 3.87 [2.53, 6.00] | -1 [-9, +0] | +0.08 [-1.14, +0.57] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 70 | 31 [6, 42] | 3.89 [2.33, 5.41] | +0 [-18, +4] | +0.10 [-1.70, +0.25] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 70 | 34 [6, 46] | 3.97 [2.46, 6.42] | +3 [-18, +8] | +0.18 [-0.98, +0.53] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 70 | 33 [0, 44] | 3.87 [2.47, 6.98] | +1 [-10, +6] | +0.08 [-1.60, +0.26] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 70 | 39 [12, 48] | 3.86 [2.36, 5.84] | +7 [-9, +10] | +0.07 [-1.45, +0.57] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 70 | 34 [6, 46] | 3.96 [2.43, 6.37] | +3 [-18, +8] | +0.17 [-0.98, +0.51] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 57 | 33 [0, 60] | 3.28 [1.61, 5.81] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 57 | 33 [0, 60] | 3.15 [1.70, 5.35] | +0 [+0, +0] | -0.13 [-0.67, +0.19] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 57 | 37 [0, 60] | 3.96 [1.67, 5.19] | +4 [+0, +4] | +0.68 [-0.83, +0.68] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 57 | 40 [0, 60] | 3.94 [1.41, 4.84] | +7 [+0, +8] | +0.66 [-1.06, +1.45] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 57 | 39 [0, 60] | 3.95 [1.25, 4.82] | +5 [+0, +6] | +0.67 [-0.99, +1.72] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 57 | 42 [0, 60] | 3.91 [1.40, 5.14] | +9 [+0, +11] | +0.63 [-1.11, +2.24] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 57 | 40 [0, 60] | 3.94 [1.44, 4.84] | +7 [+0, +8] | +0.66 [-1.07, +1.40] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 9 | 11 [0, 33] | 3.97 [3.81, 6.68] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 9 | 11 [0, 33] | 4.74 [3.71, 5.33] | +0 [+0, +0] | +0.77 [-1.94, +0.77] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 9 | 22 [17, 33] | 3.32 [3.32, 3.41] | +11 [+0, +17] | -0.65 [-3.36, -0.50] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 9 | 33 [33, 33] | 2.73 [2.36, 2.98] | +22 [+0, +33] | -1.24 [-3.95, -1.24] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 9 | 11 [0, 17] | 2.25 [2.14, 2.82] | +0 [-33, +17] | -1.72 [-4.43, -1.63] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 9 | 44 [33, 67] | 2.53 [1.26, 2.89] | +33 [+33, +33] | -1.44 [-4.15, -1.44] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 9 | 33 [33, 33] | 2.66 [2.38, 3.04] | +22 [+0, +33] | -1.31 [-4.01, -1.31] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 13 | 31 [0, 80] | 5.82 [0.86, 13.57] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 13 | 23 [0, 80] | 5.18 [0.74, 12.94] | -8 [-12, +0] | -0.64 [-2.57, -0.12] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 13 | 31 [0, 80] | 3.65 [0.77, 15.17] | +0 [+0, +0] | -2.17 [-4.29, +1.59] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 13 | 23 [0, 80] | 4.50 [0.71, 14.64] | -8 [-12, +0] | -1.32 [-2.38, +1.07] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 13 | 31 [0, 80] | 3.89 [1.28, 7.77] | +0 [+0, +0] | -1.93 [-5.80, +0.77] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 13 | 31 [0, 80] | 3.85 [1.19, 9.65] | +0 [+0, +0] | -1.96 [-3.93, +0.39] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 13 | 23 [0, 80] | 4.42 [0.73, 14.74] | -8 [-12, +0] | -1.40 [-2.43, +1.17] |
