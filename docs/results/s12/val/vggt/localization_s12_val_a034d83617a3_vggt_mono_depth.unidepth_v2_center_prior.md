Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_a034d83617a3_vggt_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth.unidepth_v2 | 5207 | 39 [35, 42] | 3.02 [2.70, 3.42] |  |  |
| car / all | vggt_n2/mono_depth.unidepth_v2 | 5207 | 39 [35, 43] | 3.00 [2.69, 3.41] | +0 [-1, +1] | -0.02 [-0.11, +0.09] |
| car / all | vggt_n4/mono_depth.unidepth_v2 | 5207 | 40 [37, 44] | 2.85 [2.53, 3.20] | +2 [+1, +3] | -0.17 [-0.32, -0.05] |
| car / all | vggt_n8/mono_depth.unidepth_v2 | 5207 | 42 [39, 46] | 2.64 [2.34, 2.95] | +4 [+2, +5] | -0.38 [-0.59, -0.23] |
| car / all | vggt_s2/mono_depth.unidepth_v2 | 5207 | 45 [42, 49] | 2.41 [2.12, 2.77] | +7 [+4, +9] | -0.61 [-0.85, -0.39] |
| car / all | vggt_s4/mono_depth.unidepth_v2 | 5207 | 47 [43, 50] | 2.23 [1.98, 2.57] | +8 [+6, +11] | -0.79 [-1.06, -0.55] |
| car / all | vggt_shuf/mono_depth.unidepth_v2 | 5207 | 43 [39, 46] | 2.63 [2.34, 2.93] | +4 [+2, +6] | -0.40 [-0.59, -0.23] |
| car / moving | vggt_n1/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.11 [2.67, 3.61] |  |  |
| car / moving | vggt_n2/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.24 [2.76, 3.76] | -0 [-1, +1] | +0.13 [-0.05, +0.31] |
| car / moving | vggt_n4/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.21 [2.72, 3.60] | +0 [-2, +2] | +0.10 [-0.21, +0.30] |
| car / moving | vggt_n8/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.13 [2.76, 3.74] | +0 [-3, +3] | +0.02 [-0.27, +0.38] |
| car / moving | vggt_s2/mono_depth.unidepth_v2 | 2032 | 39 [35, 44] | 3.15 [2.69, 3.78] | +1 [-2, +4] | +0.04 [-0.32, +0.40] |
| car / moving | vggt_s4/mono_depth.unidepth_v2 | 2032 | 39 [35, 44] | 2.97 [2.55, 3.69] | +1 [-2, +4] | -0.14 [-0.48, +0.32] |
| car / moving | vggt_shuf/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.11 [2.75, 3.71] | +0 [-2, +3] | +0.00 [-0.28, +0.39] |
| car / static | vggt_n1/mono_depth.unidepth_v2 | 3162 | 39 [35, 44] | 2.94 [2.59, 3.45] |  |  |
| car / static | vggt_n2/mono_depth.unidepth_v2 | 3162 | 40 [35, 44] | 2.89 [2.49, 3.36] | +0 [-1, +1] | -0.05 [-0.19, +0.05] |
| car / static | vggt_n4/mono_depth.unidepth_v2 | 3162 | 42 [37, 47] | 2.65 [2.26, 3.10] | +3 [+1, +4] | -0.29 [-0.47, -0.17] |
| car / static | vggt_n8/mono_depth.unidepth_v2 | 3162 | 45 [41, 50] | 2.34 [2.02, 2.76] | +6 [+4, +8] | -0.60 [-0.84, -0.44] |
| car / static | vggt_s2/mono_depth.unidepth_v2 | 3162 | 49 [45, 54] | 2.06 [1.73, 2.44] | +10 [+7, +13] | -0.88 [-1.19, -0.68] |
| car / static | vggt_s4/mono_depth.unidepth_v2 | 3162 | 52 [47, 57] | 1.86 [1.59, 2.19] | +13 [+9, +16] | -1.08 [-1.40, -0.85] |
| car / static | vggt_shuf/mono_depth.unidepth_v2 | 3162 | 46 [41, 50] | 2.33 [1.99, 2.75] | +6 [+5, +8] | -0.60 [-0.83, -0.45] |
| car / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 1133 | 80 [75, 84] | 0.86 [0.77, 0.96] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.85 [0.77, 0.94] | +2 [+1, +4] | -0.01 [-0.07, +0.02] |
| car / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 1133 | 83 [78, 87] | 0.82 [0.74, 0.92] | +3 [+1, +5] | -0.04 [-0.14, +0.02] |
| car / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.81 [0.75, 0.87] | +2 [+0, +4] | -0.05 [-0.15, +0.02] |
| car / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.79 [0.73, 0.86] | +3 [+0, +5] | -0.07 [-0.17, +0.01] |
| car / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.78 [0.70, 0.86] | +2 [-0, +5] | -0.08 [-0.19, +0.00] |
| car / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.81 [0.75, 0.88] | +2 [+0, +4] | -0.05 [-0.15, +0.02] |
| car / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 4074 | 27 [24, 31] | 3.95 [3.59, 4.35] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 4074 | 27 [24, 30] | 3.94 [3.57, 4.33] | -0 [-1, +0] | -0.01 [-0.12, +0.10] |
| car / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 4074 | 29 [26, 32] | 3.70 [3.36, 4.09] | +1 [+0, +3] | -0.26 [-0.40, -0.07] |
| car / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 4074 | 31 [28, 35] | 3.47 [3.09, 3.88] | +4 [+2, +6] | -0.49 [-0.73, -0.27] |
| car / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 4074 | 35 [31, 39] | 3.22 [2.91, 3.69] | +8 [+5, +10] | -0.73 [-0.99, -0.46] |
| car / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 4074 | 37 [33, 41] | 2.95 [2.64, 3.45] | +10 [+7, +13] | -1.00 [-1.29, -0.68] |
| car / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 4074 | 32 [28, 35] | 3.46 [3.10, 3.87] | +4 [+2, +6] | -0.49 [-0.72, -0.26] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 894 | 43 [34, 52] | 2.79 [1.81, 4.23] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 894 | 42 [32, 52] | 2.94 [1.82, 4.19] | -1 [-2, +1] | +0.16 [-0.15, +0.28] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 894 | 43 [33, 54] | 2.87 [1.66, 4.12] | +0 [-1, +2] | +0.09 [-0.31, +0.24] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 894 | 43 [34, 54] | 2.82 [1.64, 4.07] | +1 [-1, +2] | +0.03 [-0.38, +0.14] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 894 | 44 [35, 54] | 2.75 [1.62, 4.03] | +1 [-0, +3] | -0.04 [-0.44, +0.13] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 894 | 43 [34, 53] | 2.80 [1.63, 4.13] | +1 [-1, +2] | +0.01 [-0.39, +0.18] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 894 | 44 [34, 54] | 2.81 [1.65, 4.06] | +1 [-1, +2] | +0.02 [-0.38, +0.14] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 1209 | 41 [36, 45] | 2.83 [2.39, 3.30] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 1209 | 41 [36, 46] | 2.78 [2.34, 3.32] | +0 [-1, +2] | -0.04 [-0.17, +0.18] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 1209 | 43 [38, 48] | 2.60 [2.09, 3.24] | +3 [+0, +5] | -0.23 [-0.46, +0.13] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 1209 | 42 [37, 47] | 2.51 [2.15, 3.00] | +1 [-2, +4] | -0.32 [-0.53, +0.02] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 1209 | 46 [40, 51] | 2.35 [1.97, 2.96] | +5 [+2, +9] | -0.48 [-0.74, -0.05] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 1209 | 47 [41, 51] | 2.22 [1.90, 2.73] | +6 [+3, +9] | -0.60 [-0.82, -0.27] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 1209 | 42 [37, 47] | 2.48 [2.16, 3.03] | +2 [-1, +4] | -0.34 [-0.54, +0.01] |
| car / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 3104 | 37 [33, 41] | 3.17 [2.77, 3.61] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 3104 | 37 [33, 41] | 3.16 [2.75, 3.58] | +0 [-1, +1] | -0.01 [-0.15, +0.08] |
| car / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 3104 | 39 [35, 42] | 2.91 [2.56, 3.30] | +2 [+0, +3] | -0.27 [-0.43, -0.09] |
| car / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 3104 | 42 [38, 46] | 2.64 [2.31, 3.00] | +6 [+3, +8] | -0.53 [-0.77, -0.32] |
| car / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 3104 | 45 [41, 50] | 2.36 [2.02, 2.77] | +9 [+5, +12] | -0.82 [-1.12, -0.53] |
| car / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 3104 | 48 [43, 52] | 2.13 [1.82, 2.53] | +11 [+8, +15] | -1.05 [-1.37, -0.73] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 3104 | 42 [38, 46] | 2.63 [2.30, 3.01] | +6 [+3, +8] | -0.54 [-0.76, -0.32] |
| pedestrian / all | vggt_n1/mono_depth.unidepth_v2 | 1833 | 41 [36, 46] | 2.65 [2.31, 2.99] |  |  |
| pedestrian / all | vggt_n2/mono_depth.unidepth_v2 | 1833 | 43 [38, 47] | 2.50 [2.24, 2.83] | +2 [+0, +3] | -0.15 [-0.24, -0.02] |
| pedestrian / all | vggt_n4/mono_depth.unidepth_v2 | 1833 | 46 [41, 50] | 2.29 [2.02, 2.75] | +4 [+2, +7] | -0.36 [-0.46, -0.18] |
| pedestrian / all | vggt_n8/mono_depth.unidepth_v2 | 1833 | 47 [42, 52] | 2.23 [1.91, 2.63] | +6 [+3, +9] | -0.42 [-0.62, -0.22] |
| pedestrian / all | vggt_s2/mono_depth.unidepth_v2 | 1833 | 47 [41, 52] | 2.20 [1.92, 2.66] | +6 [+2, +9] | -0.45 [-0.62, -0.22] |
| pedestrian / all | vggt_s4/mono_depth.unidepth_v2 | 1833 | 47 [41, 52] | 2.21 [1.91, 2.72] | +6 [+3, +9] | -0.44 [-0.62, -0.14] |
| pedestrian / all | vggt_shuf/mono_depth.unidepth_v2 | 1833 | 47 [42, 52] | 2.23 [1.93, 2.63] | +6 [+3, +9] | -0.42 [-0.61, -0.22] |
| pedestrian / moving | vggt_n1/mono_depth.unidepth_v2 | 1153 | 36 [31, 41] | 3.13 [2.73, 3.73] |  |  |
| pedestrian / moving | vggt_n2/mono_depth.unidepth_v2 | 1153 | 38 [32, 43] | 2.99 [2.55, 3.63] | +2 [+0, +4] | -0.14 [-0.31, +0.15] |
| pedestrian / moving | vggt_n4/mono_depth.unidepth_v2 | 1153 | 40 [34, 46] | 2.87 [2.29, 3.50] | +4 [+2, +7] | -0.26 [-0.50, +0.02] |
| pedestrian / moving | vggt_n8/mono_depth.unidepth_v2 | 1153 | 41 [35, 47] | 2.79 [2.30, 3.50] | +5 [+2, +8] | -0.35 [-0.59, -0.01] |
| pedestrian / moving | vggt_s2/mono_depth.unidepth_v2 | 1153 | 40 [34, 46] | 2.82 [2.20, 3.64] | +5 [+2, +8] | -0.31 [-0.64, +0.10] |
| pedestrian / moving | vggt_s4/mono_depth.unidepth_v2 | 1153 | 41 [35, 47] | 2.85 [2.26, 3.48] | +5 [+2, +9] | -0.28 [-0.62, +0.03] |
| pedestrian / moving | vggt_shuf/mono_depth.unidepth_v2 | 1153 | 40 [34, 46] | 2.85 [2.29, 3.54] | +5 [+2, +8] | -0.28 [-0.60, -0.00] |
| pedestrian / static | vggt_n1/mono_depth.unidepth_v2 | 679 | 51 [44, 58] | 1.93 [1.49, 2.38] |  |  |
| pedestrian / static | vggt_n2/mono_depth.unidepth_v2 | 679 | 52 [45, 59] | 1.92 [1.47, 2.24] | +1 [-1, +3] | -0.02 [-0.19, +0.11] |
| pedestrian / static | vggt_n4/mono_depth.unidepth_v2 | 679 | 55 [49, 61] | 1.75 [1.46, 2.03] | +4 [+1, +8] | -0.18 [-0.45, +0.07] |
| pedestrian / static | vggt_n8/mono_depth.unidepth_v2 | 679 | 58 [53, 64] | 1.62 [1.39, 1.87] | +8 [+2, +12] | -0.31 [-0.64, +0.04] |
| pedestrian / static | vggt_s2/mono_depth.unidepth_v2 | 679 | 58 [51, 64] | 1.63 [1.36, 1.94] | +7 [+1, +13] | -0.30 [-0.65, +0.04] |
| pedestrian / static | vggt_s4/mono_depth.unidepth_v2 | 679 | 58 [51, 63] | 1.61 [1.30, 1.93] | +7 [+1, +13] | -0.33 [-0.73, +0.08] |
| pedestrian / static | vggt_shuf/mono_depth.unidepth_v2 | 679 | 59 [53, 64] | 1.64 [1.37, 1.87] | +8 [+3, +13] | -0.30 [-0.63, +0.05] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 542 | 54 [42, 64] | 1.78 [1.37, 2.43] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 542 | 58 [46, 67] | 1.58 [1.28, 2.16] | +4 [+1, +6] | -0.20 [-0.40, -0.04] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 542 | 63 [54, 71] | 1.38 [1.18, 1.77] | +10 [+5, +15] | -0.40 [-0.73, -0.16] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 542 | 66 [57, 73] | 1.32 [1.11, 1.70] | +12 [+6, +19] | -0.46 [-0.86, -0.19] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 542 | 62 [53, 70] | 1.40 [1.12, 1.91] | +8 [+2, +15] | -0.38 [-0.71, -0.09] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 542 | 62 [52, 70] | 1.51 [1.13, 1.93] | +8 [+2, +15] | -0.27 [-0.63, -0.02] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 542 | 66 [56, 72] | 1.32 [1.11, 1.68] | +12 [+5, +18] | -0.46 [-0.87, -0.19] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 1291 | 36 [31, 40] | 3.11 [2.69, 3.52] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 1291 | 37 [32, 41] | 3.03 [2.58, 3.50] | +1 [-1, +3] | -0.08 [-0.20, +0.16] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 1291 | 38 [33, 43] | 2.87 [2.47, 3.35] | +2 [+0, +4] | -0.23 [-0.36, +0.00] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 1291 | 39 [35, 44] | 2.83 [2.49, 3.26] | +4 [+1, +6] | -0.27 [-0.45, -0.04] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 1291 | 40 [35, 45] | 2.73 [2.31, 3.21] | +4 [+1, +7] | -0.38 [-0.61, -0.10] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 1291 | 41 [36, 45] | 2.72 [2.40, 3.11] | +5 [+1, +9] | -0.39 [-0.69, -0.02] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 1291 | 39 [34, 44] | 2.85 [2.47, 3.29] | +3 [+1, +6] | -0.25 [-0.44, -0.03] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 257 | 43 [31, 55] | 2.57 [1.52, 4.07] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 257 | 48 [37, 60] | 2.20 [1.42, 4.08] | +5 [+2, +10] | -0.37 [-0.88, +0.13] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 257 | 51 [39, 62] | 1.93 [1.31, 4.04] | +8 [+3, +13] | -0.64 [-1.06, +0.07] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 257 | 53 [39, 64] | 1.70 [1.28, 4.00] | +10 [+4, +16] | -0.87 [-1.46, +0.08] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 257 | 51 [38, 63] | 1.92 [1.25, 3.95] | +8 [+3, +11] | -0.65 [-0.97, +0.08] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 257 | 48 [35, 61] | 2.21 [1.25, 4.23] | +5 [+1, +10] | -0.36 [-0.90, +0.41] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 257 | 52 [39, 63] | 1.70 [1.30, 3.98] | +9 [+3, +15] | -0.87 [-1.46, +0.08] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 613 | 47 [36, 56] | 2.25 [1.64, 3.06] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 613 | 47 [37, 56] | 2.18 [1.61, 3.13] | +1 [-1, +3] | -0.08 [-0.25, +0.12] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 613 | 49 [39, 58] | 2.03 [1.58, 2.87] | +3 [-1, +7] | -0.22 [-0.44, +0.07] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 613 | 51 [40, 60] | 1.97 [1.51, 2.73] | +4 [+1, +9] | -0.29 [-0.52, -0.00] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 613 | 52 [41, 61] | 1.91 [1.51, 2.79] | +5 [+1, +9] | -0.34 [-0.57, -0.01] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 613 | 53 [42, 63] | 1.80 [1.40, 2.62] | +6 [+1, +11] | -0.46 [-0.70, -0.06] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 613 | 51 [40, 60] | 1.96 [1.49, 2.74] | +4 [+0, +8] | -0.30 [-0.51, -0.00] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 963 | 37 [32, 43] | 2.91 [2.43, 3.34] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 963 | 38 [33, 44] | 2.74 [2.37, 3.34] | +1 [-1, +3] | -0.17 [-0.28, +0.04] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 963 | 42 [36, 47] | 2.56 [2.13, 3.03] | +5 [+2, +7] | -0.35 [-0.54, -0.15] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 963 | 43 [38, 48] | 2.56 [2.07, 2.97] | +6 [+2, +10] | -0.35 [-0.63, -0.13] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 963 | 43 [37, 48] | 2.42 [2.10, 2.98] | +5 [+1, +10] | -0.49 [-0.75, -0.14] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 963 | 43 [38, 48] | 2.49 [2.14, 2.96] | +6 [+1, +10] | -0.42 [-0.79, -0.04] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 963 | 43 [38, 48] | 2.58 [2.06, 2.95] | +6 [+2, +10] | -0.33 [-0.63, -0.13] |
