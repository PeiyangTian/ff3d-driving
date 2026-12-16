# Localization, masks = oracle_gt, 47 clips from 5 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 175 | 93% | 0% | 11% | 59% | 78% | 1.83 | -1.62 | 0.39 |
| lidar_oracle/native / pedestrian | 118 | 96% | 70% | 76% | 84% | 91% | 0.14 | -0.07 | 0.07 |
| vggt/lidar / car | 175 | 100% | 2% | 15% | 34% | 60% | 2.96 | -2.58 | 0.26 |
| vggt/lidar / pedestrian | 118 | 100% | 21% | 36% | 57% | 73% | 1.43 | +0.25 | 0.06 |
| mast3r/lidar / car | 175 | 100% | 2% | 14% | 37% | 62% | 2.75 | -1.89 | 0.27 |
| mast3r/lidar / pedestrian | 118 | 100% | 13% | 25% | 46% | 58% | 2.90 | +0.75 | 0.07 |
| cut3r/lidar / car | 175 | 100% | 2% | 10% | 25% | 55% | 3.47 | -3.33 | 0.24 |
| cut3r/lidar / pedestrian | 118 | 100% | 28% | 42% | 58% | 76% | 1.63 | +0.20 | 0.05 |
| monst3r/lidar / car | 175 | 100% | 2% | 15% | 41% | 71% | 2.65 | -1.95 | 0.28 |
| monst3r/lidar / pedestrian | 118 | 100% | 14% | 30% | 54% | 75% | 1.85 | +0.95 | 0.06 |
| vggt/ego_or_ground / car | 175 | 100% | 4% | 9% | 25% | 53% | 3.63 | -3.11 | 0.25 |
| vggt/ego_or_ground / pedestrian | 118 | 100% | 11% | 27% | 50% | 68% | 2.02 | -0.56 | 0.06 |
| mast3r/ego_or_ground / car | 175 | 100% | 6% | 21% | 38% | 62% | 2.95 | -1.45 | 0.27 |
| mast3r/ego_or_ground / pedestrian | 118 | 100% | 8% | 17% | 37% | 59% | 2.71 | +1.28 | 0.07 |
| cut3r/ego_or_ground / car | 175 | 100% | 2% | 10% | 22% | 48% | 4.20 | -4.12 | 0.22 |
| cut3r/ego_or_ground / pedestrian | 118 | 100% | 22% | 39% | 57% | 75% | 1.49 | -0.45 | 0.05 |
| monst3r/ego_or_ground / car | 175 | 100% | 2% | 9% | 30% | 59% | 3.14 | -2.53 | 0.27 |
| monst3r/ego_or_ground / pedestrian | 118 | 100% | 19% | 29% | 47% | 71% | 2.11 | +0.52 | 0.06 |
| vggt/mono_depth_focal / car | 175 | 100% | 5% | 11% | 27% | 50% | 4.03 | -3.59 | 0.25 |
| vggt/mono_depth_focal / pedestrian | 118 | 100% | 11% | 24% | 47% | 66% | 2.08 | +0.39 | 0.06 |
| mast3r/mono_depth_focal / car | 175 | 100% | 5% | 11% | 30% | 50% | 3.85 | -2.71 | 0.26 |
| mast3r/mono_depth_focal / pedestrian | 118 | 100% | 6% | 15% | 28% | 49% | 4.14 | +0.58 | 0.05 |
| cut3r/mono_depth_focal / car | 175 | 100% | 5% | 14% | 26% | 52% | 3.64 | -3.30 | 0.22 |
| cut3r/mono_depth_focal / pedestrian | 118 | 100% | 10% | 31% | 46% | 60% | 2.78 | +0.49 | 0.06 |
| monst3r/mono_depth_focal / car | 175 | 100% | 2% | 8% | 30% | 61% | 3.02 | -2.58 | 0.27 |
| monst3r/mono_depth_focal / pedestrian | 118 | 100% | 4% | 15% | 37% | 65% | 2.67 | +1.14 | 0.06 |
| vggt/ground_plane / car | 175 | 100% | 1% | 2% | 9% | 33% | 5.73 | -5.56 | 0.23 |
| vggt/ground_plane / pedestrian | 118 | 100% | 9% | 26% | 36% | 69% | 2.70 | -1.38 | 0.06 |
| mast3r/ground_plane / car | 175 | 100% | 3% | 13% | 24% | 51% | 3.84 | -2.83 | 0.25 |
| mast3r/ground_plane / pedestrian | 118 | 100% | 7% | 13% | 33% | 55% | 3.45 | +0.81 | 0.07 |
| cut3r/ground_plane / car | 175 | 100% | 2% | 5% | 8% | 28% | 6.20 | -6.20 | 0.20 |
| cut3r/ground_plane / pedestrian | 118 | 100% | 18% | 28% | 42% | 68% | 2.26 | -2.02 | 0.05 |
| monst3r/ground_plane / car | 175 | 100% | 1% | 7% | 22% | 49% | 4.05 | -3.89 | 0.26 |
| monst3r/ground_plane / pedestrian | 118 | 100% | 19% | 31% | 44% | 71% | 2.40 | +0.08 | 0.05 |
| vggt/mono_depth / car | 175 | 100% | 3% | 6% | 15% | 36% | 5.00 | +4.58 | 0.34 |
| vggt/mono_depth / pedestrian | 118 | 100% | 3% | 8% | 12% | 29% | 5.46 | +5.39 | 0.09 |
| mast3r/mono_depth / car | 175 | 100% | 2% | 4% | 10% | 26% | 6.21 | +5.56 | 0.36 |
| mast3r/mono_depth / pedestrian | 118 | 100% | 3% | 4% | 6% | 20% | 7.83 | +7.60 | 0.07 |
| cut3r/mono_depth / car | 175 | 100% | 2% | 6% | 21% | 46% | 4.39 | +3.41 | 0.31 |
| cut3r/mono_depth / pedestrian | 118 | 100% | 2% | 3% | 8% | 39% | 4.93 | +4.42 | 0.08 |
| monst3r/mono_depth / car | 175 | 100% | 1% | 6% | 15% | 32% | 5.63 | +5.37 | 0.37 |
| monst3r/mono_depth / pedestrian | 118 | 100% | 5% | 7% | 12% | 25% | 6.56 | +6.51 | 0.08 |
| mast3r/native / car | 175 | 100% | 0% | 2% | 2% | 5% | 14.20 | -14.20 | 0.14 |
| mast3r/native / pedestrian | 118 | 100% | 3% | 6% | 10% | 26% | 9.35 | -9.35 | 0.02 |
| cut3r/native / car | 175 | 100% | 1% | 1% | 3% | 15% | 9.01 | -9.00 | 0.17 |
| cut3r/native / pedestrian | 118 | 100% | 3% | 7% | 23% | 49% | 4.04 | -3.16 | 0.05 |
| dav2_metric/lidar / car | 175 | 100% | 4% | 10% | 37% | 65% | 2.80 | -2.58 | 0.24 |
| dav2_metric/lidar / pedestrian | 118 | 100% | 3% | 12% | 32% | 78% | 2.39 | +2.16 | 0.06 |
| dav2_metric/mono_depth_focal / car | 175 | 100% | 5% | 12% | 34% | 59% | 3.08 | -2.78 | 0.23 |
| dav2_metric/mono_depth_focal / pedestrian | 118 | 100% | 3% | 8% | 22% | 58% | 3.28 | +2.09 | 0.06 |
| dav2_metric/native / car | 175 | 100% | 2% | 7% | 19% | 48% | 4.29 | +3.92 | 0.32 |
| dav2_metric/native / pedestrian | 118 | 100% | 0% | 1% | 5% | 12% | 7.99 | +7.85 | 0.09 |

95% intervals from 1000 bootstrap resamples of the 47 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 11% [7%, 16%] | 59% [53%, 67%] | 78% [72%, 84%] | 1.83 [1.70, 1.94] |
| lidar_oracle/native / pedestrian | 76% [69%, 84%] | 84% [76%, 91%] | 91% [85%, 96%] | 0.14 [0.12, 0.17] |
| vggt/lidar / car | 15% [10%, 20%] | 34% [27%, 41%] | 60% [52%, 67%] | 2.96 [2.60, 3.76] |
| vggt/lidar / pedestrian | 36% [21%, 53%] | 57% [42%, 72%] | 73% [60%, 85%] | 1.43 [0.99, 2.60] |
| mast3r/lidar / car | 14% [9%, 21%] | 37% [29%, 47%] | 62% [54%, 71%] | 2.75 [2.25, 3.37] |
| mast3r/lidar / pedestrian | 25% [13%, 35%] | 46% [31%, 59%] | 58% [44%, 69%] | 2.90 [1.71, 4.49] |
| cut3r/lidar / car | 10% [6%, 14%] | 25% [20%, 32%] | 55% [47%, 64%] | 3.47 [2.91, 4.20] |
| cut3r/lidar / pedestrian | 42% [31%, 59%] | 58% [45%, 71%] | 76% [65%, 87%] | 1.63 [0.61, 2.35] |
| monst3r/lidar / car | 15% [10%, 21%] | 41% [33%, 49%] | 71% [65%, 78%] | 2.65 [2.11, 2.97] |
| monst3r/lidar / pedestrian | 30% [20%, 42%] | 54% [44%, 67%] | 75% [66%, 85%] | 1.85 [1.24, 2.44] |
| vggt/ego_or_ground / car | 9% [3%, 14%] | 25% [18%, 34%] | 53% [45%, 62%] | 3.63 [2.94, 4.70] |
| vggt/ego_or_ground / pedestrian | 27% [17%, 41%] | 50% [37%, 63%] | 68% [53%, 82%] | 2.02 [1.31, 3.57] |
| mast3r/ego_or_ground / car | 21% [12%, 29%] | 38% [29%, 50%] | 62% [53%, 71%] | 2.95 [2.00, 3.82] |
| mast3r/ego_or_ground / pedestrian | 17% [11%, 23%] | 37% [27%, 46%] | 59% [44%, 70%] | 2.71 [2.11, 4.47] |
| cut3r/ego_or_ground / car | 10% [5%, 15%] | 22% [15%, 30%] | 48% [41%, 56%] | 4.20 [3.41, 5.08] |
| cut3r/ego_or_ground / pedestrian | 39% [26%, 54%] | 57% [43%, 71%] | 75% [63%, 88%] | 1.49 [0.84, 2.50] |
| monst3r/ego_or_ground / car | 9% [5%, 14%] | 30% [23%, 39%] | 59% [52%, 68%] | 3.14 [2.54, 3.89] |
| monst3r/ego_or_ground / pedestrian | 29% [17%, 44%] | 47% [35%, 60%] | 71% [60%, 82%] | 2.11 [1.49, 3.39] |
| vggt/mono_depth_focal / car | 11% [5%, 20%] | 27% [19%, 37%] | 50% [42%, 58%] | 4.03 [3.17, 4.88] |
| vggt/mono_depth_focal / pedestrian | 24% [15%, 33%] | 47% [35%, 60%] | 66% [52%, 79%] | 2.08 [1.35, 3.92] |
| mast3r/mono_depth_focal / car | 11% [5%, 19%] | 30% [21%, 40%] | 50% [41%, 60%] | 3.85 [2.83, 4.81] |
| mast3r/mono_depth_focal / pedestrian | 15% [6%, 24%] | 28% [13%, 42%] | 49% [31%, 64%] | 4.14 [2.81, 7.48] |
| cut3r/mono_depth_focal / car | 14% [8%, 22%] | 26% [19%, 36%] | 52% [43%, 62%] | 3.64 [2.87, 4.90] |
| cut3r/mono_depth_focal / pedestrian | 31% [19%, 49%] | 46% [32%, 66%] | 60% [47%, 76%] | 2.78 [1.01, 4.17] |
| monst3r/mono_depth_focal / car | 8% [4%, 12%] | 30% [23%, 39%] | 61% [54%, 69%] | 3.02 [2.62, 3.47] |
| monst3r/mono_depth_focal / pedestrian | 15% [8%, 24%] | 37% [25%, 54%] | 65% [54%, 76%] | 2.67 [1.69, 3.64] |
| vggt/ground_plane / car | 2% [0%, 4%] | 9% [5%, 14%] | 33% [24%, 41%] | 5.73 [5.03, 6.97] |
| vggt/ground_plane / pedestrian | 26% [15%, 42%] | 36% [24%, 53%] | 69% [56%, 81%] | 2.70 [1.60, 3.43] |
| mast3r/ground_plane / car | 13% [7%, 19%] | 24% [15%, 34%] | 51% [43%, 61%] | 3.84 [3.11, 4.65] |
| mast3r/ground_plane / pedestrian | 13% [6%, 21%] | 33% [23%, 43%] | 55% [41%, 67%] | 3.45 [2.43, 4.47] |
| cut3r/ground_plane / car | 5% [1%, 9%] | 8% [3%, 15%] | 28% [20%, 38%] | 6.20 [5.29, 8.06] |
| cut3r/ground_plane / pedestrian | 28% [14%, 47%] | 42% [28%, 59%] | 68% [54%, 82%] | 2.26 [1.16, 3.04] |
| monst3r/ground_plane / car | 7% [3%, 12%] | 22% [15%, 32%] | 49% [40%, 60%] | 4.05 [3.12, 4.61] |
| monst3r/ground_plane / pedestrian | 31% [19%, 47%] | 44% [30%, 58%] | 71% [60%, 82%] | 2.40 [1.26, 3.52] |
| vggt/mono_depth / car | 6% [2%, 10%] | 15% [8%, 23%] | 36% [24%, 47%] | 5.00 [4.09, 5.96] |
| vggt/mono_depth / pedestrian | 8% [3%, 15%] | 12% [4%, 20%] | 29% [17%, 41%] | 5.46 [4.55, 7.99] |
| mast3r/mono_depth / car | 4% [1%, 8%] | 10% [5%, 15%] | 26% [18%, 35%] | 6.21 [5.36, 7.15] |
| mast3r/mono_depth / pedestrian | 4% [1%, 7%] | 6% [2%, 11%] | 20% [11%, 31%] | 7.83 [5.83, 10.83] |
| cut3r/mono_depth / car | 6% [3%, 10%] | 21% [14%, 29%] | 46% [37%, 55%] | 4.39 [3.61, 5.34] |
| cut3r/mono_depth / pedestrian | 3% [0%, 6%] | 8% [1%, 17%] | 39% [23%, 57%] | 4.93 [3.74, 8.65] |
| monst3r/mono_depth / car | 6% [3%, 10%] | 15% [10%, 20%] | 32% [25%, 40%] | 5.63 [5.00, 6.44] |
| monst3r/mono_depth / pedestrian | 7% [1%, 13%] | 12% [3%, 22%] | 25% [11%, 41%] | 6.56 [4.66, 9.48] |
| mast3r/native / car | 2% [0%, 4%] | 2% [0%, 6%] | 5% [1%, 10%] | 14.20 [11.94, 15.51] |
| mast3r/native / pedestrian | 6% [1%, 14%] | 10% [4%, 20%] | 26% [12%, 45%] | 9.35 [4.80, 14.64] |
| cut3r/native / car | 1% [0%, 2%] | 3% [1%, 6%] | 15% [8%, 23%] | 9.01 [7.88, 10.43] |
| cut3r/native / pedestrian | 7% [1%, 15%] | 23% [12%, 38%] | 49% [32%, 65%] | 4.04 [2.45, 6.40] |
| dav2_metric/lidar / car | 10% [6%, 15%] | 37% [29%, 45%] | 65% [56%, 74%] | 2.80 [2.16, 3.63] |
| dav2_metric/lidar / pedestrian | 12% [6%, 18%] | 32% [25%, 41%] | 78% [67%, 86%] | 2.39 [2.18, 2.78] |
| dav2_metric/mono_depth_focal / car | 12% [6%, 19%] | 34% [25%, 44%] | 59% [50%, 69%] | 3.08 [2.42, 3.87] |
| dav2_metric/mono_depth_focal / pedestrian | 8% [3%, 15%] | 22% [11%, 35%] | 58% [41%, 74%] | 3.28 [2.76, 4.38] |
| dav2_metric/native / car | 7% [3%, 13%] | 19% [12%, 28%] | 48% [36%, 60%] | 4.29 [3.55, 5.36] |
| dav2_metric/native / pedestrian | 1% [0%, 3%] | 5% [2%, 9%] | 12% [3%, 23%] | 7.99 [6.66, 11.01] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt/lidar − mast3r/lidar / car | -3 [-13, +7] | +0.21 [-0.42, +1.06] |
| vggt/lidar − mast3r/lidar / pedestrian | +11 [-5, +28] | -1.47 [-3.05, +0.29] |
| vggt/lidar − cut3r/lidar / car | +9 [+1, +16] | -0.51 [-1.41, +0.29] |
| vggt/lidar − cut3r/lidar / pedestrian | -2 [-17, +13] | -0.20 [-0.85, +1.29] |
| vggt/lidar − monst3r/lidar / car | -6 [-15, +3] | +0.31 [-0.15, +1.09] |
| vggt/lidar − monst3r/lidar / pedestrian | +3 [-11, +15] | -0.41 [-0.86, +0.61] |
| vggt/lidar − dav2_metric/lidar / car | -2 [-9, +4] | +0.16 [-0.55, +0.97] |
| vggt/lidar − dav2_metric/lidar / pedestrian | +25 [+4, +43] | -0.96 [-1.66, +0.21] |
| mast3r/lidar − cut3r/lidar / car | +12 [+2, +22] | -0.72 [-1.60, -0.15] |
| mast3r/lidar − cut3r/lidar / pedestrian | -13 [-34, +7] | +1.27 [-0.28, +3.72] |
| mast3r/lidar − monst3r/lidar / car | -3 [-11, +4] | +0.10 [-0.27, +0.60] |
| mast3r/lidar − monst3r/lidar / pedestrian | -8 [-30, +7] | +1.06 [-0.43, +3.00] |
| mast3r/lidar − dav2_metric/lidar / car | +1 [-11, +12] | -0.06 [-1.04, +0.76] |
| mast3r/lidar − dav2_metric/lidar / pedestrian | +14 [-6, +30] | +0.51 [-0.88, +2.09] |
| cut3r/lidar − monst3r/lidar / car | -15 [-22, -8] | +0.82 [+0.38, +1.84] |
| cut3r/lidar − monst3r/lidar / pedestrian | +4 [-7, +15] | -0.22 [-1.10, +0.30] |
| cut3r/lidar − dav2_metric/lidar / car | -11 [-19, -5] | +0.66 [-0.14, +1.73] |
| cut3r/lidar − dav2_metric/lidar / pedestrian | +26 [+14, +38] | -0.76 [-1.74, -0.20] |
| monst3r/lidar − dav2_metric/lidar / car | +4 [-6, +13] | -0.16 [-1.04, +0.46] |
| monst3r/lidar − dav2_metric/lidar / pedestrian | +22 [+9, +35] | -0.55 [-1.15, +0.07] |
| vggt/ego_or_ground − mast3r/ego_or_ground / car | -13 [-25, -1] | +0.68 [-0.23, +1.79] |
| vggt/ego_or_ground − mast3r/ego_or_ground / pedestrian | +13 [+2, +25] | -0.70 [-2.80, +0.86] |
| vggt/ego_or_ground − cut3r/ego_or_ground / car | +3 [-6, +12] | -0.57 [-1.40, +0.47] |
| vggt/ego_or_ground − cut3r/ego_or_ground / pedestrian | -7 [-17, +2] | +0.52 [+0.04, +1.89] |
| vggt/ego_or_ground − monst3r/ego_or_ground / car | -5 [-15, +4] | +0.49 [-0.19, +1.47] |
| vggt/ego_or_ground − monst3r/ego_or_ground / pedestrian | +3 [-10, +15] | -0.09 [-1.13, +1.47] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / car | +16 [+4, +29] | -1.25 [-2.39, -0.32] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / pedestrian | -19 [-37, -4] | +1.22 [+0.02, +3.48] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / car | +9 [-1, +19] | -0.19 [-0.93, +0.48] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | -10 [-27, +4] | +0.61 [-0.78, +2.79] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / car | -7 [-20, +4] | +1.06 [+0.23, +2.01] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | +9 [-1, +21] | -0.62 [-1.59, -0.04] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / car | -3 [-10, +5] | +0.19 [-0.80, +0.84] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / pedestrian | +19 [+6, +38] | -2.06 [-4.54, -0.24] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / car | +1 [-7, +8] | +0.40 [-0.94, +1.13] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | +2 [-15, +16] | -0.70 [-1.91, +1.60] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / car | -3 [-10, +4] | +1.02 [+0.36, +1.76] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | +10 [-6, +24] | -0.59 [-1.22, +1.25] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / car | -6 [-14, +1] | +0.95 [+0.11, +1.65] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +25 [+8, +44] | -1.20 [-2.52, +0.73] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / car | +4 [-4, +12] | +0.21 [-0.88, +1.22] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | -18 [-46, +5] | +1.36 [-0.79, +5.12] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / car | +0 [-6, +6] | +0.83 [+0.20, +1.70] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | -9 [-36, +13] | +1.47 [-0.08, +4.58] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -3 [-11, +4] | +0.76 [-0.12, +1.87] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +6 [-12, +24] | +0.86 [-1.17, +3.81] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / car | -4 [-12, +4] | +0.62 [+0.01, +1.81] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | +8 [+2, +17] | +0.12 [-1.18, +1.14] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -7 [-14, -2] | +0.55 [-0.21, +1.71] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +24 [+7, +46] | -0.50 [-2.19, +0.95] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -3 [-12, +4] | -0.07 [-0.82, +0.53] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +15 [+1, +35] | -0.61 [-1.67, +0.36] |
| vggt/ground_plane − mast3r/ground_plane / car | -15 [-25, -6] | +1.89 [+0.97, +2.85] |
| vggt/ground_plane − mast3r/ground_plane / pedestrian | +3 [-15, +24] | -0.76 [-2.80, +0.41] |
| vggt/ground_plane − cut3r/ground_plane / car | +1 [-7, +8] | -0.47 [-2.21, +0.68] |
| vggt/ground_plane − cut3r/ground_plane / pedestrian | -6 [-21, +13] | +0.43 [-0.66, +1.48] |
| vggt/ground_plane − monst3r/ground_plane / car | -13 [-22, -5] | +1.69 [+0.89, +2.87] |
| vggt/ground_plane − monst3r/ground_plane / pedestrian | -8 [-27, +14] | +0.30 [-1.08, +1.31] |
| mast3r/ground_plane − cut3r/ground_plane / car | +16 [+6, +27] | -2.36 [-3.74, -1.54] |
| mast3r/ground_plane − cut3r/ground_plane / pedestrian | -9 [-31, +9] | +1.19 [+0.06, +3.18] |
| mast3r/ground_plane − monst3r/ground_plane / car | +2 [-5, +9] | -0.20 [-0.65, +0.63] |
| mast3r/ground_plane − monst3r/ground_plane / pedestrian | -11 [-26, +5] | +1.06 [-0.01, +2.90] |
| cut3r/ground_plane − monst3r/ground_plane / car | -14 [-23, -6] | +2.16 [+1.51, +3.74] |
| cut3r/ground_plane − monst3r/ground_plane / pedestrian | -2 [-12, +10] | -0.13 [-0.86, +0.54] |
| vggt/mono_depth − mast3r/mono_depth / car | +5 [-2, +13] | -1.20 [-1.99, -0.29] |
| vggt/mono_depth − mast3r/mono_depth / pedestrian | +6 [-1, +13] | -2.36 [-5.82, +0.12] |
| vggt/mono_depth − cut3r/mono_depth / car | -6 [-16, +4] | +0.61 [-0.28, +1.63] |
| vggt/mono_depth − cut3r/mono_depth / pedestrian | +4 [-1, +9] | +0.53 [-2.02, +2.31] |
| vggt/mono_depth − monst3r/mono_depth / car | +0 [-7, +7] | -0.63 [-1.55, +0.39] |
| vggt/mono_depth − monst3r/mono_depth / pedestrian | +0 [-6, +5] | -1.10 [-2.78, +0.81] |
| mast3r/mono_depth − cut3r/mono_depth / car | -11 [-20, -3] | +1.81 [+0.96, +2.72] |
| mast3r/mono_depth − cut3r/mono_depth / pedestrian | -2 [-9, +5] | +2.89 [-0.43, +6.42] |
| mast3r/mono_depth − monst3r/mono_depth / car | -5 [-10, -1] | +0.57 [-0.20, +1.30] |
| mast3r/mono_depth − monst3r/mono_depth / pedestrian | -6 [-14, +1] | +1.27 [-1.22, +4.85] |
| cut3r/mono_depth − monst3r/mono_depth / car | +6 [-2, +14] | -1.24 [-2.16, -0.34] |
| cut3r/mono_depth − monst3r/mono_depth / pedestrian | -4 [-11, +2] | -1.63 [-2.76, +0.11] |
| mast3r/native − cut3r/native / car | -1 [-5, +4] | +5.19 [+3.19, +6.39] |
| mast3r/native − cut3r/native / pedestrian | -13 [-22, -5] | +5.31 [+1.97, +8.42] |
| mast3r/native − dav2_metric/native / car | -17 [-26, -9] | +9.91 [+7.54, +11.26] |
| mast3r/native − dav2_metric/native / pedestrian | +5 [-3, +15] | +1.36 [-4.63, +6.58] |
| cut3r/native − dav2_metric/native / car | -17 [-25, -8] | +4.72 [+3.34, +6.01] |
| cut3r/native − dav2_metric/native / pedestrian | +18 [+5, +34] | -3.94 [-7.24, -0.71] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 23 | 100% | 78% | 87% | 100% | 100% | 0.12 | -0.09 | 0.07 |
| lidar_oracle/native / 10–20 | 72 | 100% | 38% | 50% | 86% | 99% | 0.99 | -0.89 | 0.15 |
| lidar_oracle/native / 20–30 | 106 | 97% | 26% | 38% | 73% | 85% | 1.39 | -0.97 | 0.17 |
| lidar_oracle/native / 30–50 | 92 | 84% | 11% | 15% | 45% | 64% | 1.97 | -1.58 | 0.35 |
| vggt/lidar / 0–10 | 23 | 100% | 39% | 61% | 74% | 74% | 0.58 | +0.58 | 0.08 |
| vggt/lidar / 10–20 | 72 | 100% | 21% | 40% | 79% | 88% | 1.21 | -0.50 | 0.13 |
| vggt/lidar / 20–30 | 106 | 100% | 3% | 19% | 37% | 70% | 2.61 | -1.87 | 0.12 |
| vggt/lidar / 30–50 | 92 | 100% | 2% | 7% | 15% | 40% | 5.19 | -4.78 | 0.17 |
| mast3r/lidar / 0–10 | 23 | 100% | 9% | 17% | 35% | 43% | 4.58 | +4.58 | 0.10 |
| mast3r/lidar / 10–20 | 72 | 100% | 12% | 32% | 62% | 79% | 1.70 | -0.55 | 0.14 |
| mast3r/lidar / 20–30 | 106 | 100% | 7% | 19% | 47% | 64% | 2.27 | -1.03 | 0.10 |
| mast3r/lidar / 30–50 | 92 | 100% | 1% | 8% | 17% | 47% | 4.15 | -3.32 | 0.19 |
| cut3r/lidar / 0–10 | 23 | 100% | 65% | 87% | 100% | 100% | 0.34 | +0.18 | 0.06 |
| cut3r/lidar / 10–20 | 72 | 100% | 15% | 35% | 68% | 97% | 1.53 | -0.84 | 0.12 |
| cut3r/lidar / 20–30 | 106 | 100% | 7% | 16% | 29% | 66% | 3.06 | -2.26 | 0.11 |
| cut3r/lidar / 30–50 | 92 | 100% | 4% | 5% | 11% | 26% | 6.40 | -6.06 | 0.12 |
| monst3r/lidar / 0–10 | 23 | 100% | 26% | 70% | 91% | 96% | 0.62 | +0.60 | 0.06 |
| monst3r/lidar / 10–20 | 72 | 100% | 7% | 29% | 67% | 94% | 1.64 | -0.41 | 0.12 |
| monst3r/lidar / 20–30 | 106 | 100% | 7% | 16% | 46% | 73% | 2.35 | -0.58 | 0.13 |
| monst3r/lidar / 30–50 | 92 | 100% | 2% | 8% | 18% | 51% | 3.96 | -3.38 | 0.16 |
| vggt/ego_or_ground / 0–10 | 23 | 100% | 35% | 61% | 74% | 74% | 0.69 | -0.15 | 0.07 |
| vggt/ego_or_ground / 10–20 | 72 | 100% | 8% | 22% | 57% | 83% | 1.65 | -1.07 | 0.12 |
| vggt/ego_or_ground / 20–30 | 106 | 100% | 5% | 15% | 35% | 60% | 3.02 | -2.08 | 0.12 |
| vggt/ego_or_ground / 30–50 | 92 | 100% | 1% | 1% | 9% | 35% | 5.44 | -4.86 | 0.16 |
| mast3r/ego_or_ground / 0–10 | 23 | 100% | 9% | 17% | 35% | 43% | 4.47 | +4.47 | 0.10 |
| mast3r/ego_or_ground / 10–20 | 72 | 100% | 6% | 26% | 54% | 76% | 1.79 | -0.41 | 0.15 |
| mast3r/ego_or_ground / 20–30 | 106 | 100% | 10% | 22% | 44% | 72% | 2.53 | -0.78 | 0.11 |
| mast3r/ego_or_ground / 30–50 | 92 | 100% | 4% | 11% | 18% | 40% | 4.81 | -3.76 | 0.19 |
| cut3r/ego_or_ground / 0–10 | 23 | 100% | 52% | 78% | 96% | 100% | 0.45 | -0.36 | 0.06 |
| cut3r/ego_or_ground / 10–20 | 72 | 100% | 11% | 28% | 62% | 94% | 1.50 | -1.16 | 0.11 |
| cut3r/ego_or_ground / 20–30 | 106 | 100% | 8% | 20% | 27% | 55% | 3.63 | -2.95 | 0.11 |
| cut3r/ego_or_ground / 30–50 | 92 | 100% | 2% | 5% | 11% | 26% | 6.98 | -6.84 | 0.13 |
| monst3r/ego_or_ground / 0–10 | 23 | 100% | 61% | 83% | 96% | 96% | 0.43 | +0.17 | 0.06 |
| monst3r/ego_or_ground / 10–20 | 72 | 100% | 10% | 21% | 50% | 90% | 2.01 | -0.70 | 0.12 |
| monst3r/ego_or_ground / 20–30 | 106 | 100% | 4% | 10% | 35% | 64% | 3.07 | -1.15 | 0.12 |
| monst3r/ego_or_ground / 30–50 | 92 | 100% | 2% | 5% | 14% | 36% | 5.47 | -4.63 | 0.15 |
| vggt/mono_depth_focal / 0–10 | 23 | 100% | 9% | 26% | 70% | 74% | 1.37 | +1.32 | 0.08 |
| vggt/mono_depth_focal / 10–20 | 72 | 100% | 12% | 33% | 64% | 86% | 1.54 | -0.01 | 0.12 |
| vggt/mono_depth_focal / 20–30 | 106 | 100% | 8% | 14% | 32% | 60% | 3.28 | -2.55 | 0.12 |
| vggt/mono_depth_focal / 30–50 | 92 | 100% | 3% | 3% | 9% | 24% | 6.88 | -6.75 | 0.15 |
| mast3r/mono_depth_focal / 0–10 | 23 | 100% | 4% | 13% | 22% | 35% | 5.59 | +5.59 | 0.11 |
| mast3r/mono_depth_focal / 10–20 | 72 | 100% | 6% | 21% | 54% | 71% | 1.88 | -0.68 | 0.11 |
| mast3r/mono_depth_focal / 20–30 | 106 | 100% | 8% | 12% | 29% | 59% | 3.31 | -1.63 | 0.10 |
| mast3r/mono_depth_focal / 30–50 | 92 | 100% | 2% | 8% | 12% | 26% | 6.04 | -5.49 | 0.19 |
| cut3r/mono_depth_focal / 0–10 | 23 | 100% | 30% | 78% | 91% | 100% | 0.75 | +0.56 | 0.06 |
| cut3r/mono_depth_focal / 10–20 | 72 | 100% | 10% | 33% | 60% | 88% | 1.70 | -0.40 | 0.14 |
| cut3r/mono_depth_focal / 20–30 | 106 | 100% | 6% | 16% | 29% | 59% | 3.26 | -2.43 | 0.11 |
| cut3r/mono_depth_focal / 30–50 | 92 | 100% | 0% | 3% | 5% | 14% | 7.95 | -7.32 | 0.12 |
| monst3r/mono_depth_focal / 0–10 | 23 | 100% | 13% | 30% | 91% | 96% | 1.12 | +1.08 | 0.06 |
| monst3r/mono_depth_focal / 10–20 | 72 | 100% | 4% | 21% | 57% | 92% | 1.63 | -0.76 | 0.12 |
| monst3r/mono_depth_focal / 20–30 | 106 | 100% | 0% | 5% | 24% | 63% | 3.07 | -1.95 | 0.13 |
| monst3r/mono_depth_focal / 30–50 | 92 | 100% | 2% | 5% | 11% | 32% | 5.38 | -4.95 | 0.15 |
| vggt/ground_plane / 0–10 | 23 | 100% | 35% | 65% | 74% | 74% | 0.66 | -0.15 | 0.07 |
| vggt/ground_plane / 10–20 | 72 | 100% | 4% | 18% | 31% | 82% | 2.56 | -2.26 | 0.11 |
| vggt/ground_plane / 20–30 | 106 | 100% | 1% | 6% | 17% | 46% | 4.75 | -4.27 | 0.11 |
| vggt/ground_plane / 30–50 | 92 | 100% | 0% | 0% | 2% | 15% | 9.62 | -9.25 | 0.15 |
| mast3r/ground_plane / 0–10 | 23 | 100% | 9% | 17% | 39% | 43% | 4.47 | +4.47 | 0.10 |
| mast3r/ground_plane / 10–20 | 72 | 100% | 0% | 10% | 42% | 75% | 2.18 | -1.20 | 0.13 |
| mast3r/ground_plane / 20–30 | 106 | 100% | 7% | 18% | 32% | 64% | 3.03 | -1.22 | 0.11 |
| mast3r/ground_plane / 30–50 | 92 | 100% | 5% | 8% | 9% | 24% | 6.89 | -5.71 | 0.18 |
| cut3r/ground_plane / 0–10 | 23 | 100% | 52% | 78% | 91% | 100% | 0.45 | -0.44 | 0.06 |
| cut3r/ground_plane / 10–20 | 72 | 100% | 10% | 18% | 31% | 79% | 2.49 | -2.49 | 0.11 |
| cut3r/ground_plane / 20–30 | 106 | 100% | 4% | 8% | 15% | 36% | 5.11 | -4.89 | 0.10 |
| cut3r/ground_plane / 30–50 | 92 | 100% | 2% | 2% | 5% | 12% | 11.35 | -11.35 | 0.12 |
| monst3r/ground_plane / 0–10 | 23 | 100% | 61% | 78% | 96% | 96% | 0.43 | +0.16 | 0.06 |
| monst3r/ground_plane / 10–20 | 72 | 100% | 10% | 21% | 47% | 90% | 2.08 | -1.37 | 0.12 |
| monst3r/ground_plane / 20–30 | 106 | 100% | 2% | 10% | 22% | 58% | 3.70 | -2.54 | 0.12 |
| monst3r/ground_plane / 30–50 | 92 | 100% | 1% | 7% | 13% | 24% | 7.27 | -7.27 | 0.14 |
| vggt/mono_depth / 0–10 | 23 | 100% | 0% | 4% | 4% | 22% | 4.61 | +4.61 | 0.12 |
| vggt/mono_depth / 10–20 | 72 | 100% | 6% | 7% | 14% | 36% | 5.11 | +5.11 | 0.17 |
| vggt/mono_depth / 20–30 | 106 | 100% | 2% | 6% | 13% | 31% | 5.50 | +5.10 | 0.17 |
| vggt/mono_depth / 30–50 | 92 | 100% | 4% | 9% | 16% | 36% | 5.68 | +4.90 | 0.21 |
| mast3r/mono_depth / 0–10 | 23 | 100% | 0% | 0% | 4% | 17% | 10.83 | +10.83 | 0.15 |
| mast3r/mono_depth / 10–20 | 72 | 100% | 1% | 6% | 17% | 36% | 5.09 | +4.98 | 0.15 |
| mast3r/mono_depth / 20–30 | 106 | 100% | 1% | 2% | 3% | 19% | 6.92 | +6.46 | 0.14 |
| mast3r/mono_depth / 30–50 | 92 | 100% | 5% | 7% | 9% | 22% | 7.20 | +6.57 | 0.26 |
| cut3r/mono_depth / 0–10 | 23 | 100% | 0% | 0% | 4% | 65% | 3.69 | +3.69 | 0.09 |
| cut3r/mono_depth / 10–20 | 72 | 100% | 4% | 7% | 15% | 43% | 4.53 | +4.41 | 0.19 |
| cut3r/mono_depth / 20–30 | 106 | 100% | 0% | 3% | 8% | 34% | 6.34 | +5.11 | 0.15 |
| cut3r/mono_depth / 30–50 | 92 | 100% | 2% | 7% | 28% | 49% | 4.29 | +2.36 | 0.16 |
| monst3r/mono_depth / 0–10 | 23 | 100% | 0% | 4% | 9% | 30% | 4.31 | +4.31 | 0.09 |
| monst3r/mono_depth / 10–20 | 72 | 100% | 3% | 12% | 22% | 44% | 4.78 | +4.77 | 0.17 |
| monst3r/mono_depth / 20–30 | 106 | 100% | 3% | 4% | 10% | 25% | 6.52 | +6.18 | 0.18 |
| monst3r/mono_depth / 30–50 | 92 | 100% | 2% | 5% | 12% | 22% | 7.98 | +7.07 | 0.21 |
| mast3r/native / 0–10 | 23 | 100% | 9% | 17% | 26% | 70% | 3.18 | -3.18 | 0.04 |
| mast3r/native / 10–20 | 72 | 100% | 1% | 7% | 7% | 25% | 6.16 | -6.16 | 0.05 |
| mast3r/native / 20–30 | 106 | 100% | 0% | 1% | 4% | 5% | 13.94 | -13.94 | 0.05 |
| mast3r/native / 30–50 | 92 | 100% | 0% | 0% | 1% | 1% | 19.95 | -19.95 | 0.09 |
| cut3r/native / 0–10 | 23 | 100% | 0% | 17% | 74% | 96% | 1.62 | +0.69 | 0.07 |
| cut3r/native / 10–20 | 72 | 100% | 4% | 6% | 14% | 62% | 3.45 | -3.44 | 0.09 |
| cut3r/native / 20–30 | 106 | 100% | 0% | 0% | 3% | 11% | 8.02 | -7.65 | 0.10 |
| cut3r/native / 30–50 | 92 | 100% | 1% | 1% | 2% | 5% | 13.42 | -13.42 | 0.09 |
| dav2_metric/lidar / 0–10 | 23 | 100% | 4% | 9% | 61% | 96% | 1.88 | +1.88 | 0.09 |
| dav2_metric/lidar / 10–20 | 72 | 100% | 6% | 12% | 50% | 88% | 1.99 | +0.23 | 0.12 |
| dav2_metric/lidar / 20–30 | 106 | 100% | 6% | 16% | 37% | 83% | 2.37 | -1.05 | 0.13 |
| dav2_metric/lidar / 30–50 | 92 | 100% | 0% | 4% | 14% | 35% | 5.28 | -5.15 | 0.15 |
| dav2_metric/mono_depth_focal / 0–10 | 23 | 100% | 0% | 4% | 17% | 91% | 2.76 | +2.76 | 0.10 |
| dav2_metric/mono_depth_focal / 10–20 | 72 | 100% | 7% | 15% | 50% | 69% | 1.95 | +0.11 | 0.13 |
| dav2_metric/mono_depth_focal / 20–30 | 106 | 100% | 4% | 14% | 29% | 71% | 2.96 | -1.99 | 0.13 |
| dav2_metric/mono_depth_focal / 30–50 | 92 | 100% | 3% | 4% | 15% | 28% | 6.60 | -6.60 | 0.13 |
| dav2_metric/native / 0–10 | 23 | 100% | 0% | 0% | 4% | 9% | 6.67 | +6.67 | 0.13 |
| dav2_metric/native / 10–20 | 72 | 100% | 0% | 1% | 14% | 43% | 6.21 | +6.20 | 0.17 |
| dav2_metric/native / 20–30 | 106 | 100% | 0% | 1% | 8% | 26% | 6.49 | +6.08 | 0.19 |
| dav2_metric/native / 30–50 | 92 | 100% | 4% | 13% | 23% | 40% | 4.75 | +4.48 | 0.18 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 48 | 83% | 8% | 21% | 38% | 54% | 2.24 | -1.83 | 0.17 |
| lidar_oracle/native / 40–60% | 33 | 91% | 12% | 21% | 61% | 76% | 1.81 | -1.11 | 0.45 |
| lidar_oracle/native / 60–80% | 40 | 88% | 25% | 32% | 75% | 78% | 1.37 | -1.05 | 0.29 |
| lidar_oracle/native / 80–100% | 172 | 99% | 38% | 47% | 78% | 94% | 1.08 | -0.81 | 0.13 |
| vggt/lidar / 0–40% | 48 | 100% | 6% | 17% | 21% | 42% | 4.98 | -4.63 | 0.16 |
| vggt/lidar / 40–60% | 33 | 100% | 3% | 6% | 21% | 45% | 4.88 | -4.20 | 0.29 |
| vggt/lidar / 60–80% | 40 | 100% | 12% | 32% | 48% | 72% | 2.09 | -1.64 | 0.24 |
| vggt/lidar / 80–100% | 172 | 100% | 12% | 27% | 53% | 74% | 1.89 | -0.66 | 0.10 |
| mast3r/lidar / 0–40% | 48 | 100% | 2% | 6% | 17% | 38% | 4.42 | -3.19 | 0.17 |
| mast3r/lidar / 40–60% | 33 | 100% | 6% | 15% | 24% | 42% | 4.48 | -4.04 | 0.28 |
| mast3r/lidar / 60–80% | 40 | 100% | 10% | 28% | 50% | 80% | 1.91 | -1.28 | 0.24 |
| mast3r/lidar / 80–100% | 172 | 100% | 7% | 20% | 48% | 66% | 2.17 | -0.50 | 0.10 |
| cut3r/lidar / 0–40% | 48 | 100% | 0% | 8% | 15% | 42% | 6.05 | -4.04 | 0.15 |
| cut3r/lidar / 40–60% | 33 | 100% | 0% | 9% | 27% | 39% | 5.78 | -5.70 | 0.21 |
| cut3r/lidar / 60–80% | 40 | 100% | 8% | 20% | 42% | 65% | 2.73 | -1.63 | 0.23 |
| cut3r/lidar / 80–100% | 172 | 100% | 20% | 30% | 47% | 74% | 2.08 | -1.03 | 0.09 |
| monst3r/lidar / 0–40% | 48 | 100% | 8% | 10% | 21% | 58% | 3.57 | -2.01 | 0.15 |
| monst3r/lidar / 40–60% | 33 | 100% | 0% | 9% | 36% | 61% | 3.65 | -1.73 | 0.31 |
| monst3r/lidar / 60–80% | 40 | 100% | 0% | 18% | 48% | 75% | 2.09 | -0.78 | 0.24 |
| monst3r/lidar / 80–100% | 172 | 100% | 9% | 27% | 55% | 79% | 1.90 | -0.47 | 0.10 |
| vggt/ego_or_ground / 0–40% | 48 | 100% | 4% | 10% | 21% | 35% | 5.82 | -4.91 | 0.14 |
| vggt/ego_or_ground / 40–60% | 33 | 100% | 0% | 6% | 21% | 30% | 5.41 | -5.38 | 0.33 |
| vggt/ego_or_ground / 60–80% | 40 | 100% | 5% | 10% | 32% | 72% | 2.51 | -2.12 | 0.24 |
| vggt/ego_or_ground / 80–100% | 172 | 100% | 9% | 21% | 42% | 68% | 2.43 | -1.23 | 0.09 |
| mast3r/ego_or_ground / 0–40% | 48 | 100% | 4% | 12% | 17% | 40% | 5.16 | -2.94 | 0.18 |
| mast3r/ego_or_ground / 40–60% | 33 | 100% | 0% | 9% | 24% | 42% | 5.18 | -3.63 | 0.28 |
| mast3r/ego_or_ground / 60–80% | 40 | 100% | 5% | 22% | 52% | 82% | 1.84 | -1.06 | 0.25 |
| mast3r/ego_or_ground / 80–100% | 172 | 100% | 10% | 22% | 43% | 65% | 2.50 | -0.06 | 0.10 |
| cut3r/ego_or_ground / 0–40% | 48 | 100% | 2% | 8% | 15% | 27% | 6.38 | -5.05 | 0.13 |
| cut3r/ego_or_ground / 40–60% | 33 | 100% | 3% | 9% | 18% | 30% | 7.72 | -7.68 | 0.19 |
| cut3r/ego_or_ground / 60–80% | 40 | 100% | 2% | 12% | 48% | 65% | 2.11 | -1.70 | 0.23 |
| cut3r/ego_or_ground / 80–100% | 172 | 100% | 16% | 30% | 43% | 72% | 2.41 | -1.71 | 0.09 |
| monst3r/ego_or_ground / 0–40% | 48 | 100% | 6% | 8% | 21% | 44% | 4.19 | -3.23 | 0.13 |
| monst3r/ego_or_ground / 40–60% | 33 | 100% | 0% | 9% | 30% | 52% | 3.99 | -2.23 | 0.29 |
| monst3r/ego_or_ground / 60–80% | 40 | 100% | 0% | 10% | 38% | 70% | 2.59 | -1.82 | 0.24 |
| monst3r/ego_or_ground / 80–100% | 172 | 100% | 14% | 23% | 42% | 71% | 2.32 | -1.15 | 0.09 |
| vggt/mono_depth_focal / 0–40% | 48 | 100% | 2% | 8% | 17% | 35% | 6.08 | -5.63 | 0.16 |
| vggt/mono_depth_focal / 40–60% | 33 | 100% | 3% | 9% | 21% | 33% | 5.42 | -5.31 | 0.27 |
| vggt/mono_depth_focal / 60–80% | 40 | 100% | 8% | 15% | 38% | 62% | 2.83 | -1.88 | 0.23 |
| vggt/mono_depth_focal / 80–100% | 172 | 100% | 10% | 20% | 43% | 65% | 2.50 | -1.01 | 0.10 |
| mast3r/mono_depth_focal / 0–40% | 48 | 100% | 4% | 8% | 17% | 33% | 5.45 | -4.23 | 0.16 |
| mast3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 9% | 12% | 33% | 5.14 | -4.76 | 0.28 |
| mast3r/mono_depth_focal / 60–80% | 40 | 100% | 2% | 18% | 42% | 70% | 2.53 | -1.31 | 0.23 |
| mast3r/mono_depth_focal / 80–100% | 172 | 100% | 8% | 14% | 33% | 53% | 3.47 | -0.85 | 0.09 |
| cut3r/mono_depth_focal / 0–40% | 48 | 100% | 6% | 8% | 8% | 29% | 5.51 | -4.97 | 0.14 |
| cut3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 9% | 18% | 42% | 5.77 | -5.69 | 0.21 |
| cut3r/mono_depth_focal / 60–80% | 40 | 100% | 2% | 20% | 40% | 52% | 3.22 | -1.10 | 0.22 |
| cut3r/mono_depth_focal / 80–100% | 172 | 100% | 9% | 27% | 43% | 66% | 2.47 | -1.34 | 0.08 |
| monst3r/mono_depth_focal / 0–40% | 48 | 100% | 4% | 6% | 12% | 42% | 4.14 | -3.34 | 0.15 |
| monst3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 3% | 21% | 52% | 3.96 | -2.62 | 0.29 |
| monst3r/mono_depth_focal / 60–80% | 40 | 100% | 2% | 12% | 32% | 70% | 2.66 | -1.15 | 0.24 |
| monst3r/mono_depth_focal / 80–100% | 172 | 100% | 3% | 13% | 41% | 69% | 2.43 | -1.27 | 0.09 |
| vggt/ground_plane / 0–40% | 48 | 100% | 2% | 4% | 10% | 23% | 6.80 | -6.79 | 0.13 |
| vggt/ground_plane / 40–60% | 33 | 100% | 0% | 3% | 3% | 21% | 8.37 | -8.36 | 0.24 |
| vggt/ground_plane / 60–80% | 40 | 100% | 5% | 5% | 12% | 48% | 4.50 | -3.83 | 0.20 |
| vggt/ground_plane / 80–100% | 172 | 100% | 5% | 17% | 28% | 59% | 3.17 | -2.41 | 0.09 |
| mast3r/ground_plane / 0–40% | 48 | 100% | 4% | 12% | 17% | 27% | 5.88 | -4.25 | 0.16 |
| mast3r/ground_plane / 40–60% | 33 | 100% | 0% | 6% | 18% | 30% | 6.90 | -6.24 | 0.28 |
| mast3r/ground_plane / 60–80% | 40 | 100% | 2% | 8% | 32% | 65% | 2.97 | -2.04 | 0.22 |
| mast3r/ground_plane / 80–100% | 172 | 100% | 6% | 15% | 31% | 61% | 3.08 | -0.72 | 0.10 |
| cut3r/ground_plane / 0–40% | 48 | 100% | 2% | 4% | 8% | 21% | 6.77 | -6.76 | 0.13 |
| cut3r/ground_plane / 40–60% | 33 | 100% | 0% | 6% | 9% | 27% | 10.26 | -10.24 | 0.17 |
| cut3r/ground_plane / 60–80% | 40 | 100% | 2% | 2% | 10% | 35% | 4.96 | -4.94 | 0.18 |
| cut3r/ground_plane / 80–100% | 172 | 100% | 13% | 21% | 31% | 56% | 3.24 | -2.97 | 0.08 |
| monst3r/ground_plane / 0–40% | 48 | 100% | 6% | 19% | 25% | 40% | 4.99 | -4.73 | 0.14 |
| monst3r/ground_plane / 40–60% | 33 | 100% | 3% | 12% | 30% | 42% | 5.96 | -4.22 | 0.27 |
| monst3r/ground_plane / 60–80% | 40 | 100% | 0% | 10% | 30% | 60% | 3.23 | -2.33 | 0.23 |
| monst3r/ground_plane / 80–100% | 172 | 100% | 12% | 19% | 33% | 66% | 2.74 | -2.30 | 0.08 |
| vggt/mono_depth / 0–40% | 48 | 100% | 4% | 6% | 19% | 42% | 4.42 | +2.74 | 0.21 |
| vggt/mono_depth / 40–60% | 33 | 100% | 9% | 12% | 24% | 42% | 4.64 | +4.49 | 0.37 |
| vggt/mono_depth / 60–80% | 40 | 100% | 0% | 5% | 8% | 32% | 5.53 | +5.51 | 0.32 |
| vggt/mono_depth / 80–100% | 172 | 100% | 3% | 6% | 12% | 29% | 5.54 | +5.37 | 0.13 |
| mast3r/mono_depth / 0–40% | 48 | 100% | 2% | 6% | 6% | 29% | 7.45 | +4.18 | 0.22 |
| mast3r/mono_depth / 40–60% | 33 | 100% | 0% | 0% | 6% | 30% | 5.08 | +4.74 | 0.39 |
| mast3r/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 5% | 22% | 6.41 | +6.01 | 0.32 |
| mast3r/mono_depth / 80–100% | 172 | 100% | 2% | 4% | 10% | 22% | 7.12 | +6.83 | 0.12 |
| cut3r/mono_depth / 0–40% | 48 | 100% | 0% | 4% | 12% | 38% | 5.17 | +2.61 | 0.19 |
| cut3r/mono_depth / 40–60% | 33 | 100% | 0% | 9% | 33% | 45% | 4.73 | +2.88 | 0.28 |
| cut3r/mono_depth / 60–80% | 40 | 100% | 0% | 0% | 10% | 35% | 5.63 | +5.57 | 0.30 |
| cut3r/mono_depth / 80–100% | 172 | 100% | 3% | 5% | 15% | 47% | 4.23 | +4.13 | 0.12 |
| monst3r/mono_depth / 0–40% | 48 | 100% | 0% | 2% | 8% | 27% | 8.85 | +5.95 | 0.20 |
| monst3r/mono_depth / 40–60% | 33 | 100% | 3% | 6% | 12% | 18% | 6.85 | +6.80 | 0.40 |
| monst3r/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 8% | 28% | 6.87 | +6.85 | 0.33 |
| monst3r/mono_depth / 80–100% | 172 | 100% | 2% | 8% | 17% | 32% | 5.37 | +5.35 | 0.13 |
| mast3r/native / 0–40% | 48 | 100% | 0% | 2% | 6% | 10% | 17.26 | -17.26 | 0.09 |
| mast3r/native / 40–60% | 33 | 100% | 0% | 0% | 0% | 3% | 16.12 | -16.12 | 0.14 |
| mast3r/native / 60–80% | 40 | 100% | 0% | 0% | 0% | 8% | 9.25 | -9.25 | 0.15 |
| mast3r/native / 80–100% | 172 | 100% | 2% | 5% | 8% | 18% | 10.23 | -10.23 | 0.04 |
| cut3r/native / 0–40% | 48 | 100% | 0% | 0% | 4% | 12% | 9.73 | -9.73 | 0.10 |
| cut3r/native / 40–60% | 33 | 100% | 0% | 0% | 3% | 15% | 13.45 | -13.45 | 0.16 |
| cut3r/native / 60–80% | 40 | 100% | 0% | 0% | 0% | 30% | 6.00 | -6.00 | 0.17 |
| cut3r/native / 80–100% | 172 | 100% | 2% | 5% | 17% | 35% | 5.40 | -5.04 | 0.07 |
| dav2_metric/lidar / 0–40% | 48 | 100% | 2% | 4% | 25% | 48% | 4.03 | -3.53 | 0.17 |
| dav2_metric/lidar / 40–60% | 33 | 100% | 6% | 15% | 36% | 61% | 3.46 | -3.16 | 0.22 |
| dav2_metric/lidar / 60–80% | 40 | 100% | 0% | 5% | 40% | 75% | 2.43 | -1.37 | 0.25 |
| dav2_metric/lidar / 80–100% | 172 | 100% | 5% | 13% | 36% | 77% | 2.36 | -0.59 | 0.10 |
| dav2_metric/mono_depth_focal / 0–40% | 48 | 100% | 2% | 6% | 19% | 46% | 4.57 | -3.70 | 0.18 |
| dav2_metric/mono_depth_focal / 40–60% | 33 | 100% | 3% | 6% | 30% | 52% | 3.40 | -2.54 | 0.21 |
| dav2_metric/mono_depth_focal / 60–80% | 40 | 100% | 5% | 15% | 30% | 52% | 3.49 | -1.41 | 0.26 |
| dav2_metric/mono_depth_focal / 80–100% | 172 | 100% | 5% | 12% | 31% | 65% | 2.89 | -1.30 | 0.10 |
| dav2_metric/native / 0–40% | 48 | 100% | 0% | 4% | 21% | 35% | 6.40 | +4.37 | 0.24 |
| dav2_metric/native / 40–60% | 33 | 100% | 6% | 15% | 24% | 30% | 6.88 | +6.74 | 0.30 |
| dav2_metric/native / 60–80% | 40 | 100% | 0% | 5% | 10% | 32% | 6.28 | +6.27 | 0.36 |
| dav2_metric/native / 80–100% | 172 | 100% | 1% | 3% | 10% | 34% | 6.12 | +6.01 | 0.14 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 133 | 92% | 0% | 10% | 59% | 73% | 1.79 | -1.58 | 0.40 |
| lidar_oracle/native / car, moving | 42 | 95% | 0% | 17% | 62% | 93% | 1.94 | -1.84 | 0.32 |
| lidar_oracle/native / pedestrian, static | 30 | 97% | 67% | 77% | 83% | 90% | 0.12 | -0.08 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 88 | 95% | 72% | 76% | 84% | 91% | 0.15 | -0.06 | 0.08 |
| vggt/lidar / car, static | 133 | 100% | 0% | 10% | 29% | 57% | 3.47 | -3.15 | 0.28 |
| vggt/lidar / car, moving | 42 | 100% | 10% | 31% | 52% | 69% | 1.94 | -0.54 | 0.24 |
| vggt/lidar / pedestrian, static | 30 | 100% | 30% | 50% | 70% | 73% | 1.02 | +0.04 | 0.04 |
| vggt/lidar / pedestrian, moving | 88 | 100% | 18% | 32% | 52% | 73% | 1.77 | +0.38 | 0.07 |
| mast3r/lidar / car, static | 133 | 100% | 2% | 14% | 37% | 63% | 2.69 | -2.39 | 0.28 |
| mast3r/lidar / car, moving | 42 | 100% | 5% | 14% | 38% | 60% | 2.90 | +0.74 | 0.22 |
| mast3r/lidar / pedestrian, static | 30 | 100% | 23% | 40% | 73% | 83% | 1.37 | +0.14 | 0.04 |
| mast3r/lidar / pedestrian, moving | 88 | 100% | 9% | 19% | 36% | 50% | 3.96 | +1.59 | 0.08 |
| cut3r/lidar / car, static | 133 | 100% | 3% | 9% | 23% | 50% | 4.13 | -3.91 | 0.25 |
| cut3r/lidar / car, moving | 42 | 100% | 0% | 12% | 31% | 74% | 2.54 | -2.26 | 0.18 |
| cut3r/lidar / pedestrian, static | 30 | 100% | 10% | 27% | 60% | 87% | 1.86 | +1.60 | 0.05 |
| cut3r/lidar / pedestrian, moving | 88 | 100% | 34% | 48% | 58% | 73% | 1.08 | +0.04 | 0.06 |
| monst3r/lidar / car, static | 133 | 100% | 2% | 13% | 41% | 70% | 2.70 | -1.90 | 0.30 |
| monst3r/lidar / car, moving | 42 | 100% | 2% | 21% | 40% | 76% | 2.54 | -2.06 | 0.24 |
| monst3r/lidar / pedestrian, static | 30 | 100% | 3% | 7% | 47% | 67% | 2.26 | +1.95 | 0.05 |
| monst3r/lidar / pedestrian, moving | 88 | 100% | 18% | 38% | 57% | 78% | 1.53 | +0.55 | 0.06 |
| vggt/ego_or_ground / car, static | 133 | 100% | 3% | 8% | 25% | 51% | 3.77 | -3.68 | 0.27 |
| vggt/ego_or_ground / car, moving | 42 | 100% | 7% | 12% | 26% | 60% | 3.24 | -1.97 | 0.23 |
| vggt/ego_or_ground / pedestrian, static | 30 | 100% | 13% | 27% | 60% | 73% | 1.55 | -0.99 | 0.04 |
| vggt/ego_or_ground / pedestrian, moving | 88 | 100% | 10% | 27% | 47% | 66% | 2.39 | -0.50 | 0.06 |
| mast3r/ego_or_ground / car, static | 133 | 100% | 6% | 20% | 39% | 61% | 2.99 | -1.94 | 0.28 |
| mast3r/ego_or_ground / car, moving | 42 | 100% | 7% | 21% | 36% | 64% | 2.74 | -0.34 | 0.23 |
| mast3r/ego_or_ground / pedestrian, static | 30 | 100% | 10% | 20% | 53% | 83% | 1.91 | +1.22 | 0.04 |
| mast3r/ego_or_ground / pedestrian, moving | 88 | 100% | 8% | 16% | 32% | 51% | 3.63 | +1.31 | 0.08 |
| cut3r/ego_or_ground / car, static | 133 | 100% | 2% | 9% | 21% | 41% | 4.73 | -4.69 | 0.24 |
| cut3r/ego_or_ground / car, moving | 42 | 100% | 2% | 14% | 26% | 69% | 2.87 | -2.87 | 0.17 |
| cut3r/ego_or_ground / pedestrian, static | 30 | 100% | 17% | 33% | 60% | 90% | 1.49 | +0.92 | 0.05 |
| cut3r/ego_or_ground / pedestrian, moving | 88 | 100% | 24% | 41% | 56% | 70% | 1.47 | -0.68 | 0.06 |
| monst3r/ego_or_ground / car, static | 133 | 100% | 1% | 8% | 31% | 56% | 3.46 | -2.50 | 0.28 |
| monst3r/ego_or_ground / car, moving | 42 | 100% | 7% | 14% | 26% | 69% | 2.98 | -2.77 | 0.22 |
| monst3r/ego_or_ground / pedestrian, static | 30 | 100% | 7% | 10% | 43% | 67% | 2.38 | +1.92 | 0.05 |
| monst3r/ego_or_ground / pedestrian, moving | 88 | 100% | 24% | 35% | 49% | 73% | 2.06 | +0.03 | 0.06 |
| vggt/mono_depth_focal / car, static | 133 | 100% | 6% | 11% | 21% | 43% | 4.58 | -4.56 | 0.26 |
| vggt/mono_depth_focal / car, moving | 42 | 100% | 2% | 14% | 48% | 71% | 2.11 | -0.65 | 0.22 |
| vggt/mono_depth_focal / pedestrian, static | 30 | 100% | 13% | 23% | 43% | 70% | 2.43 | +1.17 | 0.04 |
| vggt/mono_depth_focal / pedestrian, moving | 88 | 100% | 10% | 24% | 49% | 65% | 2.06 | +0.02 | 0.06 |
| mast3r/mono_depth_focal / car, static | 133 | 100% | 3% | 9% | 26% | 49% | 4.08 | -3.72 | 0.26 |
| mast3r/mono_depth_focal / car, moving | 42 | 100% | 12% | 19% | 45% | 55% | 2.78 | -0.16 | 0.19 |
| mast3r/mono_depth_focal / pedestrian, static | 30 | 100% | 13% | 33% | 57% | 83% | 1.63 | +0.86 | 0.04 |
| mast3r/mono_depth_focal / pedestrian, moving | 88 | 100% | 3% | 9% | 18% | 38% | 5.69 | +0.08 | 0.05 |
| cut3r/mono_depth_focal / car, static | 133 | 100% | 5% | 15% | 26% | 47% | 4.78 | -4.43 | 0.24 |
| cut3r/mono_depth_focal / car, moving | 42 | 100% | 5% | 12% | 29% | 69% | 2.85 | -2.44 | 0.17 |
| cut3r/mono_depth_focal / pedestrian, static | 30 | 100% | 3% | 10% | 23% | 57% | 3.70 | +3.06 | 0.05 |
| cut3r/mono_depth_focal / pedestrian, moving | 88 | 100% | 12% | 39% | 53% | 61% | 1.61 | -0.13 | 0.06 |
| monst3r/mono_depth_focal / car, static | 133 | 100% | 1% | 8% | 28% | 58% | 3.27 | -2.82 | 0.28 |
| monst3r/mono_depth_focal / car, moving | 42 | 100% | 5% | 10% | 38% | 71% | 2.36 | -1.99 | 0.24 |
| monst3r/mono_depth_focal / pedestrian, static | 30 | 100% | 0% | 7% | 20% | 60% | 3.06 | +2.97 | 0.05 |
| monst3r/mono_depth_focal / pedestrian, moving | 88 | 100% | 6% | 18% | 43% | 67% | 2.27 | +0.62 | 0.06 |
| vggt/ground_plane / car, static | 133 | 100% | 0% | 0% | 7% | 26% | 6.57 | -6.57 | 0.23 |
| vggt/ground_plane / car, moving | 42 | 100% | 2% | 7% | 17% | 55% | 3.20 | -2.46 | 0.21 |
| vggt/ground_plane / pedestrian, static | 30 | 100% | 10% | 17% | 20% | 73% | 2.95 | -2.59 | 0.04 |
| vggt/ground_plane / pedestrian, moving | 88 | 100% | 9% | 30% | 42% | 67% | 2.36 | -1.09 | 0.06 |
| mast3r/ground_plane / car, static | 133 | 100% | 2% | 11% | 22% | 47% | 4.23 | -3.72 | 0.26 |
| mast3r/ground_plane / car, moving | 42 | 100% | 7% | 19% | 31% | 64% | 2.86 | -0.32 | 0.23 |
| mast3r/ground_plane / pedestrian, static | 30 | 100% | 7% | 13% | 53% | 83% | 1.87 | -1.30 | 0.04 |
| mast3r/ground_plane / pedestrian, moving | 88 | 100% | 7% | 12% | 26% | 45% | 4.31 | +1.87 | 0.08 |
| cut3r/ground_plane / car, static | 133 | 100% | 2% | 4% | 6% | 23% | 7.33 | -7.32 | 0.21 |
| cut3r/ground_plane / car, moving | 42 | 100% | 5% | 7% | 14% | 43% | 4.23 | -4.23 | 0.15 |
| cut3r/ground_plane / pedestrian, static | 30 | 100% | 7% | 13% | 37% | 80% | 2.19 | -2.15 | 0.04 |
| cut3r/ground_plane / pedestrian, moving | 88 | 100% | 22% | 33% | 44% | 64% | 2.36 | -1.36 | 0.05 |
| monst3r/ground_plane / car, static | 133 | 100% | 2% | 8% | 23% | 47% | 4.16 | -4.05 | 0.26 |
| monst3r/ground_plane / car, moving | 42 | 100% | 0% | 5% | 21% | 55% | 3.76 | -3.21 | 0.22 |
| monst3r/ground_plane / pedestrian, static | 30 | 100% | 7% | 20% | 50% | 73% | 2.07 | +1.52 | 0.05 |
| monst3r/ground_plane / pedestrian, moving | 88 | 100% | 23% | 35% | 42% | 70% | 2.45 | -0.24 | 0.06 |
| vggt/mono_depth / car, static | 133 | 100% | 4% | 6% | 17% | 41% | 4.44 | +4.00 | 0.37 |
| vggt/mono_depth / car, moving | 42 | 100% | 2% | 5% | 10% | 19% | 8.72 | +8.57 | 0.30 |
| vggt/mono_depth / pedestrian, static | 30 | 100% | 7% | 7% | 7% | 20% | 8.24 | +8.07 | 0.06 |
| vggt/mono_depth / pedestrian, moving | 88 | 100% | 2% | 9% | 14% | 32% | 4.97 | +4.97 | 0.09 |
| mast3r/mono_depth / car, static | 133 | 100% | 2% | 4% | 8% | 26% | 5.92 | +5.07 | 0.37 |
| mast3r/mono_depth / car, moving | 42 | 100% | 2% | 5% | 17% | 26% | 8.51 | +8.28 | 0.26 |
| mast3r/mono_depth / pedestrian, static | 30 | 100% | 3% | 7% | 7% | 13% | 7.60 | +7.52 | 0.06 |
| mast3r/mono_depth / pedestrian, moving | 88 | 100% | 3% | 3% | 6% | 23% | 8.49 | +8.49 | 0.07 |
| cut3r/mono_depth / car, static | 133 | 100% | 0% | 5% | 19% | 44% | 4.64 | +3.41 | 0.33 |
| cut3r/mono_depth / car, moving | 42 | 100% | 7% | 12% | 29% | 55% | 3.54 | +3.38 | 0.24 |
| cut3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 7% | 13% | 10.68 | +10.52 | 0.07 |
| cut3r/mono_depth / pedestrian, moving | 88 | 100% | 2% | 3% | 8% | 48% | 4.13 | +3.96 | 0.08 |
| monst3r/mono_depth / car, static | 133 | 100% | 0% | 3% | 9% | 27% | 5.76 | +5.39 | 0.39 |
| monst3r/mono_depth / car, moving | 42 | 100% | 2% | 17% | 33% | 48% | 5.05 | +4.21 | 0.33 |
| monst3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 3% | 3% | 10.38 | +10.37 | 0.07 |
| monst3r/mono_depth / pedestrian, moving | 88 | 100% | 7% | 9% | 15% | 32% | 5.25 | +5.25 | 0.08 |
| mast3r/native / car, static | 133 | 100% | 0% | 0% | 1% | 2% | 14.78 | -14.78 | 0.15 |
| mast3r/native / car, moving | 42 | 100% | 0% | 7% | 7% | 14% | 10.96 | -10.96 | 0.07 |
| mast3r/native / pedestrian, static | 30 | 100% | 0% | 0% | 0% | 7% | 6.69 | -6.69 | 0.02 |
| mast3r/native / pedestrian, moving | 88 | 100% | 3% | 8% | 14% | 33% | 9.89 | -9.89 | 0.02 |
| cut3r/native / car, static | 133 | 100% | 0% | 0% | 1% | 10% | 9.78 | -9.78 | 0.18 |
| cut3r/native / car, moving | 42 | 100% | 2% | 2% | 10% | 31% | 5.28 | -5.04 | 0.14 |
| cut3r/native / pedestrian, static | 30 | 100% | 0% | 7% | 20% | 67% | 3.06 | -2.79 | 0.04 |
| cut3r/native / pedestrian, moving | 88 | 100% | 3% | 7% | 24% | 43% | 4.82 | -3.83 | 0.05 |
| dav2_metric/lidar / car, static | 133 | 100% | 3% | 9% | 33% | 59% | 3.42 | -3.16 | 0.27 |
| dav2_metric/lidar / car, moving | 42 | 100% | 7% | 14% | 48% | 83% | 2.05 | -1.95 | 0.17 |
| dav2_metric/lidar / pedestrian, static | 30 | 100% | 3% | 7% | 13% | 83% | 2.99 | +2.87 | 0.05 |
| dav2_metric/lidar / pedestrian, moving | 88 | 100% | 3% | 14% | 39% | 76% | 2.28 | +1.87 | 0.07 |
| dav2_metric/mono_depth_focal / car, static | 133 | 100% | 5% | 11% | 29% | 53% | 3.70 | -3.59 | 0.25 |
| dav2_metric/mono_depth_focal / car, moving | 42 | 100% | 5% | 14% | 50% | 79% | 2.07 | -1.71 | 0.18 |
| dav2_metric/mono_depth_focal / pedestrian, static | 30 | 100% | 3% | 10% | 17% | 37% | 4.51 | +4.31 | 0.05 |
| dav2_metric/mono_depth_focal / pedestrian, moving | 88 | 100% | 2% | 8% | 24% | 65% | 3.12 | +1.31 | 0.07 |
| dav2_metric/native / car, static | 133 | 100% | 2% | 8% | 20% | 48% | 4.28 | +3.88 | 0.34 |
| dav2_metric/native / car, moving | 42 | 100% | 2% | 5% | 19% | 48% | 4.73 | +4.23 | 0.24 |
| dav2_metric/native / pedestrian, static | 30 | 100% | 0% | 0% | 0% | 0% | 12.30 | +12.30 | 0.07 |
| dav2_metric/native / pedestrian, moving | 88 | 100% | 0% | 1% | 7% | 16% | 7.04 | +7.04 | 0.09 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 35 | 97% | 63% | 80% | 97% | 97% | 0.21 | -0.15 | 0.09 |
| lidar_oracle/native / 0.5–5 m/s | 130 | 93% | 25% | 32% | 71% | 82% | 1.44 | -1.07 | 0.19 |
| lidar_oracle/native / 5 m/s and more | 128 | 94% | 23% | 31% | 60% | 80% | 1.72 | -1.37 | 0.19 |
| vggt/lidar / under 0.5 m/s | 35 | 100% | 34% | 57% | 66% | 71% | 0.67 | +0.32 | 0.11 |
| vggt/lidar / 0.5–5 m/s | 130 | 100% | 8% | 24% | 47% | 70% | 2.13 | -1.31 | 0.15 |
| vggt/lidar / 5 m/s and more | 128 | 100% | 5% | 14% | 34% | 59% | 3.11 | -2.61 | 0.12 |
| mast3r/lidar / under 0.5 m/s | 35 | 100% | 3% | 9% | 17% | 26% | 6.33 | +6.28 | 0.15 |
| mast3r/lidar / 0.5–5 m/s | 130 | 100% | 8% | 20% | 44% | 68% | 2.40 | -1.05 | 0.16 |
| mast3r/lidar / 5 m/s and more | 128 | 100% | 6% | 20% | 44% | 63% | 2.62 | -1.68 | 0.11 |
| cut3r/lidar / under 0.5 m/s | 35 | 100% | 54% | 74% | 80% | 94% | 0.39 | +0.16 | 0.10 |
| cut3r/lidar / 0.5–5 m/s | 130 | 100% | 6% | 19% | 43% | 72% | 2.45 | -1.73 | 0.15 |
| cut3r/lidar / 5 m/s and more | 128 | 100% | 8% | 12% | 23% | 48% | 4.17 | -3.40 | 0.09 |
| monst3r/lidar / under 0.5 m/s | 35 | 100% | 23% | 60% | 77% | 89% | 0.88 | +0.55 | 0.09 |
| monst3r/lidar / 0.5–5 m/s | 130 | 100% | 4% | 15% | 47% | 76% | 2.37 | -0.72 | 0.17 |
| monst3r/lidar / 5 m/s and more | 128 | 100% | 5% | 16% | 37% | 66% | 3.01 | -1.77 | 0.12 |
| vggt/ego_or_ground / under 0.5 m/s | 35 | 100% | 17% | 46% | 51% | 66% | 1.33 | -0.62 | 0.10 |
| vggt/ego_or_ground / 0.5–5 m/s | 130 | 100% | 7% | 17% | 43% | 66% | 2.36 | -1.28 | 0.15 |
| vggt/ego_or_ground / 5 m/s and more | 128 | 100% | 4% | 7% | 23% | 50% | 4.02 | -3.53 | 0.11 |
| mast3r/ego_or_ground / under 0.5 m/s | 35 | 100% | 3% | 9% | 20% | 29% | 6.29 | +6.03 | 0.15 |
| mast3r/ego_or_ground / 0.5–5 m/s | 130 | 100% | 9% | 22% | 43% | 69% | 2.45 | -0.06 | 0.15 |
| mast3r/ego_or_ground / 5 m/s and more | 128 | 100% | 6% | 19% | 38% | 61% | 2.85 | -2.00 | 0.10 |
| cut3r/ego_or_ground / under 0.5 m/s | 35 | 100% | 46% | 66% | 80% | 91% | 0.53 | -0.44 | 0.09 |
| cut3r/ego_or_ground / 0.5–5 m/s | 130 | 100% | 8% | 20% | 40% | 64% | 2.74 | -2.49 | 0.14 |
| cut3r/ego_or_ground / 5 m/s and more | 128 | 100% | 3% | 12% | 20% | 45% | 4.75 | -3.40 | 0.10 |
| monst3r/ego_or_ground / under 0.5 m/s | 35 | 100% | 43% | 66% | 77% | 86% | 0.60 | +0.01 | 0.08 |
| monst3r/ego_or_ground / 0.5–5 m/s | 130 | 100% | 2% | 8% | 32% | 63% | 3.06 | -1.79 | 0.16 |
| monst3r/ego_or_ground / 5 m/s and more | 128 | 100% | 7% | 13% | 31% | 59% | 3.37 | -2.16 | 0.11 |
| vggt/mono_depth_focal / under 0.5 m/s | 35 | 100% | 3% | 20% | 63% | 74% | 1.37 | +1.30 | 0.12 |
| vggt/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 9% | 18% | 32% | 58% | 3.25 | -2.68 | 0.15 |
| vggt/mono_depth_focal / 5 m/s and more | 128 | 100% | 7% | 13% | 31% | 49% | 4.17 | -3.51 | 0.11 |
| mast3r/mono_depth_focal / under 0.5 m/s | 35 | 100% | 3% | 9% | 11% | 23% | 7.83 | +7.82 | 0.16 |
| mast3r/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 6% | 15% | 33% | 52% | 3.59 | -2.15 | 0.14 |
| mast3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 5% | 12% | 30% | 55% | 3.53 | -2.57 | 0.11 |
| cut3r/mono_depth_focal / under 0.5 m/s | 35 | 100% | 29% | 66% | 80% | 89% | 0.76 | +0.56 | 0.11 |
| cut3r/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 5% | 21% | 34% | 58% | 3.07 | -2.10 | 0.14 |
| cut3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 3% | 9% | 22% | 44% | 4.74 | -3.81 | 0.10 |
| monst3r/mono_depth_focal / under 0.5 m/s | 35 | 100% | 14% | 26% | 71% | 89% | 1.51 | +1.12 | 0.10 |
| monst3r/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 0% | 5% | 28% | 62% | 3.09 | -1.74 | 0.17 |
| monst3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 2% | 13% | 27% | 57% | 3.22 | -2.35 | 0.11 |
| vggt/ground_plane / under 0.5 m/s | 35 | 100% | 17% | 46% | 51% | 66% | 1.33 | -0.62 | 0.10 |
| vggt/ground_plane / 0.5–5 m/s | 130 | 100% | 4% | 8% | 18% | 56% | 3.53 | -2.89 | 0.12 |
| vggt/ground_plane / 5 m/s and more | 128 | 100% | 1% | 5% | 14% | 34% | 6.28 | -5.92 | 0.10 |
| mast3r/ground_plane / under 0.5 m/s | 35 | 100% | 3% | 9% | 20% | 29% | 6.29 | +6.03 | 0.15 |
| mast3r/ground_plane / 0.5–5 m/s | 130 | 100% | 5% | 16% | 39% | 63% | 2.83 | -0.99 | 0.15 |
| mast3r/ground_plane / 5 m/s and more | 128 | 100% | 5% | 10% | 18% | 48% | 4.15 | -3.50 | 0.10 |
| cut3r/ground_plane / under 0.5 m/s | 35 | 100% | 46% | 66% | 80% | 91% | 0.53 | -0.44 | 0.09 |
| cut3r/ground_plane / 0.5–5 m/s | 130 | 100% | 5% | 10% | 18% | 51% | 3.82 | -3.76 | 0.13 |
| cut3r/ground_plane / 5 m/s and more | 128 | 100% | 2% | 4% | 10% | 24% | 6.78 | -6.69 | 0.08 |
| monst3r/ground_plane / under 0.5 m/s | 35 | 100% | 43% | 66% | 77% | 86% | 0.60 | +0.01 | 0.08 |
| monst3r/ground_plane / 0.5–5 m/s | 130 | 100% | 3% | 13% | 31% | 62% | 2.95 | -2.27 | 0.16 |
| monst3r/ground_plane / 5 m/s and more | 128 | 100% | 4% | 8% | 19% | 47% | 4.11 | -3.94 | 0.10 |
| vggt/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 0% | 11% | 5.40 | +5.16 | 0.17 |
| vggt/mono_depth / 0.5–5 m/s | 130 | 100% | 6% | 12% | 22% | 42% | 4.55 | +4.23 | 0.21 |
| vggt/mono_depth / 5 m/s and more | 128 | 100% | 2% | 4% | 9% | 30% | 5.90 | +5.54 | 0.16 |
| mast3r/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 0% | 6% | 14.95 | +14.68 | 0.22 |
| mast3r/mono_depth / 0.5–5 m/s | 130 | 100% | 2% | 6% | 13% | 31% | 5.94 | +4.74 | 0.20 |
| mast3r/mono_depth / 5 m/s and more | 128 | 100% | 3% | 3% | 5% | 22% | 6.59 | +6.21 | 0.15 |
| cut3r/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 3% | 43% | 4.15 | +4.11 | 0.15 |
| cut3r/mono_depth / 0.5–5 m/s | 130 | 100% | 2% | 6% | 17% | 45% | 4.75 | +4.12 | 0.20 |
| cut3r/mono_depth / 5 m/s and more | 128 | 100% | 2% | 5% | 18% | 42% | 4.93 | +3.73 | 0.13 |
| monst3r/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 3% | 20% | 5.22 | +5.17 | 0.13 |
| monst3r/mono_depth / 0.5–5 m/s | 130 | 100% | 3% | 11% | 22% | 41% | 5.32 | +5.15 | 0.23 |
| monst3r/mono_depth / 5 m/s and more | 128 | 100% | 2% | 4% | 9% | 20% | 6.66 | +6.42 | 0.15 |
| mast3r/native / under 0.5 m/s | 35 | 100% | 9% | 20% | 26% | 63% | 3.61 | -3.61 | 0.05 |
| mast3r/native / 0.5–5 m/s | 130 | 100% | 0% | 2% | 3% | 10% | 10.77 | -10.77 | 0.07 |
| mast3r/native / 5 m/s and more | 128 | 100% | 0% | 0% | 2% | 4% | 15.44 | -15.44 | 0.05 |
| cut3r/native / under 0.5 m/s | 35 | 100% | 6% | 14% | 54% | 80% | 1.86 | +0.69 | 0.09 |
| cut3r/native / 0.5–5 m/s | 130 | 100% | 2% | 2% | 5% | 25% | 7.14 | -7.13 | 0.10 |
| cut3r/native / 5 m/s and more | 128 | 100% | 0% | 1% | 5% | 18% | 8.35 | -7.95 | 0.09 |
| dav2_metric/lidar / under 0.5 m/s | 35 | 100% | 6% | 11% | 46% | 91% | 2.07 | +1.88 | 0.10 |
| dav2_metric/lidar / 0.5–5 m/s | 130 | 100% | 3% | 11% | 39% | 75% | 2.45 | -1.15 | 0.15 |
| dav2_metric/lidar / 5 m/s and more | 128 | 100% | 4% | 11% | 27% | 59% | 3.10 | -2.28 | 0.12 |
| dav2_metric/mono_depth_focal / under 0.5 m/s | 35 | 100% | 0% | 3% | 17% | 77% | 2.85 | +2.79 | 0.11 |
| dav2_metric/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 3% | 10% | 32% | 55% | 3.51 | -1.76 | 0.15 |
| dav2_metric/mono_depth_focal / 5 m/s and more | 128 | 100% | 6% | 13% | 29% | 58% | 3.18 | -2.67 | 0.11 |
| dav2_metric/native / under 0.5 m/s | 35 | 100% | 0% | 0% | 0% | 0% | 7.05 | +7.04 | 0.15 |
| dav2_metric/native / 0.5–5 m/s | 130 | 100% | 1% | 2% | 18% | 43% | 4.61 | +4.50 | 0.20 |
| dav2_metric/native / 5 m/s and more | 128 | 100% | 2% | 9% | 12% | 33% | 6.42 | +5.74 | 0.16 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 96% | 0% | 11% | 57% | 75% | 1.83 | -1.61 | 0.49 |
| lidar_oracle/native / up to 2% | 34 | 85% | 18% | 21% | 68% | 82% | 1.71 | -1.63 | 0.19 |
| lidar_oracle/native / over 2% | 206 | 95% | 37% | 47% | 73% | 85% | 1.00 | -0.24 | 0.13 |
| vggt/lidar / none | 53 | 100% | 0% | 11% | 36% | 55% | 3.66 | -3.66 | 0.29 |
| vggt/lidar / up to 2% | 34 | 100% | 9% | 21% | 38% | 71% | 2.62 | -2.35 | 0.16 |
| vggt/lidar / over 2% | 206 | 100% | 13% | 27% | 46% | 67% | 2.26 | -0.75 | 0.11 |
| mast3r/lidar / none | 53 | 100% | 0% | 13% | 34% | 62% | 2.95 | -2.93 | 0.28 |
| mast3r/lidar / up to 2% | 34 | 100% | 3% | 18% | 47% | 68% | 2.22 | -1.86 | 0.14 |
| mast3r/lidar / over 2% | 206 | 100% | 9% | 20% | 41% | 59% | 2.91 | -0.03 | 0.10 |
| cut3r/lidar / none | 53 | 100% | 2% | 8% | 28% | 49% | 4.17 | -4.14 | 0.25 |
| cut3r/lidar / up to 2% | 34 | 100% | 12% | 15% | 24% | 65% | 2.79 | -2.69 | 0.13 |
| cut3r/lidar / over 2% | 206 | 100% | 16% | 28% | 44% | 67% | 2.37 | -1.08 | 0.09 |
| monst3r/lidar / none | 53 | 100% | 2% | 9% | 38% | 70% | 2.78 | -2.24 | 0.32 |
| monst3r/lidar / up to 2% | 34 | 100% | 0% | 15% | 41% | 74% | 2.37 | -1.95 | 0.14 |
| monst3r/lidar / over 2% | 206 | 100% | 9% | 25% | 49% | 74% | 2.05 | +0.09 | 0.10 |
| vggt/ego_or_ground / none | 53 | 100% | 0% | 0% | 21% | 45% | 4.80 | -4.77 | 0.27 |
| vggt/ego_or_ground / up to 2% | 34 | 100% | 6% | 9% | 35% | 65% | 2.65 | -2.40 | 0.16 |
| vggt/ego_or_ground / over 2% | 206 | 100% | 9% | 21% | 39% | 62% | 2.84 | -1.25 | 0.10 |
| mast3r/ego_or_ground / none | 53 | 100% | 4% | 17% | 38% | 64% | 3.06 | -2.94 | 0.28 |
| mast3r/ego_or_ground / up to 2% | 34 | 100% | 9% | 21% | 50% | 68% | 1.95 | -1.33 | 0.14 |
| mast3r/ego_or_ground / over 2% | 206 | 100% | 8% | 19% | 36% | 59% | 3.09 | +0.17 | 0.11 |
| cut3r/ego_or_ground / none | 53 | 100% | 2% | 9% | 25% | 40% | 5.08 | -5.07 | 0.25 |
| cut3r/ego_or_ground / up to 2% | 34 | 100% | 0% | 12% | 26% | 56% | 3.63 | -3.57 | 0.13 |
| cut3r/ego_or_ground / over 2% | 206 | 100% | 14% | 27% | 41% | 65% | 2.54 | -1.81 | 0.09 |
| monst3r/ego_or_ground / none | 53 | 100% | 0% | 6% | 25% | 51% | 3.99 | -2.89 | 0.33 |
| monst3r/ego_or_ground / up to 2% | 34 | 100% | 6% | 12% | 35% | 74% | 2.56 | -2.06 | 0.14 |
| monst3r/ego_or_ground / over 2% | 206 | 100% | 12% | 21% | 40% | 66% | 2.70 | -0.57 | 0.10 |
| vggt/mono_depth_focal / none | 53 | 100% | 11% | 17% | 34% | 58% | 3.48 | -3.47 | 0.29 |
| vggt/mono_depth_focal / up to 2% | 34 | 100% | 9% | 18% | 29% | 59% | 3.60 | -3.60 | 0.16 |
| vggt/mono_depth_focal / over 2% | 206 | 100% | 6% | 16% | 37% | 55% | 3.21 | -1.39 | 0.10 |
| mast3r/mono_depth_focal / none | 53 | 100% | 4% | 11% | 40% | 62% | 3.40 | -3.39 | 0.27 |
| mast3r/mono_depth_focal / up to 2% | 34 | 100% | 9% | 9% | 21% | 62% | 3.33 | -2.57 | 0.13 |
| mast3r/mono_depth_focal / over 2% | 206 | 100% | 5% | 14% | 28% | 45% | 4.53 | -0.84 | 0.10 |
| cut3r/mono_depth_focal / none | 53 | 100% | 6% | 23% | 38% | 57% | 3.19 | -2.98 | 0.24 |
| cut3r/mono_depth_focal / up to 2% | 34 | 100% | 6% | 18% | 26% | 59% | 3.64 | -3.33 | 0.14 |
| cut3r/mono_depth_focal / over 2% | 206 | 100% | 7% | 21% | 34% | 54% | 3.34 | -1.94 | 0.09 |
| monst3r/mono_depth_focal / none | 53 | 100% | 2% | 9% | 36% | 62% | 2.71 | -2.07 | 0.34 |
| monst3r/mono_depth_focal / up to 2% | 34 | 100% | 0% | 9% | 26% | 71% | 3.00 | -2.81 | 0.14 |
| monst3r/mono_depth_focal / over 2% | 206 | 100% | 3% | 12% | 33% | 62% | 2.85 | -1.19 | 0.10 |
| vggt/ground_plane / none | 53 | 100% | 0% | 0% | 6% | 30% | 6.26 | -6.18 | 0.26 |
| vggt/ground_plane / up to 2% | 34 | 100% | 9% | 12% | 24% | 38% | 6.05 | -6.04 | 0.15 |
| vggt/ground_plane / over 2% | 206 | 100% | 4% | 15% | 23% | 53% | 3.61 | -2.81 | 0.09 |
| mast3r/ground_plane / none | 53 | 100% | 0% | 6% | 17% | 40% | 4.82 | -4.82 | 0.25 |
| mast3r/ground_plane / up to 2% | 34 | 100% | 6% | 6% | 29% | 62% | 3.06 | -2.68 | 0.14 |
| mast3r/ground_plane / over 2% | 206 | 100% | 6% | 16% | 30% | 54% | 3.65 | -0.44 | 0.11 |
| cut3r/ground_plane / none | 53 | 100% | 4% | 6% | 6% | 25% | 7.78 | -7.77 | 0.18 |
| cut3r/ground_plane / up to 2% | 34 | 100% | 0% | 0% | 0% | 18% | 6.49 | -6.48 | 0.11 |
| cut3r/ground_plane / over 2% | 206 | 100% | 11% | 18% | 30% | 53% | 3.47 | -3.01 | 0.08 |
| monst3r/ground_plane / none | 53 | 100% | 0% | 4% | 17% | 45% | 4.34 | -4.34 | 0.31 |
| monst3r/ground_plane / up to 2% | 34 | 100% | 0% | 6% | 24% | 56% | 3.49 | -3.45 | 0.14 |
| monst3r/ground_plane / over 2% | 206 | 100% | 12% | 22% | 36% | 62% | 2.95 | -2.14 | 0.09 |
| vggt/mono_depth / none | 53 | 100% | 2% | 2% | 9% | 34% | 4.83 | +4.40 | 0.39 |
| vggt/mono_depth / up to 2% | 34 | 100% | 3% | 6% | 9% | 32% | 5.53 | +5.50 | 0.22 |
| vggt/mono_depth / over 2% | 206 | 100% | 4% | 8% | 16% | 33% | 5.39 | +4.96 | 0.14 |
| mast3r/mono_depth / none | 53 | 100% | 2% | 4% | 6% | 34% | 4.95 | +4.87 | 0.37 |
| mast3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 0% | 15% | 7.04 | +7.04 | 0.19 |
| mast3r/mono_depth / over 2% | 206 | 100% | 3% | 5% | 10% | 23% | 7.52 | +6.71 | 0.14 |
| cut3r/mono_depth / none | 53 | 100% | 0% | 2% | 13% | 34% | 4.94 | +3.76 | 0.32 |
| cut3r/mono_depth / up to 2% | 34 | 100% | 0% | 3% | 18% | 47% | 5.86 | +5.82 | 0.19 |
| cut3r/mono_depth / over 2% | 206 | 100% | 2% | 6% | 16% | 45% | 4.29 | +3.99 | 0.12 |
| monst3r/mono_depth / none | 53 | 100% | 0% | 4% | 8% | 34% | 5.25 | +4.77 | 0.47 |
| monst3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 0% | 12% | 7.18 | +7.18 | 0.19 |
| monst3r/mono_depth / over 2% | 206 | 100% | 3% | 8% | 17% | 31% | 5.78 | +5.53 | 0.13 |
| mast3r/native / none | 53 | 100% | 0% | 0% | 0% | 2% | 14.88 | -14.88 | 0.15 |
| mast3r/native / up to 2% | 34 | 100% | 0% | 0% | 3% | 15% | 9.79 | -9.79 | 0.08 |
| mast3r/native / over 2% | 206 | 100% | 1% | 5% | 7% | 17% | 11.57 | -11.57 | 0.04 |
| cut3r/native / none | 53 | 100% | 0% | 0% | 0% | 11% | 13.62 | -13.61 | 0.17 |
| cut3r/native / up to 2% | 34 | 100% | 0% | 0% | 3% | 15% | 8.01 | -8.00 | 0.10 |
| cut3r/native / over 2% | 206 | 100% | 2% | 4% | 15% | 35% | 5.40 | -4.82 | 0.07 |
| dav2_metric/lidar / none | 53 | 100% | 6% | 13% | 47% | 75% | 2.11 | -1.86 | 0.28 |
| dav2_metric/lidar / up to 2% | 34 | 100% | 3% | 3% | 18% | 47% | 4.07 | -3.91 | 0.11 |
| dav2_metric/lidar / over 2% | 206 | 100% | 3% | 12% | 34% | 72% | 2.45 | +0.03 | 0.11 |
| dav2_metric/mono_depth_focal / none | 53 | 100% | 11% | 21% | 43% | 75% | 2.30 | -2.01 | 0.29 |
| dav2_metric/mono_depth_focal / up to 2% | 34 | 100% | 3% | 9% | 24% | 38% | 5.02 | -4.27 | 0.11 |
| dav2_metric/mono_depth_focal / over 2% | 206 | 100% | 2% | 8% | 26% | 58% | 3.24 | -1.46 | 0.11 |
| dav2_metric/native / none | 53 | 100% | 0% | 0% | 6% | 32% | 6.88 | +5.11 | 0.40 |
| dav2_metric/native / up to 2% | 34 | 100% | 6% | 21% | 29% | 44% | 4.38 | +4.34 | 0.16 |
| dav2_metric/native / over 2% | 206 | 100% | 1% | 3% | 13% | 32% | 6.46 | +6.30 | 0.15 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 234 | 93% | 27% | 37% | 69% | 82% | 1.47 | -1.03 | 0.17 |
| lidar_oracle/native / night | 59 | 97% | 32% | 39% | 71% | 85% | 1.35 | -0.26 | 0.13 |
| vggt/lidar / day | 234 | 100% | 11% | 25% | 43% | 62% | 2.61 | -1.45 | 0.14 |
| vggt/lidar / night | 59 | 100% | 5% | 19% | 44% | 78% | 2.29 | -1.25 | 0.11 |
| mast3r/lidar / day | 234 | 100% | 7% | 20% | 43% | 63% | 2.56 | -1.02 | 0.13 |
| mast3r/lidar / night | 59 | 100% | 3% | 14% | 32% | 51% | 3.91 | -1.18 | 0.10 |
| cut3r/lidar / day | 234 | 100% | 14% | 23% | 38% | 63% | 2.82 | -1.97 | 0.12 |
| cut3r/lidar / night | 59 | 100% | 8% | 22% | 39% | 66% | 2.42 | -2.08 | 0.11 |
| monst3r/lidar / day | 234 | 100% | 6% | 20% | 46% | 72% | 2.33 | -0.99 | 0.13 |
| monst3r/lidar / night | 59 | 100% | 10% | 24% | 47% | 78% | 2.44 | -0.16 | 0.12 |
| vggt/ego_or_ground / day | 234 | 100% | 8% | 16% | 35% | 59% | 3.09 | -2.24 | 0.13 |
| vggt/ego_or_ground / night | 59 | 100% | 3% | 15% | 37% | 61% | 3.39 | +0.08 | 0.11 |
| mast3r/ego_or_ground / day | 234 | 100% | 7% | 20% | 39% | 62% | 2.64 | -1.04 | 0.14 |
| mast3r/ego_or_ground / night | 59 | 100% | 8% | 17% | 34% | 56% | 3.75 | +0.88 | 0.11 |
| cut3r/ego_or_ground / day | 234 | 100% | 10% | 23% | 37% | 58% | 3.06 | -2.27 | 0.11 |
| cut3r/ego_or_ground / night | 59 | 100% | 10% | 19% | 32% | 64% | 2.92 | -2.83 | 0.10 |
| monst3r/ego_or_ground / day | 234 | 100% | 10% | 18% | 39% | 65% | 2.57 | -1.79 | 0.12 |
| monst3r/ego_or_ground / night | 59 | 100% | 7% | 15% | 29% | 59% | 3.40 | -0.80 | 0.11 |
| vggt/mono_depth_focal / day | 234 | 100% | 8% | 17% | 38% | 57% | 3.31 | -1.65 | 0.14 |
| vggt/mono_depth_focal / night | 59 | 100% | 7% | 15% | 27% | 53% | 3.92 | -3.59 | 0.09 |
| mast3r/mono_depth_focal / day | 234 | 100% | 6% | 15% | 34% | 57% | 3.37 | -1.21 | 0.14 |
| mast3r/mono_depth_focal / night | 59 | 100% | 2% | 3% | 12% | 20% | 7.64 | -6.01 | 0.08 |
| cut3r/mono_depth_focal / day | 234 | 100% | 7% | 23% | 37% | 58% | 3.19 | -1.94 | 0.12 |
| cut3r/mono_depth_focal / night | 59 | 100% | 5% | 14% | 24% | 46% | 4.73 | -4.56 | 0.09 |
| monst3r/mono_depth_focal / day | 234 | 100% | 3% | 11% | 35% | 65% | 2.72 | -1.25 | 0.13 |
| monst3r/mono_depth_focal / night | 59 | 100% | 0% | 10% | 27% | 53% | 3.94 | -2.95 | 0.10 |
| vggt/ground_plane / day | 234 | 100% | 5% | 11% | 19% | 42% | 5.13 | -4.34 | 0.12 |
| vggt/ground_plane / night | 59 | 100% | 2% | 15% | 24% | 68% | 3.01 | -2.56 | 0.11 |
| mast3r/ground_plane / day | 234 | 100% | 5% | 11% | 26% | 52% | 3.74 | -2.37 | 0.13 |
| mast3r/ground_plane / night | 59 | 100% | 5% | 19% | 32% | 54% | 3.58 | +2.45 | 0.12 |
| cut3r/ground_plane / day | 234 | 100% | 9% | 14% | 21% | 45% | 4.62 | -4.39 | 0.10 |
| cut3r/ground_plane / night | 59 | 100% | 7% | 15% | 24% | 39% | 4.60 | -4.33 | 0.11 |
| monst3r/ground_plane / day | 234 | 100% | 8% | 17% | 32% | 60% | 3.12 | -2.40 | 0.13 |
| monst3r/ground_plane / night | 59 | 100% | 10% | 19% | 25% | 51% | 3.92 | -3.59 | 0.09 |
| vggt/mono_depth / day | 234 | 100% | 2% | 3% | 9% | 30% | 5.53 | +5.35 | 0.19 |
| vggt/mono_depth / night | 59 | 100% | 8% | 20% | 31% | 44% | 4.27 | +3.63 | 0.12 |
| mast3r/mono_depth / day | 234 | 100% | 2% | 3% | 6% | 21% | 7.13 | +6.83 | 0.19 |
| mast3r/mono_depth / night | 59 | 100% | 5% | 8% | 15% | 36% | 5.27 | -0.51 | 0.11 |
| cut3r/mono_depth / day | 234 | 100% | 1% | 4% | 15% | 41% | 4.85 | +4.23 | 0.16 |
| cut3r/mono_depth / night | 59 | 100% | 5% | 8% | 19% | 54% | 3.82 | +3.44 | 0.12 |
| monst3r/mono_depth / day | 234 | 100% | 1% | 5% | 9% | 24% | 6.43 | +6.01 | 0.18 |
| monst3r/mono_depth / night | 59 | 100% | 7% | 14% | 32% | 49% | 4.14 | +4.14 | 0.14 |
| mast3r/native / day | 234 | 100% | 1% | 4% | 7% | 17% | 9.83 | -9.83 | 0.07 |
| mast3r/native / night | 59 | 100% | 0% | 0% | 0% | 0% | 18.52 | -18.52 | 0.03 |
| cut3r/native / day | 234 | 100% | 2% | 4% | 13% | 35% | 5.96 | -5.28 | 0.10 |
| cut3r/native / night | 59 | 100% | 0% | 0% | 2% | 5% | 9.78 | -9.78 | 0.07 |
| dav2_metric/lidar / day | 234 | 100% | 4% | 9% | 34% | 69% | 2.58 | -1.56 | 0.12 |
| dav2_metric/lidar / night | 59 | 100% | 3% | 19% | 39% | 73% | 2.58 | +0.01 | 0.13 |
| dav2_metric/mono_depth_focal / day | 234 | 100% | 5% | 11% | 29% | 60% | 3.20 | -1.57 | 0.13 |
| dav2_metric/mono_depth_focal / night | 59 | 100% | 2% | 10% | 29% | 54% | 3.26 | -2.70 | 0.11 |
| dav2_metric/native / day | 234 | 100% | 2% | 5% | 12% | 31% | 6.52 | +6.27 | 0.18 |
| dav2_metric/native / night | 59 | 100% | 0% | 3% | 19% | 42% | 4.69 | +4.55 | 0.15 |

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 175 | 93% | 11% | 45% | 74% | 78% | 1.01 | -0.64 | 0.41 |
| lidar_oracle/native / pedestrian | 118 | 96% | 69% | 80% | 85% | 91% | 0.32 | +0.27 | 0.07 |
| vggt/lidar / car | 175 | 100% | 13% | 25% | 49% | 66% | 2.11 | -1.60 | 0.29 |
| vggt/lidar / pedestrian | 118 | 100% | 19% | 37% | 56% | 72% | 1.49 | +0.59 | 0.07 |
| mast3r/lidar / car | 175 | 100% | 13% | 26% | 49% | 68% | 2.12 | -0.91 | 0.28 |
| mast3r/lidar / pedestrian | 118 | 100% | 11% | 23% | 41% | 60% | 2.56 | +1.09 | 0.07 |
| cut3r/lidar / car | 175 | 100% | 5% | 17% | 38% | 59% | 2.93 | -2.36 | 0.25 |
| cut3r/lidar / pedestrian | 118 | 100% | 18% | 42% | 56% | 75% | 1.70 | +0.54 | 0.05 |
| monst3r/lidar / car | 175 | 100% | 9% | 25% | 50% | 76% | 2.01 | -0.97 | 0.29 |
| monst3r/lidar / pedestrian | 118 | 100% | 11% | 24% | 47% | 74% | 2.08 | +1.29 | 0.06 |
| vggt/ego_or_ground / car | 175 | 100% | 6% | 15% | 36% | 60% | 2.82 | -2.13 | 0.26 |
| vggt/ego_or_ground / pedestrian | 118 | 100% | 17% | 33% | 49% | 69% | 2.01 | -0.22 | 0.06 |
| mast3r/ego_or_ground / car | 175 | 100% | 11% | 27% | 46% | 64% | 2.38 | -0.47 | 0.28 |
| mast3r/ego_or_ground / pedestrian | 118 | 100% | 8% | 19% | 40% | 59% | 2.89 | +1.62 | 0.07 |
| cut3r/ego_or_ground / car | 175 | 100% | 7% | 17% | 34% | 57% | 3.34 | -3.14 | 0.23 |
| cut3r/ego_or_ground / pedestrian | 118 | 100% | 28% | 37% | 59% | 75% | 1.42 | -0.11 | 0.05 |
| monst3r/ego_or_ground / car | 175 | 100% | 5% | 21% | 41% | 68% | 2.53 | -1.55 | 0.28 |
| monst3r/ego_or_ground / pedestrian | 118 | 100% | 17% | 26% | 43% | 71% | 2.22 | +0.86 | 0.06 |
| vggt/mono_depth_focal / car | 175 | 100% | 9% | 18% | 33% | 59% | 3.23 | -2.61 | 0.26 |
| vggt/mono_depth_focal / pedestrian | 118 | 100% | 8% | 20% | 47% | 67% | 2.28 | +0.73 | 0.06 |
| mast3r/mono_depth_focal / car | 175 | 100% | 9% | 21% | 34% | 59% | 3.22 | -1.73 | 0.26 |
| mast3r/mono_depth_focal / pedestrian | 118 | 100% | 10% | 14% | 28% | 50% | 3.99 | +0.92 | 0.05 |
| cut3r/mono_depth_focal / car | 175 | 100% | 7% | 16% | 37% | 58% | 3.13 | -2.33 | 0.24 |
| cut3r/mono_depth_focal / pedestrian | 118 | 100% | 10% | 23% | 45% | 58% | 2.65 | +0.83 | 0.06 |
| monst3r/mono_depth_focal / car | 175 | 100% | 9% | 25% | 43% | 69% | 2.38 | -1.60 | 0.29 |
| monst3r/mono_depth_focal / pedestrian | 118 | 100% | 5% | 13% | 37% | 64% | 2.87 | +1.48 | 0.06 |
| vggt/ground_plane / car | 175 | 100% | 3% | 7% | 23% | 40% | 5.08 | -4.58 | 0.24 |
| vggt/ground_plane / pedestrian | 118 | 100% | 17% | 30% | 42% | 69% | 2.47 | -1.04 | 0.06 |
| mast3r/ground_plane / car | 175 | 100% | 6% | 14% | 34% | 55% | 3.47 | -1.85 | 0.26 |
| mast3r/ground_plane / pedestrian | 118 | 100% | 8% | 17% | 32% | 58% | 3.35 | +1.15 | 0.07 |
| cut3r/ground_plane / car | 175 | 100% | 1% | 3% | 18% | 36% | 5.37 | -5.22 | 0.21 |
| cut3r/ground_plane / pedestrian | 118 | 100% | 23% | 32% | 49% | 71% | 2.03 | -1.68 | 0.05 |
| monst3r/ground_plane / car | 175 | 100% | 6% | 14% | 38% | 62% | 3.22 | -2.91 | 0.27 |
| monst3r/ground_plane / pedestrian | 118 | 100% | 15% | 28% | 42% | 69% | 2.57 | +0.42 | 0.06 |
| vggt/mono_depth / car | 175 | 100% | 1% | 3% | 9% | 27% | 5.94 | +5.56 | 0.35 |
| vggt/mono_depth / pedestrian | 118 | 100% | 2% | 8% | 13% | 25% | 5.80 | +5.73 | 0.09 |
| mast3r/mono_depth / car | 175 | 100% | 0% | 3% | 7% | 19% | 7.18 | +6.54 | 0.36 |
| mast3r/mono_depth / pedestrian | 118 | 100% | 2% | 3% | 7% | 18% | 8.11 | +7.94 | 0.07 |
| cut3r/mono_depth / car | 175 | 100% | 3% | 7% | 14% | 37% | 4.97 | +4.39 | 0.33 |
| cut3r/mono_depth / pedestrian | 118 | 100% | 2% | 3% | 7% | 32% | 4.88 | +4.76 | 0.08 |
| monst3r/mono_depth / car | 175 | 100% | 1% | 1% | 7% | 22% | 6.61 | +6.35 | 0.39 |
| monst3r/mono_depth / pedestrian | 118 | 100% | 4% | 6% | 11% | 22% | 6.90 | +6.85 | 0.08 |
| mast3r/native / car | 175 | 100% | 1% | 1% | 3% | 6% | 13.22 | -13.22 | 0.16 |
| mast3r/native / pedestrian | 118 | 100% | 3% | 5% | 13% | 28% | 9.01 | -9.01 | 0.02 |
| cut3r/native / car | 175 | 100% | 1% | 2% | 8% | 21% | 8.09 | -8.02 | 0.18 |
| cut3r/native / pedestrian | 118 | 100% | 3% | 8% | 22% | 52% | 3.71 | -2.82 | 0.05 |
| dav2_metric/lidar / car | 175 | 100% | 7% | 26% | 47% | 71% | 2.26 | -1.60 | 0.26 |
| dav2_metric/lidar / pedestrian | 118 | 100% | 4% | 9% | 24% | 78% | 2.70 | +2.50 | 0.06 |
| dav2_metric/mono_depth_focal / car | 175 | 100% | 7% | 23% | 45% | 65% | 2.45 | -1.81 | 0.25 |
| dav2_metric/mono_depth_focal / pedestrian | 118 | 100% | 3% | 10% | 20% | 58% | 3.49 | +2.42 | 0.06 |
| dav2_metric/native / car | 175 | 100% | 1% | 5% | 11% | 33% | 5.26 | +4.89 | 0.34 |
| dav2_metric/native / pedestrian | 118 | 100% | 1% | 1% | 4% | 11% | 8.33 | +8.19 | 0.09 |

95% intervals from 1000 bootstrap resamples of the 47 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 45% [37%, 53%] | 74% [68%, 80%] | 78% [73%, 84%] | 1.01 [0.95, 1.06] |
| lidar_oracle/native / pedestrian | 80% [71%, 87%] | 85% [76%, 92%] | 91% [85%, 96%] | 0.32 [0.29, 0.37] |
| vggt/lidar / car | 25% [19%, 32%] | 49% [41%, 56%] | 66% [58%, 73%] | 2.11 [1.68, 2.79] |
| vggt/lidar / pedestrian | 37% [24%, 50%] | 56% [41%, 71%] | 72% [59%, 84%] | 1.49 [1.02, 2.73] |
| mast3r/lidar / car | 26% [19%, 34%] | 49% [41%, 58%] | 68% [61%, 75%] | 2.12 [1.63, 2.97] |
| mast3r/lidar / pedestrian | 23% [11%, 34%] | 41% [27%, 52%] | 60% [45%, 71%] | 2.56 [1.89, 4.76] |
| cut3r/lidar / car | 17% [12%, 24%] | 38% [31%, 46%] | 59% [51%, 68%] | 2.93 [2.33, 3.79] |
| cut3r/lidar / pedestrian | 42% [30%, 59%] | 56% [44%, 71%] | 75% [64%, 87%] | 1.70 [0.74, 2.47] |
| monst3r/lidar / car | 25% [19%, 32%] | 50% [43%, 57%] | 76% [70%, 82%] | 2.01 [1.76, 2.25] |
| monst3r/lidar / pedestrian | 24% [15%, 34%] | 47% [36%, 63%] | 74% [64%, 83%] | 2.08 [1.38, 2.61] |
| vggt/ego_or_ground / car | 15% [9%, 22%] | 36% [28%, 44%] | 60% [52%, 68%] | 2.82 [2.40, 3.83] |
| vggt/ego_or_ground / pedestrian | 33% [19%, 48%] | 49% [35%, 63%] | 69% [54%, 82%] | 2.01 [1.06, 3.66] |
| mast3r/ego_or_ground / car | 27% [19%, 36%] | 46% [37%, 57%] | 64% [56%, 72%] | 2.38 [1.64, 3.21] |
| mast3r/ego_or_ground / pedestrian | 19% [10%, 27%] | 40% [30%, 50%] | 59% [44%, 70%] | 2.89 [2.08, 4.77] |
| cut3r/ego_or_ground / car | 17% [11%, 24%] | 34% [27%, 43%] | 57% [48%, 65%] | 3.34 [2.66, 4.21] |
| cut3r/ego_or_ground / pedestrian | 37% [25%, 53%] | 59% [45%, 73%] | 75% [64%, 87%] | 1.42 [0.76, 2.19] |
| monst3r/ego_or_ground / car | 21% [15%, 28%] | 41% [34%, 48%] | 68% [61%, 75%] | 2.53 [2.03, 3.19] |
| monst3r/ego_or_ground / pedestrian | 26% [14%, 41%] | 43% [32%, 56%] | 71% [60%, 82%] | 2.22 [1.80, 3.40] |
| vggt/mono_depth_focal / car | 18% [11%, 24%] | 33% [24%, 42%] | 59% [51%, 67%] | 3.23 [2.62, 3.94] |
| vggt/mono_depth_focal / pedestrian | 20% [11%, 30%] | 47% [36%, 61%] | 67% [52%, 81%] | 2.28 [1.67, 3.64] |
| mast3r/mono_depth_focal / car | 21% [14%, 30%] | 34% [25%, 43%] | 59% [49%, 69%] | 3.22 [2.48, 4.24] |
| mast3r/mono_depth_focal / pedestrian | 14% [5%, 22%] | 28% [11%, 42%] | 50% [32%, 66%] | 3.99 [2.93, 7.30] |
| cut3r/mono_depth_focal / car | 16% [11%, 22%] | 37% [29%, 45%] | 58% [49%, 68%] | 3.13 [2.19, 4.17] |
| cut3r/mono_depth_focal / pedestrian | 23% [14%, 36%] | 45% [31%, 64%] | 58% [44%, 76%] | 2.65 [1.22, 4.44] |
| monst3r/mono_depth_focal / car | 25% [18%, 33%] | 43% [36%, 51%] | 69% [61%, 76%] | 2.38 [1.91, 3.04] |
| monst3r/mono_depth_focal / pedestrian | 13% [6%, 21%] | 37% [23%, 54%] | 64% [53%, 76%] | 2.87 [1.91, 3.62] |
| vggt/ground_plane / car | 7% [3%, 11%] | 23% [15%, 31%] | 40% [31%, 49%] | 5.08 [4.15, 6.14] |
| vggt/ground_plane / pedestrian | 30% [18%, 46%] | 42% [31%, 57%] | 69% [55%, 81%] | 2.47 [1.42, 3.23] |
| mast3r/ground_plane / car | 14% [7%, 22%] | 34% [25%, 45%] | 55% [46%, 66%] | 3.47 [2.57, 4.58] |
| mast3r/ground_plane / pedestrian | 17% [7%, 27%] | 32% [20%, 43%] | 58% [44%, 70%] | 3.35 [2.47, 4.71] |
| cut3r/ground_plane / car | 3% [1%, 6%] | 18% [11%, 27%] | 36% [28%, 47%] | 5.37 [4.42, 7.08] |
| cut3r/ground_plane / pedestrian | 32% [19%, 50%] | 49% [34%, 64%] | 71% [59%, 83%] | 2.03 [0.97, 2.73] |
| monst3r/ground_plane / car | 14% [8%, 23%] | 38% [29%, 48%] | 62% [53%, 71%] | 3.22 [2.29, 3.78] |
| monst3r/ground_plane / pedestrian | 28% [17%, 42%] | 42% [28%, 56%] | 69% [58%, 80%] | 2.57 [1.58, 3.25] |
| vggt/mono_depth / car | 3% [1%, 7%] | 9% [3%, 17%] | 27% [17%, 38%] | 5.94 [5.03, 6.91] |
| vggt/mono_depth / pedestrian | 8% [2%, 14%] | 13% [5%, 21%] | 25% [13%, 37%] | 5.80 [4.89, 8.33] |
| mast3r/mono_depth / car | 3% [1%, 6%] | 7% [2%, 13%] | 19% [13%, 26%] | 7.18 [6.08, 7.89] |
| mast3r/mono_depth / pedestrian | 3% [1%, 6%] | 7% [3%, 12%] | 18% [9%, 29%] | 8.11 [5.99, 11.17] |
| cut3r/mono_depth / car | 7% [2%, 12%] | 14% [9%, 21%] | 37% [27%, 46%] | 4.97 [4.27, 6.01] |
| cut3r/mono_depth / pedestrian | 3% [0%, 6%] | 7% [0%, 17%] | 32% [19%, 48%] | 4.88 [4.06, 8.99] |
| monst3r/mono_depth / car | 1% [0%, 2%] | 7% [3%, 11%] | 22% [16%, 29%] | 6.61 [5.97, 7.41] |
| monst3r/mono_depth / pedestrian | 6% [1%, 11%] | 11% [2%, 22%] | 22% [10%, 37%] | 6.90 [5.00, 9.82] |
| mast3r/native / car | 1% [0%, 2%] | 3% [0%, 6%] | 6% [1%, 11%] | 13.22 [10.96, 14.53] |
| mast3r/native / pedestrian | 5% [1%, 11%] | 13% [5%, 24%] | 28% [13%, 49%] | 9.01 [4.46, 14.30] |
| cut3r/native / car | 2% [0%, 5%] | 8% [3%, 13%] | 21% [13%, 28%] | 8.09 [7.04, 9.57] |
| cut3r/native / pedestrian | 8% [4%, 15%] | 22% [12%, 36%] | 52% [33%, 70%] | 3.71 [2.52, 6.29] |
| dav2_metric/lidar / car | 26% [18%, 34%] | 47% [39%, 56%] | 71% [63%, 80%] | 2.26 [1.61, 2.82] |
| dav2_metric/lidar / pedestrian | 9% [3%, 15%] | 24% [17%, 30%] | 78% [67%, 86%] | 2.70 [2.50, 3.09] |
| dav2_metric/mono_depth_focal / car | 23% [16%, 31%] | 45% [36%, 54%] | 65% [57%, 74%] | 2.45 [1.80, 3.22] |
| dav2_metric/mono_depth_focal / pedestrian | 10% [3%, 18%] | 20% [8%, 34%] | 58% [42%, 73%] | 3.49 [2.91, 4.61] |
| dav2_metric/native / car | 5% [1%, 8%] | 11% [5%, 17%] | 33% [23%, 42%] | 5.26 [4.49, 6.33] |
| dav2_metric/native / pedestrian | 1% [0%, 3%] | 4% [1%, 8%] | 11% [3%, 21%] | 8.33 [7.00, 11.35] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt/lidar − mast3r/lidar / car | +0 [-11, +10] | -0.01 [-0.80, +0.80] |
| vggt/lidar − mast3r/lidar / pedestrian | +15 [+1, +31] | -1.08 [-2.97, +0.24] |
| vggt/lidar − cut3r/lidar / car | +11 [+3, +19] | -0.82 [-1.59, -0.00] |
| vggt/lidar − cut3r/lidar / pedestrian | +0 [-20, +19] | -0.22 [-0.98, +1.47] |
| vggt/lidar − monst3r/lidar / car | -1 [-10, +7] | +0.10 [-0.29, +0.78] |
| vggt/lidar − monst3r/lidar / pedestrian | +8 [-9, +25] | -0.60 [-1.01, +0.67] |
| vggt/lidar − dav2_metric/lidar / car | +1 [-6, +9] | -0.15 [-0.72, +0.54] |
| vggt/lidar − dav2_metric/lidar / pedestrian | +32 [+14, +51] | -1.21 [-1.83, +0.08] |
| mast3r/lidar − cut3r/lidar / car | +11 [+4, +19] | -0.81 [-1.49, -0.04] |
| mast3r/lidar − cut3r/lidar / pedestrian | -15 [-40, +7] | +0.86 [-0.39, +3.78] |
| mast3r/lidar − monst3r/lidar / car | -1 [-6, +4] | +0.11 [-0.24, +0.79] |
| mast3r/lidar − monst3r/lidar / pedestrian | -7 [-33, +12] | +0.48 [-0.45, +3.03] |
| mast3r/lidar − dav2_metric/lidar / car | +1 [-9, +13] | -0.14 [-0.96, +0.85] |
| mast3r/lidar − dav2_metric/lidar / pedestrian | +17 [+3, +30] | -0.14 [-1.04, +1.99] |
| cut3r/lidar − monst3r/lidar / car | -12 [-18, -6] | +0.93 [+0.43, +1.68] |
| cut3r/lidar − monst3r/lidar / pedestrian | +8 [-2, +20] | -0.38 [-1.14, +0.28] |
| cut3r/lidar − dav2_metric/lidar / car | -10 [-18, -1] | +0.67 [-0.08, +1.53] |
| cut3r/lidar − dav2_metric/lidar / pedestrian | +32 [+17, +49] | -1.00 [-1.92, -0.25] |
| monst3r/lidar − dav2_metric/lidar / car | +2 [-8, +13] | -0.25 [-0.92, +0.35] |
| monst3r/lidar − dav2_metric/lidar / pedestrian | +24 [+9, +41] | -0.62 [-1.33, -0.10] |
| vggt/ego_or_ground − mast3r/ego_or_ground / car | -10 [-19, +1] | +0.44 [-0.33, +1.51] |
| vggt/ego_or_ground − mast3r/ego_or_ground / pedestrian | +9 [-7, +26] | -0.88 [-2.95, +0.87] |
| vggt/ego_or_ground − cut3r/ego_or_ground / car | +2 [-7, +11] | -0.52 [-1.19, +0.46] |
| vggt/ego_or_ground − cut3r/ego_or_ground / pedestrian | -10 [-21, -1] | +0.59 [-0.07, +2.05] |
| vggt/ego_or_ground − monst3r/ego_or_ground / car | -5 [-13, +3] | +0.29 [-0.33, +1.22] |
| vggt/ego_or_ground − monst3r/ego_or_ground / pedestrian | +6 [-10, +22] | -0.21 [-1.27, +1.32] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / car | +11 [+2, +22] | -0.96 [-1.94, +0.03] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / pedestrian | -19 [-39, -1] | +1.47 [+0.01, +3.81] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / car | +5 [-3, +12] | -0.15 [-0.82, +0.39] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | -3 [-21, +12] | +0.67 [-0.95, +2.82] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / car | -7 [-15, +2] | +0.81 [-0.03, +1.70] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | +16 [+5, +28] | -0.80 [-1.80, -0.25] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / car | -1 [-11, +8] | +0.01 [-0.88, +0.67] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / pedestrian | +19 [+2, +42] | -1.71 [-4.70, -0.17] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / car | -4 [-13, +5] | +0.10 [-0.98, +0.96] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | +3 [-12, +14] | -0.37 [-2.00, +1.27] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / car | -11 [-18, -3] | +0.85 [+0.24, +1.50] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | +10 [-2, +22] | -0.60 [-1.30, +0.92] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / car | -12 [-20, -6] | +0.78 [+0.15, +1.49] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +27 [+11, +44] | -1.22 [-2.46, +0.46] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / car | -3 [-13, +6] | +0.09 [-0.91, +1.25] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | -17 [-46, +4] | +1.34 [-0.99, +5.17] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / car | -10 [-16, -3] | +0.84 [+0.30, +1.65] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | -9 [-36, +14] | +1.12 [-0.33, +4.59] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -11 [-21, -1] | +0.77 [-0.05, +1.82] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +8 [-11, +25] | +0.50 [-1.37, +3.75] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / car | -7 [-14, +1] | +0.75 [-0.12, +1.66] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | +8 [-2, +18] | -0.22 [-1.11, +1.23] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -8 [-15, -1] | +0.68 [-0.14, +1.72] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +25 [+8, +46] | -0.84 [-2.26, +1.14] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -1 [-9, +7] | -0.07 [-0.82, +0.65] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +17 [+3, +36] | -0.62 [-1.62, +0.34] |
| vggt/ground_plane − mast3r/ground_plane / car | -11 [-21, -2] | +1.61 [+0.44, +2.79] |
| vggt/ground_plane − mast3r/ground_plane / pedestrian | +10 [-7, +31] | -0.88 [-2.99, +0.27] |
| vggt/ground_plane − cut3r/ground_plane / car | +5 [-4, +13] | -0.29 [-2.07, +0.89] |
| vggt/ground_plane − cut3r/ground_plane / pedestrian | -7 [-20, +11] | +0.44 [-0.63, +1.35] |
| vggt/ground_plane − monst3r/ground_plane / car | -15 [-24, -6] | +1.85 [+0.91, +2.96] |
| vggt/ground_plane − monst3r/ground_plane / pedestrian | +0 [-15, +19] | -0.10 [-1.14, +0.89] |
| mast3r/ground_plane − cut3r/ground_plane / car | +17 [+8, +26] | -1.90 [-3.41, -0.98] |
| mast3r/ground_plane − cut3r/ground_plane / pedestrian | -17 [-35, -2] | +1.33 [+0.11, +3.59] |
| mast3r/ground_plane − monst3r/ground_plane / car | -3 [-13, +5] | +0.24 [-0.40, +1.14] |
| mast3r/ground_plane − monst3r/ground_plane / pedestrian | -10 [-27, +5] | +0.78 [-0.17, +2.79] |
| cut3r/ground_plane − monst3r/ground_plane / car | -20 [-27, -13] | +2.14 [+1.41, +3.70] |
| cut3r/ground_plane − monst3r/ground_plane / pedestrian | +7 [-2, +17] | -0.55 [-1.06, +0.08] |
| vggt/mono_depth − mast3r/mono_depth / car | +2 [-4, +11] | -1.24 [-2.04, -0.24] |
| vggt/mono_depth − mast3r/mono_depth / pedestrian | +6 [-2, +14] | -2.31 [-5.77, +0.31] |
| vggt/mono_depth − cut3r/mono_depth / car | -5 [-13, +3] | +0.98 [-0.21, +2.03] |
| vggt/mono_depth − cut3r/mono_depth / pedestrian | +6 [+0, +12] | +0.92 [-2.02, +2.46] |
| vggt/mono_depth − monst3r/mono_depth / car | +2 [-4, +9] | -0.67 [-1.68, +0.31] |
| vggt/mono_depth − monst3r/mono_depth / pedestrian | +2 [-5, +8] | -1.10 [-2.76, +0.81] |
| mast3r/mono_depth − cut3r/mono_depth / car | -7 [-15, -1] | +2.22 [+0.97, +2.86] |
| mast3r/mono_depth − cut3r/mono_depth / pedestrian | +0 [-9, +8] | +3.23 [-0.43, +6.22] |
| mast3r/mono_depth − monst3r/mono_depth / car | +0 [-5, +7] | +0.57 [-0.23, +1.13] |
| mast3r/mono_depth − monst3r/mono_depth / pedestrian | -4 [-12, +3] | +1.21 [-1.23, +4.85] |
| cut3r/mono_depth − monst3r/mono_depth / car | +7 [+1, +15] | -1.65 [-2.62, -0.56] |
| cut3r/mono_depth − monst3r/mono_depth / pedestrian | -4 [-11, +2] | -2.02 [-2.86, +0.13] |
| mast3r/native − cut3r/native / car | -5 [-10, -1] | +5.13 [+3.15, +6.34] |
| mast3r/native − cut3r/native / pedestrian | -9 [-21, +1] | +5.30 [+1.59, +8.16] |
| mast3r/native − dav2_metric/native / car | -8 [-15, -1] | +7.96 [+5.58, +9.30] |
| mast3r/native − dav2_metric/native / pedestrian | +8 [-1, +21] | +0.68 [-5.26, +5.90] |
| cut3r/native − dav2_metric/native / car | -3 [-11, +6] | +2.83 [+1.45, +4.14] |
| cut3r/native − dav2_metric/native / pedestrian | +18 [+6, +33] | -4.62 [-7.71, -1.37] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 23 | 100% | 78% | 96% | 100% | 100% | 0.30 | +0.24 | 0.08 |
| lidar_oracle/native / 10–20 | 72 | 100% | 47% | 79% | 93% | 99% | 0.53 | +0.01 | 0.16 |
| lidar_oracle/native / 20–30 | 106 | 97% | 35% | 58% | 81% | 86% | 0.81 | -0.03 | 0.18 |
| lidar_oracle/native / 30–50 | 92 | 84% | 14% | 34% | 59% | 64% | 1.19 | -0.60 | 0.36 |
| vggt/lidar / 0–10 | 23 | 100% | 22% | 48% | 74% | 74% | 1.09 | +1.09 | 0.08 |
| vggt/lidar / 10–20 | 72 | 100% | 33% | 67% | 78% | 86% | 0.78 | +0.29 | 0.13 |
| vggt/lidar / 20–30 | 106 | 100% | 11% | 18% | 50% | 74% | 2.01 | -0.89 | 0.12 |
| vggt/lidar / 30–50 | 92 | 100% | 4% | 11% | 27% | 47% | 4.41 | -3.80 | 0.17 |
| mast3r/lidar / 0–10 | 23 | 100% | 4% | 17% | 30% | 43% | 4.92 | +4.92 | 0.10 |
| mast3r/lidar / 10–20 | 72 | 100% | 22% | 42% | 64% | 78% | 1.21 | +0.31 | 0.15 |
| mast3r/lidar / 20–30 | 106 | 100% | 13% | 27% | 51% | 69% | 1.95 | -0.20 | 0.10 |
| mast3r/lidar / 30–50 | 92 | 100% | 5% | 10% | 28% | 55% | 3.51 | -2.34 | 0.20 |
| cut3r/lidar / 0–10 | 23 | 100% | 30% | 96% | 100% | 100% | 0.57 | +0.52 | 0.06 |
| cut3r/lidar / 10–20 | 72 | 100% | 19% | 46% | 79% | 97% | 1.10 | +0.04 | 0.13 |
| cut3r/lidar / 20–30 | 106 | 100% | 8% | 19% | 37% | 70% | 2.73 | -1.33 | 0.12 |
| cut3r/lidar / 30–50 | 92 | 100% | 1% | 5% | 14% | 28% | 5.63 | -5.34 | 0.13 |
| monst3r/lidar / 0–10 | 23 | 100% | 17% | 61% | 87% | 96% | 0.94 | +0.94 | 0.06 |
| monst3r/lidar / 10–20 | 72 | 100% | 17% | 35% | 72% | 94% | 1.47 | +0.39 | 0.13 |
| monst3r/lidar / 20–30 | 106 | 100% | 8% | 23% | 46% | 73% | 2.05 | +0.05 | 0.14 |
| monst3r/lidar / 30–50 | 92 | 100% | 3% | 10% | 24% | 58% | 3.62 | -2.40 | 0.16 |
| vggt/ego_or_ground / 0–10 | 23 | 100% | 43% | 70% | 70% | 74% | 0.53 | +0.19 | 0.07 |
| vggt/ego_or_ground / 10–20 | 72 | 100% | 17% | 39% | 65% | 85% | 1.32 | -0.41 | 0.13 |
| vggt/ego_or_ground / 20–30 | 106 | 100% | 8% | 16% | 43% | 63% | 2.61 | -1.20 | 0.13 |
| vggt/ego_or_ground / 30–50 | 92 | 100% | 0% | 4% | 13% | 45% | 4.47 | -3.88 | 0.17 |
| mast3r/ego_or_ground / 0–10 | 23 | 100% | 4% | 17% | 39% | 43% | 4.81 | +4.81 | 0.10 |
| mast3r/ego_or_ground / 10–20 | 72 | 100% | 12% | 35% | 58% | 75% | 1.73 | +0.57 | 0.15 |
| mast3r/ego_or_ground / 20–30 | 106 | 100% | 10% | 28% | 49% | 70% | 2.14 | +0.13 | 0.11 |
| mast3r/ego_or_ground / 30–50 | 92 | 100% | 8% | 12% | 26% | 48% | 4.10 | -2.78 | 0.20 |
| cut3r/ego_or_ground / 0–10 | 23 | 100% | 65% | 78% | 100% | 100% | 0.39 | -0.02 | 0.06 |
| cut3r/ego_or_ground / 10–20 | 72 | 100% | 22% | 42% | 78% | 96% | 1.32 | -0.31 | 0.12 |
| cut3r/ego_or_ground / 20–30 | 106 | 100% | 11% | 19% | 34% | 64% | 3.11 | -2.01 | 0.11 |
| cut3r/ego_or_ground / 30–50 | 92 | 100% | 2% | 7% | 16% | 30% | 6.01 | -5.86 | 0.13 |
| monst3r/ego_or_ground / 0–10 | 23 | 100% | 39% | 78% | 91% | 96% | 0.60 | +0.51 | 0.06 |
| monst3r/ego_or_ground / 10–20 | 72 | 100% | 10% | 25% | 65% | 94% | 1.53 | -0.14 | 0.13 |
| monst3r/ego_or_ground / 20–30 | 106 | 100% | 8% | 21% | 39% | 69% | 2.62 | -0.30 | 0.13 |
| monst3r/ego_or_ground / 30–50 | 92 | 100% | 4% | 11% | 15% | 43% | 4.54 | -3.77 | 0.15 |
| vggt/mono_depth_focal / 0–10 | 23 | 100% | 4% | 22% | 70% | 74% | 1.67 | +1.66 | 0.09 |
| vggt/mono_depth_focal / 10–20 | 72 | 100% | 14% | 35% | 64% | 88% | 1.34 | +0.80 | 0.12 |
| vggt/mono_depth_focal / 20–30 | 106 | 100% | 9% | 18% | 37% | 70% | 2.87 | -1.75 | 0.12 |
| vggt/mono_depth_focal / 30–50 | 92 | 100% | 3% | 7% | 13% | 30% | 5.90 | -5.84 | 0.16 |
| mast3r/mono_depth_focal / 0–10 | 23 | 100% | 4% | 9% | 22% | 39% | 5.93 | +5.93 | 0.11 |
| mast3r/mono_depth_focal / 10–20 | 72 | 100% | 19% | 38% | 54% | 71% | 1.71 | +0.24 | 0.12 |
| mast3r/mono_depth_focal / 20–30 | 106 | 100% | 11% | 17% | 32% | 63% | 3.09 | -0.91 | 0.11 |
| mast3r/mono_depth_focal / 30–50 | 92 | 100% | 1% | 7% | 15% | 38% | 5.30 | -4.51 | 0.20 |
| cut3r/mono_depth_focal / 0–10 | 23 | 100% | 13% | 48% | 91% | 100% | 1.08 | +0.90 | 0.07 |
| cut3r/mono_depth_focal / 10–20 | 72 | 100% | 12% | 31% | 69% | 86% | 1.41 | +0.32 | 0.14 |
| cut3r/mono_depth_focal / 20–30 | 106 | 100% | 10% | 19% | 36% | 61% | 3.03 | -1.51 | 0.12 |
| cut3r/mono_depth_focal / 30–50 | 92 | 100% | 1% | 2% | 9% | 21% | 7.23 | -6.80 | 0.12 |
| monst3r/mono_depth_focal / 0–10 | 23 | 100% | 4% | 22% | 83% | 96% | 1.41 | +1.41 | 0.07 |
| monst3r/mono_depth_focal / 10–20 | 72 | 100% | 18% | 40% | 65% | 93% | 1.29 | +0.09 | 0.13 |
| monst3r/mono_depth_focal / 20–30 | 106 | 100% | 5% | 16% | 37% | 65% | 2.52 | -1.03 | 0.13 |
| monst3r/mono_depth_focal / 30–50 | 92 | 100% | 3% | 9% | 16% | 41% | 4.71 | -3.97 | 0.16 |
| vggt/ground_plane / 0–10 | 23 | 100% | 43% | 70% | 74% | 74% | 0.53 | +0.19 | 0.07 |
| vggt/ground_plane / 10–20 | 72 | 100% | 11% | 25% | 51% | 86% | 1.93 | -1.58 | 0.12 |
| vggt/ground_plane / 20–30 | 106 | 100% | 7% | 12% | 28% | 53% | 3.92 | -3.56 | 0.12 |
| vggt/ground_plane / 30–50 | 92 | 100% | 0% | 0% | 7% | 17% | 8.64 | -8.42 | 0.15 |
| mast3r/ground_plane / 0–10 | 23 | 100% | 9% | 22% | 39% | 43% | 4.81 | +4.81 | 0.10 |
| mast3r/ground_plane / 10–20 | 72 | 100% | 10% | 25% | 54% | 75% | 1.79 | -0.58 | 0.14 |
| mast3r/ground_plane / 20–30 | 106 | 100% | 8% | 15% | 36% | 71% | 2.80 | -0.50 | 0.11 |
| mast3r/ground_plane / 30–50 | 92 | 100% | 2% | 5% | 13% | 28% | 6.03 | -4.73 | 0.19 |
| cut3r/ground_plane / 0–10 | 23 | 100% | 65% | 78% | 100% | 100% | 0.39 | -0.10 | 0.06 |
| cut3r/ground_plane / 10–20 | 72 | 100% | 12% | 18% | 56% | 85% | 1.84 | -1.75 | 0.11 |
| cut3r/ground_plane / 20–30 | 106 | 100% | 2% | 8% | 19% | 45% | 4.58 | -4.15 | 0.10 |
| cut3r/ground_plane / 30–50 | 92 | 100% | 2% | 4% | 7% | 16% | 10.37 | -10.37 | 0.12 |
| monst3r/ground_plane / 0–10 | 23 | 100% | 39% | 74% | 96% | 96% | 0.62 | +0.50 | 0.06 |
| monst3r/ground_plane / 10–20 | 72 | 100% | 18% | 32% | 68% | 94% | 1.59 | -0.39 | 0.13 |
| monst3r/ground_plane / 20–30 | 106 | 100% | 5% | 12% | 31% | 67% | 3.20 | -1.93 | 0.13 |
| monst3r/ground_plane / 30–50 | 92 | 100% | 2% | 5% | 13% | 32% | 6.32 | -6.29 | 0.14 |
| vggt/mono_depth / 0–10 | 23 | 100% | 0% | 0% | 4% | 17% | 4.95 | +4.95 | 0.12 |
| vggt/mono_depth / 10–20 | 72 | 100% | 0% | 3% | 8% | 25% | 5.69 | +5.69 | 0.17 |
| vggt/mono_depth / 20–30 | 106 | 100% | 0% | 7% | 10% | 27% | 6.47 | +6.08 | 0.17 |
| vggt/mono_depth / 30–50 | 92 | 100% | 3% | 7% | 14% | 28% | 6.41 | +5.63 | 0.21 |
| mast3r/mono_depth / 0–10 | 23 | 100% | 0% | 0% | 0% | 13% | 11.17 | +11.17 | 0.16 |
| mast3r/mono_depth / 10–20 | 72 | 100% | 1% | 4% | 10% | 28% | 5.53 | +5.52 | 0.16 |
| mast3r/mono_depth / 20–30 | 106 | 100% | 0% | 1% | 4% | 13% | 7.56 | +7.17 | 0.14 |
| mast3r/mono_depth / 30–50 | 92 | 100% | 1% | 5% | 10% | 18% | 7.97 | +7.55 | 0.27 |
| cut3r/mono_depth / 0–10 | 23 | 100% | 4% | 4% | 4% | 48% | 4.03 | +4.03 | 0.09 |
| cut3r/mono_depth / 10–20 | 72 | 100% | 1% | 3% | 7% | 33% | 5.03 | +5.02 | 0.19 |
| cut3r/mono_depth / 20–30 | 106 | 100% | 1% | 4% | 8% | 24% | 7.23 | +6.09 | 0.16 |
| cut3r/mono_depth / 30–50 | 92 | 100% | 4% | 9% | 21% | 46% | 4.47 | +2.92 | 0.17 |
| monst3r/mono_depth / 0–10 | 23 | 100% | 0% | 0% | 4% | 26% | 4.65 | +4.65 | 0.09 |
| monst3r/mono_depth / 10–20 | 72 | 100% | 0% | 1% | 14% | 33% | 5.55 | +5.55 | 0.17 |
| monst3r/mono_depth / 20–30 | 106 | 100% | 3% | 3% | 6% | 19% | 7.32 | +6.87 | 0.18 |
| monst3r/mono_depth / 30–50 | 92 | 100% | 3% | 4% | 9% | 16% | 8.93 | +8.05 | 0.21 |
| mast3r/native / 0–10 | 23 | 100% | 13% | 13% | 26% | 74% | 2.85 | -2.84 | 0.04 |
| mast3r/native / 10–20 | 72 | 100% | 3% | 6% | 14% | 28% | 5.48 | -5.48 | 0.06 |
| mast3r/native / 20–30 | 106 | 100% | 0% | 0% | 3% | 5% | 12.96 | -12.96 | 0.05 |
| mast3r/native / 30–50 | 92 | 100% | 0% | 0% | 1% | 1% | 18.97 | -18.97 | 0.10 |
| cut3r/native / 0–10 | 23 | 100% | 4% | 17% | 61% | 100% | 1.74 | +1.03 | 0.08 |
| cut3r/native / 10–20 | 72 | 100% | 1% | 8% | 26% | 72% | 2.86 | -2.68 | 0.09 |
| cut3r/native / 20–30 | 106 | 100% | 1% | 3% | 4% | 16% | 7.19 | -6.81 | 0.10 |
| cut3r/native / 30–50 | 92 | 100% | 1% | 1% | 3% | 5% | 12.58 | -12.56 | 0.09 |
| dav2_metric/lidar / 0–10 | 23 | 100% | 0% | 4% | 35% | 96% | 2.22 | +2.22 | 0.09 |
| dav2_metric/lidar / 10–20 | 72 | 100% | 10% | 38% | 51% | 86% | 1.48 | +1.15 | 0.13 |
| dav2_metric/lidar / 20–30 | 106 | 100% | 8% | 22% | 47% | 87% | 2.22 | -0.39 | 0.13 |
| dav2_metric/lidar / 30–50 | 92 | 100% | 2% | 5% | 17% | 45% | 4.63 | -4.48 | 0.15 |
| dav2_metric/mono_depth_focal / 0–10 | 23 | 100% | 0% | 9% | 13% | 91% | 3.10 | +3.10 | 0.10 |
| dav2_metric/mono_depth_focal / 10–20 | 72 | 100% | 12% | 36% | 56% | 69% | 1.43 | +0.88 | 0.13 |
| dav2_metric/mono_depth_focal / 20–30 | 106 | 100% | 6% | 16% | 42% | 75% | 2.51 | -1.14 | 0.14 |
| dav2_metric/mono_depth_focal / 30–50 | 92 | 100% | 1% | 8% | 16% | 34% | 5.66 | -5.66 | 0.13 |
| dav2_metric/native / 0–10 | 23 | 100% | 0% | 0% | 0% | 9% | 7.01 | +7.01 | 0.14 |
| dav2_metric/native / 10–20 | 72 | 100% | 0% | 0% | 3% | 26% | 6.62 | +6.62 | 0.18 |
| dav2_metric/native / 20–30 | 106 | 100% | 1% | 1% | 4% | 17% | 7.16 | +6.67 | 0.19 |
| dav2_metric/native / 30–50 | 92 | 100% | 2% | 9% | 20% | 34% | 5.71 | +5.46 | 0.18 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 48 | 83% | 10% | 23% | 44% | 58% | 1.91 | -0.86 | 0.18 |
| lidar_oracle/native / 40–60% | 33 | 91% | 15% | 42% | 67% | 73% | 1.04 | -0.19 | 0.46 |
| lidar_oracle/native / 60–80% | 40 | 88% | 30% | 68% | 78% | 78% | 0.59 | -0.11 | 0.30 |
| lidar_oracle/native / 80–100% | 172 | 99% | 47% | 70% | 91% | 94% | 0.57 | +0.14 | 0.13 |
| vggt/lidar / 0–40% | 48 | 100% | 4% | 15% | 31% | 46% | 4.22 | -3.65 | 0.17 |
| vggt/lidar / 40–60% | 33 | 100% | 12% | 12% | 33% | 52% | 3.90 | -3.23 | 0.30 |
| vggt/lidar / 60–80% | 40 | 100% | 18% | 40% | 65% | 75% | 1.40 | -0.66 | 0.25 |
| vggt/lidar / 80–100% | 172 | 100% | 19% | 35% | 58% | 76% | 1.43 | +0.08 | 0.10 |
| mast3r/lidar / 0–40% | 48 | 100% | 4% | 8% | 21% | 54% | 3.79 | -2.23 | 0.18 |
| mast3r/lidar / 40–60% | 33 | 100% | 9% | 15% | 24% | 52% | 3.70 | -3.48 | 0.30 |
| mast3r/lidar / 60–80% | 40 | 100% | 12% | 38% | 70% | 80% | 1.49 | -0.34 | 0.24 |
| mast3r/lidar / 80–100% | 172 | 100% | 15% | 28% | 51% | 67% | 1.97 | +0.31 | 0.10 |
| cut3r/lidar / 0–40% | 48 | 100% | 4% | 8% | 17% | 42% | 5.32 | -3.37 | 0.16 |
| cut3r/lidar / 40–60% | 33 | 100% | 9% | 21% | 24% | 45% | 4.83 | -4.72 | 0.22 |
| cut3r/lidar / 60–80% | 40 | 100% | 10% | 22% | 42% | 70% | 2.33 | -0.79 | 0.24 |
| cut3r/lidar / 80–100% | 172 | 100% | 12% | 35% | 58% | 76% | 1.63 | -0.46 | 0.09 |
| monst3r/lidar / 0–40% | 48 | 100% | 6% | 10% | 23% | 60% | 3.28 | -1.35 | 0.15 |
| monst3r/lidar / 40–60% | 33 | 100% | 9% | 18% | 42% | 64% | 2.84 | -0.75 | 0.32 |
| monst3r/lidar / 60–80% | 40 | 100% | 5% | 20% | 48% | 82% | 2.03 | +0.20 | 0.25 |
| monst3r/lidar / 80–100% | 172 | 100% | 12% | 31% | 58% | 80% | 1.66 | +0.18 | 0.10 |
| vggt/ego_or_ground / 0–40% | 48 | 100% | 2% | 8% | 19% | 44% | 4.99 | -4.24 | 0.14 |
| vggt/ego_or_ground / 40–60% | 33 | 100% | 0% | 6% | 27% | 39% | 4.51 | -4.40 | 0.34 |
| vggt/ego_or_ground / 60–80% | 40 | 100% | 10% | 22% | 50% | 78% | 2.04 | -1.14 | 0.24 |
| vggt/ego_or_ground / 80–100% | 172 | 100% | 15% | 29% | 48% | 70% | 2.05 | -0.56 | 0.10 |
| mast3r/ego_or_ground / 0–40% | 48 | 100% | 4% | 6% | 25% | 48% | 4.59 | -2.06 | 0.18 |
| mast3r/ego_or_ground / 40–60% | 33 | 100% | 9% | 12% | 21% | 45% | 4.78 | -2.65 | 0.30 |
| mast3r/ego_or_ground / 60–80% | 40 | 100% | 5% | 28% | 55% | 82% | 1.79 | -0.08 | 0.26 |
| mast3r/ego_or_ground / 80–100% | 172 | 100% | 12% | 30% | 50% | 65% | 1.99 | +0.57 | 0.10 |
| cut3r/ego_or_ground / 0–40% | 48 | 100% | 2% | 4% | 17% | 35% | 5.40 | -4.34 | 0.14 |
| cut3r/ego_or_ground / 40–60% | 33 | 100% | 9% | 12% | 21% | 36% | 6.75 | -6.70 | 0.20 |
| cut3r/ego_or_ground / 60–80% | 40 | 100% | 10% | 32% | 50% | 72% | 1.87 | -0.99 | 0.23 |
| cut3r/ego_or_ground / 80–100% | 172 | 100% | 22% | 32% | 55% | 76% | 1.84 | -1.01 | 0.09 |
| monst3r/ego_or_ground / 0–40% | 48 | 100% | 6% | 12% | 17% | 52% | 3.79 | -2.25 | 0.14 |
| monst3r/ego_or_ground / 40–60% | 33 | 100% | 0% | 15% | 36% | 48% | 4.07 | -1.25 | 0.30 |
| monst3r/ego_or_ground / 60–80% | 40 | 100% | 8% | 20% | 42% | 80% | 2.14 | -0.84 | 0.25 |
| monst3r/ego_or_ground / 80–100% | 172 | 100% | 13% | 28% | 50% | 76% | 2.02 | -0.34 | 0.10 |
| vggt/mono_depth_focal / 0–40% | 48 | 100% | 0% | 4% | 21% | 46% | 5.27 | -4.65 | 0.16 |
| vggt/mono_depth_focal / 40–60% | 33 | 100% | 3% | 9% | 24% | 45% | 4.44 | -4.33 | 0.27 |
| vggt/mono_depth_focal / 60–80% | 40 | 100% | 5% | 20% | 40% | 70% | 2.60 | -1.22 | 0.24 |
| vggt/mono_depth_focal / 80–100% | 172 | 100% | 12% | 24% | 46% | 68% | 2.38 | -0.16 | 0.10 |
| mast3r/mono_depth_focal / 0–40% | 48 | 100% | 4% | 6% | 15% | 42% | 4.59 | -3.25 | 0.17 |
| mast3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 9% | 15% | 48% | 4.16 | -3.92 | 0.29 |
| mast3r/mono_depth_focal / 60–80% | 40 | 100% | 10% | 28% | 52% | 72% | 1.89 | -0.52 | 0.24 |
| mast3r/mono_depth_focal / 80–100% | 172 | 100% | 13% | 21% | 34% | 56% | 3.19 | -0.10 | 0.09 |
| cut3r/mono_depth_focal / 0–40% | 48 | 100% | 6% | 6% | 17% | 35% | 5.16 | -4.12 | 0.14 |
| cut3r/mono_depth_focal / 40–60% | 33 | 100% | 3% | 6% | 21% | 42% | 4.82 | -4.71 | 0.22 |
| cut3r/mono_depth_focal / 60–80% | 40 | 100% | 10% | 22% | 38% | 55% | 2.81 | -0.12 | 0.23 |
| cut3r/mono_depth_focal / 80–100% | 172 | 100% | 9% | 24% | 51% | 67% | 1.96 | -0.76 | 0.09 |
| monst3r/mono_depth_focal / 0–40% | 48 | 100% | 2% | 8% | 19% | 52% | 3.70 | -2.49 | 0.15 |
| monst3r/mono_depth_focal / 40–60% | 33 | 100% | 3% | 15% | 30% | 55% | 3.76 | -1.64 | 0.30 |
| monst3r/mono_depth_focal / 60–80% | 40 | 100% | 10% | 30% | 45% | 72% | 2.64 | -0.17 | 0.25 |
| monst3r/mono_depth_focal / 80–100% | 172 | 100% | 9% | 22% | 48% | 72% | 2.07 | -0.54 | 0.10 |
| vggt/ground_plane / 0–40% | 48 | 100% | 4% | 10% | 15% | 29% | 6.14 | -6.13 | 0.14 |
| vggt/ground_plane / 40–60% | 33 | 100% | 0% | 0% | 15% | 24% | 7.39 | -7.38 | 0.24 |
| vggt/ground_plane / 60–80% | 40 | 100% | 8% | 10% | 25% | 52% | 3.95 | -2.85 | 0.21 |
| vggt/ground_plane / 80–100% | 172 | 100% | 12% | 22% | 40% | 63% | 2.70 | -1.71 | 0.09 |
| mast3r/ground_plane / 0–40% | 48 | 100% | 2% | 6% | 12% | 38% | 6.04 | -3.33 | 0.17 |
| mast3r/ground_plane / 40–60% | 33 | 100% | 3% | 3% | 18% | 36% | 6.44 | -5.69 | 0.28 |
| mast3r/ground_plane / 60–80% | 40 | 100% | 5% | 20% | 42% | 72% | 2.55 | -1.20 | 0.23 |
| mast3r/ground_plane / 80–100% | 172 | 100% | 9% | 19% | 40% | 62% | 2.68 | +0.08 | 0.10 |
| cut3r/ground_plane / 0–40% | 48 | 100% | 0% | 4% | 10% | 23% | 6.02 | -5.78 | 0.13 |
| cut3r/ground_plane / 40–60% | 33 | 100% | 3% | 6% | 21% | 30% | 9.29 | -9.27 | 0.17 |
| cut3r/ground_plane / 60–80% | 40 | 100% | 0% | 5% | 20% | 50% | 4.15 | -4.13 | 0.18 |
| cut3r/ground_plane / 80–100% | 172 | 100% | 16% | 22% | 40% | 62% | 2.74 | -2.34 | 0.08 |
| monst3r/ground_plane / 0–40% | 48 | 100% | 4% | 12% | 23% | 46% | 4.41 | -3.75 | 0.14 |
| monst3r/ground_plane / 40–60% | 33 | 100% | 3% | 12% | 33% | 48% | 4.98 | -3.24 | 0.27 |
| monst3r/ground_plane / 60–80% | 40 | 100% | 8% | 18% | 42% | 68% | 2.59 | -1.35 | 0.24 |
| monst3r/ground_plane / 80–100% | 172 | 100% | 13% | 24% | 45% | 73% | 2.45 | -1.42 | 0.09 |
| vggt/mono_depth / 0–40% | 48 | 100% | 0% | 6% | 12% | 38% | 4.81 | +3.71 | 0.22 |
| vggt/mono_depth / 40–60% | 33 | 100% | 0% | 6% | 21% | 36% | 5.60 | +5.47 | 0.38 |
| vggt/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 8% | 20% | 6.50 | +6.47 | 0.32 |
| vggt/mono_depth / 80–100% | 172 | 100% | 1% | 5% | 9% | 23% | 6.03 | +5.96 | 0.13 |
| mast3r/mono_depth / 0–40% | 48 | 100% | 0% | 2% | 10% | 25% | 7.79 | +5.08 | 0.23 |
| mast3r/mono_depth / 40–60% | 33 | 100% | 0% | 0% | 6% | 18% | 5.90 | +5.68 | 0.39 |
| mast3r/mono_depth / 60–80% | 40 | 100% | 0% | 2% | 5% | 12% | 7.01 | +6.78 | 0.33 |
| mast3r/mono_depth / 80–100% | 172 | 100% | 1% | 4% | 6% | 18% | 7.62 | +7.52 | 0.13 |
| cut3r/mono_depth / 0–40% | 48 | 100% | 2% | 4% | 6% | 38% | 5.85 | +3.13 | 0.19 |
| cut3r/mono_depth / 40–60% | 33 | 100% | 6% | 15% | 27% | 42% | 4.73 | +3.22 | 0.30 |
| cut3r/mono_depth / 60–80% | 40 | 100% | 2% | 2% | 10% | 28% | 6.60 | +6.55 | 0.31 |
| cut3r/mono_depth / 80–100% | 172 | 100% | 2% | 4% | 10% | 34% | 4.62 | +4.59 | 0.12 |
| monst3r/mono_depth / 0–40% | 48 | 100% | 2% | 2% | 4% | 27% | 8.71 | +6.61 | 0.21 |
| monst3r/mono_depth / 40–60% | 33 | 100% | 3% | 3% | 6% | 15% | 7.83 | +7.78 | 0.41 |
| monst3r/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 5% | 15% | 7.85 | +7.83 | 0.34 |
| monst3r/mono_depth / 80–100% | 172 | 100% | 1% | 2% | 11% | 24% | 6.04 | +5.97 | 0.13 |
| mast3r/native / 0–40% | 48 | 100% | 0% | 0% | 4% | 10% | 16.92 | -16.92 | 0.09 |
| mast3r/native / 40–60% | 33 | 100% | 0% | 0% | 0% | 3% | 15.14 | -15.14 | 0.15 |
| mast3r/native / 60–80% | 40 | 100% | 0% | 0% | 2% | 10% | 8.27 | -8.27 | 0.16 |
| mast3r/native / 80–100% | 172 | 100% | 3% | 4% | 10% | 19% | 9.69 | -9.68 | 0.04 |
| cut3r/native / 0–40% | 48 | 100% | 0% | 0% | 8% | 17% | 9.07 | -9.07 | 0.11 |
| cut3r/native / 40–60% | 33 | 100% | 0% | 3% | 3% | 15% | 12.47 | -12.47 | 0.16 |
| cut3r/native / 60–80% | 40 | 100% | 0% | 0% | 12% | 32% | 5.11 | -5.10 | 0.17 |
| cut3r/native / 80–100% | 172 | 100% | 2% | 8% | 17% | 41% | 4.92 | -4.30 | 0.07 |
| dav2_metric/lidar / 0–40% | 48 | 100% | 0% | 2% | 31% | 60% | 3.29 | -2.55 | 0.18 |
| dav2_metric/lidar / 40–60% | 33 | 100% | 9% | 21% | 33% | 67% | 2.68 | -2.18 | 0.23 |
| dav2_metric/lidar / 60–80% | 40 | 100% | 10% | 35% | 48% | 75% | 2.37 | -0.39 | 0.25 |
| dav2_metric/lidar / 80–100% | 172 | 100% | 6% | 20% | 38% | 79% | 2.50 | +0.26 | 0.10 |
| dav2_metric/mono_depth_focal / 0–40% | 48 | 100% | 0% | 4% | 21% | 48% | 4.10 | -2.73 | 0.18 |
| dav2_metric/mono_depth_focal / 40–60% | 33 | 100% | 6% | 15% | 36% | 61% | 3.60 | -1.56 | 0.22 |
| dav2_metric/mono_depth_focal / 60–80% | 40 | 100% | 8% | 20% | 42% | 55% | 3.02 | -0.43 | 0.27 |
| dav2_metric/mono_depth_focal / 80–100% | 172 | 100% | 6% | 22% | 37% | 68% | 2.90 | -0.46 | 0.10 |
| dav2_metric/native / 0–40% | 48 | 100% | 4% | 6% | 12% | 33% | 7.27 | +5.30 | 0.25 |
| dav2_metric/native / 40–60% | 33 | 100% | 3% | 12% | 21% | 30% | 7.85 | +7.72 | 0.31 |
| dav2_metric/native / 60–80% | 40 | 100% | 0% | 0% | 10% | 18% | 6.64 | +6.64 | 0.37 |
| dav2_metric/native / 80–100% | 172 | 100% | 0% | 1% | 4% | 22% | 6.56 | +6.46 | 0.14 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 133 | 92% | 11% | 45% | 69% | 74% | 1.01 | -0.60 | 0.41 |
| lidar_oracle/native / car, moving | 42 | 95% | 14% | 43% | 90% | 93% | 1.01 | -0.87 | 0.34 |
| lidar_oracle/native / pedestrian, static | 30 | 97% | 70% | 83% | 87% | 90% | 0.31 | +0.26 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 88 | 95% | 69% | 78% | 84% | 91% | 0.32 | +0.28 | 0.08 |
| vggt/lidar / car, static | 133 | 100% | 13% | 25% | 44% | 64% | 2.49 | -2.17 | 0.30 |
| vggt/lidar / car, moving | 42 | 100% | 14% | 26% | 62% | 71% | 1.39 | +0.43 | 0.25 |
| vggt/lidar / pedestrian, static | 30 | 100% | 30% | 47% | 67% | 73% | 1.12 | +0.38 | 0.05 |
| vggt/lidar / pedestrian, moving | 88 | 100% | 15% | 34% | 52% | 72% | 1.88 | +0.72 | 0.07 |
| mast3r/lidar / car, static | 133 | 100% | 15% | 28% | 51% | 71% | 1.93 | -1.41 | 0.29 |
| mast3r/lidar / car, moving | 42 | 100% | 7% | 19% | 40% | 57% | 2.77 | +1.72 | 0.24 |
| mast3r/lidar / pedestrian, static | 30 | 100% | 23% | 37% | 67% | 83% | 1.32 | +0.48 | 0.05 |
| mast3r/lidar / pedestrian, moving | 88 | 100% | 7% | 18% | 32% | 52% | 3.79 | +1.92 | 0.08 |
| cut3r/lidar / car, static | 133 | 100% | 5% | 14% | 33% | 55% | 3.22 | -2.93 | 0.26 |
| cut3r/lidar / car, moving | 42 | 100% | 5% | 26% | 52% | 74% | 1.93 | -1.28 | 0.19 |
| cut3r/lidar / pedestrian, static | 30 | 100% | 13% | 23% | 43% | 87% | 2.20 | +1.94 | 0.05 |
| cut3r/lidar / pedestrian, moving | 88 | 100% | 19% | 49% | 60% | 72% | 1.06 | +0.38 | 0.06 |
| monst3r/lidar / car, static | 133 | 100% | 8% | 26% | 47% | 74% | 2.08 | -0.92 | 0.30 |
| monst3r/lidar / car, moving | 42 | 100% | 10% | 24% | 57% | 81% | 1.86 | -1.08 | 0.26 |
| monst3r/lidar / pedestrian, static | 30 | 100% | 3% | 3% | 20% | 67% | 2.60 | +2.29 | 0.05 |
| monst3r/lidar / pedestrian, moving | 88 | 100% | 14% | 31% | 57% | 76% | 1.55 | +0.89 | 0.06 |
| vggt/ego_or_ground / car, static | 133 | 100% | 7% | 14% | 35% | 59% | 3.02 | -2.70 | 0.28 |
| vggt/ego_or_ground / car, moving | 42 | 100% | 5% | 17% | 38% | 64% | 2.48 | -0.99 | 0.23 |
| vggt/ego_or_ground / pedestrian, static | 30 | 100% | 20% | 30% | 60% | 73% | 1.65 | -0.65 | 0.04 |
| vggt/ego_or_ground / pedestrian, moving | 88 | 100% | 16% | 34% | 45% | 67% | 2.30 | -0.16 | 0.07 |
| mast3r/ego_or_ground / car, static | 133 | 100% | 13% | 28% | 45% | 66% | 2.42 | -0.96 | 0.30 |
| mast3r/ego_or_ground / car, moving | 42 | 100% | 5% | 26% | 48% | 57% | 2.23 | +0.64 | 0.24 |
| mast3r/ego_or_ground / pedestrian, static | 30 | 100% | 7% | 20% | 47% | 80% | 2.08 | +1.56 | 0.04 |
| mast3r/ego_or_ground / pedestrian, moving | 88 | 100% | 8% | 18% | 38% | 52% | 3.61 | +1.65 | 0.08 |
| cut3r/ego_or_ground / car, static | 133 | 100% | 5% | 17% | 30% | 50% | 3.92 | -3.71 | 0.25 |
| cut3r/ego_or_ground / car, moving | 42 | 100% | 12% | 17% | 48% | 76% | 2.01 | -1.89 | 0.18 |
| cut3r/ego_or_ground / pedestrian, static | 30 | 100% | 17% | 20% | 60% | 87% | 1.58 | +1.26 | 0.05 |
| cut3r/ego_or_ground / pedestrian, moving | 88 | 100% | 32% | 43% | 59% | 72% | 1.34 | -0.34 | 0.06 |
| monst3r/ego_or_ground / car, static | 133 | 100% | 5% | 21% | 39% | 63% | 2.98 | -1.52 | 0.29 |
| monst3r/ego_or_ground / car, moving | 42 | 100% | 7% | 21% | 48% | 83% | 2.09 | -1.79 | 0.24 |
| monst3r/ego_or_ground / pedestrian, static | 30 | 100% | 7% | 7% | 27% | 67% | 2.72 | +2.26 | 0.05 |
| monst3r/ego_or_ground / pedestrian, moving | 88 | 100% | 20% | 33% | 49% | 73% | 2.10 | +0.37 | 0.06 |
| vggt/mono_depth_focal / car, static | 133 | 100% | 5% | 15% | 28% | 55% | 3.61 | -3.58 | 0.27 |
| vggt/mono_depth_focal / car, moving | 42 | 100% | 19% | 26% | 48% | 71% | 2.29 | +0.33 | 0.24 |
| vggt/mono_depth_focal / pedestrian, static | 30 | 100% | 7% | 20% | 37% | 70% | 2.77 | +1.51 | 0.04 |
| vggt/mono_depth_focal / pedestrian, moving | 88 | 100% | 8% | 20% | 51% | 66% | 1.98 | +0.36 | 0.07 |
| mast3r/mono_depth_focal / car, static | 133 | 100% | 8% | 17% | 32% | 60% | 3.23 | -2.74 | 0.28 |
| mast3r/mono_depth_focal / car, moving | 42 | 100% | 12% | 33% | 40% | 55% | 2.96 | +0.82 | 0.20 |
| mast3r/mono_depth_focal / pedestrian, static | 30 | 100% | 20% | 27% | 57% | 87% | 1.80 | +1.20 | 0.04 |
| mast3r/mono_depth_focal / pedestrian, moving | 88 | 100% | 7% | 9% | 18% | 38% | 5.76 | +0.42 | 0.06 |
| cut3r/mono_depth_focal / car, static | 133 | 100% | 5% | 14% | 32% | 51% | 3.86 | -3.46 | 0.25 |
| cut3r/mono_depth_focal / car, moving | 42 | 100% | 12% | 24% | 50% | 79% | 2.00 | -1.47 | 0.18 |
| cut3r/mono_depth_focal / pedestrian, static | 30 | 100% | 7% | 7% | 20% | 47% | 4.04 | +3.40 | 0.05 |
| cut3r/mono_depth_focal / pedestrian, moving | 88 | 100% | 11% | 28% | 53% | 61% | 1.88 | +0.21 | 0.06 |
| monst3r/mono_depth_focal / car, static | 133 | 100% | 10% | 25% | 41% | 64% | 2.61 | -1.84 | 0.29 |
| monst3r/mono_depth_focal / car, moving | 42 | 100% | 7% | 26% | 52% | 83% | 1.79 | -1.01 | 0.27 |
| monst3r/mono_depth_focal / pedestrian, static | 30 | 100% | 7% | 7% | 13% | 57% | 3.40 | +3.31 | 0.05 |
| monst3r/mono_depth_focal / pedestrian, moving | 88 | 100% | 5% | 15% | 45% | 67% | 2.34 | +0.96 | 0.06 |
| vggt/ground_plane / car, static | 133 | 100% | 2% | 6% | 18% | 32% | 5.59 | -5.59 | 0.24 |
| vggt/ground_plane / car, moving | 42 | 100% | 7% | 10% | 38% | 64% | 2.51 | -1.48 | 0.22 |
| vggt/ground_plane / pedestrian, static | 30 | 100% | 13% | 13% | 30% | 77% | 2.61 | -2.25 | 0.04 |
| vggt/ground_plane / pedestrian, moving | 88 | 100% | 18% | 35% | 47% | 66% | 2.33 | -0.75 | 0.06 |
| mast3r/ground_plane / car, static | 133 | 100% | 6% | 13% | 31% | 55% | 3.54 | -2.74 | 0.27 |
| mast3r/ground_plane / car, moving | 42 | 100% | 7% | 17% | 45% | 57% | 2.59 | +0.66 | 0.24 |
| mast3r/ground_plane / pedestrian, static | 30 | 100% | 10% | 23% | 53% | 83% | 1.79 | -0.96 | 0.04 |
| mast3r/ground_plane / pedestrian, moving | 88 | 100% | 7% | 15% | 25% | 49% | 4.11 | +2.20 | 0.08 |
| cut3r/ground_plane / car, static | 133 | 100% | 0% | 2% | 14% | 29% | 6.36 | -6.34 | 0.22 |
| cut3r/ground_plane / car, moving | 42 | 100% | 2% | 5% | 31% | 57% | 3.25 | -3.25 | 0.17 |
| cut3r/ground_plane / pedestrian, static | 30 | 100% | 10% | 13% | 57% | 80% | 1.90 | -1.81 | 0.04 |
| cut3r/ground_plane / pedestrian, moving | 88 | 100% | 27% | 39% | 47% | 68% | 2.16 | -1.02 | 0.05 |
| monst3r/ground_plane / car, static | 133 | 100% | 5% | 14% | 37% | 58% | 3.29 | -3.07 | 0.27 |
| monst3r/ground_plane / car, moving | 42 | 100% | 10% | 17% | 40% | 74% | 2.93 | -2.23 | 0.25 |
| monst3r/ground_plane / pedestrian, static | 30 | 100% | 13% | 17% | 47% | 73% | 2.18 | +1.86 | 0.05 |
| monst3r/ground_plane / pedestrian, moving | 88 | 100% | 16% | 32% | 41% | 68% | 2.64 | +0.10 | 0.06 |
| vggt/mono_depth / car, static | 133 | 100% | 1% | 4% | 11% | 32% | 5.38 | +4.98 | 0.38 |
| vggt/mono_depth / car, moving | 42 | 100% | 0% | 2% | 5% | 14% | 9.69 | +9.55 | 0.33 |
| vggt/mono_depth / pedestrian, static | 30 | 100% | 0% | 7% | 7% | 17% | 8.58 | +8.41 | 0.06 |
| vggt/mono_depth / pedestrian, moving | 88 | 100% | 2% | 8% | 15% | 27% | 5.31 | +5.31 | 0.09 |
| mast3r/mono_depth / car, static | 133 | 100% | 0% | 2% | 6% | 18% | 6.71 | +6.05 | 0.38 |
| mast3r/mono_depth / car, moving | 42 | 100% | 0% | 7% | 10% | 21% | 9.49 | +9.26 | 0.26 |
| mast3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 3% | 7% | 10% | 7.94 | +7.86 | 0.06 |
| mast3r/mono_depth / pedestrian, moving | 88 | 100% | 2% | 3% | 7% | 20% | 8.83 | +8.83 | 0.08 |
| cut3r/mono_depth / car, static | 133 | 100% | 2% | 6% | 14% | 35% | 5.24 | +4.39 | 0.34 |
| cut3r/mono_depth / car, moving | 42 | 100% | 5% | 10% | 17% | 43% | 4.52 | +4.36 | 0.25 |
| cut3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 3% | 13% | 11.02 | +10.86 | 0.07 |
| cut3r/mono_depth / pedestrian, moving | 88 | 100% | 2% | 3% | 8% | 39% | 4.47 | +4.30 | 0.08 |
| monst3r/mono_depth / car, static | 133 | 100% | 1% | 1% | 4% | 17% | 6.74 | +6.37 | 0.40 |
| monst3r/mono_depth / car, moving | 42 | 100% | 0% | 0% | 17% | 38% | 6.03 | +5.19 | 0.36 |
| monst3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 3% | 3% | 10.72 | +10.71 | 0.07 |
| monst3r/mono_depth / pedestrian, moving | 88 | 100% | 6% | 8% | 14% | 28% | 5.59 | +5.59 | 0.09 |
| mast3r/native / car, static | 133 | 100% | 0% | 0% | 0% | 3% | 13.80 | -13.80 | 0.17 |
| mast3r/native / car, moving | 42 | 100% | 2% | 2% | 12% | 14% | 9.98 | -9.98 | 0.09 |
| mast3r/native / pedestrian, static | 30 | 100% | 0% | 0% | 7% | 7% | 6.35 | -6.35 | 0.02 |
| mast3r/native / pedestrian, moving | 88 | 100% | 5% | 7% | 15% | 35% | 9.55 | -9.55 | 0.03 |
| cut3r/native / car, static | 133 | 100% | 0% | 0% | 6% | 15% | 8.80 | -8.80 | 0.20 |
| cut3r/native / car, moving | 42 | 100% | 2% | 10% | 14% | 38% | 4.57 | -4.07 | 0.16 |
| cut3r/native / pedestrian, static | 30 | 100% | 3% | 10% | 27% | 77% | 2.72 | -2.45 | 0.04 |
| cut3r/native / pedestrian, moving | 88 | 100% | 2% | 8% | 20% | 43% | 4.76 | -3.49 | 0.05 |
| dav2_metric/lidar / car, static | 133 | 100% | 7% | 24% | 42% | 68% | 2.67 | -2.18 | 0.28 |
| dav2_metric/lidar / car, moving | 42 | 100% | 10% | 31% | 64% | 83% | 1.39 | -0.97 | 0.18 |
| dav2_metric/lidar / pedestrian, static | 30 | 100% | 3% | 7% | 13% | 77% | 3.33 | +3.21 | 0.05 |
| dav2_metric/lidar / pedestrian, moving | 88 | 100% | 5% | 10% | 27% | 78% | 2.52 | +2.21 | 0.07 |
| dav2_metric/mono_depth_focal / car, static | 133 | 100% | 6% | 18% | 39% | 60% | 2.84 | -2.61 | 0.26 |
| dav2_metric/mono_depth_focal / car, moving | 42 | 100% | 12% | 38% | 62% | 81% | 1.63 | -0.73 | 0.18 |
| dav2_metric/mono_depth_focal / pedestrian, static | 30 | 100% | 3% | 10% | 13% | 33% | 4.85 | +4.65 | 0.05 |
| dav2_metric/mono_depth_focal / pedestrian, moving | 88 | 100% | 2% | 10% | 23% | 66% | 3.12 | +1.65 | 0.07 |
| dav2_metric/native / car, static | 133 | 100% | 2% | 5% | 13% | 32% | 5.26 | +4.86 | 0.35 |
| dav2_metric/native / car, moving | 42 | 100% | 0% | 2% | 5% | 33% | 5.71 | +5.21 | 0.25 |
| dav2_metric/native / pedestrian, static | 30 | 100% | 0% | 0% | 0% | 3% | 12.64 | +12.64 | 0.07 |
| dav2_metric/native / pedestrian, moving | 88 | 100% | 1% | 1% | 6% | 14% | 7.38 | +7.38 | 0.09 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 35 | 97% | 74% | 89% | 97% | 97% | 0.28 | +0.20 | 0.09 |
| lidar_oracle/native / 0.5–5 m/s | 130 | 93% | 32% | 59% | 76% | 82% | 0.74 | -0.18 | 0.20 |
| lidar_oracle/native / 5 m/s and more | 128 | 94% | 27% | 50% | 76% | 80% | 0.98 | -0.44 | 0.20 |
| vggt/lidar / under 0.5 m/s | 35 | 100% | 17% | 46% | 71% | 71% | 1.22 | +0.73 | 0.11 |
| vggt/lidar / 0.5–5 m/s | 130 | 100% | 19% | 35% | 55% | 74% | 1.64 | -0.44 | 0.15 |
| vggt/lidar / 5 m/s and more | 128 | 100% | 11% | 21% | 42% | 62% | 2.47 | -1.63 | 0.12 |
| mast3r/lidar / under 0.5 m/s | 35 | 100% | 3% | 6% | 17% | 26% | 7.11 | +6.86 | 0.15 |
| mast3r/lidar / 0.5–5 m/s | 130 | 100% | 12% | 23% | 52% | 73% | 1.92 | -0.21 | 0.17 |
| mast3r/lidar / 5 m/s and more | 128 | 100% | 16% | 31% | 47% | 67% | 2.15 | -0.76 | 0.11 |
| cut3r/lidar / under 0.5 m/s | 35 | 100% | 34% | 71% | 80% | 94% | 0.57 | +0.49 | 0.10 |
| cut3r/lidar / 0.5–5 m/s | 130 | 100% | 7% | 26% | 48% | 74% | 2.13 | -0.79 | 0.16 |
| cut3r/lidar / 5 m/s and more | 128 | 100% | 7% | 16% | 32% | 50% | 3.76 | -2.45 | 0.10 |
| monst3r/lidar / under 0.5 m/s | 35 | 100% | 17% | 40% | 74% | 89% | 1.25 | +0.95 | 0.09 |
| monst3r/lidar / 0.5–5 m/s | 130 | 100% | 9% | 24% | 50% | 77% | 2.01 | +0.14 | 0.17 |
| monst3r/lidar / 5 m/s and more | 128 | 100% | 8% | 21% | 41% | 70% | 2.32 | -0.87 | 0.12 |
| vggt/ego_or_ground / under 0.5 m/s | 35 | 100% | 31% | 51% | 66% | 69% | 0.99 | -0.28 | 0.10 |
| vggt/ego_or_ground / 0.5–5 m/s | 130 | 100% | 8% | 21% | 45% | 70% | 2.24 | -0.49 | 0.16 |
| vggt/ego_or_ground / 5 m/s and more | 128 | 100% | 7% | 16% | 30% | 55% | 3.66 | -2.72 | 0.11 |
| mast3r/ego_or_ground / under 0.5 m/s | 35 | 100% | 3% | 6% | 20% | 26% | 7.01 | +6.64 | 0.15 |
| mast3r/ego_or_ground / 0.5–5 m/s | 130 | 100% | 11% | 23% | 47% | 68% | 2.22 | +0.53 | 0.17 |
| mast3r/ego_or_ground / 5 m/s and more | 128 | 100% | 10% | 30% | 46% | 66% | 2.16 | -1.45 | 0.11 |
| cut3r/ego_or_ground / under 0.5 m/s | 35 | 100% | 54% | 69% | 80% | 91% | 0.43 | -0.10 | 0.10 |
| cut3r/ego_or_ground / 0.5–5 m/s | 130 | 100% | 12% | 25% | 50% | 71% | 2.02 | -1.64 | 0.14 |
| cut3r/ego_or_ground / 5 m/s and more | 128 | 100% | 8% | 13% | 29% | 50% | 4.08 | -2.42 | 0.10 |
| monst3r/ego_or_ground / under 0.5 m/s | 35 | 100% | 37% | 66% | 77% | 91% | 0.66 | +0.40 | 0.09 |
| monst3r/ego_or_ground / 0.5–5 m/s | 130 | 100% | 5% | 15% | 37% | 67% | 2.62 | -0.82 | 0.16 |
| monst3r/ego_or_ground / 5 m/s and more | 128 | 100% | 7% | 20% | 38% | 66% | 2.98 | -1.28 | 0.12 |
| vggt/mono_depth_focal / under 0.5 m/s | 35 | 100% | 9% | 14% | 57% | 74% | 1.70 | +1.66 | 0.12 |
| vggt/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 4% | 16% | 37% | 65% | 2.91 | -1.75 | 0.16 |
| vggt/mono_depth_focal / 5 m/s and more | 128 | 100% | 12% | 23% | 35% | 56% | 3.41 | -2.60 | 0.12 |
| mast3r/mono_depth_focal / under 0.5 m/s | 35 | 100% | 3% | 6% | 9% | 20% | 8.51 | +8.16 | 0.16 |
| mast3r/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 8% | 18% | 32% | 57% | 3.26 | -1.17 | 0.15 |
| mast3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 12% | 21% | 38% | 63% | 3.03 | -1.71 | 0.11 |
| cut3r/mono_depth_focal / under 0.5 m/s | 35 | 100% | 11% | 43% | 80% | 91% | 1.09 | +0.90 | 0.11 |
| cut3r/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 7% | 18% | 40% | 57% | 2.67 | -1.12 | 0.16 |
| cut3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 9% | 13% | 29% | 49% | 4.20 | -3.08 | 0.10 |
| monst3r/mono_depth_focal / under 0.5 m/s | 35 | 100% | 3% | 14% | 69% | 91% | 1.70 | +1.45 | 0.10 |
| monst3r/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 8% | 22% | 35% | 65% | 3.03 | -0.80 | 0.17 |
| monst3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 9% | 20% | 39% | 62% | 2.57 | -1.52 | 0.12 |
| vggt/ground_plane / under 0.5 m/s | 35 | 100% | 31% | 51% | 66% | 69% | 0.99 | -0.28 | 0.10 |
| vggt/ground_plane / 0.5–5 m/s | 130 | 100% | 7% | 13% | 34% | 60% | 3.09 | -2.41 | 0.13 |
| vggt/ground_plane / 5 m/s and more | 128 | 100% | 4% | 9% | 18% | 38% | 5.51 | -5.14 | 0.11 |
| mast3r/ground_plane / under 0.5 m/s | 35 | 100% | 3% | 6% | 20% | 26% | 7.01 | +6.64 | 0.15 |
| mast3r/ground_plane / 0.5–5 m/s | 130 | 100% | 10% | 22% | 40% | 65% | 2.66 | -0.16 | 0.16 |
| mast3r/ground_plane / 5 m/s and more | 128 | 100% | 5% | 11% | 30% | 55% | 3.52 | -2.80 | 0.10 |
| cut3r/ground_plane / under 0.5 m/s | 35 | 100% | 54% | 69% | 80% | 91% | 0.43 | -0.10 | 0.10 |
| cut3r/ground_plane / 0.5–5 m/s | 130 | 100% | 5% | 9% | 35% | 58% | 3.28 | -2.98 | 0.13 |
| cut3r/ground_plane / 5 m/s and more | 128 | 100% | 2% | 5% | 12% | 31% | 6.03 | -5.76 | 0.08 |
| monst3r/ground_plane / under 0.5 m/s | 35 | 100% | 37% | 66% | 77% | 91% | 0.66 | +0.40 | 0.09 |
| monst3r/ground_plane / 0.5–5 m/s | 130 | 100% | 6% | 15% | 43% | 65% | 2.75 | -1.29 | 0.17 |
| monst3r/ground_plane / 5 m/s and more | 128 | 100% | 6% | 12% | 26% | 57% | 3.40 | -3.21 | 0.11 |
| vggt/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 0% | 9% | 5.73 | +5.50 | 0.17 |
| vggt/mono_depth / 0.5–5 m/s | 130 | 100% | 1% | 8% | 17% | 35% | 5.36 | +5.15 | 0.21 |
| vggt/mono_depth / 5 m/s and more | 128 | 100% | 2% | 3% | 7% | 22% | 6.83 | +6.52 | 0.16 |
| mast3r/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 0% | 3% | 15.29 | +15.02 | 0.22 |
| mast3r/mono_depth / 0.5–5 m/s | 130 | 100% | 1% | 5% | 10% | 28% | 6.18 | +5.58 | 0.20 |
| mast3r/mono_depth / 5 m/s and more | 128 | 100% | 1% | 2% | 5% | 13% | 7.50 | +7.16 | 0.15 |
| cut3r/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 0% | 31% | 4.49 | +4.45 | 0.15 |
| cut3r/mono_depth / 0.5–5 m/s | 130 | 100% | 2% | 6% | 14% | 37% | 5.59 | +5.10 | 0.21 |
| cut3r/mono_depth / 5 m/s and more | 128 | 100% | 3% | 5% | 12% | 34% | 5.13 | +4.64 | 0.14 |
| monst3r/mono_depth / under 0.5 m/s | 35 | 100% | 0% | 0% | 3% | 14% | 5.55 | +5.51 | 0.14 |
| monst3r/mono_depth / 0.5–5 m/s | 130 | 100% | 3% | 4% | 15% | 33% | 6.10 | +6.08 | 0.24 |
| monst3r/mono_depth / 5 m/s and more | 128 | 100% | 2% | 2% | 4% | 13% | 7.54 | +7.31 | 0.16 |
| mast3r/native / under 0.5 m/s | 35 | 100% | 11% | 17% | 29% | 69% | 3.27 | -3.27 | 0.05 |
| mast3r/native / 0.5–5 m/s | 130 | 100% | 1% | 1% | 5% | 11% | 9.93 | -9.93 | 0.08 |
| mast3r/native / 5 m/s and more | 128 | 100% | 0% | 0% | 3% | 4% | 14.63 | -14.63 | 0.05 |
| cut3r/native / under 0.5 m/s | 35 | 100% | 3% | 14% | 46% | 77% | 2.08 | +1.03 | 0.10 |
| cut3r/native / 0.5–5 m/s | 130 | 100% | 2% | 4% | 12% | 32% | 6.40 | -6.40 | 0.11 |
| cut3r/native / 5 m/s and more | 128 | 100% | 1% | 3% | 6% | 22% | 7.53 | -7.04 | 0.09 |
| dav2_metric/lidar / under 0.5 m/s | 35 | 100% | 0% | 3% | 29% | 89% | 2.40 | +2.22 | 0.10 |
| dav2_metric/lidar / 0.5–5 m/s | 130 | 100% | 6% | 25% | 44% | 78% | 2.64 | -0.25 | 0.16 |
| dav2_metric/lidar / 5 m/s and more | 128 | 100% | 8% | 18% | 34% | 66% | 2.67 | -1.65 | 0.12 |
| dav2_metric/mono_depth_focal / under 0.5 m/s | 35 | 100% | 0% | 6% | 14% | 74% | 3.20 | +3.19 | 0.11 |
| dav2_metric/mono_depth_focal / 0.5–5 m/s | 130 | 100% | 8% | 22% | 37% | 56% | 2.98 | -0.81 | 0.16 |
| dav2_metric/mono_depth_focal / 5 m/s and more | 128 | 100% | 5% | 17% | 38% | 65% | 2.84 | -1.78 | 0.12 |
| dav2_metric/native / under 0.5 m/s | 35 | 100% | 0% | 0% | 0% | 0% | 7.64 | +7.38 | 0.16 |
| dav2_metric/native / 0.5–5 m/s | 130 | 100% | 1% | 2% | 8% | 33% | 5.56 | +5.48 | 0.21 |
| dav2_metric/native / 5 m/s and more | 128 | 100% | 2% | 5% | 11% | 21% | 6.93 | +6.39 | 0.16 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 96% | 11% | 40% | 72% | 79% | 1.06 | -0.63 | 0.53 |
| lidar_oracle/native / up to 2% | 34 | 85% | 21% | 59% | 79% | 82% | 0.82 | -0.65 | 0.20 |
| lidar_oracle/native / over 2% | 206 | 95% | 43% | 64% | 80% | 84% | 0.59 | +0.20 | 0.13 |
| vggt/lidar / none | 53 | 100% | 13% | 32% | 45% | 62% | 2.68 | -2.68 | 0.30 |
| vggt/lidar / up to 2% | 34 | 100% | 24% | 35% | 50% | 76% | 2.02 | -1.37 | 0.17 |
| vggt/lidar / over 2% | 206 | 100% | 15% | 29% | 53% | 68% | 1.82 | -0.22 | 0.11 |
| mast3r/lidar / none | 53 | 100% | 17% | 28% | 49% | 72% | 2.07 | -1.95 | 0.30 |
| mast3r/lidar / up to 2% | 34 | 100% | 15% | 32% | 59% | 71% | 1.60 | -0.88 | 0.15 |
| mast3r/lidar / over 2% | 206 | 100% | 11% | 22% | 42% | 62% | 2.72 | +0.48 | 0.10 |
| cut3r/lidar / none | 53 | 100% | 8% | 21% | 38% | 53% | 3.20 | -3.16 | 0.25 |
| cut3r/lidar / up to 2% | 34 | 100% | 9% | 15% | 47% | 76% | 2.17 | -1.71 | 0.14 |
| cut3r/lidar / over 2% | 206 | 100% | 11% | 31% | 47% | 67% | 2.33 | -0.60 | 0.10 |
| monst3r/lidar / none | 53 | 100% | 13% | 30% | 49% | 74% | 2.10 | -1.26 | 0.34 |
| monst3r/lidar / up to 2% | 34 | 100% | 6% | 24% | 56% | 79% | 1.82 | -0.97 | 0.14 |
| monst3r/lidar / over 2% | 206 | 100% | 9% | 23% | 48% | 75% | 2.05 | +0.60 | 0.11 |
| vggt/ego_or_ground / none | 53 | 100% | 8% | 19% | 34% | 53% | 3.83 | -3.79 | 0.28 |
| vggt/ego_or_ground / up to 2% | 34 | 100% | 6% | 18% | 44% | 74% | 2.69 | -1.42 | 0.17 |
| vggt/ego_or_ground / over 2% | 206 | 100% | 12% | 24% | 43% | 65% | 2.40 | -0.76 | 0.10 |
| mast3r/ego_or_ground / none | 53 | 100% | 11% | 30% | 45% | 72% | 2.17 | -1.96 | 0.30 |
| mast3r/ego_or_ground / up to 2% | 34 | 100% | 15% | 35% | 59% | 71% | 1.63 | -0.36 | 0.15 |
| mast3r/ego_or_ground / over 2% | 206 | 100% | 8% | 20% | 40% | 58% | 2.96 | +0.69 | 0.11 |
| cut3r/ego_or_ground / none | 53 | 100% | 6% | 23% | 32% | 47% | 4.31 | -4.09 | 0.26 |
| cut3r/ego_or_ground / up to 2% | 34 | 100% | 12% | 24% | 35% | 65% | 2.87 | -2.59 | 0.14 |
| cut3r/ego_or_ground / over 2% | 206 | 100% | 18% | 26% | 49% | 68% | 2.01 | -1.21 | 0.09 |
| monst3r/ego_or_ground / none | 53 | 100% | 6% | 21% | 38% | 64% | 3.02 | -1.91 | 0.34 |
| monst3r/ego_or_ground / up to 2% | 34 | 100% | 3% | 24% | 47% | 76% | 2.25 | -1.08 | 0.14 |
| monst3r/ego_or_ground / over 2% | 206 | 100% | 12% | 24% | 42% | 69% | 2.41 | -0.07 | 0.10 |
| vggt/mono_depth_focal / none | 53 | 100% | 9% | 25% | 42% | 68% | 2.50 | -2.49 | 0.29 |
| vggt/mono_depth_focal / up to 2% | 34 | 100% | 6% | 18% | 35% | 68% | 2.94 | -2.62 | 0.17 |
| vggt/mono_depth_focal / over 2% | 206 | 100% | 8% | 17% | 38% | 60% | 3.11 | -0.71 | 0.10 |
| mast3r/mono_depth_focal / none | 53 | 100% | 17% | 32% | 43% | 72% | 2.61 | -2.41 | 0.29 |
| mast3r/mono_depth_focal / up to 2% | 34 | 100% | 3% | 15% | 35% | 74% | 2.96 | -1.60 | 0.14 |
| mast3r/mono_depth_focal / over 2% | 206 | 100% | 9% | 15% | 28% | 48% | 4.34 | -0.34 | 0.10 |
| cut3r/mono_depth_focal / none | 53 | 100% | 8% | 19% | 38% | 57% | 2.32 | -2.01 | 0.25 |
| cut3r/mono_depth_focal / up to 2% | 34 | 100% | 12% | 21% | 35% | 68% | 2.72 | -2.46 | 0.14 |
| cut3r/mono_depth_focal / over 2% | 206 | 100% | 8% | 18% | 41% | 56% | 3.20 | -1.12 | 0.09 |
| monst3r/mono_depth_focal / none | 53 | 100% | 15% | 32% | 51% | 68% | 1.96 | -1.09 | 0.35 |
| monst3r/mono_depth_focal / up to 2% | 34 | 100% | 9% | 24% | 35% | 76% | 2.24 | -1.83 | 0.14 |
| monst3r/mono_depth_focal / over 2% | 206 | 100% | 5% | 17% | 39% | 65% | 2.86 | -0.46 | 0.10 |
| vggt/ground_plane / none | 53 | 100% | 0% | 4% | 17% | 40% | 5.30 | -5.21 | 0.27 |
| vggt/ground_plane / up to 2% | 34 | 100% | 15% | 21% | 32% | 38% | 5.07 | -5.06 | 0.15 |
| vggt/ground_plane / over 2% | 206 | 100% | 10% | 18% | 34% | 57% | 3.29 | -2.11 | 0.09 |
| mast3r/ground_plane / none | 53 | 100% | 8% | 13% | 26% | 51% | 3.84 | -3.84 | 0.26 |
| mast3r/ground_plane / up to 2% | 34 | 100% | 6% | 18% | 41% | 65% | 2.41 | -1.70 | 0.14 |
| mast3r/ground_plane / over 2% | 206 | 100% | 7% | 15% | 34% | 56% | 3.43 | +0.37 | 0.11 |
| cut3r/ground_plane / none | 53 | 100% | 0% | 2% | 15% | 30% | 6.81 | -6.79 | 0.19 |
| cut3r/ground_plane / up to 2% | 34 | 100% | 0% | 0% | 6% | 29% | 5.72 | -5.71 | 0.12 |
| cut3r/ground_plane / over 2% | 206 | 100% | 14% | 20% | 38% | 59% | 2.83 | -2.39 | 0.08 |
| monst3r/ground_plane / none | 53 | 100% | 8% | 11% | 34% | 58% | 3.61 | -3.36 | 0.32 |
| monst3r/ground_plane / up to 2% | 34 | 100% | 6% | 21% | 32% | 71% | 2.98 | -2.47 | 0.14 |
| monst3r/ground_plane / over 2% | 206 | 100% | 11% | 22% | 42% | 66% | 2.62 | -1.22 | 0.09 |
| vggt/mono_depth / none | 53 | 100% | 0% | 0% | 6% | 23% | 5.81 | +5.38 | 0.40 |
| vggt/mono_depth / up to 2% | 34 | 100% | 3% | 3% | 6% | 21% | 6.29 | +6.27 | 0.23 |
| vggt/mono_depth / over 2% | 206 | 100% | 1% | 7% | 13% | 28% | 5.73 | +5.64 | 0.14 |
| mast3r/mono_depth / none | 53 | 100% | 0% | 2% | 6% | 21% | 5.92 | +5.85 | 0.39 |
| mast3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 3% | 9% | 7.81 | +7.78 | 0.19 |
| mast3r/mono_depth / over 2% | 206 | 100% | 1% | 4% | 8% | 19% | 7.67 | +7.34 | 0.14 |
| cut3r/mono_depth / none | 53 | 100% | 0% | 2% | 8% | 28% | 5.54 | +4.74 | 0.33 |
| cut3r/mono_depth / up to 2% | 34 | 100% | 9% | 12% | 12% | 29% | 6.84 | +6.80 | 0.19 |
| cut3r/mono_depth / over 2% | 206 | 100% | 2% | 5% | 12% | 37% | 4.75 | +4.52 | 0.13 |
| monst3r/mono_depth / none | 53 | 100% | 2% | 2% | 6% | 19% | 6.22 | +5.75 | 0.48 |
| monst3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 0% | 9% | 7.96 | +7.95 | 0.20 |
| monst3r/mono_depth / over 2% | 206 | 100% | 2% | 3% | 11% | 25% | 6.43 | +6.19 | 0.14 |
| mast3r/native / none | 53 | 100% | 0% | 0% | 0% | 2% | 13.90 | -13.90 | 0.17 |
| mast3r/native / up to 2% | 34 | 100% | 0% | 0% | 9% | 15% | 8.81 | -8.81 | 0.08 |
| mast3r/native / over 2% | 206 | 100% | 2% | 3% | 8% | 18% | 10.93 | -10.93 | 0.05 |
| cut3r/native / none | 53 | 100% | 0% | 0% | 4% | 15% | 12.64 | -12.64 | 0.18 |
| cut3r/native / up to 2% | 34 | 100% | 0% | 0% | 9% | 21% | 7.18 | -7.17 | 0.10 |
| cut3r/native / over 2% | 206 | 100% | 2% | 7% | 17% | 40% | 5.10 | -4.24 | 0.08 |
| dav2_metric/lidar / none | 53 | 100% | 11% | 42% | 58% | 85% | 1.58 | -0.89 | 0.30 |
| dav2_metric/lidar / up to 2% | 34 | 100% | 9% | 12% | 26% | 59% | 3.25 | -2.93 | 0.12 |
| dav2_metric/lidar / over 2% | 206 | 100% | 4% | 15% | 34% | 74% | 2.68 | +0.81 | 0.11 |
| dav2_metric/mono_depth_focal / none | 53 | 100% | 11% | 32% | 57% | 79% | 1.67 | -1.03 | 0.30 |
| dav2_metric/mono_depth_focal / up to 2% | 34 | 100% | 0% | 12% | 21% | 47% | 4.46 | -3.29 | 0.12 |
| dav2_metric/mono_depth_focal / over 2% | 206 | 100% | 5% | 15% | 32% | 60% | 3.21 | -0.63 | 0.11 |
| dav2_metric/native / none | 53 | 100% | 0% | 0% | 0% | 19% | 7.85 | +6.09 | 0.41 |
| dav2_metric/native / up to 2% | 34 | 100% | 6% | 12% | 26% | 35% | 5.35 | +5.32 | 0.16 |
| dav2_metric/native / over 2% | 206 | 100% | 0% | 2% | 7% | 23% | 6.95 | +6.67 | 0.15 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 234 | 93% | 35% | 58% | 78% | 83% | 0.73 | -0.14 | 0.18 |
| lidar_oracle/native / night | 59 | 97% | 36% | 61% | 81% | 85% | 0.79 | +0.30 | 0.14 |
| vggt/lidar / day | 234 | 100% | 16% | 31% | 50% | 66% | 1.98 | -0.70 | 0.14 |
| vggt/lidar / night | 59 | 100% | 12% | 25% | 56% | 76% | 1.86 | -0.52 | 0.11 |
| mast3r/lidar / day | 234 | 100% | 14% | 27% | 47% | 68% | 2.13 | -0.21 | 0.14 |
| mast3r/lidar / night | 59 | 100% | 7% | 14% | 37% | 54% | 3.47 | -0.29 | 0.10 |
| cut3r/lidar / day | 234 | 100% | 11% | 28% | 45% | 66% | 2.38 | -1.07 | 0.12 |
| cut3r/lidar / night | 59 | 100% | 7% | 24% | 46% | 66% | 2.36 | -1.42 | 0.11 |
| monst3r/lidar / day | 234 | 100% | 10% | 24% | 49% | 75% | 2.03 | -0.03 | 0.14 |
| monst3r/lidar / night | 59 | 100% | 8% | 25% | 47% | 76% | 2.10 | +0.28 | 0.12 |
| vggt/ego_or_ground / day | 234 | 100% | 12% | 24% | 43% | 64% | 2.41 | -1.35 | 0.14 |
| vggt/ego_or_ground / night | 59 | 100% | 3% | 17% | 34% | 61% | 3.16 | +0.74 | 0.11 |
| mast3r/ego_or_ground / day | 234 | 100% | 10% | 26% | 46% | 65% | 2.21 | -0.14 | 0.14 |
| mast3r/ego_or_ground / night | 59 | 100% | 8% | 15% | 34% | 53% | 3.72 | +1.22 | 0.11 |
| cut3r/ego_or_ground / day | 234 | 100% | 17% | 27% | 44% | 62% | 2.48 | -1.35 | 0.11 |
| cut3r/ego_or_ground / night | 59 | 100% | 8% | 17% | 44% | 73% | 2.39 | -2.01 | 0.10 |
| monst3r/ego_or_ground / day | 234 | 100% | 10% | 25% | 45% | 71% | 2.15 | -0.83 | 0.14 |
| monst3r/ego_or_ground / night | 59 | 100% | 8% | 15% | 31% | 63% | 3.44 | +0.00 | 0.12 |
| vggt/mono_depth_focal / day | 234 | 100% | 9% | 19% | 39% | 64% | 2.70 | -0.80 | 0.15 |
| vggt/mono_depth_focal / night | 59 | 100% | 7% | 19% | 36% | 56% | 3.19 | -3.05 | 0.09 |
| mast3r/mono_depth_focal / day | 234 | 100% | 12% | 21% | 38% | 63% | 2.96 | -0.34 | 0.14 |
| mast3r/mono_depth_focal / night | 59 | 100% | 2% | 5% | 7% | 24% | 7.55 | -5.52 | 0.09 |
| cut3r/mono_depth_focal / day | 234 | 100% | 9% | 21% | 41% | 61% | 2.69 | -1.07 | 0.12 |
| cut3r/mono_depth_focal / night | 59 | 100% | 3% | 10% | 34% | 46% | 4.25 | -3.96 | 0.09 |
| monst3r/mono_depth_focal / day | 234 | 100% | 9% | 21% | 42% | 69% | 2.49 | -0.45 | 0.14 |
| monst3r/mono_depth_focal / night | 59 | 100% | 3% | 19% | 37% | 59% | 3.21 | -1.98 | 0.10 |
| vggt/ground_plane / day | 234 | 100% | 9% | 16% | 29% | 46% | 4.51 | -3.59 | 0.13 |
| vggt/ground_plane / night | 59 | 100% | 5% | 15% | 36% | 73% | 2.51 | -1.98 | 0.11 |
| mast3r/ground_plane / day | 234 | 100% | 7% | 15% | 34% | 58% | 3.28 | -1.59 | 0.14 |
| mast3r/ground_plane / night | 59 | 100% | 7% | 14% | 31% | 49% | 4.15 | +2.79 | 0.12 |
| cut3r/ground_plane / day | 234 | 100% | 10% | 14% | 30% | 50% | 3.99 | -3.41 | 0.10 |
| cut3r/ground_plane / night | 59 | 100% | 8% | 17% | 32% | 51% | 3.99 | -3.95 | 0.11 |
| monst3r/ground_plane / day | 234 | 100% | 11% | 22% | 41% | 67% | 2.74 | -1.53 | 0.13 |
| monst3r/ground_plane / night | 59 | 100% | 5% | 12% | 34% | 58% | 3.78 | -2.94 | 0.10 |
| vggt/mono_depth / day | 234 | 100% | 1% | 3% | 6% | 22% | 6.47 | +5.96 | 0.20 |
| vggt/mono_depth / night | 59 | 100% | 2% | 15% | 31% | 44% | 4.61 | +4.24 | 0.13 |
| mast3r/mono_depth / day | 234 | 100% | 0% | 1% | 4% | 14% | 7.81 | +7.60 | 0.20 |
| mast3r/mono_depth / night | 59 | 100% | 2% | 10% | 17% | 37% | 4.88 | +0.47 | 0.12 |
| cut3r/mono_depth / day | 234 | 100% | 2% | 3% | 9% | 33% | 5.27 | +4.74 | 0.17 |
| cut3r/mono_depth / night | 59 | 100% | 5% | 12% | 22% | 42% | 4.25 | +4.04 | 0.13 |
| monst3r/mono_depth / day | 234 | 100% | 1% | 2% | 6% | 17% | 7.21 | +6.88 | 0.19 |
| monst3r/mono_depth / night | 59 | 100% | 5% | 7% | 20% | 42% | 4.81 | +4.66 | 0.14 |
| mast3r/native / day | 234 | 100% | 2% | 3% | 9% | 18% | 9.25 | -9.23 | 0.07 |
| mast3r/native / night | 59 | 100% | 0% | 0% | 0% | 0% | 18.18 | -18.18 | 0.03 |
| cut3r/native / day | 234 | 100% | 2% | 6% | 17% | 39% | 5.15 | -4.48 | 0.10 |
| cut3r/native / night | 59 | 100% | 0% | 2% | 2% | 10% | 8.98 | -8.98 | 0.07 |
| dav2_metric/lidar / day | 234 | 100% | 6% | 20% | 38% | 74% | 2.64 | -0.64 | 0.13 |
| dav2_metric/lidar / night | 59 | 100% | 5% | 15% | 39% | 75% | 2.52 | +0.91 | 0.13 |
| dav2_metric/mono_depth_focal / day | 234 | 100% | 6% | 19% | 35% | 63% | 3.09 | -0.76 | 0.13 |
| dav2_metric/mono_depth_focal / night | 59 | 100% | 5% | 14% | 36% | 59% | 2.90 | -1.83 | 0.11 |
| dav2_metric/native / day | 234 | 100% | 1% | 3% | 8% | 21% | 7.08 | +6.66 | 0.18 |
| dav2_metric/native / night | 59 | 100% | 2% | 3% | 10% | 34% | 5.65 | +5.53 | 0.15 |

