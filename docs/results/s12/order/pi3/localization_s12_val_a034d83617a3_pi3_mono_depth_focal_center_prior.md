Scale tier: **LiDAR-free**; ego-pose metadata: **odometry upper bound**. Baseline is chronological n8.

# Localization per frame variant (`center_prior`, rows `s12_val_a034d83617a3_pi3_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n8/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n8/mono_depth_focal | 5207 | 54 [50, 57] | 1.77 [1.61, 2.01] |  |  |
| car / all | pi3_n1/mono_depth_focal | 5207 | 49 [46, 53] | 2.04 [1.84, 2.22] | -4 [-7, -2] | +0.27 [+0.11, +0.40] |
| car / all | pi3_n2/mono_depth_focal | 5207 | 51 [48, 54] | 1.96 [1.76, 2.16] | -3 [-5, -1] | +0.19 [+0.06, +0.29] |
| car / all | pi3_n4/mono_depth_focal | 5207 | 53 [49, 57] | 1.82 [1.66, 2.05] | -1 [-2, +0] | +0.05 [-0.00, +0.10] |
| car / all | pi3_s2/mono_depth_focal | 5207 | 54 [50, 58] | 1.77 [1.62, 1.99] | +0 [-0, +1] | -0.00 [-0.05, +0.05] |
| car / all | pi3_s4/mono_depth_focal | 5207 | 54 [50, 58] | 1.77 [1.61, 1.97] | +1 [-1, +2] | +0.00 [-0.06, +0.07] |
| car / all | pi3_shuf/mono_depth_focal | 5207 | 54 [50, 57] | 1.76 [1.62, 2.01] | +0 [-0, +0] | -0.01 [-0.02, +0.01] |
| car / moving | pi3_n8/mono_depth_focal | 2032 | 54 [49, 58] | 1.76 [1.56, 2.06] |  |  |
| car / moving | pi3_n1/mono_depth_focal | 2032 | 52 [48, 56] | 1.91 [1.67, 2.13] | -2 [-4, -0] | +0.15 [+0.01, +0.26] |
| car / moving | pi3_n2/mono_depth_focal | 2032 | 52 [48, 57] | 1.84 [1.61, 2.10] | -2 [-3, +0] | +0.08 [-0.03, +0.19] |
| car / moving | pi3_n4/mono_depth_focal | 2032 | 54 [49, 58] | 1.77 [1.57, 2.06] | -0 [-1, +1] | +0.01 [-0.05, +0.08] |
| car / moving | pi3_s2/mono_depth_focal | 2032 | 54 [49, 58] | 1.79 [1.57, 2.06] | -0 [-2, +1] | +0.03 [-0.05, +0.11] |
| car / moving | pi3_s4/mono_depth_focal | 2032 | 54 [50, 58] | 1.79 [1.59, 2.03] | +0 [-2, +2] | +0.03 [-0.09, +0.14] |
| car / moving | pi3_shuf/mono_depth_focal | 2032 | 54 [50, 59] | 1.76 [1.56, 2.04] | +0 [+0, +1] | -0.00 [-0.02, +0.03] |
| car / static | pi3_n8/mono_depth_focal | 3162 | 54 [49, 58] | 1.77 [1.59, 2.06] |  |  |
| car / static | pi3_n1/mono_depth_focal | 3162 | 48 [44, 52] | 2.12 [1.86, 2.34] | -6 [-9, -2] | +0.36 [+0.12, +0.54] |
| car / static | pi3_n2/mono_depth_focal | 3162 | 50 [46, 54] | 2.00 [1.81, 2.29] | -4 [-7, -1] | +0.23 [+0.06, +0.41] |
| car / static | pi3_n4/mono_depth_focal | 3162 | 53 [48, 57] | 1.84 [1.63, 2.08] | -1 [-2, +1] | +0.07 [-0.01, +0.14] |
| car / static | pi3_s2/mono_depth_focal | 3162 | 55 [50, 59] | 1.75 [1.58, 2.04] | +1 [-0, +2] | -0.01 [-0.08, +0.04] |
| car / static | pi3_s4/mono_depth_focal | 3162 | 54 [50, 59] | 1.75 [1.58, 2.02] | +1 [-0, +2] | -0.01 [-0.09, +0.05] |
| car / static | pi3_shuf/mono_depth_focal | 3162 | 54 [49, 58] | 1.75 [1.59, 2.07] | +0 [-0, +0] | -0.01 [-0.02, +0.02] |
| car / range 0–20 m | pi3_n8/mono_depth_focal | 1133 | 83 [77, 88] | 0.92 [0.80, 1.06] |  |  |
| car / range 0–20 m | pi3_n1/mono_depth_focal | 1133 | 81 [76, 86] | 1.00 [0.86, 1.15] | -1 [-4, +1] | +0.08 [+0.01, +0.13] |
| car / range 0–20 m | pi3_n2/mono_depth_focal | 1133 | 82 [77, 87] | 0.98 [0.83, 1.11] | -0 [-2, +1] | +0.06 [-0.01, +0.09] |
| car / range 0–20 m | pi3_n4/mono_depth_focal | 1133 | 83 [78, 88] | 0.95 [0.81, 1.08] | +0 [-0, +1] | +0.03 [-0.02, +0.05] |
| car / range 0–20 m | pi3_s2/mono_depth_focal | 1133 | 83 [78, 88] | 0.91 [0.78, 1.07] | +0 [-1, +1] | -0.02 [-0.04, +0.02] |
| car / range 0–20 m | pi3_s4/mono_depth_focal | 1133 | 83 [78, 88] | 0.92 [0.77, 1.09] | +0 [-1, +1] | -0.00 [-0.04, +0.03] |
| car / range 0–20 m | pi3_shuf/mono_depth_focal | 1133 | 83 [77, 88] | 0.92 [0.79, 1.07] | +0 [+0, +0] | +0.00 [-0.01, +0.01] |
| car / range 20–50 m | pi3_n8/mono_depth_focal | 4074 | 46 [42, 50] | 2.27 [2.04, 2.55] |  |  |
| car / range 20–50 m | pi3_n1/mono_depth_focal | 4074 | 40 [37, 44] | 2.52 [2.30, 2.80] | -5 [-8, -2] | +0.25 [+0.06, +0.46] |
| car / range 20–50 m | pi3_n2/mono_depth_focal | 4074 | 42 [39, 45] | 2.47 [2.26, 2.72] | -4 [-6, -1] | +0.20 [+0.05, +0.35] |
| car / range 20–50 m | pi3_n4/mono_depth_focal | 4074 | 45 [41, 49] | 2.26 [2.06, 2.56] | -1 [-2, +0] | -0.01 [-0.07, +0.08] |
| car / range 20–50 m | pi3_s2/mono_depth_focal | 4074 | 46 [42, 50] | 2.23 [2.01, 2.51] | +0 [-1, +1] | -0.04 [-0.10, +0.04] |
| car / range 20–50 m | pi3_s4/mono_depth_focal | 4074 | 46 [42, 50] | 2.22 [2.00, 2.51] | +1 [-1, +2] | -0.05 [-0.14, +0.05] |
| car / range 20–50 m | pi3_shuf/mono_depth_focal | 4074 | 46 [42, 50] | 2.27 [2.04, 2.54] | +0 [-0, +0] | -0.00 [-0.02, +0.02] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 894 | 57 [50, 64] | 1.61 [1.48, 2.04] |  |  |
| car / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 894 | 56 [49, 63] | 1.63 [1.50, 2.03] | -0 [-3, +2] | +0.02 [-0.11, +0.09] |
| car / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 894 | 57 [50, 64] | 1.61 [1.46, 2.00] | -0 [-3, +3] | -0.01 [-0.16, +0.07] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 894 | 57 [50, 63] | 1.60 [1.40, 2.01] | -0 [-2, +2] | -0.02 [-0.14, +0.01] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 894 | 57 [50, 64] | 1.63 [1.50, 2.00] | +0 [-1, +2] | +0.02 [-0.06, +0.09] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 894 | 58 [50, 65] | 1.61 [1.43, 2.01] | +1 [-1, +3] | -0.01 [-0.13, +0.08] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 894 | 57 [50, 64] | 1.62 [1.47, 2.01] | +0 [-0, +1] | +0.01 [-0.01, +0.03] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 1209 | 53 [46, 58] | 1.78 [1.50, 2.26] |  |  |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 1209 | 51 [44, 57] | 1.93 [1.63, 2.42] | -2 [-5, +1] | +0.14 [-0.06, +0.35] |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 1209 | 51 [45, 57] | 1.93 [1.63, 2.44] | -2 [-4, +1] | +0.15 [-0.03, +0.33] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 1209 | 52 [45, 58] | 1.88 [1.57, 2.29] | -1 [-3, +1] | +0.10 [-0.07, +0.21] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 1209 | 53 [46, 60] | 1.80 [1.47, 2.35] | +0 [-2, +2] | +0.02 [-0.10, +0.16] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 1209 | 54 [47, 60] | 1.77 [1.49, 2.25] | +1 [-1, +3] | -0.01 [-0.16, +0.09] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 1209 | 53 [46, 59] | 1.77 [1.49, 2.26] | +0 [-0, +0] | -0.01 [-0.04, +0.03] |
| car / ego 5 m/s and more | pi3_n8/mono_depth_focal | 3104 | 53 [48, 58] | 1.82 [1.61, 2.11] |  |  |
| car / ego 5 m/s and more | pi3_n1/mono_depth_focal | 3104 | 47 [43, 51] | 2.15 [1.96, 2.37] | -6 [-10, -2] | +0.33 [+0.10, +0.52] |
| car / ego 5 m/s and more | pi3_n2/mono_depth_focal | 3104 | 49 [45, 53] | 2.05 [1.86, 2.30] | -4 [-7, -1] | +0.23 [+0.04, +0.39] |
| car / ego 5 m/s and more | pi3_n4/mono_depth_focal | 3104 | 52 [48, 57] | 1.87 [1.67, 2.10] | -1 [-2, +1] | +0.05 [-0.04, +0.12] |
| car / ego 5 m/s and more | pi3_s2/mono_depth_focal | 3104 | 54 [49, 58] | 1.82 [1.61, 2.07] | +0 [-1, +2] | -0.00 [-0.07, +0.06] |
| car / ego 5 m/s and more | pi3_s4/mono_depth_focal | 3104 | 53 [49, 58] | 1.84 [1.61, 2.06] | +0 [-1, +2] | +0.02 [-0.08, +0.09] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 3104 | 53 [49, 58] | 1.81 [1.61, 2.11] | +0 [-0, +0] | -0.01 [-0.02, +0.02] |
| pedestrian / all | pi3_n8/mono_depth_focal | 1833 | 55 [49, 61] | 1.71 [1.39, 2.07] |  |  |
| pedestrian / all | pi3_n1/mono_depth_focal | 1833 | 52 [46, 58] | 1.88 [1.53, 2.28] | -3 [-5, -0] | +0.17 [+0.03, +0.35] |
| pedestrian / all | pi3_n2/mono_depth_focal | 1833 | 54 [47, 61] | 1.81 [1.43, 2.14] | -1 [-3, +1] | +0.10 [-0.05, +0.21] |
| pedestrian / all | pi3_n4/mono_depth_focal | 1833 | 55 [48, 61] | 1.73 [1.40, 2.07] | +0 [-1, +2] | +0.02 [-0.08, +0.09] |
| pedestrian / all | pi3_s2/mono_depth_focal | 1833 | 54 [48, 60] | 1.77 [1.48, 2.12] | -0 [-2, +1] | +0.06 [-0.05, +0.17] |
| pedestrian / all | pi3_s4/mono_depth_focal | 1833 | 54 [48, 60] | 1.81 [1.45, 2.10] | -0 [-2, +1] | +0.10 [-0.05, +0.18] |
| pedestrian / all | pi3_shuf/mono_depth_focal | 1833 | 55 [48, 60] | 1.70 [1.39, 2.07] | -0 [-0, +0] | -0.01 [-0.03, +0.02] |
| pedestrian / moving | pi3_n8/mono_depth_focal | 1153 | 54 [47, 60] | 1.75 [1.33, 2.21] |  |  |
| pedestrian / moving | pi3_n1/mono_depth_focal | 1153 | 50 [43, 57] | 1.99 [1.50, 2.54] | -4 [-6, -1] | +0.24 [+0.06, +0.43] |
| pedestrian / moving | pi3_n2/mono_depth_focal | 1153 | 53 [45, 60] | 1.84 [1.37, 2.28] | -1 [-4, +2] | +0.09 [-0.10, +0.24] |
| pedestrian / moving | pi3_n4/mono_depth_focal | 1153 | 54 [46, 61] | 1.77 [1.37, 2.22] | +0 [-2, +2] | +0.02 [-0.09, +0.13] |
| pedestrian / moving | pi3_s2/mono_depth_focal | 1153 | 53 [46, 60] | 1.76 [1.35, 2.23] | -0 [-2, +1] | +0.01 [-0.12, +0.14] |
| pedestrian / moving | pi3_s4/mono_depth_focal | 1153 | 53 [45, 60] | 1.84 [1.40, 2.20] | -0 [-3, +2] | +0.09 [-0.10, +0.23] |
| pedestrian / moving | pi3_shuf/mono_depth_focal | 1153 | 54 [46, 60] | 1.74 [1.32, 2.22] | -0 [-0, +0] | -0.01 [-0.05, +0.04] |
| pedestrian / static | pi3_n8/mono_depth_focal | 679 | 56 [47, 65] | 1.67 [1.28, 2.10] |  |  |
| pedestrian / static | pi3_n1/mono_depth_focal | 679 | 55 [46, 65] | 1.76 [1.22, 2.24] | -1 [-6, +3] | +0.08 [-0.15, +0.34] |
| pedestrian / static | pi3_n2/mono_depth_focal | 679 | 56 [46, 65] | 1.76 [1.30, 2.20] | -1 [-4, +3] | +0.09 [-0.11, +0.26] |
| pedestrian / static | pi3_n4/mono_depth_focal | 679 | 57 [47, 67] | 1.63 [1.18, 2.14] | +1 [-2, +3] | -0.04 [-0.15, +0.11] |
| pedestrian / static | pi3_s2/mono_depth_focal | 679 | 56 [46, 65] | 1.80 [1.41, 2.21] | -0 [-4, +2] | +0.13 [-0.04, +0.26] |
| pedestrian / static | pi3_s4/mono_depth_focal | 679 | 56 [46, 65] | 1.74 [1.34, 2.19] | +0 [-3, +2] | +0.07 [-0.07, +0.20] |
| pedestrian / static | pi3_shuf/mono_depth_focal | 679 | 56 [47, 65] | 1.68 [1.27, 2.10] | +0 [-1, +1] | +0.00 [-0.04, +0.04] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth_focal | 542 | 84 [76, 89] | 0.79 [0.65, 0.96] |  |  |
| pedestrian / range 0–20 m | pi3_n1/mono_depth_focal | 542 | 83 [76, 89] | 0.80 [0.70, 0.96] | -0 [-5, +4] | +0.01 [-0.06, +0.12] |
| pedestrian / range 0–20 m | pi3_n2/mono_depth_focal | 542 | 84 [77, 89] | 0.81 [0.73, 0.98] | +0 [-2, +3] | +0.02 [-0.04, +0.12] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth_focal | 542 | 83 [76, 89] | 0.78 [0.69, 0.94] | -0 [-2, +2] | -0.01 [-0.07, +0.05] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth_focal | 542 | 85 [78, 90] | 0.79 [0.66, 0.98] | +1 [-0, +3] | +0.00 [-0.05, +0.04] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth_focal | 542 | 83 [75, 88] | 0.81 [0.65, 0.99] | -1 [-3, +1] | +0.02 [-0.04, +0.07] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth_focal | 542 | 84 [76, 89] | 0.80 [0.65, 0.98] | +0 [+0, +0] | +0.01 [-0.02, +0.02] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth_focal | 1291 | 43 [37, 47] | 2.38 [2.15, 2.68] |  |  |
| pedestrian / range 20–50 m | pi3_n1/mono_depth_focal | 1291 | 39 [34, 43] | 2.73 [2.43, 3.17] | -4 [-7, -1] | +0.34 [+0.19, +0.59] |
| pedestrian / range 20–50 m | pi3_n2/mono_depth_focal | 1291 | 41 [36, 47] | 2.52 [2.19, 2.90] | -1 [-4, +2] | +0.14 [-0.00, +0.33] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth_focal | 1291 | 43 [37, 48] | 2.43 [2.11, 2.69] | +0 [-1, +3] | +0.05 [-0.10, +0.13] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth_focal | 1291 | 42 [37, 46] | 2.45 [2.23, 2.76] | -1 [-3, +1] | +0.06 [-0.03, +0.17] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth_focal | 1291 | 43 [37, 47] | 2.45 [2.12, 2.81] | +0 [-3, +2] | +0.06 [-0.10, +0.25] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth_focal | 1291 | 42 [37, 47] | 2.38 [2.15, 2.69] | -0 [-1, +0] | -0.00 [-0.04, +0.03] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 257 | 63 [39, 85] | 1.27 [0.79, 2.64] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 257 | 63 [42, 83] | 1.35 [0.80, 2.58] | +0 [-4, +4] | +0.08 [-0.18, +0.21] |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 257 | 63 [40, 84] | 1.24 [0.78, 2.51] | +0 [-3, +2] | -0.03 [-0.23, +0.15] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 257 | 61 [37, 85] | 1.26 [0.77, 2.59] | -1 [-4, +2] | -0.01 [-0.16, +0.14] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 257 | 63 [40, 85] | 1.29 [0.79, 2.55] | +0 [-2, +3] | +0.02 [-0.08, +0.19] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 257 | 63 [40, 84] | 1.51 [0.80, 2.85] | +0 [-3, +2] | +0.24 [-0.14, +0.32] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 257 | 63 [39, 85] | 1.25 [0.77, 2.66] | +0 [+0, +0] | -0.02 [-0.04, +0.05] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 613 | 62 [54, 71] | 1.34 [0.98, 1.70] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 613 | 59 [50, 68] | 1.55 [1.14, 2.00] | -4 [-9, +1] | +0.20 [-0.00, +0.45] |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 613 | 61 [53, 70] | 1.40 [1.07, 1.87] | -1 [-5, +2] | +0.05 [-0.14, +0.23] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 613 | 63 [54, 71] | 1.42 [1.09, 1.78] | +0 [-2, +3] | +0.07 [-0.05, +0.23] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 613 | 62 [54, 71] | 1.37 [1.02, 1.85] | +0 [-3, +2] | +0.02 [-0.06, +0.22] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 613 | 61 [51, 70] | 1.38 [1.04, 1.95] | -1 [-5, +2] | +0.03 [-0.12, +0.29] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 613 | 63 [54, 71] | 1.34 [0.98, 1.71] | +0 [-0, +1] | -0.00 [-0.03, +0.04] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth_focal | 963 | 48 [41, 53] | 2.17 [1.78, 2.46] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth_focal | 963 | 45 [38, 50] | 2.41 [1.99, 2.93] | -3 [-7, +1] | +0.24 [-0.02, +0.55] |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth_focal | 963 | 47 [40, 53] | 2.18 [1.88, 2.60] | -1 [-4, +2] | +0.01 [-0.16, +0.26] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth_focal | 963 | 48 [42, 54] | 2.11 [1.76, 2.54] | +1 [-1, +3] | -0.07 [-0.18, +0.12] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth_focal | 963 | 47 [41, 51] | 2.20 [1.91, 2.52] | -1 [-4, +2] | +0.02 [-0.11, +0.21] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth_focal | 963 | 48 [42, 53] | 2.12 [1.86, 2.52] | +0 [-3, +3] | -0.05 [-0.18, +0.20] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 963 | 47 [41, 53] | 2.16 [1.77, 2.46] | -0 [-1, +0] | -0.01 [-0.05, +0.04] |
