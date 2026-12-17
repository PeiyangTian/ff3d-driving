Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_e5b8b9bceec0_pi3_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

2745 scored objects from 50 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n1/mono_depth_focal | 1658 | 50 [45, 56] | 1.97 [1.69, 2.33] |  |  |
| car / all | pi3_n2/mono_depth_focal | 1658 | 52 [46, 57] | 1.92 [1.63, 2.31] | +1 [-1, +3] | -0.06 [-0.15, +0.04] |
| car / all | pi3_n4/mono_depth_focal | 1658 | 54 [48, 60] | 1.79 [1.54, 2.09] | +4 [+1, +8] | -0.18 [-0.37, -0.04] |
| car / all | pi3_n8/mono_depth_focal | 1658 | 55 [49, 61] | 1.71 [1.48, 2.12] | +5 [+1, +8] | -0.26 [-0.48, -0.07] |
| car / all | pi3_s2/mono_depth_focal | 1658 | 55 [49, 61] | 1.73 [1.52, 2.12] | +5 [+1, +9] | -0.24 [-0.47, -0.01] |
| car / all | pi3_s4/mono_depth_focal | 1658 | 56 [49, 62] | 1.70 [1.49, 2.04] | +6 [+2, +10] | -0.28 [-0.53, -0.06] |
| car / all | pi3_shuf/mono_depth_focal | 1658 | 55 [49, 61] | 1.71 [1.49, 2.11] | +4 [+1, +8] | -0.26 [-0.47, -0.07] |
| car / moving | pi3_n1/mono_depth_focal | 674 | 52 [46, 59] | 1.91 [1.58, 2.31] |  |  |
| car / moving | pi3_n2/mono_depth_focal | 674 | 52 [45, 59] | 1.86 [1.57, 2.33] | -0 [-2, +2] | -0.05 [-0.20, +0.12] |
| car / moving | pi3_n4/mono_depth_focal | 674 | 53 [45, 60] | 1.85 [1.53, 2.18] | +1 [-3, +5] | -0.06 [-0.26, +0.13] |
| car / moving | pi3_n8/mono_depth_focal | 674 | 54 [46, 61] | 1.76 [1.45, 2.30] | +2 [-2, +6] | -0.15 [-0.35, +0.13] |
| car / moving | pi3_s2/mono_depth_focal | 674 | 53 [46, 61] | 1.82 [1.53, 2.32] | +1 [-3, +5] | -0.09 [-0.26, +0.22] |
| car / moving | pi3_s4/mono_depth_focal | 674 | 55 [48, 62] | 1.80 [1.49, 2.21] | +3 [-2, +7] | -0.11 [-0.33, +0.13] |
| car / moving | pi3_shuf/mono_depth_focal | 674 | 54 [46, 61] | 1.75 [1.45, 2.31] | +2 [-2, +6] | -0.16 [-0.36, +0.13] |
| car / static | pi3_n1/mono_depth_focal | 979 | 49 [41, 57] | 2.04 [1.64, 2.47] |  |  |
| car / static | pi3_n2/mono_depth_focal | 979 | 51 [43, 59] | 1.96 [1.58, 2.43] | +2 [+0, +4] | -0.08 [-0.20, +0.02] |
| car / static | pi3_n4/mono_depth_focal | 979 | 55 [47, 63] | 1.77 [1.41, 2.13] | +6 [+2, +10] | -0.27 [-0.54, -0.09] |
| car / static | pi3_n8/mono_depth_focal | 979 | 56 [48, 64] | 1.63 [1.37, 2.13] | +7 [+2, +12] | -0.41 [-0.68, -0.11] |
| car / static | pi3_s2/mono_depth_focal | 979 | 57 [49, 65] | 1.65 [1.38, 2.11] | +8 [+2, +13] | -0.39 [-0.69, -0.07] |
| car / static | pi3_s4/mono_depth_focal | 979 | 58 [50, 65] | 1.64 [1.35, 2.02] | +8 [+3, +14] | -0.40 [-0.74, -0.09] |
| car / static | pi3_shuf/mono_depth_focal | 979 | 56 [48, 64] | 1.66 [1.35, 2.11] | +7 [+2, +12] | -0.38 [-0.67, -0.10] |
| car / range 0–20 m | pi3_n1/mono_depth_focal | 313 | 78 [67, 90] | 1.12 [0.83, 1.50] |  |  |
| car / range 0–20 m | pi3_n2/mono_depth_focal | 313 | 77 [66, 89] | 1.13 [0.83, 1.49] | -1 [-2, +0] | +0.01 [-0.10, +0.04] |
| car / range 0–20 m | pi3_n4/mono_depth_focal | 313 | 76 [65, 88] | 1.10 [0.82, 1.50] | -2 [-4, -0] | -0.02 [-0.14, +0.05] |
| car / range 0–20 m | pi3_n8/mono_depth_focal | 313 | 75 [63, 87] | 1.14 [0.81, 1.51] | -3 [-7, -1] | +0.01 [-0.09, +0.13] |
| car / range 0–20 m | pi3_s2/mono_depth_focal | 313 | 75 [63, 87] | 1.17 [0.82, 1.54] | -3 [-7, -1] | +0.05 [-0.09, +0.17] |
| car / range 0–20 m | pi3_s4/mono_depth_focal | 313 | 77 [64, 88] | 1.15 [0.84, 1.53] | -2 [-5, +0] | +0.02 [-0.05, +0.20] |
| car / range 0–20 m | pi3_shuf/mono_depth_focal | 313 | 75 [63, 87] | 1.13 [0.81, 1.51] | -3 [-7, -1] | +0.01 [-0.09, +0.13] |
| car / range 20–50 m | pi3_n1/mono_depth_focal | 1345 | 44 [38, 50] | 2.30 [2.00, 2.72] |  |  |
| car / range 20–50 m | pi3_n2/mono_depth_focal | 1345 | 46 [39, 51] | 2.25 [1.96, 2.69] | +1 [-1, +3] | -0.04 [-0.16, +0.09] |
| car / range 20–50 m | pi3_n4/mono_depth_focal | 1345 | 49 [43, 55] | 2.03 [1.78, 2.41] | +5 [+1, +9] | -0.26 [-0.47, -0.10] |
| car / range 20–50 m | pi3_n8/mono_depth_focal | 1345 | 50 [44, 56] | 1.97 [1.67, 2.39] | +6 [+3, +11] | -0.32 [-0.58, -0.07] |
| car / range 20–50 m | pi3_s2/mono_depth_focal | 1345 | 51 [44, 57] | 1.98 [1.71, 2.35] | +7 [+2, +12] | -0.32 [-0.60, -0.07] |
| car / range 20–50 m | pi3_s4/mono_depth_focal | 1345 | 52 [45, 57] | 1.91 [1.62, 2.24] | +8 [+3, +13] | -0.38 [-0.66, -0.14] |
| car / range 20–50 m | pi3_shuf/mono_depth_focal | 1345 | 50 [44, 56] | 1.97 [1.67, 2.39] | +6 [+2, +11] | -0.33 [-0.58, -0.09] |
| car / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 305 | 58 [46, 67] | 1.61 [1.09, 2.19] |  |  |
| car / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 305 | 58 [47, 68] | 1.59 [1.08, 2.16] | +1 [-2, +3] | -0.01 [-0.18, +0.06] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 305 | 58 [48, 68] | 1.59 [1.11, 2.13] | +0 [-2, +4] | -0.02 [-0.29, +0.10] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 305 | 58 [48, 70] | 1.61 [1.10, 2.14] | +0 [-4, +8] | +0.00 [-0.25, +0.12] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 305 | 61 [53, 72] | 1.60 [1.12, 1.92] | +3 [-1, +11] | -0.01 [-0.29, +0.13] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 305 | 63 [53, 73] | 1.55 [1.13, 1.82] | +5 [+3, +10] | -0.06 [-0.42, +0.04] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 305 | 58 [47, 70] | 1.61 [1.10, 2.18] | +0 [-4, +8] | +0.00 [-0.23, +0.13] |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 435 | 55 [46, 65] | 1.75 [1.41, 2.25] |  |  |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 435 | 55 [46, 65] | 1.78 [1.42, 2.25] | +0 [-2, +2] | +0.04 [-0.10, +0.14] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 435 | 54 [44, 65] | 1.86 [1.33, 2.34] | -1 [-5, +2] | +0.11 [-0.13, +0.28] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 435 | 53 [42, 65] | 1.76 [1.32, 2.50] | -2 [-7, +3] | +0.01 [-0.23, +0.45] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 435 | 54 [43, 66] | 1.74 [1.30, 2.53] | -1 [-7, +5] | -0.01 [-0.23, +0.52] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 435 | 54 [43, 65] | 1.79 [1.35, 2.47] | -0 [-7, +5] | +0.05 [-0.26, +0.42] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 435 | 53 [42, 64] | 1.75 [1.31, 2.52] | -2 [-7, +2] | +0.01 [-0.24, +0.43] |
| car / ego 5 m/s and more | pi3_n1/mono_depth_focal | 918 | 46 [38, 54] | 2.23 [1.84, 2.88] |  |  |
| car / ego 5 m/s and more | pi3_n2/mono_depth_focal | 918 | 48 [40, 55] | 2.14 [1.73, 2.73] | +2 [-1, +4] | -0.08 [-0.26, +0.06] |
| car / ego 5 m/s and more | pi3_n4/mono_depth_focal | 918 | 54 [45, 61] | 1.81 [1.54, 2.30] | +8 [+3, +12] | -0.41 [-0.69, -0.18] |
| car / ego 5 m/s and more | pi3_n8/mono_depth_focal | 918 | 55 [47, 62] | 1.71 [1.47, 2.21] | +9 [+4, +14] | -0.52 [-0.84, -0.22] |
| car / ego 5 m/s and more | pi3_s2/mono_depth_focal | 918 | 54 [45, 62] | 1.77 [1.51, 2.25] | +8 [+2, +13] | -0.46 [-0.77, -0.09] |
| car / ego 5 m/s and more | pi3_s4/mono_depth_focal | 918 | 55 [47, 62] | 1.75 [1.45, 2.22] | +9 [+3, +15] | -0.48 [-0.85, -0.14] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 918 | 55 [47, 62] | 1.73 [1.48, 2.24] | +9 [+4, +14] | -0.49 [-0.82, -0.22] |
| pedestrian / all | pi3_n1/mono_depth_focal | 1087 | 50 [41, 59] | 1.98 [1.47, 2.59] |  |  |
| pedestrian / all | pi3_n2/mono_depth_focal | 1087 | 53 [43, 62] | 1.82 [1.41, 2.41] | +3 [+0, +5] | -0.16 [-0.28, +0.03] |
| pedestrian / all | pi3_n4/mono_depth_focal | 1087 | 53 [44, 63] | 1.78 [1.35, 2.38] | +3 [-1, +6] | -0.20 [-0.39, +0.04] |
| pedestrian / all | pi3_n8/mono_depth_focal | 1087 | 53 [44, 62] | 1.75 [1.34, 2.31] | +3 [-1, +6] | -0.23 [-0.41, +0.03] |
| pedestrian / all | pi3_s2/mono_depth_focal | 1087 | 53 [44, 61] | 1.87 [1.48, 2.31] | +2 [-2, +6] | -0.11 [-0.42, +0.17] |
| pedestrian / all | pi3_s4/mono_depth_focal | 1087 | 55 [46, 63] | 1.83 [1.42, 2.29] | +4 [+0, +8] | -0.16 [-0.44, +0.11] |
| pedestrian / all | pi3_shuf/mono_depth_focal | 1087 | 53 [44, 62] | 1.76 [1.32, 2.31] | +3 [-1, +6] | -0.23 [-0.41, +0.04] |
| pedestrian / moving | pi3_n1/mono_depth_focal | 638 | 45 [37, 54] | 2.25 [1.70, 3.07] |  |  |
| pedestrian / moving | pi3_n2/mono_depth_focal | 638 | 49 [40, 58] | 2.05 [1.53, 2.60] | +4 [+1, +7] | -0.20 [-0.54, -0.06] |
| pedestrian / moving | pi3_n4/mono_depth_focal | 638 | 50 [41, 58] | 2.01 [1.58, 2.58] | +5 [+2, +7] | -0.24 [-0.54, -0.04] |
| pedestrian / moving | pi3_n8/mono_depth_focal | 638 | 50 [41, 58] | 2.02 [1.49, 2.53] | +5 [+1, +8] | -0.23 [-0.61, -0.04] |
| pedestrian / moving | pi3_s2/mono_depth_focal | 638 | 50 [41, 57] | 1.99 [1.58, 2.63] | +5 [+1, +8] | -0.27 [-0.61, -0.01] |
| pedestrian / moving | pi3_s4/mono_depth_focal | 638 | 51 [42, 59] | 1.97 [1.56, 2.68] | +5 [+1, +10] | -0.28 [-0.62, -0.01] |
| pedestrian / moving | pi3_shuf/mono_depth_focal | 638 | 50 [41, 58] | 2.02 [1.50, 2.50] | +4 [+0, +8] | -0.23 [-0.61, -0.04] |
| pedestrian / static | pi3_n1/mono_depth_focal | 448 | 58 [45, 71] | 1.60 [1.08, 2.33] |  |  |
| pedestrian / static | pi3_n2/mono_depth_focal | 448 | 58 [44, 71] | 1.67 [1.10, 2.30] | +1 [-3, +4] | +0.07 [-0.18, +0.20] |
| pedestrian / static | pi3_n4/mono_depth_focal | 448 | 58 [43, 71] | 1.58 [1.01, 2.30] | +1 [-7, +8] | -0.02 [-0.39, +0.27] |
| pedestrian / static | pi3_n8/mono_depth_focal | 448 | 58 [44, 69] | 1.60 [1.13, 2.29] | +1 [-7, +7] | -0.00 [-0.36, +0.27] |
| pedestrian / static | pi3_s2/mono_depth_focal | 448 | 57 [43, 69] | 1.73 [1.25, 2.41] | -1 [-8, +6] | +0.13 [-0.26, +0.45] |
| pedestrian / static | pi3_s4/mono_depth_focal | 448 | 60 [45, 71] | 1.61 [1.16, 2.30] | +2 [-5, +10] | +0.01 [-0.33, +0.33] |
| pedestrian / static | pi3_shuf/mono_depth_focal | 448 | 58 [44, 69] | 1.59 [1.10, 2.26] | +1 [-7, +7] | -0.01 [-0.35, +0.28] |
| pedestrian / range 0–20 m | pi3_n1/mono_depth_focal | 287 | 81 [69, 89] | 0.79 [0.63, 1.20] |  |  |
| pedestrian / range 0–20 m | pi3_n2/mono_depth_focal | 287 | 82 [69, 89] | 0.83 [0.68, 1.16] | +1 [-3, +5] | +0.05 [-0.12, +0.13] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth_focal | 287 | 80 [66, 88] | 0.80 [0.65, 1.29] | -0 [-7, +6] | +0.01 [-0.16, +0.19] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth_focal | 287 | 80 [64, 88] | 0.79 [0.60, 1.20] | -0 [-8, +7] | -0.00 [-0.17, +0.18] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth_focal | 287 | 83 [68, 90] | 0.82 [0.59, 1.29] | +2 [-6, +10] | +0.03 [-0.19, +0.20] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth_focal | 287 | 80 [66, 88] | 0.81 [0.61, 1.30] | -0 [-7, +7] | +0.02 [-0.15, +0.24] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth_focal | 287 | 80 [64, 88] | 0.79 [0.61, 1.20] | -0 [-8, +7] | +0.00 [-0.17, +0.20] |
| pedestrian / range 20–50 m | pi3_n1/mono_depth_focal | 800 | 40 [33, 46] | 2.70 [2.25, 3.32] |  |  |
| pedestrian / range 20–50 m | pi3_n2/mono_depth_focal | 800 | 43 [35, 50] | 2.50 [1.99, 3.06] | +3 [+1, +6] | -0.19 [-0.46, -0.01] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth_focal | 800 | 44 [36, 51] | 2.34 [1.94, 2.80] | +4 [-0, +8] | -0.35 [-0.64, -0.13] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth_focal | 800 | 44 [37, 50] | 2.33 [1.98, 2.76] | +4 [-0, +8] | -0.36 [-0.66, -0.12] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth_focal | 800 | 42 [36, 48] | 2.40 [2.10, 2.85] | +3 [-2, +7] | -0.29 [-0.62, -0.01] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth_focal | 800 | 45 [38, 52] | 2.34 [1.94, 2.85] | +6 [+1, +10] | -0.36 [-0.69, -0.02] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth_focal | 800 | 44 [37, 50] | 2.34 [1.97, 2.76] | +4 [-0, +8] | -0.35 [-0.67, -0.12] |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 124 | 48 [29, 80] | 2.10 [0.70, 3.88] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 124 | 48 [27, 85] | 2.06 [0.73, 3.69] | +1 [-4, +11] | -0.03 [-0.46, +0.27] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 124 | 44 [22, 85] | 2.19 [0.63, 3.59] | -3 [-9, +11] | +0.09 [-0.46, +0.26] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 124 | 47 [25, 85] | 2.16 [0.61, 3.66] | -1 [-5, +11] | +0.06 [-0.62, +0.28] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 124 | 48 [27, 85] | 2.15 [0.53, 3.68] | +0 [-3, +11] | +0.05 [-0.55, +0.50] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 124 | 49 [29, 88] | 2.10 [0.53, 3.99] | +2 [-2, +14] | +0.01 [-0.60, +0.80] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 124 | 47 [25, 85] | 2.17 [0.62, 3.68] | -1 [-5, +11] | +0.07 [-0.61, +0.19] |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 298 | 56 [40, 72] | 1.70 [1.02, 2.81] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 298 | 58 [40, 73] | 1.47 [0.99, 2.61] | +2 [-3, +7] | -0.23 [-0.46, +0.12] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 298 | 59 [42, 73] | 1.57 [0.99, 2.51] | +3 [-3, +10] | -0.13 [-0.53, +0.22] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 298 | 60 [42, 73] | 1.43 [0.89, 2.48] | +4 [-4, +12] | -0.27 [-0.67, +0.21] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 298 | 62 [44, 76] | 1.35 [0.89, 2.44] | +6 [-1, +12] | -0.35 [-0.69, +0.07] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 298 | 60 [40, 75] | 1.33 [0.90, 2.59] | +3 [-4, +11] | -0.37 [-0.64, +0.18] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 298 | 60 [42, 73] | 1.40 [0.90, 2.48] | +4 [-4, +12] | -0.30 [-0.67, +0.21] |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth_focal | 665 | 48 [40, 56] | 2.08 [1.56, 2.64] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth_focal | 665 | 52 [43, 59] | 1.91 [1.58, 2.44] | +3 [+1, +6] | -0.17 [-0.34, +0.09] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth_focal | 665 | 52 [45, 60] | 1.82 [1.54, 2.36] | +4 [-0, +9] | -0.26 [-0.55, +0.09] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth_focal | 665 | 52 [45, 58] | 1.86 [1.54, 2.31] | +3 [-2, +8] | -0.23 [-0.50, +0.14] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth_focal | 665 | 50 [43, 55] | 2.01 [1.66, 2.40] | +2 [-4, +7] | -0.07 [-0.47, +0.34] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth_focal | 665 | 53 [46, 59] | 1.86 [1.57, 2.30] | +5 [-1, +11] | -0.22 [-0.59, +0.19] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 665 | 51 [44, 58] | 1.88 [1.54, 2.31] | +3 [-2, +8] | -0.20 [-0.51, +0.12] |
