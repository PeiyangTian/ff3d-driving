# Localization per frame variant (`center_prior`, rows `s12_val_e5b8b9bceec0_vggt_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

2745 scored objects from 50 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth_focal | 1658 | 32 [26, 38] | 3.64 [2.92, 4.24] |  |  |
| car / all | vggt_n2/mono_depth_focal | 1658 | 32 [26, 38] | 3.76 [2.98, 4.35] | -0 [-2, +1] | +0.12 [-0.06, +0.25] |
| car / all | vggt_n4/mono_depth_focal | 1658 | 33 [27, 39] | 3.53 [2.79, 4.01] | +1 [-1, +2] | -0.11 [-0.44, +0.13] |
| car / all | vggt_n8/mono_depth_focal | 1658 | 34 [29, 40] | 3.12 [2.61, 3.57] | +2 [-2, +6] | -0.52 [-0.95, -0.14] |
| car / all | vggt_s2/mono_depth_focal | 1658 | 37 [31, 43] | 2.90 [2.47, 3.51] | +5 [-0, +10] | -0.74 [-1.25, -0.20] |
| car / all | vggt_s4/mono_depth_focal | 1658 | 40 [34, 48] | 2.68 [2.21, 3.27] | +8 [+2, +15] | -0.96 [-1.53, -0.36] |
| car / all | vggt_shuf/mono_depth_focal | 1658 | 34 [29, 40] | 3.11 [2.63, 3.58] | +2 [-2, +6] | -0.54 [-0.95, -0.14] |
| car / moving | vggt_n1/mono_depth_focal | 674 | 35 [30, 40] | 3.41 [2.83, 3.95] |  |  |
| car / moving | vggt_n2/mono_depth_focal | 674 | 34 [29, 39] | 3.44 [2.87, 4.22] | -1 [-3, +2] | +0.03 [-0.14, +0.39] |
| car / moving | vggt_n4/mono_depth_focal | 674 | 33 [29, 38] | 3.48 [2.80, 4.07] | -2 [-5, +2] | +0.06 [-0.25, +0.46] |
| car / moving | vggt_n8/mono_depth_focal | 674 | 34 [29, 39] | 3.16 [2.70, 3.73] | -1 [-6, +4] | -0.26 [-0.59, +0.16] |
| car / moving | vggt_s2/mono_depth_focal | 674 | 35 [28, 41] | 3.02 [2.66, 3.71] | -0 [-5, +5] | -0.40 [-0.71, +0.12] |
| car / moving | vggt_s4/mono_depth_focal | 674 | 40 [33, 47] | 2.82 [2.32, 3.46] | +5 [-1, +11] | -0.60 [-1.00, +0.02] |
| car / moving | vggt_shuf/mono_depth_focal | 674 | 34 [29, 39] | 3.15 [2.71, 3.69] | -1 [-6, +4] | -0.27 [-0.57, +0.16] |
| car / static | vggt_n1/mono_depth_focal | 979 | 30 [22, 41] | 3.81 [2.71, 4.60] |  |  |
| car / static | vggt_n2/mono_depth_focal | 979 | 31 [22, 41] | 3.85 [2.71, 4.54] | +0 [-1, +2] | +0.05 [-0.14, +0.23] |
| car / static | vggt_n4/mono_depth_focal | 979 | 33 [24, 43] | 3.54 [2.56, 4.05] | +2 [+1, +4] | -0.27 [-0.67, -0.01] |
| car / static | vggt_n8/mono_depth_focal | 979 | 34 [27, 44] | 3.06 [2.38, 3.70] | +4 [-0, +8] | -0.74 [-1.26, -0.20] |
| car / static | vggt_s2/mono_depth_focal | 979 | 38 [30, 48] | 2.77 [2.16, 3.57] | +8 [+1, +15] | -1.04 [-1.75, -0.28] |
| car / static | vggt_s4/mono_depth_focal | 979 | 41 [32, 52] | 2.55 [1.80, 3.29] | +11 [+2, +20] | -1.25 [-2.05, -0.38] |
| car / static | vggt_shuf/mono_depth_focal | 979 | 35 [27, 44] | 3.05 [2.38, 3.72] | +4 [+0, +8] | -0.75 [-1.26, -0.19] |
| car / range 0–20 m | vggt_n1/mono_depth_focal | 313 | 83 [74, 91] | 0.89 [0.61, 1.10] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth_focal | 313 | 84 [73, 92] | 0.84 [0.59, 1.10] | +0 [-2, +3] | -0.05 [-0.11, +0.01] |
| car / range 0–20 m | vggt_n4/mono_depth_focal | 313 | 82 [72, 90] | 0.84 [0.61, 1.08] | -1 [-6, +3] | -0.05 [-0.15, +0.03] |
| car / range 0–20 m | vggt_n8/mono_depth_focal | 313 | 80 [68, 89] | 0.84 [0.61, 1.19] | -4 [-10, +1] | -0.05 [-0.15, +0.17] |
| car / range 0–20 m | vggt_s2/mono_depth_focal | 313 | 79 [67, 89] | 0.87 [0.62, 1.31] | -5 [-12, -0] | -0.02 [-0.14, +0.29] |
| car / range 0–20 m | vggt_s4/mono_depth_focal | 313 | 80 [68, 90] | 0.85 [0.61, 1.22] | -4 [-11, +2] | -0.04 [-0.19, +0.20] |
| car / range 0–20 m | vggt_shuf/mono_depth_focal | 313 | 80 [68, 90] | 0.84 [0.62, 1.19] | -4 [-10, +2] | -0.05 [-0.15, +0.17] |
| car / range 20–50 m | vggt_n1/mono_depth_focal | 1345 | 20 [16, 25] | 4.47 [4.06, 4.92] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth_focal | 1345 | 20 [16, 25] | 4.60 [4.17, 5.00] | -0 [-2, +1] | +0.12 [-0.04, +0.34] |
| car / range 20–50 m | vggt_n4/mono_depth_focal | 1345 | 21 [18, 26] | 4.20 [3.80, 4.68] | +1 [-1, +3] | -0.27 [-0.57, +0.09] |
| car / range 20–50 m | vggt_n8/mono_depth_focal | 1345 | 23 [19, 28] | 3.80 [3.34, 4.44] | +3 [-1, +8] | -0.67 [-1.05, -0.17] |
| car / range 20–50 m | vggt_s2/mono_depth_focal | 1345 | 27 [21, 33] | 3.64 [3.00, 4.43] | +7 [+1, +12] | -0.83 [-1.37, -0.11] |
| car / range 20–50 m | vggt_s4/mono_depth_focal | 1345 | 31 [24, 38] | 3.37 [2.76, 4.16] | +11 [+4, +18] | -1.11 [-1.64, -0.39] |
| car / range 20–50 m | vggt_shuf/mono_depth_focal | 1345 | 23 [19, 28] | 3.79 [3.34, 4.44] | +3 [-1, +8] | -0.68 [-1.05, -0.16] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 305 | 43 [18, 57] | 2.46 [1.25, 5.27] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 305 | 41 [16, 55] | 2.53 [1.19, 5.25] | -2 [-4, +0] | +0.07 [-0.21, +0.35] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 305 | 41 [14, 56] | 2.47 [1.01, 5.47] | -2 [-5, +1] | +0.01 [-0.49, +0.31] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 305 | 42 [17, 56] | 2.49 [1.08, 5.37] | -1 [-4, +1] | +0.03 [-0.45, +0.26] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 305 | 42 [16, 57] | 2.48 [1.14, 5.38] | -1 [-4, +2] | +0.02 [-0.45, +0.32] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 305 | 42 [16, 57] | 2.43 [1.37, 5.44] | -1 [-3, +2] | -0.03 [-0.53, +0.31] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 305 | 42 [17, 56] | 2.50 [1.09, 5.37] | -1 [-4, +1] | +0.03 [-0.45, +0.26] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 435 | 39 [31, 48] | 3.05 [2.22, 3.97] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 435 | 39 [32, 49] | 3.06 [2.08, 4.01] | +0 [-2, +3] | +0.01 [-0.24, +0.33] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 435 | 38 [30, 47] | 3.19 [2.12, 3.80] | -1 [-5, +2] | +0.14 [-0.26, +0.40] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 435 | 36 [29, 44] | 2.97 [2.31, 3.51] | -3 [-8, +2] | -0.08 [-0.59, +0.33] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 435 | 37 [30, 45] | 2.85 [2.30, 3.41] | -2 [-8, +3] | -0.20 [-0.74, +0.25] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 435 | 43 [36, 53] | 2.60 [1.83, 3.19] | +4 [-2, +11] | -0.44 [-1.09, +0.15] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 435 | 36 [30, 44] | 2.89 [2.31, 3.50] | -3 [-8, +2] | -0.16 [-0.61, +0.33] |
| car / ego 5 m/s and more | vggt_n1/mono_depth_focal | 918 | 25 [21, 30] | 4.34 [3.73, 4.69] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth_focal | 918 | 25 [21, 31] | 4.37 [3.77, 4.78] | -0 [-2, +2] | +0.04 [-0.17, +0.34] |
| car / ego 5 m/s and more | vggt_n4/mono_depth_focal | 918 | 27 [23, 33] | 3.92 [3.40, 4.44] | +2 [-1, +4] | -0.42 [-0.74, +0.06] |
| car / ego 5 m/s and more | vggt_n8/mono_depth_focal | 918 | 31 [24, 37] | 3.36 [2.87, 4.14] | +5 [-0, +10] | -0.98 [-1.33, -0.27] |
| car / ego 5 m/s and more | vggt_s2/mono_depth_focal | 918 | 35 [27, 43] | 3.12 [2.45, 4.19] | +9 [+2, +17] | -1.21 [-1.77, -0.27] |
| car / ego 5 m/s and more | vggt_s4/mono_depth_focal | 918 | 39 [29, 49] | 2.83 [2.07, 3.87] | +13 [+4, +23] | -1.51 [-2.14, -0.54] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 918 | 31 [25, 37] | 3.36 [2.87, 4.18] | +5 [-0, +10] | -0.98 [-1.33, -0.27] |
| pedestrian / all | vggt_n1/mono_depth_focal | 1087 | 40 [33, 46] | 2.74 [2.21, 3.23] |  |  |
| pedestrian / all | vggt_n2/mono_depth_focal | 1087 | 42 [36, 48] | 2.60 [2.14, 3.14] | +2 [-0, +5] | -0.14 [-0.28, +0.06] |
| pedestrian / all | vggt_n4/mono_depth_focal | 1087 | 44 [36, 50] | 2.42 [2.01, 2.94] | +3 [+0, +6] | -0.32 [-0.47, -0.07] |
| pedestrian / all | vggt_n8/mono_depth_focal | 1087 | 46 [38, 52] | 2.24 [1.80, 2.90] | +6 [+3, +9] | -0.50 [-0.66, -0.17] |
| pedestrian / all | vggt_s2/mono_depth_focal | 1087 | 47 [39, 53] | 2.15 [1.84, 2.70] | +7 [+2, +10] | -0.59 [-0.74, -0.22] |
| pedestrian / all | vggt_s4/mono_depth_focal | 1087 | 50 [43, 55] | 2.01 [1.68, 2.55] | +10 [+6, +13] | -0.73 [-0.90, -0.34] |
| pedestrian / all | vggt_shuf/mono_depth_focal | 1087 | 46 [39, 52] | 2.24 [1.84, 2.88] | +6 [+3, +9] | -0.50 [-0.65, -0.16] |
| pedestrian / moving | vggt_n1/mono_depth_focal | 638 | 35 [27, 43] | 3.21 [2.53, 3.90] |  |  |
| pedestrian / moving | vggt_n2/mono_depth_focal | 638 | 36 [28, 43] | 3.16 [2.48, 3.94] | +1 [-2, +4] | -0.06 [-0.29, +0.18] |
| pedestrian / moving | vggt_n4/mono_depth_focal | 638 | 38 [30, 46] | 2.90 [2.35, 3.57] | +3 [-0, +7] | -0.31 [-0.58, -0.02] |
| pedestrian / moving | vggt_n8/mono_depth_focal | 638 | 40 [32, 47] | 2.64 [2.18, 3.47] | +6 [+1, +10] | -0.57 [-0.87, -0.18] |
| pedestrian / moving | vggt_s2/mono_depth_focal | 638 | 41 [33, 48] | 2.60 [2.13, 3.16] | +7 [+2, +11] | -0.61 [-0.97, -0.27] |
| pedestrian / moving | vggt_s4/mono_depth_focal | 638 | 45 [37, 53] | 2.41 [1.85, 3.12] | +11 [+5, +15] | -0.80 [-1.11, -0.43] |
| pedestrian / moving | vggt_shuf/mono_depth_focal | 638 | 40 [32, 47] | 2.66 [2.20, 3.48] | +5 [+1, +10] | -0.55 [-0.86, -0.16] |
| pedestrian / static | vggt_n1/mono_depth_focal | 448 | 48 [39, 57] | 2.11 [1.50, 2.61] |  |  |
| pedestrian / static | vggt_n2/mono_depth_focal | 448 | 51 [44, 59] | 1.89 [1.60, 2.37] | +4 [-1, +9] | -0.22 [-0.40, +0.19] |
| pedestrian / static | vggt_n4/mono_depth_focal | 448 | 51 [44, 58] | 1.92 [1.53, 2.26] | +4 [-3, +9] | -0.19 [-0.46, +0.22] |
| pedestrian / static | vggt_n8/mono_depth_focal | 448 | 55 [47, 62] | 1.75 [1.43, 2.13] | +7 [-1, +12] | -0.36 [-0.63, +0.14] |
| pedestrian / static | vggt_s2/mono_depth_focal | 448 | 54 [47, 62] | 1.76 [1.44, 2.09] | +6 [-2, +12] | -0.36 [-0.63, +0.13] |
| pedestrian / static | vggt_s4/mono_depth_focal | 448 | 56 [48, 64] | 1.65 [1.33, 2.11] | +8 [+0, +14] | -0.46 [-0.78, +0.10] |
| pedestrian / static | vggt_shuf/mono_depth_focal | 448 | 55 [47, 63] | 1.76 [1.39, 2.13] | +7 [-0, +13] | -0.35 [-0.62, +0.15] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth_focal | 287 | 64 [49, 73] | 1.43 [1.05, 2.10] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth_focal | 287 | 69 [57, 76] | 1.32 [0.93, 1.70] | +5 [+0, +11] | -0.11 [-0.52, +0.03] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth_focal | 287 | 72 [58, 80] | 1.10 [0.84, 1.40] | +8 [+3, +14] | -0.32 [-0.73, -0.10] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth_focal | 287 | 74 [60, 81] | 1.05 [0.83, 1.47] | +9 [+2, +16] | -0.38 [-0.81, -0.11] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth_focal | 287 | 72 [57, 79] | 1.05 [0.88, 1.67] | +8 [-1, +15] | -0.38 [-0.75, -0.01] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth_focal | 287 | 71 [58, 78] | 0.99 [0.80, 1.65] | +7 [+1, +13] | -0.44 [-0.75, -0.03] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth_focal | 287 | 74 [60, 81] | 1.05 [0.83, 1.47] | +10 [+2, +17] | -0.38 [-0.81, -0.11] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth_focal | 800 | 31 [25, 38] | 3.33 [2.83, 3.82] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth_focal | 800 | 32 [26, 38] | 3.41 [2.98, 3.91] | +1 [-2, +4] | +0.08 [-0.13, +0.25] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth_focal | 800 | 33 [27, 39] | 3.18 [2.60, 3.69] | +2 [-1, +5] | -0.15 [-0.45, +0.07] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth_focal | 800 | 37 [31, 42] | 3.05 [2.51, 3.52] | +5 [+1, +9] | -0.29 [-0.60, -0.06] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth_focal | 800 | 38 [31, 42] | 2.76 [2.41, 3.23] | +6 [+1, +11] | -0.57 [-0.88, -0.26] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth_focal | 800 | 42 [36, 46] | 2.55 [2.18, 3.12] | +10 [+6, +14] | -0.78 [-1.05, -0.40] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth_focal | 800 | 36 [30, 42] | 3.07 [2.50, 3.53] | +5 [+1, +9] | -0.26 [-0.57, -0.02] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 124 | 40 [18, 69] | 2.41 [0.61, 7.65] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 124 | 50 [28, 71] | 1.99 [0.63, 5.29] | +10 [-3, +17] | -0.42 [-2.44, +0.28] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 124 | 51 [29, 73] | 1.80 [0.63, 5.48] | +11 [+0, +17] | -0.61 [-2.91, +0.36] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 124 | 56 [34, 79] | 1.64 [0.59, 5.49] | +16 [+6, +22] | -0.77 [-2.55, +0.46] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 124 | 55 [33, 79] | 1.64 [0.62, 5.11] | +15 [+6, +22] | -0.77 [-2.60, +0.17] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 124 | 55 [33, 79] | 1.65 [0.60, 5.16] | +15 [+6, +22] | -0.76 [-2.62, +0.35] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 124 | 56 [34, 79] | 1.68 [0.60, 5.51] | +16 [+6, +22] | -0.73 [-2.60, +0.41] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 298 | 48 [29, 62] | 2.15 [1.54, 3.70] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 298 | 52 [33, 66] | 1.90 [1.45, 3.78] | +4 [+2, +8] | -0.24 [-0.50, +0.22] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 298 | 52 [33, 66] | 1.79 [1.36, 3.80] | +5 [+1, +9] | -0.36 [-0.67, +0.24] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 298 | 53 [33, 67] | 1.74 [1.15, 3.62] | +6 [+1, +10] | -0.41 [-0.79, +0.11] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 298 | 55 [36, 70] | 1.66 [1.13, 3.23] | +8 [+4, +13] | -0.49 [-0.85, +0.01] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 298 | 56 [36, 70] | 1.56 [1.07, 3.30] | +8 [+3, +13] | -0.59 [-0.92, +0.10] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 298 | 53 [32, 67] | 1.77 [1.15, 3.62] | +5 [+1, +10] | -0.38 [-0.78, +0.11] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth_focal | 665 | 37 [30, 44] | 2.99 [2.49, 3.48] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth_focal | 665 | 36 [30, 43] | 2.98 [2.43, 3.34] | -0 [-3, +2] | -0.01 [-0.24, +0.14] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth_focal | 665 | 38 [33, 44] | 2.63 [2.27, 3.11] | +2 [-2, +5] | -0.36 [-0.62, -0.03] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth_focal | 665 | 42 [37, 46] | 2.52 [2.22, 3.03] | +5 [-0, +10] | -0.47 [-0.78, -0.12] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth_focal | 665 | 41 [36, 46] | 2.45 [2.16, 2.81] | +4 [-1, +10] | -0.54 [-0.87, -0.15] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth_focal | 665 | 46 [41, 50] | 2.20 [1.98, 2.57] | +9 [+3, +15] | -0.79 [-1.11, -0.32] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 665 | 42 [37, 46] | 2.51 [2.21, 3.06] | +5 [-0, +10] | -0.48 [-0.77, -0.11] |
