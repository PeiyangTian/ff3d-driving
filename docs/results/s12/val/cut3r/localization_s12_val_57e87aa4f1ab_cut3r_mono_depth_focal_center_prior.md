# Localization per frame variant (`center_prior`, rows `s12_val_57e87aa4f1ab_cut3r_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

299 scored objects from 10 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth_focal | 220 | 17 [10, 27] | 5.41 [4.38, 7.03] |  |  |
| car / all | cut3r_n2/mono_depth_focal | 220 | 12 [7, 25] | 6.01 [5.21, 8.05] | -5 [-7, +0] | +0.61 [+0.38, +1.34] |
| car / all | cut3r_n4/mono_depth_focal | 220 | 13 [7, 24] | 6.25 [5.56, 8.01] | -5 [-7, -1] | +0.84 [+0.70, +1.23] |
| car / all | cut3r_n8/mono_depth_focal | 220 | 12 [7, 24] | 6.36 [5.83, 8.24] | -5 [-8, -1] | +0.95 [+0.53, +1.47] |
| car / all | cut3r_s2/mono_depth_focal | 220 | 11 [6, 23] | 6.30 [5.75, 8.29] | -6 [-8, -1] | +0.89 [+0.69, +1.43] |
| car / all | cut3r_s4/mono_depth_focal | 220 | 10 [6, 20] | 6.52 [5.57, 8.15] | -7 [-10, -2] | +1.12 [+0.62, +1.42] |
| car / all | cut3r_shuf/mono_depth_focal | 220 | 12 [8, 23] | 6.18 [5.57, 7.91] | -5 [-7, +0] | +0.77 [+0.25, +1.19] |
| car / moving | cut3r_n1/mono_depth_focal | 31 | 35 [17, 50] | 3.57 [2.12, 8.57] |  |  |
| car / moving | cut3r_n2/mono_depth_focal | 31 | 32 [17, 44] | 3.63 [2.59, 10.06] | -3 [-8, +0] | +0.06 [-0.12, +1.49] |
| car / moving | cut3r_n4/mono_depth_focal | 31 | 35 [17, 50] | 3.54 [2.46, 10.59] | +0 [+0, +0] | -0.03 [-0.25, +2.02] |
| car / moving | cut3r_n8/mono_depth_focal | 31 | 35 [17, 50] | 3.50 [2.36, 10.81] | +0 [+0, +0] | -0.07 [-0.28, +2.24] |
| car / moving | cut3r_s2/mono_depth_focal | 31 | 32 [17, 44] | 3.82 [2.60, 10.03] | -3 [-8, +0] | +0.25 [-0.06, +1.46] |
| car / moving | cut3r_s4/mono_depth_focal | 31 | 29 [14, 36] | 3.86 [2.45, 8.04] | -6 [-17, +0] | +0.30 [-0.59, +1.26] |
| car / moving | cut3r_shuf/mono_depth_focal | 31 | 32 [17, 44] | 3.46 [2.43, 9.95] | -3 [-8, +0] | -0.11 [-0.32, +1.38] |
| car / static | cut3r_n1/mono_depth_focal | 185 | 15 [4, 19] | 5.39 [4.35, 7.46] |  |  |
| car / static | cut3r_n2/mono_depth_focal | 185 | 9 [2, 17] | 6.00 [5.19, 8.43] | -5 [-7, +0] | +0.61 [+0.38, +1.34] |
| car / static | cut3r_n4/mono_depth_focal | 185 | 9 [1, 13] | 6.24 [5.54, 8.52] | -5 [-8, -1] | +0.85 [+0.77, +1.34] |
| car / static | cut3r_n8/mono_depth_focal | 185 | 8 [1, 12] | 6.31 [5.81, 8.55] | -6 [-9, -1] | +0.92 [+0.58, +1.54] |
| car / static | cut3r_s2/mono_depth_focal | 185 | 8 [1, 12] | 6.29 [5.73, 8.50] | -6 [-9, -1] | +0.90 [+0.76, +1.51] |
| car / static | cut3r_s4/mono_depth_focal | 185 | 7 [1, 11] | 6.41 [5.51, 8.42] | -8 [-11, -1] | +1.02 [+0.66, +1.54] |
| car / static | cut3r_shuf/mono_depth_focal | 185 | 9 [3, 12] | 6.19 [5.57, 8.27] | -5 [-9, +0] | +0.81 [+0.52, +1.24] |
| car / range 0–20 m | cut3r_n1/mono_depth_focal | 9 | 89 [67, 100] | 1.36 [0.71, 1.54] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth_focal | 9 | 89 [67, 100] | 1.53 [0.94, 1.79] | +0 [+0, +0] | +0.17 [-0.56, +0.49] |
| car / range 0–20 m | cut3r_n4/mono_depth_focal | 9 | 89 [67, 100] | 1.58 [0.72, 1.87] | +0 [+0, +0] | +0.22 [-0.78, +0.51] |
| car / range 0–20 m | cut3r_n8/mono_depth_focal | 9 | 89 [67, 100] | 1.53 [0.81, 1.80] | +0 [+0, +0] | +0.17 [-0.68, +0.52] |
| car / range 0–20 m | cut3r_s2/mono_depth_focal | 9 | 89 [67, 100] | 1.20 [0.76, 1.53] | +0 [+0, +0] | -0.15 [-0.74, +0.50] |
| car / range 0–20 m | cut3r_s4/mono_depth_focal | 9 | 89 [67, 100] | 1.27 [1.05, 1.75] | +0 [+0, +0] | -0.09 [-0.25, +0.40] |
| car / range 0–20 m | cut3r_shuf/mono_depth_focal | 9 | 89 [67, 100] | 1.25 [0.54, 1.79] | +0 [+0, +0] | -0.11 [-0.96, +0.43] |
| car / range 20–50 m | cut3r_n1/mono_depth_focal | 211 | 14 [4, 19] | 5.57 [4.65, 8.01] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth_focal | 211 | 9 [2, 15] | 6.32 [5.54, 9.06] | -5 [-7, +0] | +0.75 [+0.55, +1.32] |
| car / range 20–50 m | cut3r_n4/mono_depth_focal | 211 | 9 [1, 15] | 6.54 [5.78, 9.75] | -5 [-7, -1] | +0.98 [+0.77, +1.44] |
| car / range 20–50 m | cut3r_n8/mono_depth_focal | 211 | 9 [1, 15] | 6.72 [5.97, 9.23] | -6 [-8, -1] | +1.15 [+0.68, +1.45] |
| car / range 20–50 m | cut3r_s2/mono_depth_focal | 211 | 8 [1, 12] | 6.75 [5.86, 9.17] | -6 [-8, -2] | +1.18 [+0.76, +1.52] |
| car / range 20–50 m | cut3r_s4/mono_depth_focal | 211 | 7 [0, 10] | 6.73 [5.70, 8.42] | -8 [-11, -2] | +1.16 [+0.41, +1.42] |
| car / range 20–50 m | cut3r_shuf/mono_depth_focal | 211 | 9 [3, 13] | 6.44 [5.65, 9.24] | -5 [-8, +0] | +0.87 [+0.57, +1.22] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 72 | 17 [0, 35] | 5.67 [2.99, 10.13] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 72 | 12 [0, 33] | 6.50 [3.19, 11.07] | -4 [-5, +0] | +0.83 [+0.21, +1.70] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 72 | 12 [0, 35] | 6.35 [3.23, 11.36] | -4 [-7, +0] | +0.68 [+0.32, +1.76] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 72 | 12 [0, 35] | 6.80 [3.13, 11.26] | -4 [-7, +0] | +1.13 [+0.21, +1.66] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 72 | 10 [0, 33] | 6.88 [3.27, 11.18] | -7 [-9, +0] | +1.21 [+0.31, +2.02] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 72 | 8 [0, 21] | 7.01 [3.11, 11.65] | -8 [-16, +0] | +1.34 [+0.13, +2.24] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 72 | 11 [0, 33] | 6.49 [3.06, 11.27] | -6 [-7, +0] | +0.82 [+0.17, +1.48] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 81 | 10 [0, 26] | 5.48 [4.68, 7.03] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 81 | 6 [0, 26] | 6.36 [5.23, 7.87] | -4 [-6, +0] | +0.88 [+0.21, +1.00] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 81 | 6 [0, 26] | 6.66 [5.17, 8.01] | -4 [-6, +0] | +1.17 [+0.49, +1.18] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 81 | 6 [0, 26] | 6.72 [4.61, 8.24] | -4 [-6, +0] | +1.24 [-0.07, +1.30] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 81 | 6 [0, 26] | 6.77 [4.76, 8.44] | -4 [-6, +0] | +1.29 [+0.08, +1.51] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 81 | 5 [0, 26] | 7.05 [4.73, 8.40] | -5 [-9, +0] | +1.57 [+0.05, +1.69] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 81 | 7 [0, 26] | 6.51 [4.94, 7.91] | -2 [-6, +0] | +1.03 [+0.15, +1.13] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 67 | 27 [0, 35] | 4.23 [3.85, 8.73] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 67 | 19 [0, 35] | 4.94 [3.69, 10.12] | -7 [-10, +0] | +0.72 [-0.15, +1.69] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 67 | 21 [0, 26] | 5.32 [3.87, 10.68] | -6 [-21, +0] | +1.10 [+0.00, +2.02] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 67 | 18 [0, 26] | 5.21 [4.37, 10.94] | -9 [-21, +0] | +0.99 [+0.50, +2.24] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 67 | 19 [0, 26] | 5.35 [4.54, 10.35] | -7 [-21, +0] | +1.12 [+0.64, +1.61] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 67 | 18 [0, 26] | 5.00 [4.27, 8.44] | -9 [-21, +0] | +0.77 [-0.54, +1.31] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 67 | 19 [0, 26] | 4.76 [3.76, 10.10] | -7 [-21, +0] | +0.53 [+0.02, +1.60] |
| pedestrian / all | cut3r_n1/mono_depth_focal | 79 | 24 [13, 50] | 2.85 [2.42, 11.38] |  |  |
| pedestrian / all | cut3r_n2/mono_depth_focal | 79 | 23 [16, 50] | 3.65 [2.72, 12.54] | -1 [-4, +6] | +0.80 [-0.42, +1.35] |
| pedestrian / all | cut3r_n4/mono_depth_focal | 79 | 28 [18, 57] | 3.38 [1.79, 12.85] | +4 [-2, +22] | +0.53 [-1.02, +1.39] |
| pedestrian / all | cut3r_n8/mono_depth_focal | 79 | 27 [16, 60] | 3.54 [1.42, 12.91] | +3 [-6, +28] | +0.69 [-2.28, +1.40] |
| pedestrian / all | cut3r_s2/mono_depth_focal | 79 | 27 [18, 57] | 3.44 [1.64, 12.94] | +3 [-4, +22] | +0.59 [-1.60, +1.43] |
| pedestrian / all | cut3r_s4/mono_depth_focal | 79 | 20 [9, 48] | 3.52 [2.41, 13.02] | -4 [-6, +0] | +0.67 [-1.03, +1.47] |
| pedestrian / all | cut3r_shuf/mono_depth_focal | 79 | 24 [16, 52] | 3.42 [1.56, 12.93] | +0 [-6, +17] | +0.57 [-2.09, +1.46] |
| pedestrian / moving | cut3r_n1/mono_depth_focal | 19 | 26 [11, 60] | 4.14 [1.24, 24.62] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth_focal | 19 | 32 [17, 60] | 3.06 [1.24, 25.04] | +5 [+0, +11] | -1.07 [-1.07, +1.26] |
| pedestrian / moving | cut3r_n4/mono_depth_focal | 19 | 37 [17, 60] | 3.49 [1.37, 26.41] | +11 [+0, +21] | -0.64 [-1.08, +1.79] |
| pedestrian / moving | cut3r_n8/mono_depth_focal | 19 | 37 [17, 60] | 3.85 [1.13, 20.08] | +11 [+0, +21] | -0.28 [-5.13, +1.75] |
| pedestrian / moving | cut3r_s2/mono_depth_focal | 19 | 37 [17, 60] | 3.94 [1.16, 20.96] | +11 [+0, +21] | -0.20 [-4.19, +1.64] |
| pedestrian / moving | cut3r_s4/mono_depth_focal | 19 | 21 [0, 60] | 4.23 [1.11, 22.49] | -5 [-11, +0] | +0.09 [-2.61, +1.93] |
| pedestrian / moving | cut3r_shuf/mono_depth_focal | 19 | 37 [17, 60] | 3.38 [1.13, 28.62] | +11 [+0, +21] | -0.75 [-1.07, +4.00] |
| pedestrian / static | cut3r_n1/mono_depth_focal | 60 | 23 [5, 100] | 2.83 [0.40, 11.59] |  |  |
| pedestrian / static | cut3r_n2/mono_depth_focal | 60 | 20 [5, 100] | 3.69 [0.20, 12.74] | -3 [-4, +0] | +0.87 [-0.21, +2.05] |
| pedestrian / static | cut3r_n4/mono_depth_focal | 60 | 25 [11, 100] | 3.36 [0.25, 12.98] | +2 [-2, +25] | +0.54 [-1.56, +1.47] |
| pedestrian / static | cut3r_n8/mono_depth_focal | 60 | 23 [11, 100] | 3.50 [0.31, 13.00] | +0 [-7, +38] | +0.67 [-1.65, +1.54] |
| pedestrian / static | cut3r_s2/mono_depth_focal | 60 | 23 [11, 100] | 3.43 [0.37, 13.03] | +0 [-4, +25] | +0.60 [-1.83, +1.56] |
| pedestrian / static | cut3r_s4/mono_depth_focal | 60 | 20 [5, 100] | 3.40 [0.52, 13.09] | -3 [-4, +0] | +0.57 [-1.93, +1.64] |
| pedestrian / static | cut3r_shuf/mono_depth_focal | 60 | 20 [9, 100] | 3.42 [0.21, 13.03] | -3 [-7, +13] | +0.59 [-2.06, +1.55] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth_focal | 9 | 56 [20, 100] | 1.32 [0.40, 2.71] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth_focal | 9 | 56 [20, 100] | 1.64 [0.20, 4.50] | +0 [+0, +0] | +0.32 [-0.41, +1.79] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth_focal | 9 | 67 [40, 100] | 1.19 [0.25, 2.64] | +11 [+0, +20] | -0.13 [-0.60, -0.02] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth_focal | 9 | 78 [60, 100] | 1.13 [0.31, 1.85] | +22 [+0, +40] | -0.19 [-0.86, +0.01] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth_focal | 9 | 67 [40, 100] | 1.16 [0.37, 2.47] | +11 [+0, +20] | -0.15 [-0.92, +0.00] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth_focal | 9 | 44 [0, 100] | 2.27 [0.52, 2.85] | -11 [-20, +0] | +0.96 [-0.13, +0.96] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth_focal | 9 | 56 [20, 100] | 1.13 [0.21, 2.12] | +0 [+0, +0] | -0.18 [-0.80, -0.01] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth_focal | 70 | 20 [6, 25] | 2.90 [2.70, 11.66] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth_focal | 70 | 19 [6, 21] | 3.69 [3.06, 12.80] | -1 [-4, +9] | +0.79 [-2.00, +1.17] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth_focal | 70 | 23 [6, 37] | 3.51 [3.06, 13.05] | +3 [-2, +27] | +0.60 [-1.70, +1.47] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth_focal | 70 | 20 [6, 37] | 3.61 [3.11, 13.12] | +0 [-6, +27] | +0.71 [-2.28, +1.54] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth_focal | 70 | 21 [6, 37] | 3.63 [3.20, 13.11] | +1 [-4, +27] | +0.73 [-0.71, +1.56] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth_focal | 70 | 17 [6, 21] | 3.65 [3.44, 13.17] | -3 [-4, +0] | +0.75 [-1.07, +1.64] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth_focal | 70 | 20 [6, 37] | 3.61 [3.11, 13.14] | +0 [-6, +27] | +0.71 [-2.23, +1.55] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 57 | 25 [0, 80] | 2.85 [1.24, 11.65] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 57 | 21 [0, 80] | 3.53 [1.24, 12.77] | -4 [-4, +0] | +0.69 [+0.01, +1.18] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 57 | 23 [0, 80] | 3.39 [1.19, 13.04] | -2 [-2, +0] | +0.54 [-0.05, +1.47] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 57 | 19 [0, 80] | 3.54 [1.13, 13.08] | -5 [-6, +0] | +0.69 [-0.11, +1.54] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 57 | 21 [0, 80] | 3.48 [1.16, 13.08] | -4 [-4, +0] | +0.64 [-0.07, +1.56] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 57 | 21 [0, 80] | 3.54 [1.11, 13.12] | -4 [-4, +0] | +0.69 [-0.13, +1.64] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 57 | 19 [0, 80] | 3.59 [1.13, 13.09] | -5 [-6, +0] | +0.74 [-0.10, +1.55] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 9 | 11 [0, 17] | 2.71 [2.63, 8.63] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 9 | 11 [0, 17] | 4.59 [3.50, 8.95] | +0 [+0, +0] | +1.88 [+0.18, +1.88] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 9 | 22 [0, 33] | 4.41 [3.45, 8.95] | +11 [+0, +17] | +1.70 [+0.31, +1.70] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 9 | 22 [0, 33] | 4.33 [3.41, 9.48] | +11 [+0, +17] | +1.62 [+0.28, +1.62] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 9 | 22 [0, 33] | 4.21 [2.73, 9.27] | +11 [+0, +17] | +1.49 [+0.10, +1.49] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 9 | 11 [0, 17] | 4.18 [3.00, 9.10] | +0 [+0, +0] | +1.47 [+0.36, +1.47] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 9 | 11 [0, 17] | 3.74 [3.17, 9.92] | +0 [+0, +0] | +1.03 [+0.34, +1.28] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 13 | 31 [7, 100] | 2.87 [0.63, 39.16] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 13 | 38 [14, 100] | 3.06 [0.22, 39.22] | +8 [+0, +12] | +0.19 [-0.99, +0.49] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 13 | 54 [20, 100] | 1.79 [0.40, 41.74] | +23 [+0, +36] | -1.08 [-2.45, +2.58] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 13 | 62 [20, 100] | 1.76 [0.46, 29.01] | +31 [+0, +48] | -1.12 [-10.16, +1.08] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 13 | 54 [20, 100] | 1.95 [0.55, 30.85] | +23 [+0, +36] | -0.92 [-8.32, +1.27] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 13 | 23 [0, 100] | 3.22 [0.71, 34.07] | -8 [-12, +0] | +0.35 [-5.10, +0.93] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 13 | 54 [20, 100] | 1.79 [0.30, 46.09] | +23 [+0, +36] | -1.08 [-2.77, +6.92] |
