# Localization per frame variant (`center_prior`, rows `s12_val_57e87aa4f1ab_vggt_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

299 scored objects from 10 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth_focal | 220 | 20 [15, 32] | 4.67 [3.78, 7.45] |  |  |
| car / all | vggt_n2/mono_depth_focal | 220 | 19 [15, 32] | 4.86 [4.17, 7.89] | -1 [-3, +3] | +0.19 [-0.34, +1.04] |
| car / all | vggt_n4/mono_depth_focal | 220 | 22 [16, 31] | 4.39 [3.98, 8.06] | +2 [-4, +4] | -0.28 [-0.76, +0.85] |
| car / all | vggt_n8/mono_depth_focal | 220 | 25 [17, 29] | 3.91 [3.16, 8.30] | +5 [-6, +9] | -0.76 [-1.28, +0.85] |
| car / all | vggt_s2/mono_depth_focal | 220 | 27 [14, 35] | 3.86 [2.92, 8.99] | +7 [-7, +13] | -0.81 [-1.41, +1.61] |
| car / all | vggt_s4/mono_depth_focal | 220 | 31 [15, 39] | 3.61 [2.84, 8.73] | +11 [-5, +17] | -1.06 [-1.75, +1.46] |
| car / all | vggt_shuf/mono_depth_focal | 220 | 25 [17, 29] | 3.91 [3.12, 8.32] | +5 [-6, +9] | -0.76 [-1.27, +0.83] |
| car / moving | vggt_n1/mono_depth_focal | 31 | 23 [7, 50] | 5.07 [2.16, 9.41] |  |  |
| car / moving | vggt_n2/mono_depth_focal | 31 | 26 [7, 52] | 4.67 [1.49, 9.06] | +3 [+0, +8] | -0.40 [-2.53, +0.30] |
| car / moving | vggt_n4/mono_depth_focal | 31 | 26 [8, 47] | 4.42 [2.04, 8.38] | +3 [-14, +9] | -0.66 [-2.78, +0.35] |
| car / moving | vggt_n8/mono_depth_focal | 31 | 26 [13, 50] | 4.59 [2.25, 8.07] | +3 [+0, +8] | -0.49 [-1.64, +0.45] |
| car / moving | vggt_s2/mono_depth_focal | 31 | 19 [0, 50] | 4.83 [2.31, 11.01] | -3 [-16, +10] | -0.24 [-2.36, +2.71] |
| car / moving | vggt_s4/mono_depth_focal | 31 | 19 [5, 57] | 3.90 [1.24, 12.05] | -3 [-14, +13] | -1.17 [-3.55, +3.35] |
| car / moving | vggt_shuf/mono_depth_focal | 31 | 26 [13, 50] | 4.58 [2.26, 8.04] | +3 [+0, +8] | -0.49 [-1.71, +0.46] |
| car / static | vggt_n1/mono_depth_focal | 185 | 20 [14, 34] | 4.41 [3.78, 8.17] |  |  |
| car / static | vggt_n2/mono_depth_focal | 185 | 18 [16, 31] | 4.68 [4.26, 9.58] | -2 [-5, +3] | +0.28 [-0.12, +3.21] |
| car / static | vggt_n4/mono_depth_focal | 185 | 22 [14, 29] | 4.31 [4.00, 13.62] | +2 [-5, +3] | -0.09 [-0.66, +7.40] |
| car / static | vggt_n8/mono_depth_focal | 185 | 25 [14, 29] | 3.80 [3.16, 13.42] | +5 [-13, +10] | -0.61 [-1.31, +7.61] |
| car / static | vggt_s2/mono_depth_focal | 185 | 29 [17, 35] | 3.64 [2.93, 17.99] | +9 [-10, +16] | -0.77 [-1.58, +9.24] |
| car / static | vggt_s4/mono_depth_focal | 185 | 34 [20, 39] | 3.43 [2.82, 18.15] | +14 [-6, +20] | -0.98 [-1.88, +10.11] |
| car / static | vggt_shuf/mono_depth_focal | 185 | 25 [14, 29] | 3.79 [3.15, 13.44] | +5 [-13, +10] | -0.62 [-1.33, +7.63] |
| car / range 0–20 m | vggt_n1/mono_depth_focal | 9 | 44 [25, 67] | 2.49 [1.24, 5.07] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth_focal | 9 | 33 [10, 62] | 2.34 [0.49, 3.04] | -11 [-33, +0] | -0.15 [-2.04, +0.56] |
| car / range 0–20 m | vggt_n4/mono_depth_focal | 9 | 33 [10, 62] | 2.40 [1.59, 3.88] | -11 [-33, +0] | -0.09 [-1.20, +0.66] |
| car / range 0–20 m | vggt_n8/mono_depth_focal | 9 | 33 [0, 47] | 2.25 [2.19, 5.14] | -11 [-50, +0] | -0.24 [-0.31, +0.95] |
| car / range 0–20 m | vggt_s2/mono_depth_focal | 9 | 44 [11, 100] | 2.46 [0.99, 4.39] | +0 [-33, +33] | -0.03 [-4.08, +1.24] |
| car / range 0–20 m | vggt_s4/mono_depth_focal | 9 | 44 [11, 100] | 2.17 [0.87, 4.90] | +0 [-33, +33] | -0.32 [-3.83, +2.02] |
| car / range 0–20 m | vggt_shuf/mono_depth_focal | 9 | 33 [0, 47] | 2.26 [2.18, 5.23] | -11 [-50, +0] | -0.23 [-0.30, +0.94] |
| car / range 20–50 m | vggt_n1/mono_depth_focal | 211 | 19 [13, 30] | 4.95 [4.25, 8.91] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth_focal | 211 | 18 [15, 32] | 4.99 [4.44, 9.06] | -0 [-2, +7] | +0.04 [-0.31, +1.14] |
| car / range 20–50 m | vggt_n4/mono_depth_focal | 211 | 21 [16, 30] | 4.54 [4.02, 8.94] | +2 [-2, +4] | -0.41 [-0.82, +1.07] |
| car / range 20–50 m | vggt_n8/mono_depth_focal | 211 | 25 [15, 29] | 4.07 [3.27, 9.74] | +6 [-7, +9] | -0.88 [-1.41, +1.96] |
| car / range 20–50 m | vggt_s2/mono_depth_focal | 211 | 27 [12, 34] | 3.96 [3.12, 11.01] | +8 [-8, +14] | -0.99 [-1.50, +3.55] |
| car / range 20–50 m | vggt_s4/mono_depth_focal | 211 | 30 [14, 38] | 3.73 [2.84, 12.05] | +11 [-7, +18] | -1.22 [-2.21, +3.14] |
| car / range 20–50 m | vggt_shuf/mono_depth_focal | 211 | 25 [15, 29] | 4.07 [3.27, 9.74] | +6 [-7, +9] | -0.88 [-1.41, +1.95] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 72 | 4 [0, 15] | 6.79 [4.23, 12.54] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 72 | 3 [0, 16] | 6.76 [4.25, 15.97] | -1 [-5, +4] | -0.03 [-0.83, +3.44] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 72 | 1 [0, 4] | 6.86 [4.30, 17.95] | -3 [-15, +4] | +0.07 [-0.54, +5.41] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 72 | 4 [0, 16] | 6.78 [4.41, 19.44] | +0 [-2, +4] | -0.01 [-0.28, +6.35] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 72 | 1 [0, 2] | 7.49 [4.88, 19.25] | -3 [-15, +0] | +0.70 [-0.54, +7.08] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 72 | 3 [0, 21] | 7.08 [3.90, 19.38] | -1 [-4, +12] | +0.29 [-2.47, +7.10] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 72 | 4 [0, 16] | 6.77 [4.41, 19.81] | +0 [-2, +4] | -0.02 [-0.26, +6.63] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 81 | 22 [14, 47] | 4.34 [2.56, 4.69] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 81 | 21 [14, 44] | 5.22 [2.81, 5.34] | -1 [-8, +5] | +0.88 [-0.12, +2.15] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 81 | 22 [14, 44] | 4.90 [2.98, 5.25] | +0 [-8, +5] | +0.56 [-0.21, +1.91] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 81 | 20 [10, 30] | 4.09 [2.67, 4.45] | -2 [-28, +2] | -0.24 [-0.96, +1.57] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 81 | 23 [10, 31] | 4.02 [3.64, 8.10] | +1 [-28, +8] | -0.31 [-0.88, +5.17] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 81 | 28 [18, 38] | 3.69 [3.09, 8.20] | +6 [-15, +14] | -0.65 [-1.30, +5.28] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 81 | 21 [10, 30] | 4.10 [2.64, 4.44] | -1 [-28, +4] | -0.24 [-0.95, +1.44] |
| car / ego 5 m/s and more | vggt_n1/mono_depth_focal | 67 | 34 [17, 55] | 3.62 [1.76, 6.82] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth_focal | 67 | 34 [17, 55] | 3.31 [1.20, 6.79] | +0 [+0, +0] | -0.31 [-0.68, +0.39] |
| car / ego 5 m/s and more | vggt_n4/mono_depth_focal | 67 | 43 [17, 55] | 2.45 [1.72, 4.69] | +9 [+0, +12] | -1.18 [-2.56, +0.20] |
| car / ego 5 m/s and more | vggt_n8/mono_depth_focal | 67 | 54 [26, 61] | 1.81 [1.56, 4.32] | +19 [+0, +24] | -1.81 [-3.42, -0.12] |
| car / ego 5 m/s and more | vggt_s2/mono_depth_focal | 67 | 60 [36, 70] | 1.45 [1.25, 3.79] | +25 [-6, +43] | -2.17 [-4.59, -0.31] |
| car / ego 5 m/s and more | vggt_s4/mono_depth_focal | 67 | 64 [25, 70] | 1.59 [1.52, 2.88] | +30 [-19, +44] | -2.04 [-5.09, +0.46] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 67 | 52 [26, 60] | 1.77 [1.55, 4.34] | +18 [+0, +23] | -1.85 [-3.48, -0.14] |
| pedestrian / all | vggt_n1/mono_depth_focal | 79 | 22 [9, 33] | 3.68 [2.63, 9.41] |  |  |
| pedestrian / all | vggt_n2/mono_depth_focal | 79 | 33 [11, 44] | 3.56 [2.44, 9.07] | +11 [+0, +16] | -0.12 [-1.86, +0.31] |
| pedestrian / all | vggt_n4/mono_depth_focal | 79 | 33 [12, 44] | 3.49 [2.49, 9.16] | +11 [+0, +16] | -0.19 [-2.80, +0.74] |
| pedestrian / all | vggt_n8/mono_depth_focal | 79 | 35 [11, 47] | 3.94 [2.70, 8.95] | +14 [+0, +20] | +0.26 [-1.25, +0.89] |
| pedestrian / all | vggt_s2/mono_depth_focal | 79 | 35 [9, 43] | 3.60 [2.40, 8.69] | +14 [-16, +19] | -0.08 [-1.66, +0.87] |
| pedestrian / all | vggt_s4/mono_depth_focal | 79 | 38 [12, 48] | 4.05 [2.27, 8.82] | +16 [+0, +21] | +0.38 [-1.71, +1.08] |
| pedestrian / all | vggt_shuf/mono_depth_focal | 79 | 37 [12, 47] | 3.93 [2.67, 8.96] | +15 [+0, +20] | +0.25 [-1.28, +0.95] |
| pedestrian / moving | vggt_n1/mono_depth_focal | 19 | 26 [0, 45] | 3.40 [2.74, 11.80] |  |  |
| pedestrian / moving | vggt_n2/mono_depth_focal | 19 | 21 [0, 45] | 4.11 [2.04, 11.08] | -5 [-11, +0] | +0.71 [-1.21, +0.87] |
| pedestrian / moving | vggt_n4/mono_depth_focal | 19 | 21 [0, 40] | 3.87 [3.47, 12.11] | -5 [-20, +17] | +0.47 [-1.38, +1.79] |
| pedestrian / moving | vggt_n8/mono_depth_focal | 19 | 11 [0, 26] | 4.42 [4.25, 12.43] | -16 [-26, +0] | +1.03 [-0.51, +1.51] |
| pedestrian / moving | vggt_s2/mono_depth_focal | 19 | 16 [0, 26] | 4.90 [3.19, 8.07] | -11 [-21, +0] | +1.50 [-1.95, +1.71] |
| pedestrian / moving | vggt_s4/mono_depth_focal | 19 | 16 [0, 26] | 4.58 [4.18, 8.82] | -11 [-21, +0] | +1.18 [-1.41, +2.07] |
| pedestrian / moving | vggt_shuf/mono_depth_focal | 19 | 16 [0, 26] | 4.37 [4.14, 12.49] | -11 [-21, +0] | +0.97 [-0.52, +1.50] |
| pedestrian / static | vggt_n1/mono_depth_focal | 60 | 20 [0, 100] | 3.79 [1.64, 9.49] |  |  |
| pedestrian / static | vggt_n2/mono_depth_focal | 60 | 37 [9, 100] | 3.21 [1.27, 9.14] | +17 [+0, +25] | -0.57 [-3.09, +0.25] |
| pedestrian / static | vggt_n4/mono_depth_focal | 60 | 37 [5, 100] | 3.24 [1.15, 9.16] | +17 [+0, +20] | -0.55 [-3.78, +0.46] |
| pedestrian / static | vggt_n8/mono_depth_focal | 60 | 43 [11, 100] | 3.22 [1.17, 8.97] | +23 [+0, +38] | -0.56 [-3.08, +0.27] |
| pedestrian / static | vggt_s2/mono_depth_focal | 60 | 42 [6, 56] | 2.87 [1.88, 9.00] | +22 [-50, +48] | -0.92 [-3.55, +0.27] |
| pedestrian / static | vggt_s4/mono_depth_focal | 60 | 45 [12, 100] | 2.50 [1.73, 9.10] | +25 [+0, +50] | -1.28 [-3.49, +0.18] |
| pedestrian / static | vggt_shuf/mono_depth_focal | 60 | 43 [11, 100] | 3.19 [1.21, 8.98] | +23 [+0, +38] | -0.59 [-3.10, +0.29] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth_focal | 9 | 22 [0, 100] | 2.98 [1.64, 6.31] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth_focal | 9 | 56 [0, 100] | 1.58 [1.27, 6.21] | +33 [+0, +60] | -1.40 [-1.72, -0.10] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth_focal | 9 | 44 [0, 100] | 2.03 [1.15, 6.35] | +22 [+0, +40] | -0.95 [-1.42, +0.05] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth_focal | 9 | 44 [0, 100] | 2.13 [1.17, 7.13] | +22 [+0, +40] | -0.85 [-1.41, +1.45] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth_focal | 9 | 44 [0, 60] | 2.03 [1.40, 7.23] | +22 [-50, +60] | -0.94 [-1.90, +1.71] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth_focal | 9 | 44 [0, 100] | 2.32 [1.82, 7.36] | +22 [+0, +40] | -0.66 [-0.98, +2.18] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth_focal | 9 | 56 [0, 100] | 1.97 [1.21, 7.11] | +33 [+0, +60] | -1.01 [-1.38, +1.39] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth_focal | 70 | 21 [6, 25] | 3.95 [2.72, 9.64] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth_focal | 70 | 30 [0, 42] | 3.96 [2.60, 9.25] | +9 [-18, +17] | +0.01 [-1.64, +0.31] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth_focal | 70 | 31 [0, 42] | 3.81 [3.17, 9.24] | +10 [-18, +17] | -0.14 [-1.63, +0.89] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth_focal | 70 | 34 [6, 46] | 4.17 [2.87, 9.11] | +13 [-9, +21] | +0.22 [-1.09, +0.61] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth_focal | 70 | 34 [6, 44] | 4.12 [2.54, 8.76] | +13 [+0, +19] | +0.17 [-1.14, +0.47] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth_focal | 70 | 37 [6, 46] | 4.14 [2.48, 8.82] | +16 [+0, +21] | +0.19 [-1.37, +0.80] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth_focal | 70 | 34 [6, 46] | 4.15 [2.86, 9.11] | +13 [-9, +21] | +0.20 [-1.08, +0.70] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 57 | 21 [0, 25] | 3.40 [2.42, 9.58] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 57 | 35 [0, 42] | 3.92 [2.33, 9.22] | +14 [+0, +17] | +0.52 [-0.36, +0.52] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 57 | 35 [0, 42] | 3.87 [2.22, 9.16] | +14 [+0, +17] | +0.47 [-0.42, +0.89] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 57 | 40 [0, 60] | 4.07 [1.90, 9.00] | +19 [+0, +60] | +0.67 [-0.58, +1.45] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 57 | 39 [0, 60] | 4.12 [1.60, 9.07] | +18 [+0, +60] | +0.72 [-0.82, +1.71] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 57 | 40 [0, 60] | 4.18 [1.73, 9.11] | +19 [+0, +60] | +0.78 [-0.68, +2.18] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 57 | 40 [0, 60] | 4.06 [1.91, 9.00] | +19 [+0, +60] | +0.66 [-0.58, +1.39] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 9 | 11 [0, 33] | 3.68 [3.37, 5.61] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 9 | 33 [33, 33] | 3.03 [2.98, 4.97] | +22 [+0, +33] | -0.65 [-1.49, -0.39] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 9 | 22 [17, 33] | 3.26 [3.24, 4.29] | +11 [+0, +17] | -0.42 [-1.71, -0.13] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 9 | 22 [17, 33] | 3.58 [3.39, 5.64] | +11 [+0, +17] | -0.10 [-1.47, +0.03] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 9 | 44 [33, 50] | 3.06 [2.47, 5.26] | +33 [+0, +50] | -0.62 [-1.42, -0.35] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 9 | 22 [0, 33] | 3.32 [3.30, 4.58] | +11 [-33, +33] | -0.36 [-1.19, -0.07] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 9 | 33 [33, 33] | 3.54 [3.33, 5.59] | +22 [+0, +33] | -0.14 [-1.35, -0.02] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth_focal | 13 | 31 [0, 80] | 4.71 [1.79, 13.96] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth_focal | 13 | 23 [0, 80] | 3.56 [1.42, 12.59] | -8 [-12, +0] | -1.15 [-1.97, -0.37] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth_focal | 13 | 31 [7, 100] | 3.14 [0.49, 14.54] | +0 [-12, +71] | -1.56 [-2.62, +0.58] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth_focal | 13 | 23 [0, 80] | 4.10 [1.29, 15.02] | -8 [-12, +0] | -0.61 [-1.20, +1.06] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth_focal | 13 | 15 [0, 40] | 3.59 [2.03, 8.07] | -15 [-40, +0] | -1.12 [-5.89, +0.26] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth_focal | 13 | 38 [14, 100] | 3.52 [0.90, 8.82] | +8 [+0, +71] | -1.19 [-5.14, +0.17] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 13 | 23 [0, 80] | 3.93 [1.33, 15.13] | -8 [-12, +0] | -0.78 [-1.30, +1.17] |
