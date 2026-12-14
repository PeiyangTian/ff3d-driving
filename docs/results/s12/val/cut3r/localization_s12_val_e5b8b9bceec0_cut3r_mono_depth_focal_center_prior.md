Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_e5b8b9bceec0_cut3r_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

2745 scored objects from 50 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth_focal | 1658 | 32 [26, 38] | 3.50 [3.03, 4.03] |  |  |
| car / all | cut3r_n2/mono_depth_focal | 1658 | 30 [24, 35] | 3.96 [3.39, 4.51] | -2 [-4, -1] | +0.45 [+0.24, +0.65] |
| car / all | cut3r_n4/mono_depth_focal | 1658 | 28 [23, 34] | 4.20 [3.60, 4.83] | -4 [-6, -1] | +0.70 [+0.40, +1.01] |
| car / all | cut3r_n8/mono_depth_focal | 1658 | 27 [21, 32] | 4.25 [3.66, 5.05] | -5 [-7, -3] | +0.75 [+0.50, +1.21] |
| car / all | cut3r_s2/mono_depth_focal | 1658 | 27 [21, 33] | 4.40 [3.64, 5.06] | -5 [-7, -3] | +0.90 [+0.53, +1.23] |
| car / all | cut3r_s4/mono_depth_focal | 1658 | 28 [22, 34] | 4.22 [3.64, 4.95] | -4 [-7, -2] | +0.72 [+0.42, +1.13] |
| car / all | cut3r_shuf/mono_depth_focal | 1658 | 28 [22, 33] | 4.06 [3.52, 4.78] | -4 [-6, -2] | +0.56 [+0.31, +0.94] |
| car / moving | cut3r_n1/mono_depth_focal | 674 | 29 [23, 35] | 3.63 [3.21, 4.23] |  |  |
| car / moving | cut3r_n2/mono_depth_focal | 674 | 26 [21, 31] | 4.20 [3.76, 4.81] | -3 [-6, -1] | +0.57 [+0.22, +0.86] |
| car / moving | cut3r_n4/mono_depth_focal | 674 | 25 [20, 29] | 4.63 [3.99, 5.22] | -4 [-7, -1] | +0.99 [+0.53, +1.33] |
| car / moving | cut3r_n8/mono_depth_focal | 674 | 24 [20, 29] | 4.87 [4.14, 5.34] | -5 [-9, -1] | +1.23 [+0.71, +1.57] |
| car / moving | cut3r_s2/mono_depth_focal | 674 | 24 [19, 28] | 4.81 [4.14, 5.49] | -6 [-10, -2] | +1.17 [+0.68, +1.58] |
| car / moving | cut3r_s4/mono_depth_focal | 674 | 24 [19, 28] | 4.60 [4.03, 5.32] | -5 [-10, -2] | +0.97 [+0.54, +1.44] |
| car / moving | cut3r_shuf/mono_depth_focal | 674 | 24 [19, 28] | 4.70 [3.98, 5.28] | -5 [-9, -2] | +1.06 [+0.54, +1.41] |
| car / static | cut3r_n1/mono_depth_focal | 979 | 34 [25, 43] | 3.32 [2.47, 4.06] |  |  |
| car / static | cut3r_n2/mono_depth_focal | 979 | 32 [24, 42] | 3.69 [2.75, 4.52] | -2 [-4, +1] | +0.36 [+0.10, +0.57] |
| car / static | cut3r_n4/mono_depth_focal | 979 | 31 [22, 40] | 3.87 [3.05, 4.80] | -3 [-5, -1] | +0.54 [+0.30, +0.90] |
| car / static | cut3r_n8/mono_depth_focal | 979 | 29 [20, 39] | 3.95 [3.05, 4.96] | -5 [-7, -2] | +0.62 [+0.31, +1.04] |
| car / static | cut3r_s2/mono_depth_focal | 979 | 29 [21, 40] | 4.03 [3.12, 5.00] | -4 [-7, -1] | +0.70 [+0.33, +1.12] |
| car / static | cut3r_s4/mono_depth_focal | 979 | 30 [21, 41] | 3.93 [2.94, 4.94] | -3 [-6, -0] | +0.61 [+0.22, +1.05] |
| car / static | cut3r_shuf/mono_depth_focal | 979 | 30 [22, 40] | 3.72 [2.92, 4.71] | -3 [-6, -0] | +0.40 [+0.12, +0.68] |
| car / range 0–20 m | cut3r_n1/mono_depth_focal | 313 | 83 [73, 90] | 1.07 [0.84, 1.16] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth_focal | 313 | 80 [71, 87] | 0.97 [0.83, 1.15] | -3 [-5, -1] | -0.10 [-0.16, +0.06] |
| car / range 0–20 m | cut3r_n4/mono_depth_focal | 313 | 81 [72, 89] | 1.03 [0.85, 1.19] | -2 [-3, +0] | -0.04 [-0.11, +0.12] |
| car / range 0–20 m | cut3r_n8/mono_depth_focal | 313 | 82 [73, 90] | 1.03 [0.86, 1.21] | -1 [-3, +2] | -0.04 [-0.09, +0.12] |
| car / range 0–20 m | cut3r_s2/mono_depth_focal | 313 | 82 [73, 90] | 1.01 [0.85, 1.14] | -1 [-3, +3] | -0.06 [-0.11, +0.08] |
| car / range 0–20 m | cut3r_s4/mono_depth_focal | 313 | 82 [73, 91] | 1.03 [0.86, 1.14] | -0 [-3, +3] | -0.04 [-0.10, +0.08] |
| car / range 0–20 m | cut3r_shuf/mono_depth_focal | 313 | 81 [72, 89] | 1.04 [0.89, 1.20] | -2 [-4, +1] | -0.03 [-0.08, +0.13] |
| car / range 20–50 m | cut3r_n1/mono_depth_focal | 1345 | 20 [16, 24] | 4.27 [3.80, 4.76] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth_focal | 1345 | 18 [15, 21] | 4.81 [4.33, 5.26] | -2 [-4, +0] | +0.55 [+0.29, +0.78] |
| car / range 20–50 m | cut3r_n4/mono_depth_focal | 1345 | 16 [13, 19] | 5.17 [4.71, 5.71] | -4 [-7, -1] | +0.91 [+0.62, +1.23] |
| car / range 20–50 m | cut3r_n8/mono_depth_focal | 1345 | 14 [12, 17] | 5.35 [4.88, 5.95] | -6 [-9, -3] | +1.08 [+0.77, +1.45] |
| car / range 20–50 m | cut3r_s2/mono_depth_focal | 1345 | 14 [11, 17] | 5.41 [4.89, 5.97] | -6 [-9, -3] | +1.15 [+0.82, +1.49] |
| car / range 20–50 m | cut3r_s4/mono_depth_focal | 1345 | 15 [12, 18] | 5.34 [4.73, 5.83] | -5 [-8, -2] | +1.08 [+0.67, +1.36] |
| car / range 20–50 m | cut3r_shuf/mono_depth_focal | 1345 | 15 [13, 18] | 5.14 [4.71, 5.59] | -5 [-8, -2] | +0.87 [+0.56, +1.17] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 305 | 41 [21, 54] | 2.85 [1.64, 4.45] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 305 | 40 [18, 53] | 3.26 [1.56, 5.35] | -1 [-5, +1] | +0.41 [-0.09, +1.23] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 305 | 40 [18, 52] | 3.35 [1.73, 5.57] | -1 [-6, +2] | +0.50 [-0.01, +1.46] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 305 | 39 [18, 52] | 3.28 [1.82, 5.81] | -2 [-5, +1] | +0.43 [+0.03, +1.52] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 305 | 39 [16, 54] | 3.31 [1.73, 5.76] | -2 [-8, +2] | +0.46 [-0.06, +1.61] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 305 | 39 [15, 53] | 3.35 [1.66, 5.77] | -2 [-9, +1] | +0.50 [-0.04, +1.63] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 305 | 40 [18, 53] | 3.28 [1.80, 5.54] | -1 [-5, +2] | +0.43 [-0.03, +1.48] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 435 | 34 [25, 43] | 3.18 [2.39, 3.86] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 435 | 33 [24, 41] | 3.38 [2.54, 4.56] | -1 [-4, +2] | +0.21 [-0.00, +0.65] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 435 | 32 [23, 41] | 3.52 [2.59, 4.68] | -2 [-5, +2] | +0.34 [+0.02, +0.85] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 435 | 32 [23, 40] | 3.50 [2.56, 4.57] | -2 [-7, +2] | +0.32 [-0.06, +0.81] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 435 | 31 [23, 40] | 3.49 [2.58, 4.59] | -2 [-6, +1] | +0.31 [+0.04, +0.77] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 435 | 32 [22, 42] | 3.59 [2.71, 4.78] | -2 [-8, +2] | +0.41 [+0.05, +0.94] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 435 | 32 [24, 41] | 3.49 [2.69, 4.39] | -1 [-6, +3] | +0.31 [+0.01, +0.76] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 918 | 28 [22, 34] | 3.97 [3.39, 4.43] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 918 | 25 [20, 30] | 4.33 [3.94, 4.87] | -3 [-5, -1] | +0.36 [+0.17, +0.69] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 918 | 23 [19, 26] | 4.79 [4.33, 5.36] | -5 [-8, -3] | +0.82 [+0.57, +1.27] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 918 | 21 [17, 25] | 5.07 [4.53, 5.61] | -7 [-10, -4] | +1.10 [+0.74, +1.52] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 918 | 21 [16, 25] | 5.11 [4.61, 5.77] | -7 [-10, -4] | +1.14 [+0.81, +1.71] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 918 | 22 [18, 27] | 4.92 [4.27, 5.51] | -6 [-9, -3] | +0.95 [+0.59, +1.41] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 918 | 22 [17, 26] | 4.77 [4.08, 5.20] | -6 [-9, -4] | +0.80 [+0.48, +1.22] |
| pedestrian / all | cut3r_n1/mono_depth_focal | 1087 | 41 [31, 49] | 2.77 [2.05, 4.03] |  |  |
| pedestrian / all | cut3r_n2/mono_depth_focal | 1087 | 41 [31, 51] | 2.81 [1.87, 3.92] | +1 [-2, +3] | +0.04 [-0.26, +0.31] |
| pedestrian / all | cut3r_n4/mono_depth_focal | 1087 | 42 [33, 51] | 2.59 [1.90, 3.56] | +1 [-1, +4] | -0.17 [-0.65, +0.17] |
| pedestrian / all | cut3r_n8/mono_depth_focal | 1087 | 43 [34, 51] | 2.71 [1.92, 3.63] | +2 [-2, +5] | -0.06 [-0.58, +0.29] |
| pedestrian / all | cut3r_s2/mono_depth_focal | 1087 | 43 [32, 53] | 2.60 [1.84, 3.51] | +2 [-2, +5] | -0.16 [-0.67, +0.37] |
| pedestrian / all | cut3r_s4/mono_depth_focal | 1087 | 40 [31, 50] | 2.83 [2.02, 3.70] | -0 [-4, +3] | +0.07 [-0.45, +0.40] |
| pedestrian / all | cut3r_shuf/mono_depth_focal | 1087 | 43 [34, 50] | 2.63 [1.99, 3.57] | +2 [-1, +5] | -0.14 [-0.62, +0.21] |
| pedestrian / moving | cut3r_n1/mono_depth_focal | 638 | 36 [27, 46] | 3.26 [2.25, 5.04] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth_focal | 638 | 37 [28, 47] | 3.17 [2.29, 4.68] | +1 [-2, +4] | -0.09 [-0.51, +0.24] |
| pedestrian / moving | cut3r_n4/mono_depth_focal | 638 | 39 [32, 47] | 2.86 [2.12, 3.99] | +2 [-2, +7] | -0.40 [-1.27, +0.12] |
| pedestrian / moving | cut3r_n8/mono_depth_focal | 638 | 40 [32, 48] | 2.93 [2.21, 3.99] | +3 [-2, +9] | -0.33 [-1.27, +0.23] |
| pedestrian / moving | cut3r_s2/mono_depth_focal | 638 | 40 [31, 49] | 2.95 [2.03, 3.77] | +3 [-2, +8] | -0.30 [-1.41, +0.22] |
| pedestrian / moving | cut3r_s4/mono_depth_focal | 638 | 37 [29, 46] | 3.09 [2.30, 3.96] | +1 [-4, +5] | -0.16 [-1.19, +0.29] |
| pedestrian / moving | cut3r_shuf/mono_depth_focal | 638 | 40 [33, 48] | 2.85 [2.14, 3.83] | +4 [-1, +8] | -0.41 [-1.31, +0.14] |
| pedestrian / static | cut3r_n1/mono_depth_focal | 448 | 47 [33, 58] | 2.30 [1.44, 3.20] |  |  |
| pedestrian / static | cut3r_n2/mono_depth_focal | 448 | 48 [33, 61] | 2.23 [1.40, 3.57] | +1 [-3, +4] | -0.06 [-0.27, +0.51] |
| pedestrian / static | cut3r_n4/mono_depth_focal | 448 | 47 [34, 59] | 2.32 [1.54, 3.45] | +0 [-2, +3] | +0.02 [-0.23, +0.43] |
| pedestrian / static | cut3r_n8/mono_depth_focal | 448 | 46 [34, 57] | 2.41 [1.55, 3.54] | -0 [-3, +3] | +0.12 [-0.16, +0.55] |
| pedestrian / static | cut3r_s2/mono_depth_focal | 448 | 47 [32, 60] | 2.31 [1.48, 3.50] | +0 [-4, +4] | +0.01 [-0.30, +0.68] |
| pedestrian / static | cut3r_s4/mono_depth_focal | 448 | 45 [30, 58] | 2.46 [1.54, 3.62] | -2 [-6, +2] | +0.16 [-0.22, +0.70] |
| pedestrian / static | cut3r_shuf/mono_depth_focal | 448 | 46 [33, 57] | 2.42 [1.61, 3.47] | -0 [-4, +3] | +0.12 [-0.21, +0.50] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth_focal | 287 | 74 [60, 83] | 1.11 [0.90, 1.45] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth_focal | 287 | 77 [64, 85] | 1.09 [0.88, 1.58] | +3 [+0, +5] | -0.01 [-0.11, +0.15] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth_focal | 287 | 78 [68, 85] | 1.04 [0.85, 1.30] | +4 [+0, +9] | -0.07 [-0.24, +0.06] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth_focal | 287 | 84 [74, 89] | 0.98 [0.82, 1.30] | +9 [+5, +16] | -0.13 [-0.30, -0.01] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth_focal | 287 | 82 [69, 89] | 1.07 [0.78, 1.40] | +8 [+3, +15] | -0.04 [-0.22, +0.06] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth_focal | 287 | 77 [64, 85] | 1.01 [0.83, 1.34] | +3 [-2, +9] | -0.09 [-0.33, +0.06] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth_focal | 287 | 80 [69, 87] | 1.06 [0.81, 1.27] | +6 [+1, +12] | -0.05 [-0.27, +0.02] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth_focal | 800 | 28 [22, 34] | 3.76 [3.03, 5.42] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth_focal | 800 | 29 [22, 35] | 3.89 [3.10, 5.24] | +0 [-2, +3] | +0.13 [-0.31, +0.46] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth_focal | 800 | 29 [24, 35] | 3.73 [3.16, 4.93] | +0 [-3, +4] | -0.03 [-0.81, +0.45] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth_focal | 800 | 28 [23, 33] | 3.84 [3.31, 4.61] | -1 [-5, +3] | +0.07 [-1.03, +0.52] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth_focal | 800 | 28 [23, 34] | 3.75 [3.24, 4.49] | -0 [-5, +5] | -0.01 [-1.17, +0.46] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth_focal | 800 | 27 [22, 32] | 3.81 [3.16, 4.64] | -2 [-6, +3] | +0.04 [-1.07, +0.50] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth_focal | 800 | 29 [24, 35] | 3.83 [3.31, 4.48] | +0 [-4, +5] | +0.06 [-1.12, +0.48] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 124 | 40 [17, 75] | 2.75 [0.68, 5.80] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 124 | 40 [16, 76] | 3.09 [0.66, 5.96] | -1 [-3, +4] | +0.34 [-0.33, +0.82] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 124 | 40 [17, 74] | 2.92 [0.73, 5.31] | +0 [-5, +3] | +0.17 [-0.67, +0.60] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 124 | 40 [17, 76] | 3.26 [0.82, 5.33] | -1 [-6, +5] | +0.52 [-0.80, +0.73] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 124 | 40 [16, 79] | 3.04 [0.79, 5.72] | +0 [-3, +5] | +0.29 [-0.59, +0.70] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 124 | 38 [15, 71] | 3.11 [0.85, 6.31] | -2 [-6, +0] | +0.37 [-0.38, +0.80] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 124 | 40 [17, 79] | 3.09 [0.80, 5.39] | +0 [-5, +6] | +0.34 [-0.70, +0.74] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 298 | 47 [29, 64] | 2.29 [1.37, 4.34] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 298 | 47 [26, 65] | 2.39 [1.32, 4.59] | -0 [-5, +3] | +0.10 [-0.39, +0.56] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 298 | 46 [25, 63] | 2.36 [1.47, 4.67] | -2 [-7, +4] | +0.06 [-0.58, +0.72] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 298 | 47 [28, 66] | 2.31 [1.39, 4.73] | +0 [-6, +6] | +0.01 [-0.68, +0.64] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 298 | 48 [27, 67] | 2.08 [1.28, 4.68] | +1 [-6, +7] | -0.22 [-0.81, +0.90] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 298 | 45 [23, 66] | 2.51 [1.40, 4.74] | -2 [-9, +4] | +0.22 [-0.36, +0.92] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 298 | 47 [27, 65] | 2.21 [1.46, 4.25] | -0 [-6, +5] | -0.08 [-0.76, +0.46] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 665 | 38 [29, 45] | 2.91 [2.29, 4.38] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 665 | 39 [31, 47] | 2.93 [2.21, 4.29] | +2 [-1, +5] | +0.02 [-0.36, +0.23] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 665 | 41 [34, 48] | 2.68 [2.10, 3.60] | +3 [-1, +7] | -0.23 [-1.03, +0.10] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 665 | 41 [34, 48] | 2.80 [2.26, 3.68] | +3 [-1, +8] | -0.11 [-0.82, +0.22] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 665 | 40 [32, 49] | 2.64 [2.10, 3.59] | +3 [-2, +8] | -0.27 [-1.01, +0.29] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 665 | 38 [31, 45] | 2.80 [2.24, 3.58] | +1 [-4, +5] | -0.11 [-0.96, +0.38] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 665 | 41 [34, 48] | 2.69 [2.11, 3.63] | +3 [-1, +8] | -0.22 [-0.88, +0.19] |
