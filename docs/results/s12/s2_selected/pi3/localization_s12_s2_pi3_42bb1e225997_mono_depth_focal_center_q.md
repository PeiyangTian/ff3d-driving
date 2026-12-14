Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_q`, rows `s12_s2_pi3_42bb1e225997_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n1/mono_depth_focal | 5207 | 51 [48, 54] | 1.95 [1.77, 2.15] |  |  |
| car / all | pi3_n2/mono_depth_focal | 5207 | 52 [49, 55] | 1.87 [1.69, 2.07] | +1 [+0, +2] | -0.08 [-0.15, -0.02] |
| car / all | pi3_n4/mono_depth_focal | 5207 | 54 [50, 57] | 1.79 [1.63, 2.02] | +3 [+1, +5] | -0.16 [-0.27, -0.04] |
| car / all | pi3_n8/mono_depth_focal | 5207 | 53 [49, 56] | 1.83 [1.67, 2.04] | +2 [-0, +4] | -0.12 [-0.24, +0.02] |
| car / all | pi3_s2/mono_depth_focal | 5207 | 53 [49, 57] | 1.85 [1.69, 2.05] | +2 [-0, +5] | -0.10 [-0.23, +0.03] |
| car / all | pi3_s4/mono_depth_focal | 5207 | 53 [49, 57] | 1.82 [1.65, 2.05] | +2 [-0, +5] | -0.13 [-0.27, +0.03] |
| car / all | pi3_shuf/mono_depth_focal | 5207 | 53 [49, 56] | 1.84 [1.67, 2.06] | +2 [-0, +4] | -0.11 [-0.24, +0.03] |
| car / moving | pi3_n1/mono_depth_focal | 2032 | 53 [48, 57] | 1.83 [1.60, 2.11] |  |  |
| car / moving | pi3_n2/mono_depth_focal | 2032 | 54 [49, 58] | 1.77 [1.54, 2.08] | +1 [-1, +2] | -0.06 [-0.15, +0.01] |
| car / moving | pi3_n4/mono_depth_focal | 2032 | 54 [49, 58] | 1.76 [1.56, 2.06] | +1 [-1, +2] | -0.07 [-0.15, +0.04] |
| car / moving | pi3_n8/mono_depth_focal | 2032 | 53 [48, 57] | 1.87 [1.64, 2.13] | +0 [-2, +2] | +0.04 [-0.08, +0.15] |
| car / moving | pi3_s2/mono_depth_focal | 2032 | 53 [47, 57] | 1.90 [1.68, 2.18] | -0 [-3, +2] | +0.06 [-0.06, +0.19] |
| car / moving | pi3_s4/mono_depth_focal | 2032 | 52 [47, 57] | 1.84 [1.63, 2.19] | -1 [-3, +2] | +0.01 [-0.13, +0.19] |
| car / moving | pi3_shuf/mono_depth_focal | 2032 | 53 [48, 57] | 1.86 [1.65, 2.11] | -0 [-2, +2] | +0.03 [-0.07, +0.14] |
| car / static | pi3_n1/mono_depth_focal | 3162 | 50 [46, 54] | 2.02 [1.77, 2.25] |  |  |
| car / static | pi3_n2/mono_depth_focal | 3162 | 51 [47, 55] | 1.92 [1.70, 2.15] | +2 [+1, +3] | -0.10 [-0.18, -0.01] |
| car / static | pi3_n4/mono_depth_focal | 3162 | 54 [49, 58] | 1.80 [1.60, 2.07] | +4 [+1, +7] | -0.22 [-0.38, -0.03] |
| car / static | pi3_n8/mono_depth_focal | 3162 | 53 [49, 58] | 1.81 [1.59, 2.08] | +4 [+0, +7] | -0.21 [-0.40, -0.00] |
| car / static | pi3_s2/mono_depth_focal | 3162 | 54 [49, 58] | 1.81 [1.60, 2.07] | +4 [+1, +8] | -0.21 [-0.39, -0.01] |
| car / static | pi3_s4/mono_depth_focal | 3162 | 54 [49, 58] | 1.80 [1.56, 2.07] | +4 [+1, +7] | -0.22 [-0.42, -0.02] |
| car / static | pi3_shuf/mono_depth_focal | 3162 | 53 [48, 57] | 1.82 [1.60, 2.09] | +3 [+0, +7] | -0.20 [-0.38, +0.00] |
| car / range 0–20 m | pi3_n1/mono_depth_focal | 1133 | 85 [81, 89] | 0.76 [0.67, 0.92] |  |  |
| car / range 0–20 m | pi3_n2/mono_depth_focal | 1133 | 86 [82, 89] | 0.77 [0.67, 0.91] | +1 [-0, +2] | +0.01 [-0.04, +0.04] |
| car / range 0–20 m | pi3_n4/mono_depth_focal | 1133 | 85 [81, 89] | 0.82 [0.69, 0.91] | +0 [-1, +1] | +0.05 [-0.02, +0.10] |
| car / range 0–20 m | pi3_n8/mono_depth_focal | 1133 | 86 [82, 90] | 0.81 [0.70, 0.93] | +1 [-1, +3] | +0.05 [-0.03, +0.10] |
| car / range 0–20 m | pi3_s2/mono_depth_focal | 1133 | 86 [81, 90] | 0.81 [0.70, 0.91] | +1 [-1, +3] | +0.04 [-0.04, +0.10] |
| car / range 0–20 m | pi3_s4/mono_depth_focal | 1133 | 85 [81, 89] | 0.81 [0.71, 0.94] | +0 [-2, +2] | +0.05 [-0.03, +0.11] |
| car / range 0–20 m | pi3_shuf/mono_depth_focal | 1133 | 86 [82, 90] | 0.81 [0.69, 0.93] | +1 [-1, +2] | +0.05 [-0.02, +0.10] |
| car / range 20–50 m | pi3_n1/mono_depth_focal | 4074 | 41 [38, 45] | 2.49 [2.28, 2.79] |  |  |
| car / range 20–50 m | pi3_n2/mono_depth_focal | 4074 | 43 [39, 46] | 2.46 [2.24, 2.68] | +2 [+0, +3] | -0.02 [-0.12, +0.05] |
| car / range 20–50 m | pi3_n4/mono_depth_focal | 4074 | 45 [41, 48] | 2.31 [2.09, 2.61] | +3 [+1, +6] | -0.18 [-0.33, -0.02] |
| car / range 20–50 m | pi3_n8/mono_depth_focal | 4074 | 44 [40, 47] | 2.32 [2.16, 2.61] | +3 [-0, +5] | -0.16 [-0.34, +0.01] |
| car / range 20–50 m | pi3_s2/mono_depth_focal | 4074 | 44 [40, 48] | 2.36 [2.13, 2.62] | +3 [-0, +6] | -0.13 [-0.32, +0.04] |
| car / range 20–50 m | pi3_s4/mono_depth_focal | 4074 | 44 [40, 48] | 2.33 [2.12, 2.58] | +3 [-0, +6] | -0.16 [-0.33, +0.01] |
| car / range 20–50 m | pi3_shuf/mono_depth_focal | 4074 | 44 [40, 47] | 2.32 [2.14, 2.61] | +2 [-0, +5] | -0.16 [-0.34, +0.01] |
| car / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 894 | 58 [51, 65] | 1.43 [1.15, 1.93] |  |  |
| car / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 894 | 60 [53, 66] | 1.47 [1.15, 1.87] | +2 [+0, +3] | +0.03 [-0.14, +0.09] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 894 | 60 [52, 66] | 1.42 [1.14, 1.89] | +2 [-0, +3] | -0.02 [-0.17, +0.06] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 894 | 60 [51, 66] | 1.45 [1.15, 1.92] | +1 [-1, +3] | +0.02 [-0.10, +0.12] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 894 | 60 [51, 67] | 1.42 [1.16, 1.95] | +2 [-1, +4] | -0.01 [-0.14, +0.11] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 894 | 60 [51, 67] | 1.36 [1.13, 1.96] | +2 [-2, +4] | -0.07 [-0.23, +0.09] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 894 | 60 [51, 66] | 1.46 [1.14, 1.94] | +1 [-1, +3] | +0.02 [-0.10, +0.12] |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 1209 | 53 [47, 59] | 1.75 [1.41, 2.24] |  |  |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 1209 | 53 [46, 58] | 1.80 [1.41, 2.29] | -0 [-2, +0] | +0.05 [-0.06, +0.14] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 1209 | 55 [49, 60] | 1.69 [1.41, 2.09] | +2 [-0, +3] | -0.05 [-0.21, +0.05] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 1209 | 54 [48, 59] | 1.72 [1.45, 2.10] | +1 [-2, +4] | -0.03 [-0.25, +0.13] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 1209 | 54 [48, 60] | 1.77 [1.51, 2.16] | +1 [-2, +4] | +0.02 [-0.23, +0.22] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 1209 | 54 [48, 59] | 1.73 [1.48, 2.13] | +1 [-3, +5] | -0.02 [-0.29, +0.20] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 1209 | 54 [48, 58] | 1.73 [1.45, 2.11] | +1 [-2, +3] | -0.02 [-0.25, +0.14] |
| car / ego 5 m/s and more | pi3_n1/mono_depth_focal | 3104 | 48 [44, 51] | 2.14 [1.93, 2.31] |  |  |
| car / ego 5 m/s and more | pi3_n2/mono_depth_focal | 3104 | 50 [46, 53] | 2.01 [1.82, 2.24] | +2 [+0, +3] | -0.13 [-0.20, -0.02] |
| car / ego 5 m/s and more | pi3_n4/mono_depth_focal | 3104 | 51 [47, 55] | 1.92 [1.72, 2.19] | +3 [-0, +6] | -0.21 [-0.37, +0.00] |
| car / ego 5 m/s and more | pi3_n8/mono_depth_focal | 3104 | 51 [46, 55] | 1.96 [1.74, 2.24] | +3 [-1, +6] | -0.18 [-0.34, +0.07] |
| car / ego 5 m/s and more | pi3_s2/mono_depth_focal | 3104 | 51 [46, 55] | 1.97 [1.76, 2.24] | +3 [-1, +7] | -0.17 [-0.33, +0.07] |
| car / ego 5 m/s and more | pi3_s4/mono_depth_focal | 3104 | 51 [46, 55] | 1.97 [1.73, 2.24] | +3 [-1, +6] | -0.17 [-0.34, +0.05] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 3104 | 51 [46, 55] | 1.97 [1.75, 2.23] | +3 [-1, +6] | -0.16 [-0.33, +0.06] |
| pedestrian / all | pi3_n1/mono_depth_focal | 1833 | 50 [44, 56] | 2.01 [1.64, 2.34] |  |  |
| pedestrian / all | pi3_n2/mono_depth_focal | 1833 | 52 [46, 58] | 1.90 [1.52, 2.26] | +2 [+0, +4] | -0.10 [-0.23, -0.03] |
| pedestrian / all | pi3_n4/mono_depth_focal | 1833 | 54 [48, 60] | 1.81 [1.44, 2.15] | +4 [+2, +6] | -0.19 [-0.33, -0.10] |
| pedestrian / all | pi3_n8/mono_depth_focal | 1833 | 54 [47, 60] | 1.80 [1.46, 2.14] | +4 [+1, +6] | -0.20 [-0.34, -0.08] |
| pedestrian / all | pi3_s2/mono_depth_focal | 1833 | 53 [47, 58] | 1.84 [1.52, 2.18] | +3 [+0, +5] | -0.17 [-0.34, -0.04] |
| pedestrian / all | pi3_s4/mono_depth_focal | 1833 | 53 [47, 59] | 1.83 [1.49, 2.21] | +3 [+1, +6] | -0.18 [-0.32, -0.05] |
| pedestrian / all | pi3_shuf/mono_depth_focal | 1833 | 54 [47, 60] | 1.78 [1.47, 2.15] | +4 [+1, +6] | -0.22 [-0.35, -0.08] |
| pedestrian / moving | pi3_n1/mono_depth_focal | 1153 | 48 [40, 56] | 2.12 [1.64, 2.76] |  |  |
| pedestrian / moving | pi3_n2/mono_depth_focal | 1153 | 51 [44, 59] | 1.95 [1.45, 2.43] | +3 [+1, +5] | -0.18 [-0.33, -0.05] |
| pedestrian / moving | pi3_n4/mono_depth_focal | 1153 | 54 [46, 61] | 1.81 [1.35, 2.33] | +6 [+3, +8] | -0.31 [-0.49, -0.14] |
| pedestrian / moving | pi3_n8/mono_depth_focal | 1153 | 53 [45, 60] | 1.80 [1.37, 2.34] | +5 [+1, +7] | -0.32 [-0.50, -0.08] |
| pedestrian / moving | pi3_s2/mono_depth_focal | 1153 | 53 [46, 60] | 1.77 [1.41, 2.25] | +5 [+2, +8] | -0.36 [-0.58, -0.12] |
| pedestrian / moving | pi3_s4/mono_depth_focal | 1153 | 52 [45, 59] | 1.86 [1.44, 2.31] | +4 [+1, +7] | -0.27 [-0.50, -0.06] |
| pedestrian / moving | pi3_shuf/mono_depth_focal | 1153 | 53 [45, 60] | 1.79 [1.39, 2.34] | +5 [+2, +8] | -0.33 [-0.51, -0.09] |
| pedestrian / static | pi3_n1/mono_depth_focal | 679 | 53 [44, 62] | 1.88 [1.41, 2.31] |  |  |
| pedestrian / static | pi3_n2/mono_depth_focal | 679 | 54 [44, 63] | 1.78 [1.36, 2.24] | +1 [-2, +4] | -0.11 [-0.21, +0.07] |
| pedestrian / static | pi3_n4/mono_depth_focal | 679 | 55 [45, 64] | 1.81 [1.27, 2.28] | +2 [-2, +6] | -0.08 [-0.32, +0.10] |
| pedestrian / static | pi3_n8/mono_depth_focal | 679 | 55 [45, 65] | 1.80 [1.40, 2.20] | +2 [-2, +7] | -0.08 [-0.27, +0.12] |
| pedestrian / static | pi3_s2/mono_depth_focal | 679 | 53 [42, 62] | 1.87 [1.48, 2.29] | -0 [-4, +4] | -0.01 [-0.19, +0.23] |
| pedestrian / static | pi3_s4/mono_depth_focal | 679 | 55 [45, 64] | 1.80 [1.40, 2.26] | +2 [-1, +6] | -0.08 [-0.26, +0.13] |
| pedestrian / static | pi3_shuf/mono_depth_focal | 679 | 55 [45, 65] | 1.77 [1.39, 2.18] | +2 [-2, +7] | -0.11 [-0.28, +0.12] |
| pedestrian / range 0–20 m | pi3_n1/mono_depth_focal | 542 | 82 [76, 88] | 0.72 [0.63, 0.96] |  |  |
| pedestrian / range 0–20 m | pi3_n2/mono_depth_focal | 542 | 84 [78, 89] | 0.75 [0.66, 0.92] | +1 [-0, +4] | +0.03 [-0.08, +0.09] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth_focal | 542 | 84 [78, 89] | 0.71 [0.63, 0.91] | +1 [-2, +5] | -0.01 [-0.13, +0.05] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth_focal | 542 | 83 [77, 89] | 0.74 [0.64, 0.93] | +1 [-2, +4] | +0.02 [-0.08, +0.10] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth_focal | 542 | 85 [79, 89] | 0.75 [0.61, 0.94] | +2 [-1, +6] | +0.03 [-0.12, +0.11] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth_focal | 542 | 85 [79, 89] | 0.75 [0.61, 0.95] | +2 [-1, +6] | +0.03 [-0.11, +0.12] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth_focal | 542 | 84 [78, 89] | 0.75 [0.64, 0.94] | +1 [-1, +5] | +0.03 [-0.08, +0.10] |
| pedestrian / range 20–50 m | pi3_n1/mono_depth_focal | 1291 | 36 [31, 41] | 2.89 [2.44, 3.29] |  |  |
| pedestrian / range 20–50 m | pi3_n2/mono_depth_focal | 1291 | 39 [33, 44] | 2.67 [2.34, 3.11] | +2 [+0, +5] | -0.22 [-0.35, -0.06] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth_focal | 1291 | 42 [36, 47] | 2.53 [2.20, 2.86] | +5 [+3, +8] | -0.36 [-0.54, -0.19] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth_focal | 1291 | 41 [35, 46] | 2.52 [2.25, 2.81] | +5 [+2, +8] | -0.37 [-0.57, -0.15] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth_focal | 1291 | 39 [34, 44] | 2.54 [2.29, 2.92] | +3 [+0, +7] | -0.35 [-0.53, -0.11] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth_focal | 1291 | 40 [34, 45] | 2.52 [2.27, 3.00] | +4 [+1, +7] | -0.37 [-0.53, -0.12] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth_focal | 1291 | 41 [35, 47] | 2.51 [2.24, 2.81] | +5 [+2, +8] | -0.38 [-0.57, -0.16] |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth_focal | 257 | 59 [35, 83] | 1.50 [0.66, 2.78] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth_focal | 257 | 59 [34, 82] | 1.45 [0.69, 2.78] | -0 [-2, +2] | -0.05 [-0.26, +0.21] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth_focal | 257 | 60 [35, 83] | 1.45 [0.69, 2.68] | +1 [-1, +4] | -0.04 [-0.23, +0.22] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth_focal | 257 | 58 [32, 82] | 1.38 [0.64, 2.86] | -2 [-5, +3] | -0.12 [-0.37, +0.21] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth_focal | 257 | 57 [30, 83] | 1.44 [0.66, 2.68] | -2 [-6, +3] | -0.06 [-0.36, +0.23] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth_focal | 257 | 58 [31, 83] | 1.56 [0.68, 2.72] | -2 [-5, +4] | +0.06 [-0.30, +0.25] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth_focal | 257 | 58 [32, 82] | 1.36 [0.64, 2.84] | -2 [-5, +3] | -0.14 [-0.37, +0.22] |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth_focal | 613 | 56 [48, 65] | 1.63 [1.27, 2.12] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth_focal | 613 | 59 [51, 68] | 1.47 [1.16, 1.94] | +3 [+0, +6] | -0.15 [-0.39, -0.01] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth_focal | 613 | 62 [54, 70] | 1.43 [1.07, 1.83] | +6 [+2, +10] | -0.20 [-0.46, -0.03] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth_focal | 613 | 61 [53, 69] | 1.42 [1.10, 1.84] | +5 [+1, +10] | -0.21 [-0.53, -0.01] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth_focal | 613 | 61 [53, 68] | 1.45 [1.09, 1.87] | +5 [+0, +10] | -0.18 [-0.48, +0.03] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth_focal | 613 | 61 [52, 69] | 1.43 [1.06, 1.83] | +5 [+0, +9] | -0.20 [-0.46, +0.01] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth_focal | 613 | 61 [53, 69] | 1.43 [1.09, 1.81] | +5 [+1, +10] | -0.20 [-0.50, -0.01] |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth_focal | 963 | 44 [37, 49] | 2.46 [2.08, 3.10] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth_focal | 963 | 45 [39, 51] | 2.27 [1.91, 2.77] | +2 [-1, +5] | -0.19 [-0.40, -0.03] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth_focal | 963 | 48 [41, 54] | 2.21 [1.83, 2.54] | +4 [+1, +7] | -0.26 [-0.58, -0.11] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth_focal | 963 | 48 [41, 53] | 2.18 [1.82, 2.59] | +4 [+1, +8] | -0.28 [-0.59, -0.09] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth_focal | 963 | 47 [41, 52] | 2.19 [1.87, 2.57] | +3 [-1, +7] | -0.28 [-0.64, -0.04] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth_focal | 963 | 47 [42, 52] | 2.19 [1.89, 2.62] | +4 [+0, +7] | -0.27 [-0.59, +0.00] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth_focal | 963 | 48 [41, 54] | 2.18 [1.81, 2.61] | +4 [+1, +8] | -0.28 [-0.60, -0.09] |
