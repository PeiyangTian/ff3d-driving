Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_e5b8b9bceec0_pi3_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

2745 scored objects from 50 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus pi3_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | pi3_n1/mono_depth.unidepth_v2 | 1658 | 60 [56, 65] | 1.45 [1.30, 1.67] |  |  |
| car / all | pi3_n2/mono_depth.unidepth_v2 | 1658 | 63 [59, 67] | 1.40 [1.23, 1.57] | +2 [+1, +4] | -0.05 [-0.13, +0.01] |
| car / all | pi3_n4/mono_depth.unidepth_v2 | 1658 | 65 [61, 69] | 1.34 [1.14, 1.46] | +5 [+1, +8] | -0.12 [-0.30, -0.00] |
| car / all | pi3_n8/mono_depth.unidepth_v2 | 1658 | 65 [61, 68] | 1.34 [1.17, 1.48] | +4 [+0, +8] | -0.12 [-0.31, +0.02] |
| car / all | pi3_s2/mono_depth.unidepth_v2 | 1658 | 65 [61, 69] | 1.36 [1.20, 1.50] | +5 [+0, +9] | -0.09 [-0.29, +0.05] |
| car / all | pi3_s4/mono_depth.unidepth_v2 | 1658 | 65 [62, 69] | 1.37 [1.18, 1.50] | +5 [+1, +9] | -0.08 [-0.29, +0.06] |
| car / all | pi3_shuf/mono_depth.unidepth_v2 | 1658 | 64 [61, 68] | 1.33 [1.17, 1.49] | +4 [+0, +8] | -0.12 [-0.30, +0.02] |
| car / moving | pi3_n1/mono_depth.unidepth_v2 | 674 | 64 [59, 70] | 1.32 [1.11, 1.54] |  |  |
| car / moving | pi3_n2/mono_depth.unidepth_v2 | 674 | 66 [61, 71] | 1.27 [1.04, 1.53] | +1 [+0, +3] | -0.05 [-0.13, +0.04] |
| car / moving | pi3_n4/mono_depth.unidepth_v2 | 674 | 65 [60, 70] | 1.34 [1.11, 1.54] | +0 [-2, +3] | +0.02 [-0.10, +0.13] |
| car / moving | pi3_n8/mono_depth.unidepth_v2 | 674 | 61 [57, 66] | 1.36 [1.17, 1.60] | -3 [-6, +0] | +0.04 [-0.12, +0.21] |
| car / moving | pi3_s2/mono_depth.unidepth_v2 | 674 | 62 [57, 67] | 1.39 [1.24, 1.61] | -2 [-6, +2] | +0.07 [-0.08, +0.26] |
| car / moving | pi3_s4/mono_depth.unidepth_v2 | 674 | 63 [58, 68] | 1.42 [1.17, 1.64] | -1 [-6, +4] | +0.10 [-0.10, +0.29] |
| car / moving | pi3_shuf/mono_depth.unidepth_v2 | 674 | 61 [57, 66] | 1.35 [1.18, 1.62] | -3 [-6, +0] | +0.04 [-0.12, +0.22] |
| car / static | pi3_n1/mono_depth.unidepth_v2 | 979 | 58 [52, 65] | 1.59 [1.31, 1.91] |  |  |
| car / static | pi3_n2/mono_depth.unidepth_v2 | 979 | 61 [55, 67] | 1.48 [1.24, 1.71] | +3 [+1, +5] | -0.10 [-0.26, +0.01] |
| car / static | pi3_n4/mono_depth.unidepth_v2 | 979 | 66 [60, 71] | 1.32 [1.06, 1.50] | +8 [+3, +12] | -0.26 [-0.52, -0.02] |
| car / static | pi3_n8/mono_depth.unidepth_v2 | 979 | 67 [62, 73] | 1.32 [1.02, 1.51] | +9 [+3, +14] | -0.26 [-0.56, -0.00] |
| car / static | pi3_s2/mono_depth.unidepth_v2 | 979 | 67 [62, 73] | 1.34 [1.10, 1.50] | +10 [+4, +15] | -0.24 [-0.52, +0.00] |
| car / static | pi3_s4/mono_depth.unidepth_v2 | 979 | 67 [62, 73] | 1.35 [1.08, 1.50] | +10 [+5, +15] | -0.23 [-0.53, +0.01] |
| car / static | pi3_shuf/mono_depth.unidepth_v2 | 979 | 67 [62, 72] | 1.32 [1.01, 1.52] | +9 [+3, +14] | -0.26 [-0.55, -0.00] |
| car / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 313 | 89 [79, 99] | 0.75 [0.65, 0.95] |  |  |
| car / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 313 | 88 [79, 99] | 0.74 [0.62, 0.96] | -0 [-1, +0] | -0.01 [-0.05, +0.03] |
| car / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 313 | 88 [78, 98] | 0.70 [0.56, 0.94] | -1 [-2, +0] | -0.05 [-0.12, +0.05] |
| car / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 313 | 88 [78, 98] | 0.72 [0.60, 0.98] | -1 [-3, -0] | -0.03 [-0.10, +0.07] |
| car / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 313 | 88 [78, 98] | 0.73 [0.61, 0.96] | -1 [-2, +0] | -0.02 [-0.09, +0.09] |
| car / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 313 | 88 [79, 98] | 0.73 [0.60, 0.96] | -1 [-2, +0] | -0.02 [-0.10, +0.06] |
| car / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 313 | 88 [78, 98] | 0.72 [0.60, 0.98] | -1 [-3, -0] | -0.03 [-0.10, +0.07] |
| car / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 1345 | 54 [49, 58] | 1.82 [1.59, 2.02] |  |  |
| car / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 1345 | 57 [53, 61] | 1.69 [1.53, 1.84] | +3 [+1, +5] | -0.13 [-0.24, -0.02] |
| car / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 1345 | 60 [56, 64] | 1.57 [1.40, 1.72] | +6 [+2, +10] | -0.25 [-0.43, -0.06] |
| car / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 1345 | 59 [56, 63] | 1.59 [1.41, 1.75] | +6 [+1, +10] | -0.23 [-0.45, +0.01] |
| car / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 1345 | 60 [56, 64] | 1.60 [1.43, 1.74] | +6 [+0, +11] | -0.22 [-0.43, +0.03] |
| car / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 1345 | 60 [57, 64] | 1.61 [1.45, 1.77] | +6 [+2, +11] | -0.21 [-0.43, +0.04] |
| car / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 1345 | 59 [55, 62] | 1.60 [1.42, 1.76] | +5 [+1, +10] | -0.22 [-0.45, +0.01] |
| car / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 305 | 60 [46, 71] | 1.46 [0.89, 2.32] |  |  |
| car / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 305 | 60 [46, 71] | 1.48 [0.92, 2.32] | -0 [-2, +2] | +0.03 [-0.15, +0.16] |
| car / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 305 | 59 [46, 70] | 1.52 [0.94, 2.27] | -1 [-3, +2] | +0.07 [-0.14, +0.18] |
| car / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 305 | 59 [44, 71] | 1.50 [0.96, 2.30] | -1 [-3, +0] | +0.04 [-0.10, +0.20] |
| car / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 305 | 63 [49, 75] | 1.40 [0.97, 2.07] | +3 [+1, +7] | -0.05 [-0.32, +0.14] |
| car / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 305 | 62 [47, 74] | 1.40 [0.97, 2.18] | +2 [-1, +4] | -0.06 [-0.31, +0.16] |
| car / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 305 | 59 [44, 71] | 1.49 [0.97, 2.31] | -1 [-3, +0] | +0.03 [-0.10, +0.21] |
| car / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 435 | 67 [60, 74] | 1.17 [0.89, 1.54] |  |  |
| car / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 435 | 69 [62, 77] | 1.14 [0.86, 1.46] | +2 [+0, +5] | -0.03 [-0.10, +0.08] |
| car / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 435 | 71 [64, 80] | 1.13 [0.83, 1.44] | +5 [+1, +9] | -0.03 [-0.18, +0.08] |
| car / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 435 | 72 [66, 79] | 1.07 [0.86, 1.41] | +5 [+1, +10] | -0.09 [-0.23, +0.08] |
| car / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 435 | 71 [65, 77] | 1.15 [0.93, 1.39] | +4 [-1, +9] | -0.02 [-0.24, +0.11] |
| car / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 435 | 70 [65, 76] | 1.14 [0.85, 1.47] | +3 [-1, +8] | -0.02 [-0.26, +0.19] |
| car / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 435 | 71 [65, 78] | 1.06 [0.86, 1.43] | +4 [+0, +9] | -0.10 [-0.23, +0.08] |
| car / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 918 | 57 [51, 63] | 1.61 [1.33, 1.93] |  |  |
| car / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 918 | 61 [56, 65] | 1.50 [1.29, 1.73] | +3 [+1, +6] | -0.11 [-0.28, +0.02] |
| car / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 918 | 64 [59, 68] | 1.32 [1.16, 1.50] | +7 [+2, +12] | -0.29 [-0.60, -0.03] |
| car / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 918 | 63 [59, 68] | 1.35 [1.19, 1.58] | +6 [-1, +13] | -0.26 [-0.58, +0.02] |
| car / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 918 | 63 [58, 69] | 1.44 [1.26, 1.61] | +6 [-1, +14] | -0.17 [-0.52, +0.11] |
| car / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 918 | 64 [60, 69] | 1.42 [1.25, 1.61] | +7 [+0, +15] | -0.19 [-0.55, +0.12] |
| car / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 918 | 63 [59, 68] | 1.34 [1.18, 1.61] | +6 [-1, +12] | -0.28 [-0.58, +0.04] |
| pedestrian / all | pi3_n1/mono_depth.unidepth_v2 | 1087 | 58 [50, 66] | 1.58 [1.18, 2.00] |  |  |
| pedestrian / all | pi3_n2/mono_depth.unidepth_v2 | 1087 | 61 [54, 68] | 1.47 [1.13, 1.85] | +3 [+1, +6] | -0.11 [-0.27, +0.07] |
| pedestrian / all | pi3_n4/mono_depth.unidepth_v2 | 1087 | 61 [54, 69] | 1.30 [1.05, 1.71] | +3 [-0, +7] | -0.28 [-0.45, -0.08] |
| pedestrian / all | pi3_n8/mono_depth.unidepth_v2 | 1087 | 63 [55, 70] | 1.36 [1.10, 1.73] | +5 [+2, +9] | -0.22 [-0.40, -0.03] |
| pedestrian / all | pi3_s2/mono_depth.unidepth_v2 | 1087 | 60 [53, 66] | 1.46 [1.22, 1.81] | +2 [-1, +6] | -0.12 [-0.32, +0.08] |
| pedestrian / all | pi3_s4/mono_depth.unidepth_v2 | 1087 | 62 [55, 68] | 1.39 [1.19, 1.69] | +4 [-1, +9] | -0.19 [-0.42, +0.04] |
| pedestrian / all | pi3_shuf/mono_depth.unidepth_v2 | 1087 | 63 [55, 70] | 1.36 [1.10, 1.70] | +5 [+2, +9] | -0.22 [-0.40, -0.03] |
| pedestrian / moving | pi3_n1/mono_depth.unidepth_v2 | 638 | 51 [45, 58] | 1.92 [1.46, 2.39] |  |  |
| pedestrian / moving | pi3_n2/mono_depth.unidepth_v2 | 638 | 56 [50, 62] | 1.62 [1.28, 1.99] | +5 [+2, +8] | -0.30 [-0.50, -0.06] |
| pedestrian / moving | pi3_n4/mono_depth.unidepth_v2 | 638 | 56 [49, 63] | 1.50 [1.22, 2.04] | +5 [+1, +9] | -0.42 [-0.59, -0.08] |
| pedestrian / moving | pi3_n8/mono_depth.unidepth_v2 | 638 | 58 [51, 64] | 1.60 [1.30, 1.94] | +6 [+2, +10] | -0.32 [-0.59, -0.09] |
| pedestrian / moving | pi3_s2/mono_depth.unidepth_v2 | 638 | 54 [49, 59] | 1.71 [1.40, 2.06] | +3 [-2, +8] | -0.21 [-0.54, +0.10] |
| pedestrian / moving | pi3_s4/mono_depth.unidepth_v2 | 638 | 57 [50, 62] | 1.65 [1.38, 2.03] | +5 [-1, +11] | -0.27 [-0.61, +0.09] |
| pedestrian / moving | pi3_shuf/mono_depth.unidepth_v2 | 638 | 57 [51, 64] | 1.59 [1.29, 1.98] | +6 [+2, +10] | -0.33 [-0.61, -0.08] |
| pedestrian / static | pi3_n1/mono_depth.unidepth_v2 | 448 | 67 [54, 77] | 1.12 [0.79, 1.74] |  |  |
| pedestrian / static | pi3_n2/mono_depth.unidepth_v2 | 448 | 69 [57, 77] | 1.26 [0.92, 1.75] | +1 [-2, +5] | +0.14 [-0.04, +0.29] |
| pedestrian / static | pi3_n4/mono_depth.unidepth_v2 | 448 | 69 [57, 78] | 1.03 [0.81, 1.50] | +1 [-5, +9] | -0.08 [-0.48, +0.11] |
| pedestrian / static | pi3_n8/mono_depth.unidepth_v2 | 448 | 71 [61, 78] | 1.04 [0.85, 1.48] | +3 [-2, +11] | -0.08 [-0.43, +0.14] |
| pedestrian / static | pi3_s2/mono_depth.unidepth_v2 | 448 | 68 [56, 76] | 1.27 [1.05, 1.68] | +1 [-4, +7] | +0.15 [-0.22, +0.33] |
| pedestrian / static | pi3_s4/mono_depth.unidepth_v2 | 448 | 69 [60, 76] | 1.19 [0.97, 1.49] | +2 [-4, +11] | +0.07 [-0.37, +0.24] |
| pedestrian / static | pi3_shuf/mono_depth.unidepth_v2 | 448 | 71 [61, 78] | 1.06 [0.84, 1.47] | +4 [-2, +12] | -0.06 [-0.44, +0.13] |
| pedestrian / range 0–20 m | pi3_n1/mono_depth.unidepth_v2 | 287 | 86 [78, 91] | 0.60 [0.52, 0.91] |  |  |
| pedestrian / range 0–20 m | pi3_n2/mono_depth.unidepth_v2 | 287 | 88 [80, 92] | 0.60 [0.53, 0.88] | +2 [-1, +5] | -0.00 [-0.09, +0.07] |
| pedestrian / range 0–20 m | pi3_n4/mono_depth.unidepth_v2 | 287 | 85 [76, 91] | 0.60 [0.49, 0.83] | -1 [-5, +4] | -0.00 [-0.14, +0.05] |
| pedestrian / range 0–20 m | pi3_n8/mono_depth.unidepth_v2 | 287 | 90 [82, 93] | 0.63 [0.54, 0.90] | +3 [-0, +9] | +0.02 [-0.12, +0.10] |
| pedestrian / range 0–20 m | pi3_s2/mono_depth.unidepth_v2 | 287 | 88 [80, 93] | 0.68 [0.57, 0.95] | +2 [-3, +8] | +0.08 [-0.09, +0.18] |
| pedestrian / range 0–20 m | pi3_s4/mono_depth.unidepth_v2 | 287 | 88 [80, 92] | 0.73 [0.57, 0.94] | +2 [-3, +7] | +0.13 [-0.06, +0.22] |
| pedestrian / range 0–20 m | pi3_shuf/mono_depth.unidepth_v2 | 287 | 90 [82, 93] | 0.62 [0.55, 0.89] | +3 [-0, +9] | +0.02 [-0.12, +0.10] |
| pedestrian / range 20–50 m | pi3_n1/mono_depth.unidepth_v2 | 800 | 48 [42, 53] | 2.10 [1.82, 2.52] |  |  |
| pedestrian / range 20–50 m | pi3_n2/mono_depth.unidepth_v2 | 800 | 52 [47, 57] | 1.93 [1.72, 2.20] | +4 [+1, +7] | -0.17 [-0.47, +0.01] |
| pedestrian / range 20–50 m | pi3_n4/mono_depth.unidepth_v2 | 800 | 53 [47, 59] | 1.81 [1.47, 2.15] | +5 [-0, +10] | -0.29 [-0.65, +0.00] |
| pedestrian / range 20–50 m | pi3_n8/mono_depth.unidepth_v2 | 800 | 54 [48, 59] | 1.82 [1.53, 2.16] | +6 [+1, +10] | -0.28 [-0.61, -0.07] |
| pedestrian / range 20–50 m | pi3_s2/mono_depth.unidepth_v2 | 800 | 50 [45, 54] | 2.01 [1.84, 2.24] | +2 [-2, +6] | -0.09 [-0.47, +0.14] |
| pedestrian / range 20–50 m | pi3_s4/mono_depth.unidepth_v2 | 800 | 53 [47, 58] | 1.84 [1.65, 2.23] | +5 [-1, +11] | -0.27 [-0.69, +0.09] |
| pedestrian / range 20–50 m | pi3_shuf/mono_depth.unidepth_v2 | 800 | 53 [47, 59] | 1.80 [1.53, 2.13] | +6 [+1, +10] | -0.30 [-0.64, -0.07] |
| pedestrian / ego under 0.5 m/s | pi3_n1/mono_depth.unidepth_v2 | 124 | 56 [33, 76] | 1.54 [0.68, 2.94] |  |  |
| pedestrian / ego under 0.5 m/s | pi3_n2/mono_depth.unidepth_v2 | 124 | 57 [36, 76] | 1.58 [0.63, 3.02] | +1 [-3, +5] | +0.04 [-0.45, +0.26] |
| pedestrian / ego under 0.5 m/s | pi3_n4/mono_depth.unidepth_v2 | 124 | 58 [32, 78] | 1.33 [0.53, 2.54] | +2 [-6, +8] | -0.20 [-0.59, +0.18] |
| pedestrian / ego under 0.5 m/s | pi3_n8/mono_depth.unidepth_v2 | 124 | 60 [36, 81] | 1.32 [0.54, 2.99] | +3 [-3, +12] | -0.22 [-0.78, +0.24] |
| pedestrian / ego under 0.5 m/s | pi3_s2/mono_depth.unidepth_v2 | 124 | 60 [35, 82] | 1.22 [0.42, 3.08] | +3 [-5, +14] | -0.32 [-0.86, +0.54] |
| pedestrian / ego under 0.5 m/s | pi3_s4/mono_depth.unidepth_v2 | 124 | 58 [35, 82] | 1.36 [0.39, 3.13] | +2 [-5, +14] | -0.17 [-0.57, +0.53] |
| pedestrian / ego under 0.5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 124 | 60 [36, 81] | 1.35 [0.55, 3.00] | +3 [-3, +12] | -0.19 [-0.78, +0.26] |
| pedestrian / ego 0.5–5 m/s | pi3_n1/mono_depth.unidepth_v2 | 298 | 64 [50, 76] | 1.33 [0.84, 2.02] |  |  |
| pedestrian / ego 0.5–5 m/s | pi3_n2/mono_depth.unidepth_v2 | 298 | 68 [54, 79] | 1.15 [0.88, 1.74] | +4 [+0, +8] | -0.18 [-0.39, +0.07] |
| pedestrian / ego 0.5–5 m/s | pi3_n4/mono_depth.unidepth_v2 | 298 | 68 [55, 79] | 1.05 [0.79, 1.46] | +4 [-2, +11] | -0.28 [-0.70, +0.00] |
| pedestrian / ego 0.5–5 m/s | pi3_n8/mono_depth.unidepth_v2 | 298 | 70 [57, 81] | 1.01 [0.68, 1.60] | +6 [+2, +13] | -0.32 [-0.71, -0.02] |
| pedestrian / ego 0.5–5 m/s | pi3_s2/mono_depth.unidepth_v2 | 298 | 67 [53, 79] | 1.10 [0.81, 1.79] | +3 [-2, +9] | -0.23 [-0.54, +0.05] |
| pedestrian / ego 0.5–5 m/s | pi3_s4/mono_depth.unidepth_v2 | 298 | 68 [52, 80] | 1.11 [0.89, 1.82] | +4 [-4, +13] | -0.21 [-0.55, +0.12] |
| pedestrian / ego 0.5–5 m/s | pi3_shuf/mono_depth.unidepth_v2 | 298 | 70 [57, 81] | 1.03 [0.70, 1.61] | +6 [+1, +13] | -0.30 [-0.70, -0.01] |
| pedestrian / ego 5 m/s and more | pi3_n1/mono_depth.unidepth_v2 | 665 | 55 [48, 62] | 1.70 [1.38, 2.06] |  |  |
| pedestrian / ego 5 m/s and more | pi3_n2/mono_depth.unidepth_v2 | 665 | 59 [53, 64] | 1.62 [1.30, 1.89] | +4 [+1, +7] | -0.08 [-0.31, +0.14] |
| pedestrian / ego 5 m/s and more | pi3_n4/mono_depth.unidepth_v2 | 665 | 59 [52, 66] | 1.47 [1.23, 1.88] | +3 [-1, +9] | -0.23 [-0.48, -0.00] |
| pedestrian / ego 5 m/s and more | pi3_n8/mono_depth.unidepth_v2 | 665 | 60 [54, 66] | 1.52 [1.31, 1.82] | +5 [+1, +9] | -0.18 [-0.39, +0.02] |
| pedestrian / ego 5 m/s and more | pi3_s2/mono_depth.unidepth_v2 | 665 | 57 [51, 62] | 1.68 [1.49, 1.92] | +2 [-3, +6] | -0.02 [-0.30, +0.23] |
| pedestrian / ego 5 m/s and more | pi3_s4/mono_depth.unidepth_v2 | 665 | 60 [55, 64] | 1.54 [1.39, 1.70] | +5 [-1, +11] | -0.17 [-0.48, +0.15] |
| pedestrian / ego 5 m/s and more | pi3_shuf/mono_depth.unidepth_v2 | 665 | 60 [54, 66] | 1.52 [1.30, 1.80] | +5 [+1, +9] | -0.18 [-0.41, +0.02] |
