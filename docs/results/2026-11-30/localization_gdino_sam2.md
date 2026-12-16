# Localization, masks = gdino_sam2, 47 clips from 5 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 175 | 55% | 0% | 9% | 43% | 55% | 1.69 | -1.61 | 0.34 |
| lidar_oracle/native / pedestrian | 118 | 72% | 65% | 68% | 71% | 72% | 0.13 | -0.06 | 0.08 |
| vggt/lidar / car | 175 | 46% | 2% | 13% | 29% | 46% | 1.47 | -1.35 | 0.21 |
| vggt/lidar / pedestrian | 118 | 60% | 19% | 36% | 48% | 60% | 0.74 | +0.04 | 0.10 |
| mast3r/lidar / car | 175 | 47% | 2% | 11% | 30% | 47% | 1.78 | -1.26 | 0.23 |
| mast3r/lidar / pedestrian | 118 | 49% | 8% | 23% | 35% | 49% | 1.45 | +0.24 | 0.10 |
| cut3r/lidar / car | 175 | 42% | 1% | 7% | 22% | 42% | 2.05 | -1.56 | 0.26 |
| cut3r/lidar / pedestrian | 118 | 66% | 33% | 42% | 53% | 66% | 0.50 | +0.18 | 0.08 |
| monst3r/lidar / car | 175 | 51% | 1% | 11% | 31% | 51% | 1.71 | -1.37 | 0.27 |
| monst3r/lidar / pedestrian | 118 | 65% | 18% | 33% | 48% | 65% | 1.12 | +0.55 | 0.11 |
| vggt/ego_or_ground / car | 175 | 43% | 2% | 9% | 19% | 43% | 2.18 | -1.85 | 0.23 |
| vggt/ego_or_ground / pedestrian | 118 | 55% | 12% | 27% | 43% | 55% | 1.13 | -0.49 | 0.10 |
| mast3r/ego_or_ground / car | 175 | 47% | 4% | 15% | 30% | 47% | 1.51 | -0.90 | 0.26 |
| mast3r/ego_or_ground / pedestrian | 118 | 48% | 8% | 19% | 31% | 48% | 1.24 | -0.32 | 0.10 |
| cut3r/ego_or_ground / car | 175 | 39% | 1% | 8% | 19% | 39% | 2.18 | -1.72 | 0.27 |
| cut3r/ego_or_ground / pedestrian | 118 | 64% | 26% | 39% | 53% | 64% | 0.83 | -0.28 | 0.09 |
| monst3r/ego_or_ground / car | 175 | 45% | 2% | 7% | 23% | 45% | 2.05 | -1.84 | 0.28 |
| monst3r/ego_or_ground / pedestrian | 118 | 64% | 21% | 31% | 45% | 64% | 1.16 | +0.22 | 0.10 |
| vggt/mono_depth_focal / car | 175 | 42% | 5% | 11% | 25% | 42% | 1.63 | -1.14 | 0.23 |
| vggt/mono_depth_focal / pedestrian | 118 | 55% | 9% | 26% | 43% | 55% | 1.11 | +0.45 | 0.16 |
| mast3r/mono_depth_focal / car | 175 | 41% | 5% | 11% | 28% | 41% | 1.48 | -1.01 | 0.25 |
| mast3r/mono_depth_focal / pedestrian | 118 | 47% | 6% | 18% | 31% | 47% | 1.31 | +0.27 | 0.23 |
| cut3r/mono_depth_focal / car | 175 | 41% | 5% | 12% | 22% | 41% | 1.94 | -0.94 | 0.25 |
| cut3r/mono_depth_focal / pedestrian | 118 | 60% | 13% | 31% | 45% | 60% | 1.01 | +0.64 | 0.15 |
| monst3r/mono_depth_focal / car | 175 | 45% | 2% | 6% | 27% | 45% | 1.73 | -1.34 | 0.27 |
| monst3r/mono_depth_focal / pedestrian | 118 | 64% | 9% | 20% | 43% | 64% | 1.47 | +1.00 | 0.14 |
| vggt/ground_plane / car | 175 | 31% | 1% | 2% | 9% | 31% | 2.48 | -2.33 | 0.33 |
| vggt/ground_plane / pedestrian | 118 | 57% | 8% | 25% | 36% | 57% | 1.34 | -0.69 | 0.09 |
| mast3r/ground_plane / car | 175 | 42% | 3% | 10% | 21% | 42% | 2.04 | -1.44 | 0.26 |
| mast3r/ground_plane / pedestrian | 118 | 50% | 7% | 16% | 32% | 50% | 1.63 | +0.05 | 0.13 |
| cut3r/ground_plane / car | 175 | 25% | 2% | 4% | 7% | 25% | 2.53 | -2.14 | 0.37 |
| cut3r/ground_plane / pedestrian | 118 | 63% | 19% | 33% | 48% | 63% | 1.01 | -0.60 | 0.09 |
| monst3r/ground_plane / car | 175 | 41% | 0% | 3% | 14% | 41% | 2.34 | -2.04 | 0.29 |
| monst3r/ground_plane / pedestrian | 118 | 64% | 19% | 32% | 45% | 64% | 1.13 | +0.06 | 0.10 |
| vggt/mono_depth / car | 175 | 27% | 1% | 5% | 10% | 27% | 2.64 | +0.77 | 0.74 |
| vggt/mono_depth / pedestrian | 118 | 32% | 3% | 5% | 11% | 32% | 2.87 | +1.79 | 0.51 |
| mast3r/mono_depth / car | 175 | 25% | 0% | 1% | 9% | 25% | 2.57 | +0.87 | 0.86 |
| mast3r/mono_depth / pedestrian | 118 | 19% | 2% | 3% | 9% | 19% | 2.59 | +0.86 | 0.62 |
| cut3r/mono_depth / car | 175 | 36% | 2% | 4% | 17% | 36% | 2.04 | +1.23 | 0.35 |
| cut3r/mono_depth / pedestrian | 118 | 30% | 2% | 4% | 11% | 30% | 2.51 | +1.67 | 0.22 |
| monst3r/mono_depth / car | 175 | 31% | 1% | 6% | 14% | 31% | 2.37 | +0.97 | 0.55 |
| monst3r/mono_depth / pedestrian | 118 | 29% | 4% | 6% | 14% | 29% | 2.38 | +1.23 | 0.42 |
| mast3r/native / car | 175 | 9% | 0% | 2% | 2% | 9% | 3.08 | -2.35 | 0.85 |
| mast3r/native / pedestrian | 118 | 30% | 3% | 8% | 14% | 30% | 2.24 | -1.84 | 0.42 |
| cut3r/native / car | 175 | 18% | 1% | 1% | 4% | 18% | 2.73 | -1.50 | 0.49 |
| cut3r/native / pedestrian | 118 | 49% | 3% | 12% | 25% | 49% | 2.12 | -0.70 | 0.21 |
| dav2_metric/lidar / car | 175 | 50% | 4% | 9% | 32% | 50% | 1.65 | -1.41 | 0.28 |
| dav2_metric/lidar / pedestrian | 118 | 64% | 3% | 16% | 37% | 64% | 1.95 | +1.23 | 0.17 |
| dav2_metric/mono_depth_focal / car | 175 | 47% | 4% | 11% | 30% | 47% | 1.71 | -1.36 | 0.26 |
| dav2_metric/mono_depth_focal / pedestrian | 118 | 56% | 3% | 11% | 29% | 56% | 2.17 | +1.11 | 0.17 |
| dav2_metric/native / car | 175 | 35% | 1% | 3% | 13% | 35% | 2.47 | +2.07 | 0.47 |
| dav2_metric/native / pedestrian | 118 | 19% | 0% | 3% | 8% | 19% | 2.52 | +1.10 | 0.86 |

95% intervals from 1000 bootstrap resamples of the 47 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 9% [5%, 13%] | 43% [36%, 53%] | 55% [47%, 64%] | 1.69 [1.53, 1.87] |
| lidar_oracle/native / pedestrian | 68% [60%, 75%] | 71% [65%, 78%] | 72% [66%, 79%] | 0.13 [0.11, 0.16] |
| vggt/lidar / car | 13% [9%, 18%] | 29% [23%, 36%] | 46% [38%, 53%] | 1.47 [1.21, 1.88] |
| vggt/lidar / pedestrian | 36% [24%, 48%] | 48% [38%, 58%] | 60% [52%, 68%] | 0.74 [0.54, 1.20] |
| mast3r/lidar / car | 11% [7%, 16%] | 30% [22%, 38%] | 47% [39%, 57%] | 1.78 [1.28, 2.00] |
| mast3r/lidar / pedestrian | 23% [13%, 31%] | 35% [25%, 43%] | 49% [37%, 59%] | 1.45 [0.83, 1.68] |
| cut3r/lidar / car | 7% [4%, 11%] | 22% [15%, 29%] | 42% [35%, 51%] | 2.05 [1.70, 2.31] |
| cut3r/lidar / pedestrian | 42% [32%, 58%] | 53% [43%, 65%] | 66% [56%, 77%] | 0.50 [0.34, 0.97] |
| monst3r/lidar / car | 11% [6%, 17%] | 31% [23%, 39%] | 51% [42%, 60%] | 1.71 [1.38, 2.01] |
| monst3r/lidar / pedestrian | 33% [25%, 43%] | 48% [39%, 58%] | 65% [57%, 74%] | 1.12 [0.83, 1.48] |
| vggt/ego_or_ground / car | 9% [4%, 14%] | 19% [14%, 26%] | 43% [36%, 50%] | 2.18 [1.80, 2.36] |
| vggt/ego_or_ground / pedestrian | 27% [19%, 37%] | 43% [34%, 51%] | 55% [45%, 65%] | 1.13 [0.69, 1.25] |
| mast3r/ego_or_ground / car | 15% [9%, 22%] | 30% [22%, 40%] | 47% [40%, 56%] | 1.51 [1.17, 1.96] |
| mast3r/ego_or_ground / pedestrian | 19% [14%, 24%] | 31% [24%, 37%] | 48% [39%, 57%] | 1.24 [1.06, 1.63] |
| cut3r/ego_or_ground / car | 8% [4%, 13%] | 19% [13%, 27%] | 39% [31%, 48%] | 2.18 [1.58, 2.63] |
| cut3r/ego_or_ground / pedestrian | 39% [26%, 53%] | 53% [42%, 66%] | 64% [53%, 76%] | 0.83 [0.46, 1.34] |
| monst3r/ego_or_ground / car | 7% [3%, 12%] | 23% [16%, 30%] | 45% [37%, 54%] | 2.05 [1.86, 2.36] |
| monst3r/ego_or_ground / pedestrian | 31% [22%, 42%] | 45% [34%, 56%] | 64% [55%, 74%] | 1.16 [0.58, 1.76] |
| vggt/mono_depth_focal / car | 11% [4%, 19%] | 25% [17%, 34%] | 42% [34%, 52%] | 1.63 [1.30, 2.11] |
| vggt/mono_depth_focal / pedestrian | 26% [20%, 33%] | 43% [34%, 53%] | 55% [48%, 63%] | 1.11 [0.84, 1.30] |
| mast3r/mono_depth_focal / car | 11% [5%, 18%] | 28% [19%, 38%] | 41% [30%, 52%] | 1.48 [1.15, 1.95] |
| mast3r/mono_depth_focal / pedestrian | 18% [10%, 25%] | 31% [21%, 38%] | 47% [36%, 57%] | 1.31 [1.05, 1.88] |
| cut3r/mono_depth_focal / car | 12% [6%, 19%] | 22% [15%, 31%] | 41% [32%, 50%] | 1.94 [1.21, 2.35] |
| cut3r/mono_depth_focal / pedestrian | 31% [20%, 47%] | 45% [33%, 61%] | 60% [52%, 70%] | 1.01 [0.75, 1.63] |
| monst3r/mono_depth_focal / car | 6% [3%, 10%] | 27% [19%, 37%] | 45% [37%, 54%] | 1.73 [1.40, 2.03] |
| monst3r/mono_depth_focal / pedestrian | 20% [12%, 30%] | 43% [35%, 55%] | 64% [58%, 73%] | 1.47 [1.25, 1.81] |
| vggt/ground_plane / car | 2% [0%, 4%] | 9% [5%, 13%] | 31% [24%, 39%] | 2.48 [2.27, 2.79] |
| vggt/ground_plane / pedestrian | 25% [15%, 38%] | 36% [27%, 47%] | 57% [46%, 67%] | 1.34 [0.71, 1.74] |
| mast3r/ground_plane / car | 10% [5%, 15%] | 21% [12%, 31%] | 42% [34%, 52%] | 2.04 [1.47, 2.43] |
| mast3r/ground_plane / pedestrian | 16% [10%, 22%] | 32% [25%, 38%] | 50% [41%, 58%] | 1.63 [1.33, 1.95] |
| cut3r/ground_plane / car | 4% [1%, 8%] | 7% [4%, 13%] | 25% [18%, 33%] | 2.53 [2.34, 2.69] |
| cut3r/ground_plane / pedestrian | 33% [22%, 47%] | 48% [37%, 60%] | 63% [54%, 71%] | 1.01 [0.59, 1.59] |
| monst3r/ground_plane / car | 3% [1%, 6%] | 14% [7%, 22%] | 41% [32%, 51%] | 2.34 [2.07, 2.50] |
| monst3r/ground_plane / pedestrian | 32% [22%, 43%] | 45% [36%, 55%] | 64% [56%, 73%] | 1.13 [0.58, 1.50] |
| vggt/mono_depth / car | 5% [1%, 9%] | 10% [6%, 16%] | 27% [21%, 34%] | 2.64 [1.96, 3.13] |
| vggt/mono_depth / pedestrian | 5% [1%, 10%] | 11% [5%, 18%] | 32% [22%, 44%] | 2.87 [2.44, 3.16] |
| mast3r/mono_depth / car | 1% [0%, 3%] | 9% [5%, 14%] | 25% [18%, 32%] | 2.57 [1.85, 3.07] |
| mast3r/mono_depth / pedestrian | 3% [0%, 5%] | 9% [4%, 16%] | 19% [10%, 30%] | 2.59 [1.48, 2.91] |
| cut3r/mono_depth / car | 4% [2%, 7%] | 17% [11%, 23%] | 36% [29%, 43%] | 2.04 [1.74, 2.66] |
| cut3r/mono_depth / pedestrian | 4% [1%, 8%] | 11% [5%, 18%] | 30% [19%, 44%] | 2.51 [2.13, 2.91] |
| monst3r/mono_depth / car | 6% [3%, 10%] | 14% [9%, 20%] | 31% [26%, 38%] | 2.37 [1.72, 2.83] |
| monst3r/mono_depth / pedestrian | 6% [1%, 12%] | 14% [6%, 23%] | 29% [17%, 43%] | 2.38 [1.93, 2.82] |
| mast3r/native / car | 2% [0%, 4%] | 2% [0%, 5%] | 9% [4%, 14%] | 3.08 [1.77, 3.25] |
| mast3r/native / pedestrian | 8% [2%, 16%] | 14% [6%, 25%] | 30% [15%, 47%] | 2.24 [1.84, 2.89] |
| cut3r/native / car | 1% [0%, 3%] | 4% [1%, 7%] | 18% [12%, 26%] | 2.73 [2.40, 2.84] |
| cut3r/native / pedestrian | 12% [6%, 21%] | 25% [17%, 36%] | 49% [37%, 61%] | 2.12 [1.43, 2.52] |
| dav2_metric/lidar / car | 9% [6%, 14%] | 32% [24%, 41%] | 50% [41%, 60%] | 1.65 [1.51, 1.97] |
| dav2_metric/lidar / pedestrian | 16% [11%, 21%] | 37% [32%, 43%] | 64% [58%, 72%] | 1.95 [1.80, 2.23] |
| dav2_metric/mono_depth_focal / car | 11% [5%, 17%] | 30% [22%, 40%] | 47% [38%, 57%] | 1.71 [1.38, 1.95] |
| dav2_metric/mono_depth_focal / pedestrian | 11% [5%, 18%] | 29% [19%, 39%] | 56% [46%, 66%] | 2.17 [1.60, 2.85] |
| dav2_metric/native / car | 3% [1%, 8%] | 13% [7%, 19%] | 35% [26%, 43%] | 2.47 [1.97, 2.99] |
| dav2_metric/native / pedestrian | 3% [1%, 6%] | 8% [3%, 13%] | 19% [8%, 32%] | 2.52 [1.92, 2.70] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt/lidar − mast3r/lidar / car | -1 [-8, +7] | -0.31 [-0.56, +0.29] |
| vggt/lidar − mast3r/lidar / pedestrian | +14 [-0, +28] | -0.71 [-1.05, -0.06] |
| vggt/lidar − cut3r/lidar / car | +7 [+1, +14] | -0.58 [-0.86, -0.09] |
| vggt/lidar − cut3r/lidar / pedestrian | -5 [-19, +6] | +0.24 [-0.08, +0.59] |
| vggt/lidar − monst3r/lidar / car | -2 [-9, +5] | -0.24 [-0.57, +0.23] |
| vggt/lidar − monst3r/lidar / pedestrian | +0 [-13, +11] | -0.38 [-0.70, +0.11] |
| vggt/lidar − dav2_metric/lidar / car | -3 [-9, +3] | -0.18 [-0.55, +0.22] |
| vggt/lidar − dav2_metric/lidar / pedestrian | +11 [-1, +21] | -1.21 [-1.49, -0.78] |
| mast3r/lidar − cut3r/lidar / car | +8 [+1, +15] | -0.28 [-0.78, +0.10] |
| mast3r/lidar − cut3r/lidar / pedestrian | -19 [-37, -3] | +0.95 [+0.23, +1.27] |
| mast3r/lidar − monst3r/lidar / car | -1 [-7, +5] | +0.07 [-0.46, +0.43] |
| mast3r/lidar − monst3r/lidar / pedestrian | -14 [-29, -1] | +0.33 [-0.47, +0.81] |
| mast3r/lidar − dav2_metric/lidar / car | -2 [-11, +6] | +0.13 [-0.47, +0.40] |
| mast3r/lidar − dav2_metric/lidar / pedestrian | -3 [-15, +8] | -0.49 [-1.21, -0.25] |
| cut3r/lidar − monst3r/lidar / car | -9 [-16, -2] | +0.34 [-0.06, +0.68] |
| cut3r/lidar − monst3r/lidar / pedestrian | +5 [-5, +15] | -0.62 [-0.87, -0.18] |
| cut3r/lidar − dav2_metric/lidar / car | -10 [-17, -5] | +0.40 [-0.00, +0.64] |
| cut3r/lidar − dav2_metric/lidar / pedestrian | +16 [+7, +26] | -1.45 [-1.71, -0.94] |
| monst3r/lidar − dav2_metric/lidar / car | -1 [-9, +6] | +0.06 [-0.30, +0.32] |
| monst3r/lidar − dav2_metric/lidar / pedestrian | +11 [+2, +21] | -0.82 [-1.29, -0.43] |
| vggt/ego_or_ground − mast3r/ego_or_ground / car | -11 [-20, -2] | +0.67 [+0.12, +1.06] |
| vggt/ego_or_ground − mast3r/ego_or_ground / pedestrian | +12 [+1, +22] | -0.12 [-0.74, +0.12] |
| vggt/ego_or_ground − cut3r/ego_or_ground / car | +0 [-8, +7] | -0.00 [-0.49, +0.47] |
| vggt/ego_or_ground − cut3r/ego_or_ground / pedestrian | -10 [-24, +1] | +0.30 [-0.16, +0.57] |
| vggt/ego_or_ground − monst3r/ego_or_ground / car | -3 [-10, +3] | +0.13 [-0.36, +0.42] |
| vggt/ego_or_ground − monst3r/ego_or_ground / pedestrian | -2 [-16, +11] | -0.04 [-0.60, +0.41] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / car | +11 [+3, +18] | -0.67 [-1.19, +0.02] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / pedestrian | -22 [-40, -8] | +0.41 [-0.09, +1.00] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / car | +7 [-2, +18] | -0.53 [-1.11, +0.05] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | -14 [-29, +0] | +0.08 [-0.61, +0.91] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / car | -3 [-11, +5] | +0.14 [-0.58, +0.66] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | +8 [-2, +19] | -0.33 [-0.77, +0.16] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / car | -3 [-10, +4] | +0.16 [-0.25, +0.57] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / pedestrian | +13 [-1, +28] | -0.19 [-0.89, +0.13] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / car | +3 [-3, +10] | -0.31 [-0.70, +0.48] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | -2 [-16, +10] | +0.10 [-0.55, +0.39] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / car | -2 [-8, +3] | -0.10 [-0.43, +0.32] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | +0 [-14, +11] | -0.35 [-0.78, -0.08] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / car | -5 [-14, +3] | -0.08 [-0.34, +0.39] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +14 [-1, +29] | -1.06 [-1.78, -0.49] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / car | +6 [-1, +14] | -0.46 [-0.90, +0.35] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | -14 [-37, +3] | +0.29 [-0.56, +1.03] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / car | +1 [-5, +6] | -0.25 [-0.57, +0.19] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | -13 [-31, +1] | -0.16 [-0.74, +0.54] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -2 [-9, +6] | -0.23 [-0.52, +0.18] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +2 [-12, +14] | -0.87 [-1.71, +0.12] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / car | -6 [-13, +1] | +0.21 [-0.53, +0.60] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | +2 [-8, +12] | -0.46 [-0.75, +0.06] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -8 [-14, -3] | +0.23 [-0.47, +0.64] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +16 [+3, +32] | -1.16 [-1.95, -0.39] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -2 [-9, +4] | +0.02 [-0.24, +0.36] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +14 [+4, +26] | -0.70 [-1.35, -0.18] |
| vggt/ground_plane − mast3r/ground_plane / car | -11 [-21, -4] | +0.44 [-0.02, +1.04] |
| vggt/ground_plane − mast3r/ground_plane / pedestrian | +4 [-7, +19] | -0.29 [-1.13, +0.22] |
| vggt/ground_plane − cut3r/ground_plane / car | +2 [-5, +7] | -0.05 [-0.30, +0.34] |
| vggt/ground_plane − cut3r/ground_plane / pedestrian | -12 [-23, +2] | +0.33 [-0.37, +0.76] |
| vggt/ground_plane − monst3r/ground_plane / car | -5 [-11, +1] | +0.14 [-0.11, +0.47] |
| vggt/ground_plane − monst3r/ground_plane / pedestrian | -8 [-20, +6] | +0.20 [-0.46, +0.72] |
| mast3r/ground_plane − cut3r/ground_plane / car | +13 [+4, +24] | -0.49 [-1.12, +0.06] |
| mast3r/ground_plane − cut3r/ground_plane / pedestrian | -16 [-34, -2] | +0.62 [-0.11, +1.20] |
| mast3r/ground_plane − monst3r/ground_plane / car | +7 [+1, +14] | -0.30 [-0.80, +0.10] |
| mast3r/ground_plane − monst3r/ground_plane / pedestrian | -13 [-29, +0] | +0.49 [+0.02, +1.05] |
| cut3r/ground_plane − monst3r/ground_plane / car | -6 [-14, +1] | +0.19 [-0.11, +0.52] |
| cut3r/ground_plane − monst3r/ground_plane / pedestrian | +3 [-4, +12] | -0.12 [-0.47, +0.37] |
| vggt/mono_depth − mast3r/mono_depth / car | +1 [-4, +6] | +0.07 [-0.82, +0.62] |
| vggt/mono_depth − mast3r/mono_depth / pedestrian | +2 [-4, +7] | +0.28 [-0.02, +1.34] |
| vggt/mono_depth − cut3r/mono_depth / car | -7 [-13, -1] | +0.60 [-0.07, +1.09] |
| vggt/mono_depth − cut3r/mono_depth / pedestrian | +0 [-6, +7] | +0.36 [-0.15, +0.75] |
| vggt/mono_depth − monst3r/mono_depth / car | -3 [-9, +2] | +0.26 [-0.57, +0.88] |
| vggt/mono_depth − monst3r/mono_depth / pedestrian | -3 [-8, +3] | +0.50 [+0.04, +1.01] |
| mast3r/mono_depth − cut3r/mono_depth / car | -8 [-14, -2] | +0.53 [-0.20, +1.17] |
| mast3r/mono_depth − cut3r/mono_depth / pedestrian | -2 [-8, +4] | +0.08 [-1.03, +0.54] |
| mast3r/mono_depth − monst3r/mono_depth / car | -5 [-10, +0] | +0.20 [-0.27, +0.91] |
| mast3r/mono_depth − monst3r/mono_depth / pedestrian | -4 [-10, +1] | +0.21 [-0.90, +0.71] |
| cut3r/mono_depth − monst3r/mono_depth / car | +3 [-2, +9] | -0.34 [-0.90, +0.35] |
| cut3r/mono_depth − monst3r/mono_depth / pedestrian | -3 [-6, +2] | +0.13 [-0.20, +0.63] |
| mast3r/native − cut3r/native / car | -2 [-6, +2] | +0.35 [-0.90, +0.75] |
| mast3r/native − cut3r/native / pedestrian | -12 [-18, -5] | +0.11 [-0.37, +0.82] |
| mast3r/native − dav2_metric/native / car | -10 [-17, -5] | +0.61 [-0.82, +1.19] |
| mast3r/native − dav2_metric/native / pedestrian | +6 [-5, +20] | -0.28 [-0.79, +0.73] |
| cut3r/native − dav2_metric/native / car | -9 [-15, -2] | +0.26 [-0.40, +0.77] |
| cut3r/native − dav2_metric/native / pedestrian | +18 [+7, +31] | -0.39 [-1.06, +0.29] |

Detections after the range limit. `ignored` landed on an annotated object that is not scored (out of range, no LiDAR return, centre outside the image, or a compatible class such as a truck for "car") and count neither way. AP as in nuScenes.

| run / class | detections | ignored @2 m | precision @2 m | recall @2 m | AP @0.5 | AP @1 | AP @2 | AP @4 | mean AP |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 105 | 12 | 72% | 43% | 0.000 | 0.000 | 0.260 | 0.474 | 0.184 |
| lidar_oracle/native / pedestrian | 92 | 3 | 91% | 71% | 0.560 | 0.583 | 0.648 | 0.670 | 0.615 |
| vggt/lidar / car | 137 | 10 | 37% | 29% | 0.000 | 0.003 | 0.076 | 0.235 | 0.078 |
| vggt/lidar / pedestrian | 108 | 3 | 53% | 48% | 0.022 | 0.116 | 0.241 | 0.412 | 0.197 |
| mast3r/lidar / car | 125 | 12 | 42% | 30% | 0.000 | 0.000 | 0.083 | 0.279 | 0.090 |
| mast3r/lidar / pedestrian | 101 | 4 | 41% | 35% | 0.000 | 0.025 | 0.086 | 0.216 | 0.082 |
| cut3r/lidar / car | 142 | 10 | 27% | 22% | 0.000 | 0.000 | 0.025 | 0.218 | 0.061 |
| cut3r/lidar / pedestrian | 106 | 3 | 59% | 53% | 0.108 | 0.213 | 0.349 | 0.549 | 0.305 |
| monst3r/lidar / car | 141 | 8 | 38% | 31% | 0.000 | 0.001 | 0.069 | 0.296 | 0.091 |
| monst3r/lidar / pedestrian | 109 | 2 | 52% | 48% | 0.013 | 0.104 | 0.280 | 0.513 | 0.228 |
| vggt/ego_or_ground / car | 141 | 7 | 24% | 19% | 0.000 | 0.000 | 0.017 | 0.185 | 0.050 |
| vggt/ego_or_ground / pedestrian | 102 | 4 | 50% | 43% | 0.001 | 0.066 | 0.216 | 0.355 | 0.160 |
| mast3r/ego_or_ground / car | 126 | 13 | 42% | 30% | 0.000 | 0.007 | 0.079 | 0.283 | 0.092 |
| mast3r/ego_or_ground / pedestrian | 100 | 2 | 37% | 31% | 0.000 | 0.016 | 0.073 | 0.217 | 0.076 |
| cut3r/ego_or_ground / car | 145 | 10 | 23% | 19% | 0.000 | 0.000 | 0.017 | 0.187 | 0.051 |
| cut3r/ego_or_ground / pedestrian | 109 | 1 | 58% | 53% | 0.042 | 0.155 | 0.350 | 0.521 | 0.267 |
| monst3r/ego_or_ground / car | 139 | 10 | 29% | 23% | 0.000 | 0.000 | 0.026 | 0.234 | 0.065 |
| monst3r/ego_or_ground / pedestrian | 110 | 1 | 48% | 45% | 0.034 | 0.100 | 0.247 | 0.515 | 0.224 |
| vggt/mono_depth_focal / car | 140 | 9 | 31% | 25% | 0.000 | 0.000 | 0.051 | 0.218 | 0.067 |
| vggt/mono_depth_focal / pedestrian | 110 | 2 | 46% | 43% | 0.000 | 0.045 | 0.192 | 0.329 | 0.141 |
| mast3r/mono_depth_focal / car | 128 | 8 | 38% | 28% | 0.000 | 0.000 | 0.076 | 0.204 | 0.070 |
| mast3r/mono_depth_focal / pedestrian | 108 | 3 | 33% | 31% | 0.000 | 0.010 | 0.055 | 0.175 | 0.060 |
| cut3r/mono_depth_focal / car | 144 | 9 | 26% | 22% | 0.000 | 0.001 | 0.025 | 0.198 | 0.056 |
| cut3r/mono_depth_focal / pedestrian | 109 | 3 | 49% | 45% | 0.002 | 0.115 | 0.271 | 0.447 | 0.209 |
| monst3r/mono_depth_focal / car | 136 | 13 | 35% | 27% | 0.000 | 0.000 | 0.055 | 0.235 | 0.073 |
| monst3r/mono_depth_focal / pedestrian | 110 | 1 | 46% | 43% | 0.000 | 0.026 | 0.222 | 0.518 | 0.192 |
| vggt/ground_plane / car | 146 | 5 | 11% | 9% | 0.000 | 0.000 | 0.000 | 0.095 | 0.024 |
| vggt/ground_plane / pedestrian | 115 | 1 | 37% | 36% | 0.000 | 0.066 | 0.144 | 0.369 | 0.145 |
| mast3r/ground_plane / car | 130 | 10 | 28% | 21% | 0.000 | 0.000 | 0.026 | 0.217 | 0.061 |
| mast3r/ground_plane / pedestrian | 99 | 1 | 38% | 32% | 0.000 | 0.008 | 0.085 | 0.255 | 0.087 |
| cut3r/ground_plane / car | 151 | 5 | 9% | 7% | 0.000 | 0.000 | 0.000 | 0.053 | 0.013 |
| cut3r/ground_plane / pedestrian | 109 | 2 | 52% | 48% | 0.013 | 0.105 | 0.230 | 0.442 | 0.198 |
| monst3r/ground_plane / car | 144 | 8 | 17% | 14% | 0.000 | 0.000 | 0.004 | 0.170 | 0.043 |
| monst3r/ground_plane / pedestrian | 110 | 2 | 48% | 45% | 0.024 | 0.107 | 0.236 | 0.525 | 0.223 |
| vggt/mono_depth / car | 119 | 3 | 15% | 10% | 0.000 | 0.000 | 0.000 | 0.063 | 0.016 |
| vggt/mono_depth / pedestrian | 102 | 1 | 13% | 11% | 0.000 | 0.000 | 0.001 | 0.085 | 0.022 |
| mast3r/mono_depth / car | 119 | 1 | 13% | 9% | 0.000 | 0.000 | 0.000 | 0.053 | 0.013 |
| mast3r/mono_depth / pedestrian | 87 | 2 | 13% | 9% | 0.000 | 0.000 | 0.000 | 0.018 | 0.005 |
| cut3r/mono_depth / car | 129 | 5 | 23% | 17% | 0.000 | 0.000 | 0.010 | 0.141 | 0.038 |
| cut3r/mono_depth / pedestrian | 91 | 0 | 14% | 11% | 0.000 | 0.000 | 0.001 | 0.088 | 0.022 |
| monst3r/mono_depth / car | 115 | 2 | 21% | 14% | 0.000 | 0.000 | 0.004 | 0.117 | 0.030 |
| monst3r/mono_depth / pedestrian | 90 | 0 | 18% | 14% | 0.000 | 0.000 | 0.003 | 0.070 | 0.018 |
| mast3r/native / car | 156 | 3 | 3% | 2% | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| mast3r/native / pedestrian | 120 | 0 | 13% | 14% | 0.000 | 0.000 | 0.005 | 0.078 | 0.021 |
| cut3r/native / car | 151 | 4 | 5% | 4% | 0.000 | 0.000 | 0.000 | 0.013 | 0.003 |
| cut3r/native / pedestrian | 111 | 2 | 27% | 25% | 0.000 | 0.001 | 0.064 | 0.281 | 0.087 |
| dav2_metric/lidar / car | 144 | 10 | 39% | 32% | 0.000 | 0.000 | 0.088 | 0.323 | 0.103 |
| dav2_metric/lidar / pedestrian | 112 | 1 | 39% | 37% | 0.000 | 0.007 | 0.126 | 0.481 | 0.153 |
| dav2_metric/mono_depth_focal / car | 142 | 10 | 37% | 30% | 0.000 | 0.000 | 0.084 | 0.278 | 0.091 |
| dav2_metric/mono_depth_focal / pedestrian | 115 | 0 | 30% | 29% | 0.000 | 0.000 | 0.053 | 0.330 | 0.096 |
| dav2_metric/native / car | 120 | 5 | 18% | 13% | 0.000 | 0.000 | 0.002 | 0.130 | 0.033 |
| dav2_metric/native / pedestrian | 96 | 0 | 9% | 8% | 0.000 | 0.000 | 0.000 | 0.020 | 0.005 |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 23 | 96% | 83% | 87% | 96% | 96% | 0.11 | -0.08 | 0.07 |
| lidar_oracle/native / 10–20 | 72 | 88% | 38% | 47% | 78% | 88% | 0.94 | -0.75 | 0.18 |
| lidar_oracle/native / 20–30 | 106 | 63% | 24% | 31% | 57% | 63% | 1.00 | -0.81 | 0.14 |
| lidar_oracle/native / 30–50 | 92 | 32% | 7% | 9% | 24% | 32% | 1.58 | -1.37 | 0.22 |
| vggt/lidar / 0–10 | 23 | 61% | 39% | 52% | 61% | 61% | 0.34 | +0.10 | 0.12 |
| vggt/lidar / 10–20 | 72 | 76% | 18% | 44% | 71% | 76% | 0.85 | -0.57 | 0.14 |
| vggt/lidar / 20–30 | 106 | 55% | 4% | 16% | 32% | 55% | 1.55 | -0.82 | 0.15 |
| vggt/lidar / 30–50 | 92 | 26% | 1% | 4% | 10% | 26% | 2.26 | -1.52 | 0.21 |
| mast3r/lidar / 0–10 | 23 | 43% | 4% | 17% | 30% | 43% | 1.63 | +1.00 | 0.20 |
| mast3r/lidar / 10–20 | 72 | 69% | 11% | 31% | 53% | 69% | 1.12 | -0.60 | 0.17 |
| mast3r/lidar / 20–30 | 106 | 52% | 4% | 14% | 37% | 52% | 1.48 | -1.04 | 0.20 |
| mast3r/lidar / 30–50 | 92 | 28% | 0% | 5% | 10% | 28% | 2.58 | -2.53 | 0.24 |
| cut3r/lidar / 0–10 | 23 | 96% | 70% | 83% | 96% | 96% | 0.29 | +0.18 | 0.06 |
| cut3r/lidar / 10–20 | 72 | 82% | 19% | 33% | 62% | 82% | 1.16 | -0.93 | 0.18 |
| cut3r/lidar / 20–30 | 106 | 53% | 9% | 16% | 26% | 53% | 2.06 | -0.65 | 0.19 |
| cut3r/lidar / 30–50 | 92 | 16% | 1% | 3% | 7% | 16% | 2.26 | +0.15 | 0.33 |
| monst3r/lidar / 0–10 | 23 | 87% | 35% | 61% | 74% | 87% | 0.67 | +0.50 | 0.15 |
| monst3r/lidar / 10–20 | 72 | 82% | 8% | 32% | 57% | 82% | 1.27 | -0.53 | 0.21 |
| monst3r/lidar / 20–30 | 106 | 56% | 7% | 14% | 38% | 56% | 1.58 | -1.13 | 0.16 |
| monst3r/lidar / 30–50 | 92 | 30% | 2% | 8% | 14% | 30% | 2.01 | -0.33 | 0.14 |
| vggt/ego_or_ground / 0–10 | 23 | 65% | 30% | 48% | 57% | 65% | 0.62 | -0.49 | 0.06 |
| vggt/ego_or_ground / 10–20 | 72 | 76% | 10% | 24% | 51% | 76% | 1.53 | -1.11 | 0.16 |
| vggt/ego_or_ground / 20–30 | 106 | 47% | 3% | 17% | 29% | 47% | 1.41 | -0.61 | 0.16 |
| vggt/ego_or_ground / 30–50 | 92 | 22% | 1% | 1% | 4% | 22% | 2.74 | -2.23 | 0.22 |
| mast3r/ego_or_ground / 0–10 | 23 | 43% | 4% | 17% | 30% | 43% | 1.31 | +0.98 | 0.21 |
| mast3r/ego_or_ground / 10–20 | 72 | 65% | 7% | 26% | 44% | 65% | 1.18 | -0.80 | 0.24 |
| mast3r/ego_or_ground / 20–30 | 106 | 57% | 8% | 18% | 37% | 57% | 1.53 | -1.06 | 0.10 |
| mast3r/ego_or_ground / 30–50 | 92 | 25% | 3% | 9% | 13% | 25% | 1.73 | -0.68 | 0.39 |
| cut3r/ego_or_ground / 0–10 | 23 | 96% | 61% | 78% | 91% | 96% | 0.45 | -0.32 | 0.06 |
| cut3r/ego_or_ground / 10–20 | 72 | 82% | 12% | 29% | 60% | 82% | 1.45 | -0.98 | 0.20 |
| cut3r/ego_or_ground / 20–30 | 106 | 46% | 8% | 17% | 24% | 46% | 2.00 | -0.71 | 0.16 |
| cut3r/ego_or_ground / 30–50 | 92 | 16% | 2% | 3% | 9% | 16% | 2.19 | -0.52 | 0.13 |
| monst3r/ego_or_ground / 0–10 | 23 | 87% | 61% | 70% | 83% | 87% | 0.36 | +0.16 | 0.08 |
| monst3r/ego_or_ground / 10–20 | 72 | 79% | 11% | 24% | 46% | 79% | 1.88 | -0.81 | 0.21 |
| monst3r/ego_or_ground / 20–30 | 106 | 53% | 4% | 9% | 30% | 53% | 1.95 | -1.14 | 0.19 |
| monst3r/ego_or_ground / 30–50 | 92 | 24% | 3% | 7% | 10% | 24% | 2.92 | -0.58 | 0.19 |
| vggt/mono_depth_focal / 0–10 | 23 | 61% | 9% | 35% | 57% | 61% | 1.00 | +0.68 | 0.29 |
| vggt/mono_depth_focal / 10–20 | 72 | 76% | 12% | 33% | 62% | 76% | 1.17 | -0.30 | 0.19 |
| vggt/mono_depth_focal / 20–30 | 106 | 52% | 8% | 16% | 29% | 52% | 1.57 | -0.89 | 0.22 |
| vggt/mono_depth_focal / 30–50 | 92 | 16% | 1% | 1% | 7% | 16% | 2.15 | -1.30 | 0.24 |
| mast3r/mono_depth_focal / 0–10 | 23 | 35% | 4% | 4% | 22% | 35% | 1.28 | +1.13 | 0.16 |
| mast3r/mono_depth_focal / 10–20 | 72 | 65% | 6% | 26% | 54% | 65% | 1.11 | -0.68 | 0.26 |
| mast3r/mono_depth_focal / 20–30 | 106 | 49% | 7% | 11% | 28% | 49% | 1.79 | -0.89 | 0.15 |
| mast3r/mono_depth_focal / 30–50 | 92 | 21% | 4% | 9% | 12% | 21% | 1.62 | -0.15 | 0.46 |
| cut3r/mono_depth_focal / 0–10 | 23 | 96% | 26% | 65% | 83% | 96% | 0.77 | +0.65 | 0.14 |
| cut3r/mono_depth_focal / 10–20 | 72 | 79% | 12% | 36% | 58% | 79% | 1.23 | -0.50 | 0.21 |
| cut3r/mono_depth_focal / 20–30 | 106 | 53% | 7% | 15% | 26% | 53% | 2.17 | -0.58 | 0.21 |
| cut3r/mono_depth_focal / 30–50 | 92 | 8% | 1% | 1% | 2% | 8% | 3.17 | -0.86 | 0.71 |
| monst3r/mono_depth_focal / 0–10 | 23 | 87% | 17% | 35% | 74% | 87% | 1.12 | +0.99 | 0.16 |
| monst3r/mono_depth_focal / 10–20 | 72 | 81% | 6% | 21% | 60% | 81% | 1.36 | -0.76 | 0.24 |
| monst3r/mono_depth_focal / 20–30 | 106 | 53% | 3% | 5% | 25% | 53% | 2.09 | -1.39 | 0.22 |
| monst3r/mono_depth_focal / 30–50 | 92 | 22% | 3% | 8% | 13% | 22% | 1.88 | -0.03 | 0.29 |
| vggt/ground_plane / 0–10 | 23 | 65% | 30% | 52% | 57% | 65% | 0.62 | -0.48 | 0.06 |
| vggt/ground_plane / 10–20 | 72 | 75% | 7% | 22% | 36% | 75% | 2.19 | -2.01 | 0.20 |
| vggt/ground_plane / 20–30 | 106 | 40% | 0% | 5% | 16% | 40% | 2.24 | -2.04 | 0.17 |
| vggt/ground_plane / 30–50 | 92 | 12% | 0% | 0% | 3% | 12% | 2.22 | -1.94 | 0.83 |
| mast3r/ground_plane / 0–10 | 23 | 43% | 9% | 17% | 35% | 43% | 1.31 | +0.93 | 0.21 |
| mast3r/ground_plane / 10–20 | 72 | 74% | 1% | 15% | 40% | 74% | 1.78 | -1.18 | 0.24 |
| mast3r/ground_plane / 20–30 | 106 | 52% | 7% | 15% | 26% | 52% | 2.04 | -0.75 | 0.13 |
| mast3r/ground_plane / 30–50 | 92 | 15% | 4% | 5% | 10% | 15% | 1.87 | -0.65 | 0.25 |
| cut3r/ground_plane / 0–10 | 23 | 96% | 61% | 83% | 87% | 96% | 0.45 | -0.36 | 0.06 |
| cut3r/ground_plane / 10–20 | 72 | 72% | 10% | 21% | 38% | 72% | 2.34 | -1.60 | 0.14 |
| cut3r/ground_plane / 20–30 | 106 | 33% | 3% | 8% | 16% | 33% | 2.00 | -0.44 | 0.42 |
| cut3r/ground_plane / 30–50 | 92 | 10% | 2% | 4% | 7% | 10% | 1.03 | -0.36 | 0.13 |
| monst3r/ground_plane / 0–10 | 23 | 87% | 61% | 65% | 83% | 87% | 0.34 | +0.09 | 0.08 |
| monst3r/ground_plane / 10–20 | 72 | 78% | 11% | 24% | 46% | 78% | 1.90 | -1.26 | 0.20 |
| monst3r/ground_plane / 20–30 | 106 | 51% | 0% | 9% | 17% | 51% | 2.40 | -1.56 | 0.25 |
| monst3r/ground_plane / 30–50 | 92 | 18% | 1% | 2% | 8% | 18% | 2.19 | -1.24 | 0.44 |
| vggt/mono_depth / 0–10 | 23 | 26% | 0% | 4% | 4% | 26% | 2.86 | +2.26 | 0.99 |
| vggt/mono_depth / 10–20 | 72 | 39% | 3% | 4% | 11% | 39% | 2.74 | +2.54 | 0.37 |
| vggt/mono_depth / 20–30 | 106 | 26% | 2% | 5% | 9% | 26% | 2.71 | +0.21 | 0.41 |
| vggt/mono_depth / 30–50 | 92 | 26% | 1% | 5% | 13% | 26% | 2.82 | -0.01 | 1.37 |
| mast3r/mono_depth / 0–10 | 23 | 13% | 0% | 0% | 4% | 13% | 2.91 | +1.78 | 0.21 |
| mast3r/mono_depth / 10–20 | 72 | 32% | 0% | 1% | 14% | 32% | 2.56 | +1.29 | 0.26 |
| mast3r/mono_depth / 20–30 | 106 | 23% | 0% | 2% | 7% | 23% | 2.71 | +0.38 | 1.09 |
| mast3r/mono_depth / 30–50 | 92 | 17% | 2% | 2% | 10% | 17% | 2.45 | +0.45 | 1.31 |
| cut3r/mono_depth / 0–10 | 23 | 43% | 0% | 0% | 9% | 43% | 2.57 | +2.38 | 0.40 |
| cut3r/mono_depth / 10–20 | 72 | 46% | 4% | 8% | 15% | 46% | 2.44 | +2.07 | 0.35 |
| cut3r/mono_depth / 20–30 | 106 | 28% | 0% | 3% | 12% | 28% | 2.76 | -0.43 | 0.28 |
| cut3r/mono_depth / 30–50 | 92 | 27% | 2% | 3% | 18% | 27% | 1.61 | +1.22 | 0.29 |
| monst3r/mono_depth / 0–10 | 23 | 30% | 0% | 4% | 9% | 30% | 2.77 | +2.20 | 0.73 |
| monst3r/mono_depth / 10–20 | 72 | 42% | 3% | 11% | 22% | 42% | 1.80 | +1.25 | 0.38 |
| monst3r/mono_depth / 20–30 | 106 | 28% | 3% | 5% | 10% | 28% | 2.71 | +0.84 | 0.60 |
| monst3r/mono_depth / 30–50 | 92 | 24% | 1% | 4% | 12% | 24% | 2.59 | +0.89 | 0.96 |
| mast3r/native / 0–10 | 23 | 78% | 9% | 26% | 39% | 78% | 2.30 | -1.78 | 0.60 |
| mast3r/native / 10–20 | 72 | 36% | 1% | 7% | 10% | 36% | 2.73 | -2.27 | 0.51 |
| mast3r/native / 20–30 | 106 | 6% | 0% | 1% | 4% | 6% | 1.80 | -1.67 | 0.30 |
| mast3r/native / 30–50 | 92 | 1% | 0% | 0% | 0% | 1% | 3.22 | -0.60 | 3.16 |
| cut3r/native / 0–10 | 23 | 96% | 4% | 35% | 65% | 96% | 1.30 | +0.37 | 0.27 |
| cut3r/native / 10–20 | 72 | 62% | 4% | 10% | 22% | 62% | 2.52 | -1.99 | 0.23 |
| cut3r/native / 20–30 | 106 | 17% | 0% | 1% | 5% | 17% | 2.82 | -1.45 | 0.59 |
| cut3r/native / 30–50 | 92 | 5% | 0% | 0% | 1% | 5% | 2.19 | -0.07 | 1.73 |
| dav2_metric/lidar / 0–10 | 23 | 74% | 4% | 17% | 48% | 74% | 1.93 | +1.92 | 0.25 |
| dav2_metric/lidar / 10–20 | 72 | 75% | 7% | 14% | 54% | 75% | 1.63 | -0.96 | 0.27 |
| dav2_metric/lidar / 20–30 | 106 | 63% | 5% | 18% | 38% | 63% | 1.64 | -0.53 | 0.17 |
| dav2_metric/lidar / 30–50 | 92 | 28% | 0% | 2% | 11% | 28% | 2.30 | -1.50 | 0.51 |
| dav2_metric/mono_depth_focal / 0–10 | 23 | 70% | 0% | 4% | 26% | 70% | 2.61 | +2.61 | 0.22 |
| dav2_metric/mono_depth_focal / 10–20 | 72 | 75% | 6% | 17% | 53% | 75% | 1.52 | -1.03 | 0.26 |
| dav2_metric/mono_depth_focal / 20–30 | 106 | 58% | 6% | 16% | 32% | 58% | 2.36 | -0.94 | 0.16 |
| dav2_metric/mono_depth_focal / 30–50 | 92 | 18% | 1% | 2% | 9% | 18% | 2.00 | -1.03 | 0.31 |
| dav2_metric/native / 0–10 | 23 | 9% | 0% | 0% | 4% | 9% | 1.77 | +1.68 | 0.56 |
| dav2_metric/native / 10–20 | 72 | 38% | 0% | 4% | 15% | 38% | 2.39 | +2.33 | 0.41 |
| dav2_metric/native / 20–30 | 106 | 28% | 0% | 2% | 9% | 28% | 2.86 | +1.81 | 0.59 |
| dav2_metric/native / 30–50 | 92 | 27% | 2% | 5% | 10% | 27% | 2.44 | +0.86 | 0.55 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 48 | 17% | 6% | 8% | 15% | 17% | 0.99 | -0.35 | 0.79 |
| lidar_oracle/native / 40–60% | 33 | 27% | 9% | 12% | 24% | 27% | 1.35 | -0.05 | 0.53 |
| lidar_oracle/native / 60–80% | 40 | 60% | 22% | 30% | 60% | 60% | 0.98 | -0.61 | 0.22 |
| lidar_oracle/native / 80–100% | 172 | 81% | 36% | 44% | 70% | 81% | 0.93 | -0.69 | 0.13 |
| vggt/lidar / 0–40% | 48 | 25% | 6% | 10% | 15% | 25% | 1.05 | -0.45 | 0.58 |
| vggt/lidar / 40–60% | 33 | 15% | 3% | 6% | 12% | 15% | 1.12 | -1.11 | 0.12 |
| vggt/lidar / 60–80% | 40 | 52% | 12% | 28% | 38% | 52% | 0.95 | -0.84 | 0.33 |
| vggt/lidar / 80–100% | 172 | 66% | 10% | 27% | 48% | 66% | 1.20 | -0.58 | 0.13 |
| mast3r/lidar / 0–40% | 48 | 23% | 0% | 2% | 8% | 23% | 2.45 | -0.61 | 1.12 |
| mast3r/lidar / 40–60% | 33 | 30% | 0% | 9% | 18% | 30% | 1.49 | -0.78 | 0.61 |
| mast3r/lidar / 60–80% | 40 | 55% | 8% | 22% | 35% | 55% | 1.24 | -0.89 | 0.27 |
| mast3r/lidar / 80–100% | 172 | 57% | 6% | 19% | 40% | 57% | 1.52 | -0.76 | 0.13 |
| cut3r/lidar / 0–40% | 48 | 19% | 0% | 4% | 6% | 19% | 2.81 | -0.50 | 0.77 |
| cut3r/lidar / 40–60% | 33 | 30% | 9% | 9% | 27% | 30% | 1.50 | -0.26 | 0.28 |
| cut3r/lidar / 60–80% | 40 | 45% | 8% | 18% | 30% | 45% | 1.18 | -0.28 | 0.36 |
| cut3r/lidar / 80–100% | 172 | 67% | 20% | 30% | 45% | 67% | 1.37 | -0.11 | 0.13 |
| monst3r/lidar / 0–40% | 48 | 29% | 8% | 10% | 15% | 29% | 1.98 | +0.21 | 0.72 |
| monst3r/lidar / 40–60% | 33 | 30% | 0% | 3% | 24% | 30% | 1.51 | -0.23 | 0.31 |
| monst3r/lidar / 60–80% | 40 | 52% | 0% | 15% | 38% | 52% | 1.38 | -0.54 | 0.32 |
| monst3r/lidar / 80–100% | 172 | 70% | 11% | 27% | 47% | 70% | 1.45 | -0.43 | 0.12 |
| vggt/ego_or_ground / 0–40% | 48 | 17% | 0% | 6% | 6% | 17% | 2.56 | +0.30 | 1.24 |
| vggt/ego_or_ground / 40–60% | 33 | 18% | 0% | 6% | 12% | 18% | 1.28 | -0.52 | 0.27 |
| vggt/ego_or_ground / 60–80% | 40 | 52% | 5% | 12% | 28% | 52% | 1.89 | -1.55 | 0.34 |
| vggt/ego_or_ground / 80–100% | 172 | 61% | 9% | 22% | 39% | 61% | 1.48 | -0.97 | 0.12 |
| mast3r/ego_or_ground / 0–40% | 48 | 25% | 0% | 6% | 12% | 25% | 2.23 | +0.24 | 0.76 |
| mast3r/ego_or_ground / 40–60% | 33 | 21% | 0% | 9% | 12% | 21% | 1.13 | -0.89 | 0.28 |
| mast3r/ego_or_ground / 60–80% | 40 | 52% | 8% | 22% | 40% | 52% | 1.17 | -0.86 | 0.30 |
| mast3r/ego_or_ground / 80–100% | 172 | 58% | 8% | 20% | 37% | 58% | 1.41 | -0.82 | 0.12 |
| cut3r/ego_or_ground / 0–40% | 48 | 19% | 2% | 4% | 10% | 19% | 2.12 | -0.52 | 0.69 |
| cut3r/ego_or_ground / 40–60% | 33 | 18% | 3% | 12% | 15% | 18% | 0.77 | -0.43 | 0.12 |
| cut3r/ego_or_ground / 60–80% | 40 | 45% | 5% | 12% | 35% | 45% | 1.19 | -0.71 | 0.40 |
| cut3r/ego_or_ground / 80–100% | 172 | 65% | 17% | 28% | 42% | 65% | 1.40 | -0.70 | 0.12 |
| monst3r/ego_or_ground / 0–40% | 48 | 25% | 6% | 8% | 12% | 25% | 2.38 | -0.01 | 0.63 |
| monst3r/ego_or_ground / 40–60% | 33 | 30% | 0% | 6% | 21% | 30% | 1.51 | +0.36 | 0.20 |
| monst3r/ego_or_ground / 60–80% | 40 | 50% | 2% | 8% | 30% | 50% | 2.04 | -1.13 | 0.36 |
| monst3r/ego_or_ground / 80–100% | 172 | 66% | 15% | 23% | 40% | 66% | 1.72 | -0.57 | 0.12 |
| vggt/mono_depth_focal / 0–40% | 48 | 25% | 0% | 8% | 15% | 25% | 1.65 | -0.46 | 0.77 |
| vggt/mono_depth_focal / 40–60% | 33 | 15% | 3% | 6% | 12% | 15% | 1.04 | +0.17 | 0.12 |
| vggt/mono_depth_focal / 60–80% | 40 | 42% | 8% | 18% | 32% | 42% | 1.19 | -0.26 | 0.36 |
| vggt/mono_depth_focal / 80–100% | 172 | 61% | 9% | 22% | 41% | 61% | 1.35 | -0.42 | 0.19 |
| mast3r/mono_depth_focal / 0–40% | 48 | 21% | 2% | 4% | 8% | 21% | 2.61 | -0.07 | 1.18 |
| mast3r/mono_depth_focal / 40–60% | 33 | 24% | 0% | 9% | 12% | 24% | 2.02 | -1.13 | 0.32 |
| mast3r/mono_depth_focal / 60–80% | 40 | 52% | 5% | 20% | 40% | 52% | 1.11 | -0.55 | 0.29 |
| mast3r/mono_depth_focal / 80–100% | 172 | 51% | 8% | 16% | 35% | 51% | 1.39 | -0.47 | 0.16 |
| cut3r/mono_depth_focal / 0–40% | 48 | 19% | 6% | 8% | 10% | 19% | 1.63 | -0.41 | 0.52 |
| cut3r/mono_depth_focal / 40–60% | 33 | 21% | 0% | 6% | 15% | 21% | 1.28 | +0.51 | 0.21 |
| cut3r/mono_depth_focal / 60–80% | 40 | 42% | 2% | 18% | 32% | 42% | 1.21 | -0.61 | 0.36 |
| cut3r/mono_depth_focal / 80–100% | 172 | 63% | 11% | 26% | 40% | 63% | 1.36 | -0.18 | 0.16 |
| monst3r/mono_depth_focal / 0–40% | 48 | 27% | 4% | 4% | 17% | 27% | 1.96 | -0.01 | 0.60 |
| monst3r/mono_depth_focal / 40–60% | 33 | 27% | 0% | 0% | 18% | 27% | 1.65 | +0.82 | 0.24 |
| monst3r/mono_depth_focal / 60–80% | 40 | 50% | 2% | 12% | 32% | 50% | 1.27 | -0.52 | 0.43 |
| monst3r/mono_depth_focal / 80–100% | 172 | 65% | 6% | 16% | 42% | 65% | 1.59 | -0.68 | 0.16 |
| vggt/ground_plane / 0–40% | 48 | 6% | 0% | 0% | 0% | 6% | 2.54 | -2.23 | 0.07 |
| vggt/ground_plane / 40–60% | 33 | 12% | 0% | 3% | 3% | 12% | 2.82 | -0.98 | 0.73 |
| vggt/ground_plane / 60–80% | 40 | 42% | 5% | 5% | 15% | 42% | 2.25 | -2.04 | 0.44 |
| vggt/ground_plane / 80–100% | 172 | 57% | 6% | 17% | 30% | 57% | 2.00 | -1.47 | 0.14 |
| mast3r/ground_plane / 0–40% | 48 | 15% | 0% | 2% | 8% | 15% | 1.95 | +0.54 | 1.48 |
| mast3r/ground_plane / 40–60% | 33 | 12% | 0% | 0% | 3% | 12% | 2.58 | +0.21 | 0.74 |
| mast3r/ground_plane / 60–80% | 40 | 55% | 8% | 10% | 30% | 55% | 1.83 | -1.46 | 0.29 |
| mast3r/ground_plane / 80–100% | 172 | 58% | 6% | 18% | 33% | 58% | 1.74 | -0.80 | 0.15 |
| cut3r/ground_plane / 0–40% | 48 | 10% | 0% | 4% | 8% | 10% | 1.19 | -0.28 | 0.49 |
| cut3r/ground_plane / 40–60% | 33 | 21% | 0% | 6% | 9% | 21% | 2.03 | -0.83 | 0.67 |
| cut3r/ground_plane / 60–80% | 40 | 32% | 2% | 5% | 15% | 32% | 2.50 | -1.95 | 0.45 |
| cut3r/ground_plane / 80–100% | 172 | 54% | 15% | 23% | 33% | 54% | 1.51 | -0.80 | 0.13 |
| monst3r/ground_plane / 0–40% | 48 | 21% | 6% | 10% | 12% | 21% | 1.44 | -0.55 | 0.37 |
| monst3r/ground_plane / 40–60% | 33 | 30% | 3% | 9% | 18% | 30% | 1.64 | -0.86 | 0.52 |
| monst3r/ground_plane / 60–80% | 40 | 48% | 0% | 5% | 22% | 48% | 2.05 | -1.23 | 0.36 |
| monst3r/ground_plane / 80–100% | 172 | 63% | 11% | 20% | 33% | 63% | 2.01 | -1.08 | 0.15 |
| vggt/mono_depth / 0–40% | 48 | 27% | 2% | 2% | 8% | 27% | 2.89 | -1.20 | 0.92 |
| vggt/mono_depth / 40–60% | 33 | 36% | 0% | 6% | 18% | 36% | 2.11 | -0.65 | 0.87 |
| vggt/mono_depth / 60–80% | 40 | 32% | 0% | 2% | 12% | 32% | 3.13 | +1.30 | 1.26 |
| vggt/mono_depth / 80–100% | 172 | 28% | 2% | 6% | 9% | 28% | 2.74 | +2.05 | 0.34 |
| mast3r/mono_depth / 0–40% | 48 | 19% | 0% | 0% | 2% | 19% | 2.92 | -0.30 | 1.18 |
| mast3r/mono_depth / 40–60% | 33 | 27% | 0% | 0% | 15% | 27% | 2.19 | +0.87 | 1.02 |
| mast3r/mono_depth / 60–80% | 40 | 28% | 2% | 2% | 10% | 28% | 2.99 | +0.37 | 1.98 |
| mast3r/mono_depth / 80–100% | 172 | 22% | 1% | 2% | 10% | 22% | 2.31 | +0.92 | 0.37 |
| cut3r/mono_depth / 0–40% | 48 | 15% | 0% | 6% | 6% | 15% | 2.73 | -0.58 | 0.37 |
| cut3r/mono_depth / 40–60% | 33 | 39% | 0% | 3% | 18% | 39% | 2.34 | -0.27 | 1.00 |
| cut3r/mono_depth / 60–80% | 40 | 30% | 0% | 0% | 12% | 30% | 2.28 | +0.24 | 0.98 |
| cut3r/mono_depth / 80–100% | 172 | 38% | 3% | 5% | 17% | 38% | 2.17 | +1.81 | 0.22 |
| monst3r/mono_depth / 0–40% | 48 | 23% | 0% | 0% | 2% | 23% | 3.06 | +1.47 | 1.80 |
| monst3r/mono_depth / 40–60% | 33 | 24% | 0% | 6% | 9% | 24% | 2.90 | +1.00 | 1.52 |
| monst3r/mono_depth / 60–80% | 40 | 32% | 0% | 0% | 8% | 32% | 2.72 | +0.37 | 1.59 |
| monst3r/mono_depth / 80–100% | 172 | 33% | 3% | 9% | 19% | 33% | 1.85 | +1.21 | 0.34 |
| mast3r/native / 0–40% | 48 | 6% | 0% | 2% | 4% | 6% | 2.82 | -2.82 | 0.46 |
| mast3r/native / 40–60% | 33 | 3% | 0% | 0% | 0% | 3% | 2.07 | +2.07 | 0.03 |
| mast3r/native / 60–80% | 40 | 15% | 0% | 2% | 2% | 15% | 2.73 | -2.32 | 0.93 |
| mast3r/native / 80–100% | 172 | 24% | 2% | 6% | 10% | 24% | 2.35 | -1.84 | 0.58 |
| cut3r/native / 0–40% | 48 | 12% | 0% | 2% | 6% | 12% | 1.71 | -0.46 | 0.91 |
| cut3r/native / 40–60% | 33 | 15% | 0% | 0% | 0% | 15% | 2.84 | -1.99 | 1.22 |
| cut3r/native / 60–80% | 40 | 25% | 0% | 2% | 5% | 25% | 2.51 | -1.97 | 0.54 |
| cut3r/native / 80–100% | 172 | 40% | 2% | 8% | 19% | 40% | 2.25 | -0.81 | 0.24 |
| dav2_metric/lidar / 0–40% | 48 | 23% | 0% | 6% | 17% | 23% | 1.59 | +0.96 | 0.65 |
| dav2_metric/lidar / 40–60% | 33 | 33% | 0% | 6% | 27% | 33% | 1.59 | -0.53 | 0.33 |
| dav2_metric/lidar / 60–80% | 40 | 57% | 2% | 5% | 42% | 57% | 1.51 | -1.19 | 0.30 |
| dav2_metric/lidar / 80–100% | 172 | 69% | 6% | 16% | 38% | 69% | 1.96 | -0.44 | 0.17 |
| dav2_metric/mono_depth_focal / 0–40% | 48 | 21% | 0% | 6% | 8% | 21% | 2.03 | +0.71 | 0.55 |
| dav2_metric/mono_depth_focal / 40–60% | 33 | 27% | 0% | 0% | 18% | 27% | 1.88 | -1.52 | 0.62 |
| dav2_metric/mono_depth_focal / 60–80% | 40 | 48% | 2% | 15% | 28% | 48% | 1.46 | -0.79 | 0.33 |
| dav2_metric/mono_depth_focal / 80–100% | 172 | 64% | 6% | 13% | 38% | 64% | 1.84 | -0.80 | 0.18 |
| dav2_metric/native / 0–40% | 48 | 23% | 0% | 4% | 10% | 23% | 2.26 | +0.15 | 0.83 |
| dav2_metric/native / 40–60% | 33 | 24% | 0% | 3% | 12% | 24% | 2.03 | +0.67 | 1.37 |
| dav2_metric/native / 60–80% | 40 | 30% | 0% | 5% | 10% | 30% | 2.23 | +0.98 | 0.87 |
| dav2_metric/native / 80–100% | 172 | 31% | 1% | 3% | 10% | 31% | 2.61 | +2.33 | 0.33 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 133 | 44% | 0% | 6% | 37% | 44% | 1.55 | -1.46 | 0.39 |
| lidar_oracle/native / car, moving | 42 | 90% | 0% | 17% | 64% | 90% | 1.92 | -1.84 | 0.30 |
| lidar_oracle/native / pedestrian, static | 30 | 63% | 60% | 63% | 63% | 63% | 0.08 | -0.07 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 88 | 75% | 67% | 69% | 74% | 75% | 0.14 | -0.06 | 0.09 |
| vggt/lidar / car, static | 133 | 40% | 0% | 8% | 23% | 40% | 1.81 | -1.39 | 0.21 |
| vggt/lidar / car, moving | 42 | 64% | 10% | 29% | 48% | 64% | 1.18 | -0.87 | 0.20 |
| vggt/lidar / pedestrian, static | 30 | 60% | 30% | 40% | 50% | 60% | 0.46 | +0.03 | 0.07 |
| vggt/lidar / pedestrian, moving | 88 | 60% | 16% | 34% | 48% | 60% | 0.86 | +0.09 | 0.11 |
| mast3r/lidar / car, static | 133 | 44% | 1% | 11% | 27% | 44% | 1.74 | -1.27 | 0.25 |
| mast3r/lidar / car, moving | 42 | 60% | 5% | 12% | 38% | 60% | 1.82 | -1.25 | 0.22 |
| mast3r/lidar / pedestrian, static | 30 | 60% | 20% | 37% | 50% | 60% | 0.76 | +0.19 | 0.05 |
| mast3r/lidar / pedestrian, moving | 88 | 45% | 5% | 18% | 30% | 45% | 1.52 | +0.24 | 0.17 |
| cut3r/lidar / car, static | 133 | 32% | 2% | 6% | 20% | 32% | 1.67 | -1.37 | 0.27 |
| cut3r/lidar / car, moving | 42 | 74% | 0% | 12% | 29% | 74% | 2.24 | -1.77 | 0.24 |
| cut3r/lidar / pedestrian, static | 30 | 60% | 30% | 30% | 50% | 60% | 0.79 | +0.45 | 0.20 |
| cut3r/lidar / pedestrian, moving | 88 | 68% | 34% | 47% | 55% | 68% | 0.47 | +0.18 | 0.07 |
| monst3r/lidar / car, static | 133 | 42% | 1% | 8% | 28% | 42% | 1.62 | -1.18 | 0.28 |
| monst3r/lidar / car, moving | 42 | 79% | 2% | 21% | 40% | 79% | 1.86 | -1.80 | 0.25 |
| monst3r/lidar / pedestrian, static | 30 | 53% | 13% | 17% | 40% | 53% | 1.56 | +1.56 | 0.31 |
| monst3r/lidar / pedestrian, moving | 88 | 69% | 19% | 39% | 51% | 69% | 0.91 | +0.34 | 0.10 |
| vggt/ego_or_ground / car, static | 133 | 38% | 2% | 8% | 18% | 38% | 2.18 | -1.65 | 0.21 |
| vggt/ego_or_ground / car, moving | 42 | 57% | 5% | 12% | 24% | 57% | 2.20 | -1.96 | 0.23 |
| vggt/ego_or_ground / pedestrian, static | 30 | 57% | 17% | 27% | 47% | 57% | 1.19 | -0.49 | 0.08 |
| vggt/ego_or_ground / pedestrian, moving | 88 | 55% | 10% | 27% | 42% | 55% | 1.08 | -0.50 | 0.10 |
| mast3r/ego_or_ground / car, static | 133 | 41% | 2% | 14% | 29% | 41% | 1.35 | -1.02 | 0.28 |
| mast3r/ego_or_ground / car, moving | 42 | 67% | 10% | 21% | 36% | 67% | 1.89 | -0.60 | 0.24 |
| mast3r/ego_or_ground / pedestrian, static | 30 | 57% | 10% | 23% | 40% | 57% | 1.22 | +0.58 | 0.27 |
| mast3r/ego_or_ground / pedestrian, moving | 88 | 45% | 8% | 18% | 28% | 45% | 1.29 | -0.63 | 0.10 |
| cut3r/ego_or_ground / car, static | 133 | 29% | 1% | 7% | 18% | 29% | 1.84 | -1.34 | 0.35 |
| cut3r/ego_or_ground / car, moving | 42 | 71% | 2% | 12% | 24% | 71% | 2.49 | -2.30 | 0.22 |
| cut3r/ego_or_ground / pedestrian, static | 30 | 63% | 17% | 27% | 50% | 63% | 1.10 | +0.83 | 0.11 |
| cut3r/ego_or_ground / pedestrian, moving | 88 | 65% | 30% | 43% | 55% | 65% | 0.72 | -0.43 | 0.07 |
| monst3r/ego_or_ground / car, static | 133 | 38% | 1% | 5% | 22% | 38% | 1.93 | -1.50 | 0.35 |
| monst3r/ego_or_ground / car, moving | 42 | 69% | 7% | 14% | 26% | 69% | 2.49 | -2.17 | 0.23 |
| monst3r/ego_or_ground / pedestrian, static | 30 | 53% | 13% | 20% | 40% | 53% | 1.44 | +1.28 | 0.31 |
| monst3r/ego_or_ground / pedestrian, moving | 88 | 68% | 24% | 34% | 47% | 68% | 0.94 | +0.03 | 0.09 |
| vggt/mono_depth_focal / car, static | 133 | 35% | 6% | 11% | 20% | 35% | 1.65 | -1.24 | 0.25 |
| vggt/mono_depth_focal / car, moving | 42 | 67% | 2% | 12% | 43% | 67% | 1.63 | -0.99 | 0.22 |
| vggt/mono_depth_focal / pedestrian, static | 30 | 53% | 13% | 30% | 40% | 53% | 0.85 | +0.54 | 0.18 |
| vggt/mono_depth_focal / pedestrian, moving | 88 | 56% | 8% | 25% | 44% | 56% | 1.17 | +0.32 | 0.16 |
| mast3r/mono_depth_focal / car, static | 133 | 36% | 3% | 8% | 23% | 36% | 1.64 | -1.06 | 0.27 |
| mast3r/mono_depth_focal / car, moving | 42 | 55% | 12% | 19% | 45% | 55% | 1.39 | -0.41 | 0.16 |
| mast3r/mono_depth_focal / pedestrian, static | 30 | 57% | 7% | 30% | 47% | 57% | 0.96 | +0.61 | 0.04 |
| mast3r/mono_depth_focal / pedestrian, moving | 88 | 43% | 6% | 14% | 25% | 43% | 1.64 | +0.24 | 0.35 |
| cut3r/mono_depth_focal / car, static | 133 | 32% | 5% | 13% | 20% | 32% | 1.22 | -0.67 | 0.36 |
| cut3r/mono_depth_focal / car, moving | 42 | 69% | 2% | 10% | 26% | 69% | 2.40 | -1.91 | 0.20 |
| cut3r/mono_depth_focal / pedestrian, static | 30 | 50% | 7% | 17% | 27% | 50% | 1.92 | +1.29 | 0.21 |
| cut3r/mono_depth_focal / pedestrian, moving | 88 | 64% | 15% | 36% | 51% | 64% | 0.84 | +0.54 | 0.14 |
| monst3r/mono_depth_focal / car, static | 133 | 37% | 1% | 5% | 24% | 37% | 1.63 | -1.23 | 0.29 |
| monst3r/mono_depth_focal / car, moving | 42 | 69% | 5% | 10% | 38% | 69% | 1.81 | -1.70 | 0.26 |
| monst3r/mono_depth_focal / pedestrian, static | 30 | 53% | 0% | 7% | 33% | 53% | 1.87 | +1.40 | 0.49 |
| monst3r/mono_depth_focal / pedestrian, moving | 88 | 68% | 12% | 25% | 47% | 68% | 1.44 | +0.62 | 0.12 |
| vggt/ground_plane / car, static | 133 | 25% | 1% | 1% | 8% | 25% | 2.61 | -2.32 | 0.35 |
| vggt/ground_plane / car, moving | 42 | 52% | 2% | 5% | 14% | 52% | 2.37 | -2.33 | 0.29 |
| vggt/ground_plane / pedestrian, static | 30 | 53% | 10% | 20% | 33% | 53% | 1.61 | -1.19 | 0.07 |
| vggt/ground_plane / pedestrian, moving | 88 | 58% | 8% | 27% | 38% | 58% | 1.24 | -0.66 | 0.10 |
| mast3r/ground_plane / car, static | 133 | 35% | 2% | 7% | 17% | 35% | 2.03 | -1.56 | 0.26 |
| mast3r/ground_plane / car, moving | 42 | 64% | 7% | 19% | 31% | 64% | 2.20 | -0.69 | 0.23 |
| mast3r/ground_plane / pedestrian, static | 30 | 70% | 10% | 23% | 47% | 70% | 1.55 | -0.77 | 0.10 |
| mast3r/ground_plane / pedestrian, moving | 88 | 43% | 6% | 14% | 27% | 43% | 1.68 | +0.38 | 0.13 |
| cut3r/ground_plane / car, static | 133 | 18% | 2% | 3% | 5% | 18% | 2.62 | -1.55 | 0.62 |
| cut3r/ground_plane / car, moving | 42 | 48% | 5% | 7% | 14% | 48% | 2.39 | -2.36 | 0.24 |
| cut3r/ground_plane / pedestrian, static | 30 | 67% | 7% | 23% | 50% | 67% | 1.76 | -1.29 | 0.13 |
| cut3r/ground_plane / pedestrian, moving | 88 | 61% | 23% | 36% | 48% | 61% | 0.79 | -0.44 | 0.09 |
| monst3r/ground_plane / car, static | 133 | 36% | 0% | 3% | 11% | 36% | 2.38 | -2.00 | 0.32 |
| monst3r/ground_plane / car, moving | 42 | 55% | 0% | 5% | 21% | 55% | 2.18 | -2.13 | 0.26 |
| monst3r/ground_plane / pedestrian, static | 30 | 53% | 10% | 27% | 43% | 53% | 1.30 | +0.60 | 0.31 |
| monst3r/ground_plane / pedestrian, moving | 88 | 68% | 23% | 34% | 45% | 68% | 1.03 | +0.01 | 0.09 |
| vggt/mono_depth / car, static | 133 | 29% | 1% | 5% | 11% | 29% | 2.68 | +0.50 | 0.92 |
| vggt/mono_depth / car, moving | 42 | 21% | 2% | 5% | 10% | 21% | 2.54 | +1.91 | 0.31 |
| vggt/mono_depth / pedestrian, static | 30 | 23% | 0% | 0% | 3% | 23% | 3.27 | +2.10 | 0.75 |
| vggt/mono_depth / pedestrian, moving | 88 | 35% | 3% | 7% | 14% | 35% | 2.81 | +1.59 | 0.45 |
| mast3r/mono_depth / car, static | 133 | 25% | 0% | 1% | 8% | 25% | 2.60 | +0.87 | 1.24 |
| mast3r/mono_depth / car, moving | 42 | 24% | 0% | 2% | 14% | 24% | 1.85 | +0.82 | 0.21 |
| mast3r/mono_depth / pedestrian, static | 30 | 10% | 0% | 0% | 3% | 10% | 3.13 | +1.91 | 0.90 |
| mast3r/mono_depth / pedestrian, moving | 88 | 23% | 2% | 3% | 11% | 23% | 2.40 | +0.45 | 0.57 |
| cut3r/mono_depth / car, static | 133 | 32% | 0% | 2% | 14% | 32% | 2.30 | +1.23 | 0.59 |
| cut3r/mono_depth / car, moving | 42 | 50% | 7% | 12% | 29% | 50% | 1.37 | +1.33 | 0.19 |
| cut3r/mono_depth / pedestrian, static | 30 | 13% | 0% | 3% | 3% | 13% | 2.97 | +0.63 | 2.48 |
| cut3r/mono_depth / pedestrian, moving | 88 | 35% | 2% | 5% | 14% | 35% | 2.51 | +1.67 | 0.14 |
| monst3r/mono_depth / car, static | 133 | 28% | 0% | 2% | 8% | 28% | 2.72 | +0.91 | 1.09 |
| monst3r/mono_depth / car, moving | 42 | 43% | 2% | 19% | 31% | 43% | 1.35 | +1.23 | 0.29 |
| monst3r/mono_depth / pedestrian, static | 30 | 10% | 0% | 0% | 7% | 10% | 2.59 | +0.91 | 2.42 |
| monst3r/mono_depth / pedestrian, moving | 88 | 35% | 6% | 8% | 16% | 35% | 2.36 | +1.33 | 0.27 |
| mast3r/native / car, static | 133 | 5% | 0% | 1% | 1% | 5% | 3.10 | -2.65 | 1.61 |
| mast3r/native / car, moving | 42 | 24% | 0% | 5% | 7% | 24% | 2.83 | -1.58 | 0.51 |
| mast3r/native / pedestrian, static | 30 | 27% | 0% | 0% | 3% | 27% | 3.28 | -2.33 | 1.61 |
| mast3r/native / pedestrian, moving | 88 | 31% | 3% | 10% | 17% | 31% | 1.98 | -1.56 | 0.14 |
| cut3r/native / car, static | 133 | 11% | 0% | 1% | 2% | 11% | 2.70 | -1.95 | 1.67 |
| cut3r/native / car, moving | 42 | 43% | 2% | 2% | 12% | 43% | 2.74 | -1.33 | 0.32 |
| cut3r/native / pedestrian, static | 30 | 53% | 0% | 13% | 30% | 53% | 2.19 | -1.96 | 0.06 |
| cut3r/native / pedestrian, moving | 88 | 48% | 3% | 11% | 24% | 48% | 2.08 | -0.01 | 0.27 |
| dav2_metric/lidar / car, static | 133 | 41% | 3% | 8% | 28% | 41% | 1.54 | -1.33 | 0.30 |
| dav2_metric/lidar / car, moving | 42 | 81% | 7% | 14% | 45% | 81% | 1.96 | -1.75 | 0.23 |
| dav2_metric/lidar / pedestrian, static | 30 | 57% | 0% | 7% | 23% | 57% | 2.22 | +1.80 | 0.38 |
| dav2_metric/lidar / pedestrian, moving | 88 | 67% | 5% | 19% | 42% | 67% | 1.90 | +1.10 | 0.13 |
| dav2_metric/mono_depth_focal / car, static | 133 | 38% | 4% | 10% | 24% | 38% | 1.55 | -1.26 | 0.30 |
| dav2_metric/mono_depth_focal / car, moving | 42 | 74% | 5% | 14% | 48% | 74% | 1.75 | -1.58 | 0.20 |
| dav2_metric/mono_depth_focal / pedestrian, static | 30 | 47% | 3% | 7% | 13% | 47% | 2.80 | +2.30 | 0.16 |
| dav2_metric/mono_depth_focal / pedestrian, moving | 88 | 59% | 3% | 12% | 34% | 59% | 1.88 | +0.84 | 0.17 |
| dav2_metric/native / car, static | 133 | 32% | 1% | 3% | 11% | 32% | 2.45 | +1.83 | 0.54 |
| dav2_metric/native / car, moving | 42 | 45% | 2% | 5% | 19% | 45% | 2.49 | +2.40 | 0.35 |
| dav2_metric/native / pedestrian, static | 30 | 7% | 0% | 3% | 3% | 7% | 1.74 | +0.57 | 1.11 |
| dav2_metric/native / pedestrian, moving | 88 | 24% | 0% | 3% | 9% | 24% | 2.52 | +1.10 | 0.86 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 35 | 91% | 66% | 80% | 91% | 91% | 0.18 | -0.14 | 0.08 |
| lidar_oracle/native / 0.5–5 m/s | 130 | 62% | 23% | 28% | 55% | 62% | 1.20 | -0.88 | 0.21 |
| lidar_oracle/native / 5 m/s and more | 128 | 54% | 19% | 24% | 45% | 54% | 1.06 | -0.98 | 0.13 |
| vggt/lidar / under 0.5 m/s | 35 | 63% | 34% | 54% | 57% | 63% | 0.41 | +0.05 | 0.18 |
| vggt/lidar / 0.5–5 m/s | 130 | 56% | 8% | 20% | 40% | 56% | 1.24 | -0.73 | 0.16 |
| vggt/lidar / 5 m/s and more | 128 | 44% | 4% | 16% | 28% | 44% | 1.22 | -0.88 | 0.13 |
| mast3r/lidar / under 0.5 m/s | 35 | 29% | 3% | 9% | 14% | 29% | 1.97 | +1.40 | 0.42 |
| mast3r/lidar / 0.5–5 m/s | 130 | 53% | 5% | 18% | 35% | 53% | 1.50 | -0.76 | 0.24 |
| mast3r/lidar / 5 m/s and more | 128 | 48% | 4% | 16% | 34% | 48% | 1.54 | -1.14 | 0.11 |
| cut3r/lidar / under 0.5 m/s | 35 | 89% | 57% | 71% | 74% | 89% | 0.29 | +0.18 | 0.09 |
| cut3r/lidar / 0.5–5 m/s | 130 | 56% | 9% | 17% | 36% | 56% | 1.58 | -0.97 | 0.23 |
| cut3r/lidar / 5 m/s and more | 128 | 38% | 7% | 12% | 22% | 38% | 1.89 | -0.65 | 0.16 |
| monst3r/lidar / under 0.5 m/s | 35 | 80% | 29% | 51% | 66% | 80% | 0.66 | +0.36 | 0.20 |
| monst3r/lidar / 0.5–5 m/s | 130 | 57% | 5% | 18% | 38% | 57% | 1.53 | -0.71 | 0.23 |
| monst3r/lidar / 5 m/s and more | 128 | 50% | 5% | 14% | 30% | 50% | 1.56 | -0.47 | 0.12 |
| vggt/ego_or_ground / under 0.5 m/s | 35 | 57% | 14% | 37% | 40% | 57% | 0.68 | -0.68 | 0.09 |
| vggt/ego_or_ground / 0.5–5 m/s | 130 | 52% | 5% | 17% | 35% | 52% | 1.59 | -0.58 | 0.16 |
| vggt/ego_or_ground / 5 m/s and more | 128 | 41% | 5% | 9% | 20% | 41% | 2.03 | -1.60 | 0.18 |
| mast3r/ego_or_ground / under 0.5 m/s | 35 | 31% | 3% | 9% | 17% | 31% | 1.95 | +1.28 | 0.56 |
| mast3r/ego_or_ground / 0.5–5 m/s | 130 | 53% | 8% | 22% | 36% | 53% | 1.13 | -0.48 | 0.26 |
| mast3r/ego_or_ground / 5 m/s and more | 128 | 47% | 4% | 14% | 29% | 47% | 1.65 | -1.34 | 0.08 |
| cut3r/ego_or_ground / under 0.5 m/s | 35 | 86% | 51% | 66% | 77% | 86% | 0.45 | -0.32 | 0.08 |
| cut3r/ego_or_ground / 0.5–5 m/s | 130 | 52% | 7% | 18% | 35% | 52% | 1.52 | -1.09 | 0.24 |
| cut3r/ego_or_ground / 5 m/s and more | 128 | 37% | 5% | 11% | 19% | 37% | 2.02 | -0.71 | 0.14 |
| monst3r/ego_or_ground / under 0.5 m/s | 35 | 77% | 43% | 57% | 71% | 77% | 0.45 | +0.06 | 0.11 |
| monst3r/ego_or_ground / 0.5–5 m/s | 130 | 51% | 4% | 11% | 27% | 51% | 2.07 | -0.92 | 0.29 |
| monst3r/ego_or_ground / 5 m/s and more | 128 | 48% | 7% | 12% | 26% | 48% | 1.92 | -1.14 | 0.12 |
| vggt/mono_depth_focal / under 0.5 m/s | 35 | 66% | 3% | 26% | 54% | 66% | 1.20 | +0.82 | 0.30 |
| vggt/mono_depth_focal / 0.5–5 m/s | 130 | 49% | 9% | 22% | 33% | 49% | 1.41 | -0.26 | 0.28 |
| vggt/mono_depth_focal / 5 m/s and more | 128 | 41% | 5% | 10% | 26% | 41% | 1.31 | -1.01 | 0.13 |
| mast3r/mono_depth_focal / under 0.5 m/s | 35 | 26% | 3% | 6% | 11% | 26% | 2.29 | +1.99 | 0.61 |
| mast3r/mono_depth_focal / 0.5–5 m/s | 130 | 44% | 5% | 16% | 33% | 44% | 1.15 | -0.15 | 0.29 |
| mast3r/mono_depth_focal / 5 m/s and more | 128 | 47% | 7% | 13% | 30% | 47% | 1.69 | -1.22 | 0.13 |
| cut3r/mono_depth_focal / under 0.5 m/s | 35 | 83% | 26% | 57% | 71% | 83% | 0.76 | +0.64 | 0.16 |
| cut3r/mono_depth_focal / 0.5–5 m/s | 130 | 50% | 6% | 19% | 31% | 50% | 1.80 | -0.24 | 0.29 |
| cut3r/mono_depth_focal / 5 m/s and more | 128 | 38% | 5% | 10% | 20% | 38% | 1.97 | -0.88 | 0.16 |
| monst3r/mono_depth_focal / under 0.5 m/s | 35 | 80% | 17% | 31% | 60% | 80% | 1.38 | +1.11 | 0.21 |
| monst3r/mono_depth_focal / 0.5–5 m/s | 130 | 51% | 2% | 6% | 33% | 51% | 1.73 | -1.03 | 0.29 |
| monst3r/mono_depth_focal / 5 m/s and more | 128 | 47% | 4% | 12% | 27% | 47% | 1.62 | -0.86 | 0.14 |
| vggt/ground_plane / under 0.5 m/s | 35 | 57% | 14% | 37% | 40% | 57% | 0.68 | -0.68 | 0.09 |
| vggt/ground_plane / 0.5–5 m/s | 130 | 48% | 5% | 9% | 21% | 48% | 2.22 | -1.99 | 0.25 |
| vggt/ground_plane / 5 m/s and more | 128 | 30% | 0% | 6% | 14% | 30% | 2.27 | -1.94 | 0.18 |
| mast3r/ground_plane / under 0.5 m/s | 35 | 31% | 3% | 9% | 17% | 31% | 1.95 | +1.28 | 0.56 |
| mast3r/ground_plane / 0.5–5 m/s | 130 | 55% | 5% | 15% | 35% | 55% | 1.60 | -0.75 | 0.25 |
| mast3r/ground_plane / 5 m/s and more | 128 | 39% | 5% | 11% | 18% | 39% | 2.17 | -1.90 | 0.10 |
| cut3r/ground_plane / under 0.5 m/s | 35 | 86% | 51% | 66% | 77% | 86% | 0.45 | -0.32 | 0.08 |
| cut3r/ground_plane / 0.5–5 m/s | 130 | 43% | 4% | 12% | 22% | 43% | 2.19 | -1.85 | 0.24 |
| cut3r/ground_plane / 5 m/s and more | 128 | 25% | 2% | 5% | 12% | 25% | 2.15 | -1.09 | 0.22 |
| monst3r/ground_plane / under 0.5 m/s | 35 | 77% | 43% | 57% | 71% | 77% | 0.45 | +0.06 | 0.11 |
| monst3r/ground_plane / 0.5–5 m/s | 130 | 52% | 2% | 10% | 25% | 52% | 2.07 | -1.29 | 0.26 |
| monst3r/ground_plane / 5 m/s and more | 128 | 41% | 4% | 9% | 16% | 41% | 2.38 | -1.93 | 0.16 |
| vggt/mono_depth / under 0.5 m/s | 35 | 23% | 0% | 0% | 0% | 23% | 2.87 | +2.69 | 0.81 |
| vggt/mono_depth / 0.5–5 m/s | 130 | 37% | 2% | 8% | 15% | 37% | 2.78 | +1.41 | 0.41 |
| vggt/mono_depth / 5 m/s and more | 128 | 23% | 2% | 2% | 9% | 23% | 2.50 | -0.34 | 0.81 |
| mast3r/mono_depth / under 0.5 m/s | 35 | 3% | 0% | 0% | 0% | 3% | 2.91 | +2.90 | 0.17 |
| mast3r/mono_depth / 0.5–5 m/s | 130 | 29% | 1% | 3% | 14% | 29% | 2.56 | +0.22 | 0.78 |
| mast3r/mono_depth / 5 m/s and more | 128 | 21% | 1% | 1% | 7% | 21% | 2.59 | +1.62 | 0.79 |
| cut3r/mono_depth / under 0.5 m/s | 35 | 34% | 0% | 0% | 9% | 34% | 2.59 | +2.43 | 0.40 |
| cut3r/mono_depth / 0.5–5 m/s | 130 | 38% | 2% | 7% | 17% | 38% | 2.13 | +0.91 | 0.37 |
| cut3r/mono_depth / 5 m/s and more | 128 | 29% | 2% | 2% | 14% | 29% | 2.13 | +1.23 | 0.26 |
| monst3r/mono_depth / under 0.5 m/s | 35 | 23% | 0% | 0% | 3% | 23% | 2.80 | +2.48 | 0.62 |
| monst3r/mono_depth / 0.5–5 m/s | 130 | 38% | 4% | 10% | 20% | 38% | 2.03 | +0.95 | 0.62 |
| monst3r/mono_depth / 5 m/s and more | 128 | 24% | 1% | 4% | 10% | 24% | 2.72 | +0.91 | 0.47 |
| mast3r/native / under 0.5 m/s | 35 | 60% | 9% | 26% | 34% | 60% | 1.98 | -1.56 | 0.42 |
| mast3r/native / 0.5–5 m/s | 130 | 15% | 0% | 2% | 4% | 15% | 2.82 | -2.29 | 0.48 |
| mast3r/native / 5 m/s and more | 128 | 9% | 0% | 1% | 2% | 9% | 3.00 | -1.91 | 1.52 |
| cut3r/native / under 0.5 m/s | 35 | 74% | 9% | 29% | 43% | 74% | 1.59 | +0.60 | 0.22 |
| cut3r/native / 0.5–5 m/s | 130 | 29% | 1% | 3% | 9% | 29% | 2.57 | -2.00 | 0.49 |
| cut3r/native / 5 m/s and more | 128 | 20% | 0% | 2% | 8% | 20% | 2.65 | -0.72 | 0.32 |
| dav2_metric/lidar / under 0.5 m/s | 35 | 80% | 6% | 23% | 43% | 80% | 2.02 | +1.87 | 0.21 |
| dav2_metric/lidar / 0.5–5 m/s | 130 | 59% | 3% | 11% | 41% | 59% | 1.73 | -0.97 | 0.30 |
| dav2_metric/lidar / 5 m/s and more | 128 | 46% | 4% | 10% | 25% | 46% | 1.87 | -0.98 | 0.17 |
| dav2_metric/mono_depth_focal / under 0.5 m/s | 35 | 69% | 0% | 6% | 29% | 69% | 2.42 | +2.25 | 0.23 |
| dav2_metric/mono_depth_focal / 0.5–5 m/s | 130 | 52% | 2% | 11% | 34% | 52% | 1.61 | -1.17 | 0.31 |
| dav2_metric/mono_depth_focal / 5 m/s and more | 128 | 45% | 6% | 12% | 25% | 45% | 1.86 | -0.94 | 0.15 |
| dav2_metric/native / under 0.5 m/s | 35 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| dav2_metric/native / 0.5–5 m/s | 130 | 35% | 0% | 3% | 15% | 35% | 2.13 | +1.70 | 0.53 |
| dav2_metric/native / 5 m/s and more | 128 | 30% | 2% | 5% | 9% | 30% | 2.86 | +2.31 | 0.43 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 47% | 0% | 9% | 42% | 47% | 1.45 | -1.43 | 0.49 |
| lidar_oracle/native / up to 2% | 34 | 53% | 15% | 18% | 47% | 53% | 1.66 | -1.60 | 0.15 |
| lidar_oracle/native / over 2% | 206 | 67% | 35% | 41% | 59% | 67% | 0.27 | -0.14 | 0.12 |
| vggt/lidar / none | 53 | 43% | 0% | 11% | 32% | 43% | 1.46 | -1.37 | 0.25 |
| vggt/lidar / up to 2% | 34 | 53% | 9% | 21% | 29% | 53% | 1.28 | -0.96 | 0.13 |
| vggt/lidar / over 2% | 206 | 53% | 12% | 25% | 39% | 53% | 1.05 | -0.26 | 0.14 |
| mast3r/lidar / none | 53 | 49% | 0% | 13% | 30% | 49% | 1.27 | -1.14 | 0.27 |
| mast3r/lidar / up to 2% | 34 | 44% | 6% | 12% | 29% | 44% | 1.55 | -1.04 | 0.10 |
| mast3r/lidar / over 2% | 206 | 49% | 5% | 17% | 33% | 49% | 1.68 | -0.53 | 0.18 |
| cut3r/lidar / none | 53 | 40% | 4% | 11% | 30% | 40% | 1.40 | -1.14 | 0.26 |
| cut3r/lidar / up to 2% | 34 | 41% | 6% | 9% | 21% | 41% | 2.04 | -1.68 | 0.15 |
| cut3r/lidar / over 2% | 206 | 57% | 18% | 26% | 38% | 57% | 1.36 | +0.03 | 0.13 |
| monst3r/lidar / none | 53 | 43% | 2% | 8% | 30% | 43% | 1.38 | -1.10 | 0.23 |
| monst3r/lidar / up to 2% | 34 | 50% | 0% | 12% | 35% | 50% | 1.86 | -1.57 | 0.14 |
| monst3r/lidar / over 2% | 206 | 61% | 11% | 25% | 40% | 61% | 1.36 | -0.12 | 0.14 |
| vggt/ego_or_ground / none | 53 | 42% | 0% | 2% | 23% | 42% | 2.03 | -1.91 | 0.24 |
| vggt/ego_or_ground / up to 2% | 34 | 47% | 6% | 12% | 29% | 47% | 1.75 | -0.23 | 0.16 |
| vggt/ego_or_ground / over 2% | 206 | 50% | 8% | 20% | 31% | 50% | 1.34 | -0.62 | 0.13 |
| mast3r/ego_or_ground / none | 53 | 43% | 4% | 17% | 36% | 43% | 1.13 | -1.06 | 0.28 |
| mast3r/ego_or_ground / up to 2% | 34 | 44% | 9% | 18% | 32% | 44% | 1.33 | -0.80 | 0.11 |
| mast3r/ego_or_ground / over 2% | 206 | 50% | 6% | 17% | 29% | 50% | 1.63 | -0.55 | 0.21 |
| cut3r/ego_or_ground / none | 53 | 34% | 2% | 13% | 26% | 34% | 1.29 | -0.99 | 0.24 |
| cut3r/ego_or_ground / up to 2% | 34 | 41% | 0% | 9% | 24% | 41% | 1.84 | -1.68 | 0.14 |
| cut3r/ego_or_ground / over 2% | 206 | 55% | 16% | 24% | 36% | 55% | 1.26 | -0.47 | 0.13 |
| monst3r/ego_or_ground / none | 53 | 42% | 0% | 6% | 23% | 42% | 2.08 | -1.83 | 0.35 |
| monst3r/ego_or_ground / up to 2% | 34 | 53% | 6% | 12% | 29% | 53% | 1.99 | -0.87 | 0.14 |
| monst3r/ego_or_ground / over 2% | 206 | 56% | 13% | 20% | 34% | 56% | 1.63 | -0.29 | 0.14 |
| vggt/mono_depth_focal / none | 53 | 49% | 11% | 19% | 32% | 49% | 1.19 | -1.09 | 0.25 |
| vggt/mono_depth_focal / up to 2% | 34 | 47% | 9% | 18% | 29% | 47% | 1.28 | +0.22 | 0.13 |
| vggt/mono_depth_focal / over 2% | 206 | 47% | 5% | 17% | 33% | 47% | 1.37 | -0.21 | 0.26 |
| mast3r/mono_depth_focal / none | 53 | 51% | 4% | 13% | 36% | 51% | 1.17 | -1.05 | 0.27 |
| mast3r/mono_depth_focal / up to 2% | 34 | 44% | 9% | 12% | 24% | 44% | 1.96 | -0.23 | 0.13 |
| mast3r/mono_depth_focal / over 2% | 206 | 41% | 5% | 14% | 28% | 41% | 1.46 | -0.15 | 0.26 |
| cut3r/mono_depth_focal / none | 53 | 43% | 9% | 23% | 36% | 43% | 1.06 | -0.48 | 0.29 |
| cut3r/mono_depth_focal / up to 2% | 34 | 41% | 6% | 15% | 21% | 41% | 1.99 | -1.19 | 0.14 |
| cut3r/mono_depth_focal / over 2% | 206 | 51% | 8% | 20% | 32% | 51% | 1.44 | +0.02 | 0.20 |
| monst3r/mono_depth_focal / none | 53 | 43% | 2% | 9% | 34% | 43% | 1.16 | -1.08 | 0.24 |
| monst3r/mono_depth_focal / up to 2% | 34 | 50% | 0% | 0% | 24% | 50% | 2.15 | -1.60 | 0.13 |
| monst3r/mono_depth_focal / over 2% | 206 | 55% | 6% | 15% | 35% | 55% | 1.61 | +0.29 | 0.21 |
| vggt/ground_plane / none | 53 | 32% | 2% | 2% | 9% | 32% | 2.69 | -2.59 | 0.43 |
| vggt/ground_plane / up to 2% | 34 | 38% | 9% | 12% | 24% | 38% | 1.52 | -1.26 | 0.16 |
| vggt/ground_plane / over 2% | 206 | 45% | 4% | 14% | 22% | 45% | 2.02 | -1.38 | 0.14 |
| mast3r/ground_plane / none | 53 | 40% | 4% | 8% | 19% | 40% | 2.07 | -1.99 | 0.27 |
| mast3r/ground_plane / up to 2% | 34 | 44% | 9% | 9% | 24% | 44% | 1.78 | -1.15 | 0.13 |
| mast3r/ground_plane / over 2% | 206 | 47% | 4% | 14% | 27% | 47% | 1.79 | -0.62 | 0.21 |
| cut3r/ground_plane / none | 53 | 23% | 4% | 4% | 8% | 23% | 2.53 | -1.47 | 0.66 |
| cut3r/ground_plane / up to 2% | 34 | 15% | 0% | 0% | 3% | 15% | 2.86 | -2.50 | 0.06 |
| cut3r/ground_plane / over 2% | 206 | 49% | 12% | 21% | 32% | 49% | 1.47 | -0.68 | 0.15 |
| monst3r/ground_plane / none | 53 | 40% | 0% | 2% | 9% | 40% | 2.38 | -1.98 | 0.32 |
| monst3r/ground_plane / up to 2% | 34 | 47% | 0% | 6% | 21% | 47% | 2.29 | -1.43 | 0.14 |
| monst3r/ground_plane / over 2% | 206 | 53% | 11% | 20% | 32% | 53% | 1.62 | -0.53 | 0.18 |
| vggt/mono_depth / none | 53 | 25% | 0% | 0% | 6% | 25% | 3.13 | +1.62 | 0.80 |
| vggt/mono_depth / up to 2% | 34 | 29% | 0% | 3% | 6% | 29% | 3.41 | +0.81 | 1.03 |
| vggt/mono_depth / over 2% | 206 | 31% | 2% | 6% | 13% | 31% | 2.54 | +1.13 | 0.56 |
| mast3r/mono_depth / none | 53 | 23% | 0% | 0% | 4% | 23% | 2.89 | +1.49 | 1.61 |
| mast3r/mono_depth / up to 2% | 34 | 21% | 0% | 0% | 6% | 21% | 2.45 | +0.37 | 1.24 |
| mast3r/mono_depth / over 2% | 206 | 23% | 1% | 2% | 11% | 23% | 2.21 | +0.47 | 0.57 |
| cut3r/mono_depth / none | 53 | 32% | 0% | 0% | 11% | 32% | 2.75 | +1.23 | 0.42 |
| cut3r/mono_depth / up to 2% | 34 | 26% | 0% | 0% | 9% | 26% | 2.84 | +2.82 | 0.22 |
| cut3r/mono_depth / over 2% | 206 | 35% | 2% | 6% | 17% | 35% | 2.10 | +1.37 | 0.32 |
| monst3r/mono_depth / none | 53 | 28% | 0% | 2% | 2% | 28% | 3.06 | +1.14 | 1.84 |
| monst3r/mono_depth / up to 2% | 34 | 21% | 0% | 0% | 6% | 21% | 2.59 | +0.87 | 1.35 |
| monst3r/mono_depth / over 2% | 206 | 33% | 3% | 8% | 18% | 33% | 1.93 | +1.20 | 0.44 |
| mast3r/native / none | 53 | 4% | 0% | 2% | 2% | 4% | 1.67 | +0.09 | 1.60 |
| mast3r/native / up to 2% | 34 | 21% | 0% | 0% | 6% | 21% | 2.82 | -2.59 | 0.08 |
| mast3r/native / over 2% | 206 | 20% | 1% | 5% | 8% | 20% | 2.43 | -1.78 | 0.56 |
| cut3r/native / none | 53 | 15% | 0% | 2% | 2% | 15% | 2.79 | -1.95 | 1.71 |
| cut3r/native / up to 2% | 34 | 12% | 0% | 3% | 3% | 12% | 2.38 | -2.06 | 0.06 |
| cut3r/native / over 2% | 206 | 38% | 2% | 7% | 17% | 38% | 2.26 | -0.83 | 0.32 |
| dav2_metric/lidar / none | 53 | 51% | 6% | 11% | 42% | 51% | 1.42 | -1.29 | 0.28 |
| dav2_metric/lidar / up to 2% | 34 | 41% | 3% | 3% | 21% | 41% | 2.03 | -2.02 | 0.12 |
| dav2_metric/lidar / over 2% | 206 | 60% | 3% | 14% | 34% | 60% | 1.93 | +0.18 | 0.25 |
| dav2_metric/mono_depth_focal / none | 53 | 51% | 8% | 19% | 38% | 51% | 1.23 | -0.98 | 0.30 |
| dav2_metric/mono_depth_focal / up to 2% | 34 | 38% | 3% | 9% | 24% | 38% | 1.80 | -1.23 | 0.10 |
| dav2_metric/mono_depth_focal / over 2% | 206 | 52% | 3% | 9% | 28% | 52% | 2.03 | -0.51 | 0.25 |
| dav2_metric/native / none | 53 | 26% | 0% | 0% | 4% | 26% | 3.07 | +1.86 | 0.74 |
| dav2_metric/native / up to 2% | 34 | 26% | 0% | 3% | 9% | 26% | 2.39 | +1.88 | 0.53 |
| dav2_metric/native / over 2% | 206 | 30% | 1% | 4% | 13% | 30% | 2.46 | +1.80 | 0.47 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 234 | 63% | 26% | 34% | 56% | 63% | 0.93 | -0.67 | 0.15 |
| lidar_oracle/native / night | 59 | 58% | 25% | 27% | 49% | 58% | 1.18 | -0.17 | 0.15 |
| vggt/lidar / day | 234 | 50% | 11% | 24% | 36% | 50% | 1.07 | -0.70 | 0.16 |
| vggt/lidar / night | 59 | 56% | 2% | 17% | 41% | 56% | 1.43 | -0.54 | 0.10 |
| mast3r/lidar / day | 234 | 49% | 6% | 18% | 33% | 49% | 1.48 | -0.68 | 0.20 |
| mast3r/lidar / night | 59 | 44% | 0% | 8% | 27% | 44% | 1.84 | -1.30 | 0.19 |
| cut3r/lidar / day | 234 | 51% | 17% | 23% | 35% | 51% | 1.24 | -0.09 | 0.17 |
| cut3r/lidar / night | 59 | 54% | 3% | 15% | 32% | 54% | 1.71 | -0.94 | 0.11 |
| monst3r/lidar / day | 234 | 56% | 8% | 20% | 38% | 56% | 1.43 | -0.28 | 0.20 |
| monst3r/lidar / night | 59 | 58% | 8% | 22% | 36% | 58% | 1.46 | -0.48 | 0.10 |
| vggt/ego_or_ground / day | 234 | 48% | 7% | 17% | 29% | 48% | 1.57 | -1.11 | 0.16 |
| vggt/ego_or_ground / night | 59 | 46% | 3% | 14% | 31% | 46% | 1.72 | +0.20 | 0.12 |
| mast3r/ego_or_ground / day | 234 | 47% | 6% | 17% | 31% | 47% | 1.35 | -0.80 | 0.22 |
| mast3r/ego_or_ground / night | 59 | 49% | 5% | 19% | 31% | 49% | 1.63 | -0.82 | 0.12 |
| cut3r/ego_or_ground / day | 234 | 49% | 12% | 22% | 34% | 49% | 1.14 | -0.49 | 0.15 |
| cut3r/ego_or_ground / night | 59 | 53% | 7% | 14% | 29% | 53% | 2.00 | -1.71 | 0.13 |
| monst3r/ego_or_ground / day | 234 | 54% | 10% | 17% | 34% | 54% | 1.78 | -0.62 | 0.16 |
| monst3r/ego_or_ground / night | 59 | 49% | 8% | 15% | 24% | 49% | 2.15 | -0.40 | 0.13 |
| vggt/mono_depth_focal / day | 234 | 48% | 8% | 18% | 35% | 48% | 1.26 | -0.30 | 0.23 |
| vggt/mono_depth_focal / night | 59 | 44% | 3% | 14% | 24% | 44% | 2.13 | -0.74 | 0.22 |
| mast3r/mono_depth_focal / day | 234 | 47% | 6% | 15% | 32% | 47% | 1.41 | -0.58 | 0.23 |
| mast3r/mono_depth_focal / night | 59 | 27% | 2% | 7% | 19% | 27% | 1.67 | -0.21 | 0.95 |
| cut3r/mono_depth_focal / day | 234 | 50% | 9% | 22% | 34% | 50% | 1.22 | -0.21 | 0.19 |
| cut3r/mono_depth_focal / night | 59 | 44% | 3% | 10% | 20% | 44% | 2.25 | -0.36 | 0.22 |
| monst3r/mono_depth_focal / day | 234 | 54% | 5% | 11% | 35% | 54% | 1.61 | -0.66 | 0.22 |
| monst3r/mono_depth_focal / night | 59 | 47% | 5% | 15% | 31% | 47% | 1.45 | -0.59 | 0.19 |
| vggt/ground_plane / day | 234 | 38% | 4% | 11% | 19% | 38% | 2.04 | -1.85 | 0.18 |
| vggt/ground_plane / night | 59 | 54% | 3% | 14% | 25% | 54% | 2.11 | -1.30 | 0.15 |
| mast3r/ground_plane / day | 234 | 46% | 5% | 12% | 24% | 46% | 1.87 | -1.06 | 0.23 |
| mast3r/ground_plane / night | 59 | 42% | 3% | 12% | 29% | 42% | 1.61 | +0.47 | 0.13 |
| cut3r/ground_plane / day | 234 | 41% | 10% | 15% | 23% | 41% | 1.91 | -1.09 | 0.14 |
| cut3r/ground_plane / night | 59 | 37% | 5% | 19% | 27% | 37% | 1.01 | -0.57 | 0.24 |
| monst3r/ground_plane / day | 234 | 52% | 8% | 15% | 28% | 52% | 1.92 | -1.13 | 0.18 |
| monst3r/ground_plane / night | 59 | 44% | 7% | 15% | 20% | 44% | 2.13 | -0.53 | 0.22 |
| vggt/mono_depth / day | 234 | 26% | 1% | 2% | 8% | 26% | 2.82 | +1.52 | 0.71 |
| vggt/mono_depth / night | 59 | 41% | 5% | 15% | 22% | 41% | 1.50 | +0.74 | 0.29 |
| mast3r/mono_depth / day | 234 | 20% | 0% | 1% | 7% | 20% | 2.58 | +1.50 | 0.85 |
| mast3r/mono_depth / night | 59 | 34% | 2% | 5% | 17% | 34% | 2.58 | -1.55 | 0.54 |
| cut3r/mono_depth / day | 234 | 31% | 1% | 3% | 13% | 31% | 2.41 | +1.67 | 0.35 |
| cut3r/mono_depth / night | 59 | 42% | 5% | 10% | 22% | 42% | 2.07 | -0.08 | 0.14 |
| monst3r/mono_depth / day | 234 | 26% | 0% | 4% | 10% | 26% | 2.59 | +1.33 | 0.69 |
| monst3r/mono_depth / night | 59 | 47% | 8% | 15% | 29% | 47% | 1.53 | +0.92 | 0.47 |
| mast3r/native / day | 234 | 21% | 1% | 5% | 9% | 21% | 2.35 | -1.84 | 0.49 |
| mast3r/native / night | 59 | 3% | 0% | 0% | 0% | 3% | 3.38 | -2.92 | 1.57 |
| cut3r/native / day | 234 | 35% | 2% | 7% | 14% | 35% | 2.33 | -0.81 | 0.31 |
| cut3r/native / night | 59 | 15% | 0% | 0% | 7% | 15% | 2.79 | -1.57 | 0.96 |
| dav2_metric/lidar / day | 234 | 55% | 4% | 11% | 33% | 55% | 1.82 | -0.75 | 0.25 |
| dav2_metric/lidar / night | 59 | 61% | 3% | 15% | 37% | 61% | 1.94 | -0.26 | 0.19 |
| dav2_metric/mono_depth_focal / day | 234 | 50% | 4% | 12% | 29% | 50% | 1.80 | -0.51 | 0.23 |
| dav2_metric/mono_depth_focal / night | 59 | 51% | 2% | 8% | 32% | 51% | 2.11 | -1.49 | 0.23 |
| dav2_metric/native / day | 234 | 26% | 1% | 3% | 9% | 26% | 2.50 | +1.91 | 0.46 |
| dav2_metric/native / night | 59 | 41% | 0% | 3% | 17% | 41% | 2.19 | +1.77 | 0.61 |

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 175 | 55% | 11% | 34% | 53% | 55% | 0.92 | -0.64 | 0.36 |
| lidar_oracle/native / pedestrian | 118 | 72% | 64% | 68% | 70% | 72% | 0.29 | +0.27 | 0.08 |
| vggt/lidar / car | 175 | 50% | 13% | 23% | 39% | 50% | 1.12 | -0.41 | 0.22 |
| vggt/lidar / pedestrian | 118 | 60% | 19% | 37% | 47% | 60% | 0.74 | +0.36 | 0.11 |
| mast3r/lidar / car | 175 | 50% | 10% | 21% | 37% | 50% | 1.31 | -0.61 | 0.25 |
| mast3r/lidar / pedestrian | 118 | 48% | 13% | 17% | 35% | 48% | 1.35 | +0.08 | 0.17 |
| cut3r/lidar / car | 175 | 45% | 5% | 15% | 30% | 45% | 1.58 | -0.77 | 0.29 |
| cut3r/lidar / pedestrian | 118 | 66% | 20% | 39% | 54% | 66% | 0.80 | +0.52 | 0.12 |
| monst3r/lidar / car | 175 | 54% | 8% | 21% | 39% | 54% | 1.38 | -0.72 | 0.29 |
| monst3r/lidar / pedestrian | 118 | 64% | 16% | 27% | 47% | 64% | 1.25 | +0.71 | 0.12 |
| vggt/ego_or_ground / car | 175 | 45% | 5% | 13% | 30% | 45% | 1.45 | -1.19 | 0.25 |
| vggt/ego_or_ground / pedestrian | 118 | 55% | 18% | 31% | 45% | 55% | 0.92 | -0.18 | 0.10 |
| mast3r/ego_or_ground / car | 175 | 50% | 9% | 23% | 37% | 50% | 1.11 | -0.24 | 0.29 |
| mast3r/ego_or_ground / pedestrian | 118 | 49% | 8% | 21% | 36% | 49% | 1.29 | -0.04 | 0.10 |
| cut3r/ego_or_ground / car | 175 | 43% | 6% | 14% | 28% | 43% | 1.75 | -1.24 | 0.31 |
| cut3r/ego_or_ground / pedestrian | 118 | 65% | 25% | 38% | 53% | 65% | 0.82 | -0.12 | 0.09 |
| monst3r/ego_or_ground / car | 175 | 51% | 6% | 16% | 31% | 51% | 1.52 | -1.10 | 0.29 |
| monst3r/ego_or_ground / pedestrian | 118 | 64% | 19% | 30% | 44% | 64% | 1.36 | +0.34 | 0.12 |
| vggt/mono_depth_focal / car | 175 | 46% | 8% | 17% | 30% | 46% | 1.44 | -0.46 | 0.22 |
| vggt/mono_depth_focal / pedestrian | 118 | 56% | 9% | 23% | 41% | 56% | 1.37 | +0.58 | 0.28 |
| mast3r/mono_depth_focal / car | 175 | 43% | 10% | 21% | 27% | 43% | 1.07 | -0.15 | 0.23 |
| mast3r/mono_depth_focal / pedestrian | 118 | 46% | 8% | 16% | 32% | 46% | 1.36 | +0.30 | 0.26 |
| cut3r/mono_depth_focal / car | 175 | 45% | 5% | 14% | 28% | 45% | 1.46 | -0.37 | 0.27 |
| cut3r/mono_depth_focal / pedestrian | 118 | 58% | 12% | 25% | 42% | 58% | 1.22 | +0.74 | 0.18 |
| monst3r/mono_depth_focal / car | 175 | 50% | 9% | 21% | 34% | 50% | 1.12 | -0.65 | 0.29 |
| monst3r/mono_depth_focal / pedestrian | 118 | 64% | 6% | 21% | 42% | 64% | 1.74 | +1.15 | 0.15 |
| vggt/ground_plane / car | 175 | 37% | 2% | 6% | 22% | 37% | 1.84 | -1.53 | 0.28 |
| vggt/ground_plane / pedestrian | 118 | 57% | 17% | 27% | 42% | 57% | 1.07 | -0.46 | 0.10 |
| mast3r/ground_plane / car | 175 | 43% | 5% | 12% | 28% | 43% | 1.67 | -1.01 | 0.26 |
| mast3r/ground_plane / pedestrian | 118 | 49% | 6% | 18% | 35% | 49% | 1.68 | -0.06 | 0.13 |
| cut3r/ground_plane / car | 175 | 34% | 1% | 3% | 16% | 34% | 2.32 | -1.64 | 0.34 |
| cut3r/ground_plane / pedestrian | 118 | 64% | 22% | 38% | 51% | 64% | 0.87 | -0.32 | 0.10 |
| monst3r/ground_plane / car | 175 | 47% | 6% | 11% | 27% | 47% | 1.59 | -1.36 | 0.28 |
| monst3r/ground_plane / pedestrian | 118 | 63% | 17% | 31% | 46% | 63% | 1.18 | +0.29 | 0.13 |
| vggt/mono_depth / car | 175 | 22% | 0% | 2% | 9% | 22% | 2.42 | +0.52 | 1.33 |
| vggt/mono_depth / pedestrian | 118 | 30% | 3% | 5% | 11% | 30% | 3.10 | +1.46 | 0.60 |
| mast3r/mono_depth / car | 175 | 22% | 0% | 1% | 7% | 22% | 2.56 | -0.11 | 1.22 |
| mast3r/mono_depth / pedestrian | 118 | 20% | 3% | 3% | 9% | 20% | 2.56 | -0.26 | 0.32 |
| cut3r/mono_depth / car | 175 | 32% | 1% | 4% | 11% | 32% | 2.32 | +1.31 | 0.56 |
| cut3r/mono_depth / pedestrian | 118 | 28% | 2% | 4% | 10% | 28% | 2.67 | +0.52 | 0.68 |
| monst3r/mono_depth / car | 175 | 26% | 0% | 0% | 8% | 26% | 2.63 | +1.61 | 1.16 |
| monst3r/mono_depth / pedestrian | 118 | 27% | 2% | 6% | 12% | 27% | 2.53 | +1.48 | 0.45 |
| mast3r/native / car | 175 | 11% | 1% | 1% | 3% | 11% | 2.61 | -1.50 | 1.33 |
| mast3r/native / pedestrian | 118 | 33% | 3% | 7% | 14% | 33% | 2.48 | -1.70 | 0.45 |
| cut3r/native / car | 175 | 22% | 1% | 2% | 9% | 22% | 2.34 | -1.76 | 0.35 |
| cut3r/native / pedestrian | 118 | 49% | 2% | 11% | 25% | 49% | 2.12 | -0.73 | 0.24 |
| dav2_metric/lidar / car | 175 | 53% | 7% | 23% | 40% | 53% | 1.08 | -0.60 | 0.28 |
| dav2_metric/lidar / pedestrian | 118 | 64% | 3% | 15% | 33% | 64% | 2.21 | +1.49 | 0.20 |
| dav2_metric/mono_depth_focal / car | 175 | 50% | 7% | 22% | 37% | 50% | 1.21 | -0.55 | 0.28 |
| dav2_metric/mono_depth_focal / pedestrian | 118 | 53% | 2% | 10% | 27% | 53% | 2.21 | +0.96 | 0.17 |
| dav2_metric/native / car | 175 | 27% | 0% | 2% | 6% | 27% | 2.75 | +1.84 | 0.60 |
| dav2_metric/native / pedestrian | 118 | 16% | 1% | 3% | 8% | 16% | 2.43 | +1.11 | 0.84 |

95% intervals from 1000 bootstrap resamples of the 47 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 34% [27%, 42%] | 53% [45%, 63%] | 55% [47%, 64%] | 0.92 [0.73, 1.00] |
| lidar_oracle/native / pedestrian | 68% [60%, 75%] | 70% [64%, 77%] | 72% [66%, 79%] | 0.29 [0.28, 0.33] |
| vggt/lidar / car | 23% [17%, 29%] | 39% [31%, 47%] | 50% [42%, 57%] | 1.12 [0.82, 1.38] |
| vggt/lidar / pedestrian | 37% [26%, 47%] | 47% [36%, 57%] | 60% [52%, 68%] | 0.74 [0.59, 1.42] |
| mast3r/lidar / car | 21% [15%, 28%] | 37% [29%, 45%] | 50% [42%, 58%] | 1.31 [0.86, 1.67] |
| mast3r/lidar / pedestrian | 17% [8%, 25%] | 35% [25%, 43%] | 48% [37%, 58%] | 1.35 [1.02, 1.75] |
| cut3r/lidar / car | 15% [10%, 22%] | 30% [22%, 38%] | 45% [37%, 54%] | 1.58 [1.21, 1.87] |
| cut3r/lidar / pedestrian | 39% [29%, 52%] | 54% [45%, 65%] | 66% [56%, 77%] | 0.80 [0.57, 1.24] |
| monst3r/lidar / car | 21% [14%, 29%] | 39% [31%, 49%] | 54% [45%, 63%] | 1.38 [0.92, 1.80] |
| monst3r/lidar / pedestrian | 27% [20%, 35%] | 47% [39%, 58%] | 64% [55%, 73%] | 1.25 [0.91, 1.63] |
| vggt/ego_or_ground / car | 13% [8%, 18%] | 30% [23%, 37%] | 45% [38%, 52%] | 1.45 [1.33, 1.73] |
| vggt/ego_or_ground / pedestrian | 31% [21%, 42%] | 45% [35%, 54%] | 55% [45%, 65%] | 0.92 [0.58, 1.31] |
| mast3r/ego_or_ground / car | 23% [17%, 31%] | 37% [29%, 45%] | 50% [42%, 58%] | 1.11 [0.81, 1.64] |
| mast3r/ego_or_ground / pedestrian | 21% [15%, 28%] | 36% [27%, 44%] | 49% [39%, 58%] | 1.29 [0.99, 1.73] |
| cut3r/ego_or_ground / car | 14% [8%, 22%] | 28% [20%, 37%] | 43% [35%, 54%] | 1.75 [1.35, 1.94] |
| cut3r/ego_or_ground / pedestrian | 38% [25%, 54%] | 53% [41%, 67%] | 65% [53%, 77%] | 0.82 [0.42, 1.38] |
| monst3r/ego_or_ground / car | 16% [10%, 22%] | 31% [24%, 39%] | 51% [43%, 61%] | 1.52 [1.22, 1.96] |
| monst3r/ego_or_ground / pedestrian | 30% [21%, 41%] | 44% [34%, 56%] | 64% [54%, 74%] | 1.36 [0.75, 1.76] |
| vggt/mono_depth_focal / car | 17% [11%, 23%] | 30% [21%, 39%] | 46% [38%, 56%] | 1.44 [1.14, 1.92] |
| vggt/mono_depth_focal / pedestrian | 23% [16%, 30%] | 41% [33%, 49%] | 56% [49%, 64%] | 1.37 [0.95, 1.64] |
| mast3r/mono_depth_focal / car | 21% [13%, 29%] | 27% [19%, 35%] | 43% [33%, 53%] | 1.07 [0.72, 1.45] |
| mast3r/mono_depth_focal / pedestrian | 16% [8%, 23%] | 32% [23%, 41%] | 46% [36%, 55%] | 1.36 [1.23, 1.82] |
| cut3r/mono_depth_focal / car | 14% [9%, 20%] | 28% [20%, 37%] | 45% [37%, 55%] | 1.46 [1.25, 1.95] |
| cut3r/mono_depth_focal / pedestrian | 25% [17%, 39%] | 42% [32%, 57%] | 58% [49%, 69%] | 1.22 [0.90, 1.64] |
| monst3r/mono_depth_focal / car | 21% [14%, 29%] | 34% [26%, 44%] | 50% [42%, 60%] | 1.12 [0.84, 1.72] |
| monst3r/mono_depth_focal / pedestrian | 21% [13%, 30%] | 42% [34%, 54%] | 64% [57%, 72%] | 1.74 [1.30, 1.99] |
| vggt/ground_plane / car | 6% [2%, 10%] | 22% [14%, 31%] | 37% [28%, 45%] | 1.84 [1.47, 2.30] |
| vggt/ground_plane / pedestrian | 27% [18%, 40%] | 42% [32%, 52%] | 57% [46%, 66%] | 1.07 [0.56, 1.70] |
| mast3r/ground_plane / car | 12% [5%, 20%] | 28% [20%, 37%] | 43% [35%, 53%] | 1.67 [1.26, 2.11] |
| mast3r/ground_plane / pedestrian | 18% [10%, 25%] | 35% [26%, 42%] | 49% [40%, 56%] | 1.68 [1.21, 1.96] |
| cut3r/ground_plane / car | 3% [1%, 6%] | 16% [9%, 24%] | 34% [26%, 44%] | 2.32 [1.79, 2.79] |
| cut3r/ground_plane / pedestrian | 38% [26%, 53%] | 51% [40%, 63%] | 64% [55%, 73%] | 0.87 [0.49, 1.62] |
| monst3r/ground_plane / car | 11% [6%, 19%] | 27% [20%, 37%] | 47% [39%, 56%] | 1.59 [1.31, 2.16] |
| monst3r/ground_plane / pedestrian | 31% [22%, 41%] | 46% [37%, 56%] | 63% [55%, 71%] | 1.18 [0.78, 1.65] |
| vggt/mono_depth / car | 2% [0%, 6%] | 9% [5%, 14%] | 22% [16%, 27%] | 2.42 [1.85, 2.74] |
| vggt/mono_depth / pedestrian | 5% [1%, 9%] | 11% [5%, 18%] | 30% [19%, 41%] | 3.10 [2.60, 3.34] |
| mast3r/mono_depth / car | 1% [0%, 3%] | 7% [4%, 12%] | 22% [17%, 28%] | 2.56 [1.86, 2.87] |
| mast3r/mono_depth / pedestrian | 3% [1%, 6%] | 9% [4%, 16%] | 20% [10%, 31%] | 2.56 [1.81, 3.07] |
| cut3r/mono_depth / car | 4% [1%, 8%] | 11% [7%, 17%] | 32% [25%, 39%] | 2.32 [2.07, 2.70] |
| cut3r/mono_depth / pedestrian | 4% [1%, 8%] | 10% [3%, 19%] | 28% [18%, 40%] | 2.67 [2.08, 3.07] |
| monst3r/mono_depth / car | 0% [0%, 0%] | 8% [4%, 13%] | 26% [21%, 33%] | 2.63 [2.29, 3.03] |
| monst3r/mono_depth / pedestrian | 6% [2%, 10%] | 12% [6%, 19%] | 27% [15%, 41%] | 2.53 [1.89, 3.08] |
| mast3r/native / car | 1% [0%, 3%] | 3% [1%, 6%] | 11% [6%, 16%] | 2.61 [2.02, 3.26] |
| mast3r/native / pedestrian | 7% [2%, 15%] | 14% [6%, 27%] | 33% [18%, 50%] | 2.48 [1.68, 3.21] |
| cut3r/native / car | 2% [0%, 5%] | 9% [5%, 14%] | 22% [14%, 31%] | 2.34 [1.84, 2.84] |
| cut3r/native / pedestrian | 11% [4%, 21%] | 25% [15%, 35%] | 49% [37%, 62%] | 2.12 [1.70, 2.41] |
| dav2_metric/lidar / car | 23% [16%, 32%] | 40% [32%, 49%] | 53% [45%, 63%] | 1.08 [0.86, 1.53] |
| dav2_metric/lidar / pedestrian | 15% [9%, 22%] | 33% [26%, 41%] | 64% [57%, 73%] | 2.21 [1.88, 2.37] |
| dav2_metric/mono_depth_focal / car | 22% [16%, 31%] | 37% [29%, 47%] | 50% [43%, 60%] | 1.21 [0.88, 1.49] |
| dav2_metric/mono_depth_focal / pedestrian | 10% [4%, 18%] | 27% [16%, 39%] | 53% [45%, 61%] | 2.21 [1.66, 2.74] |
| dav2_metric/native / car | 2% [0%, 4%] | 6% [2%, 11%] | 27% [20%, 34%] | 2.75 [2.44, 3.23] |
| dav2_metric/native / pedestrian | 3% [0%, 5%] | 8% [3%, 12%] | 16% [7%, 26%] | 2.43 [1.83, 3.24] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt/lidar − mast3r/lidar / car | +2 [-6, +10] | -0.20 [-0.58, +0.33] |
| vggt/lidar − mast3r/lidar / pedestrian | +12 [-3, +27] | -0.61 [-1.03, +0.08] |
| vggt/lidar − cut3r/lidar / car | +9 [+2, +16] | -0.47 [-0.78, +0.01] |
| vggt/lidar − cut3r/lidar / pedestrian | -8 [-20, +3] | -0.06 [-0.53, +0.49] |
| vggt/lidar − monst3r/lidar / car | -1 [-7, +6] | -0.26 [-0.66, +0.20] |
| vggt/lidar − monst3r/lidar / pedestrian | -1 [-14, +10] | -0.51 [-0.97, +0.22] |
| vggt/lidar − dav2_metric/lidar / car | -1 [-8, +5] | +0.04 [-0.34, +0.30] |
| vggt/lidar − dav2_metric/lidar / pedestrian | +14 [-2, +28] | -1.47 [-1.71, -0.73] |
| mast3r/lidar − cut3r/lidar / car | +7 [+1, +13] | -0.27 [-0.76, +0.24] |
| mast3r/lidar − cut3r/lidar / pedestrian | -19 [-39, -4] | +0.55 [-0.06, +1.07] |
| mast3r/lidar − monst3r/lidar / car | -3 [-9, +4] | -0.07 [-0.50, +0.33] |
| mast3r/lidar − monst3r/lidar / pedestrian | -13 [-29, +0] | +0.10 [-0.48, +0.67] |
| mast3r/lidar − dav2_metric/lidar / car | -3 [-9, +3] | +0.24 [-0.33, +0.59] |
| mast3r/lidar − dav2_metric/lidar / pedestrian | +2 [-11, +12] | -0.86 [-1.19, -0.43] |
| cut3r/lidar − monst3r/lidar / car | -10 [-15, -4] | +0.20 [-0.16, +0.62] |
| cut3r/lidar − monst3r/lidar / pedestrian | +7 [-3, +16] | -0.45 [-0.81, -0.03] |
| cut3r/lidar − dav2_metric/lidar / car | -10 [-16, -5] | +0.51 [+0.04, +0.72] |
| cut3r/lidar − dav2_metric/lidar / pedestrian | +21 [+9, +36] | -1.41 [-1.69, -0.78] |
| monst3r/lidar − dav2_metric/lidar / car | -1 [-7, +6] | +0.30 [-0.20, +0.66] |
| monst3r/lidar − dav2_metric/lidar / pedestrian | +14 [+4, +25] | -0.96 [-1.34, -0.35] |
| vggt/ego_or_ground − mast3r/ego_or_ground / car | -7 [-14, -1] | +0.34 [-0.08, +0.67] |
| vggt/ego_or_ground − mast3r/ego_or_ground / pedestrian | +9 [-5, +23] | -0.37 [-1.04, +0.10] |
| vggt/ego_or_ground − cut3r/ego_or_ground / car | +2 [-5, +8] | -0.30 [-0.47, +0.13] |
| vggt/ego_or_ground − cut3r/ego_or_ground / pedestrian | -8 [-24, +5] | +0.10 [-0.27, +0.45] |
| vggt/ego_or_ground − monst3r/ego_or_ground / car | -2 [-8, +5] | -0.07 [-0.45, +0.35] |
| vggt/ego_or_ground − monst3r/ego_or_ground / pedestrian | +1 [-13, +12] | -0.44 [-0.87, +0.15] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / car | +9 [+3, +16] | -0.64 [-0.99, -0.09] |
| mast3r/ego_or_ground − cut3r/ego_or_ground / pedestrian | -18 [-38, -2] | +0.47 [-0.27, +1.20] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / car | +5 [-1, +12] | -0.41 [-0.89, +0.20] |
| mast3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | -8 [-26, +4] | -0.07 [-0.61, +0.91] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / car | -3 [-10, +3] | +0.23 [-0.22, +0.61] |
| cut3r/ego_or_ground − monst3r/ego_or_ground / pedestrian | +9 [-2, +22] | -0.54 [-1.00, +0.05] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / car | +3 [-4, +10] | +0.37 [-0.08, +0.80] |
| vggt/mono_depth_focal − mast3r/mono_depth_focal / pedestrian | +8 [-5, +24] | +0.01 [-0.57, +0.38] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / car | +2 [-6, +9] | -0.02 [-0.47, +0.32] |
| vggt/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | -2 [-15, +7] | +0.15 [-0.33, +0.53] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / car | -5 [-10, +1] | +0.32 [-0.24, +0.69] |
| vggt/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | -2 [-15, +8] | -0.37 [-0.79, +0.18] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / car | -7 [-15, -2] | +0.23 [-0.15, +0.70] |
| vggt/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +14 [-2, +29] | -0.84 [-1.34, -0.19] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / car | -1 [-9, +6] | -0.39 [-0.90, -0.03] |
| mast3r/mono_depth_focal − cut3r/mono_depth_focal / pedestrian | -10 [-32, +6] | +0.14 [-0.40, +0.77] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / car | -7 [-13, -2] | -0.05 [-0.58, +0.32] |
| mast3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | -10 [-29, +3] | -0.38 [-0.76, +0.39] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -10 [-18, -3] | -0.14 [-0.47, +0.34] |
| mast3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +5 [-9, +17] | -0.85 [-1.47, -0.06] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / car | -6 [-13, +2] | +0.34 [-0.12, +0.84] |
| cut3r/mono_depth_focal − monst3r/mono_depth_focal / pedestrian | +0 [-9, +9] | -0.52 [-0.79, -0.06] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -9 [-14, -4] | +0.25 [-0.06, +0.79] |
| cut3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +15 [+1, +32] | -0.99 [-1.55, -0.36] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / car | -3 [-9, +3] | -0.08 [-0.36, +0.42] |
| monst3r/mono_depth_focal − dav2_metric/mono_depth_focal / pedestrian | +15 [+4, +28] | -0.47 [-0.96, -0.00] |
| vggt/ground_plane − mast3r/ground_plane / car | -6 [-14, +1] | +0.16 [-0.18, +0.54] |
| vggt/ground_plane − mast3r/ground_plane / pedestrian | +7 [-6, +23] | -0.61 [-1.31, +0.14] |
| vggt/ground_plane − cut3r/ground_plane / car | +6 [-2, +13] | -0.49 [-0.94, +0.14] |
| vggt/ground_plane − cut3r/ground_plane / pedestrian | -9 [-20, +1] | +0.19 [-0.52, +0.68] |
| vggt/ground_plane − monst3r/ground_plane / car | -6 [-13, +1] | +0.25 [-0.30, +0.61] |
| vggt/ground_plane − monst3r/ground_plane / pedestrian | -4 [-15, +8] | -0.12 [-0.67, +0.49] |
| mast3r/ground_plane − cut3r/ground_plane / car | +12 [+5, +19] | -0.65 [-1.19, -0.02] |
| mast3r/ground_plane − cut3r/ground_plane / pedestrian | -16 [-34, -3] | +0.81 [-0.12, +1.34] |
| mast3r/ground_plane − monst3r/ground_plane / car | +1 [-6, +7] | +0.09 [-0.50, +0.40] |
| mast3r/ground_plane − monst3r/ground_plane / pedestrian | -11 [-28, +2] | +0.49 [-0.32, +1.06] |
| cut3r/ground_plane − monst3r/ground_plane / car | -11 [-18, -5] | +0.74 [+0.09, +1.01] |
| cut3r/ground_plane − monst3r/ground_plane / pedestrian | +5 [-4, +15] | -0.31 [-0.66, +0.20] |
| vggt/mono_depth − mast3r/mono_depth / car | +2 [-3, +7] | -0.15 [-0.80, +0.40] |
| vggt/mono_depth − mast3r/mono_depth / pedestrian | +2 [-4, +7] | +0.53 [-0.01, +1.24] |
| vggt/mono_depth − cut3r/mono_depth / car | -2 [-9, +3] | +0.10 [-0.48, +0.48] |
| vggt/mono_depth − cut3r/mono_depth / pedestrian | +1 [-5, +8] | +0.42 [-0.16, +0.92] |
| vggt/mono_depth − monst3r/mono_depth / car | +1 [-3, +5] | -0.21 [-0.80, +0.29] |
| vggt/mono_depth − monst3r/mono_depth / pedestrian | -1 [-5, +4] | +0.56 [-0.01, +1.24] |
| mast3r/mono_depth − cut3r/mono_depth / car | -4 [-10, +1] | +0.25 [-0.44, +0.68] |
| mast3r/mono_depth − cut3r/mono_depth / pedestrian | -1 [-7, +5] | -0.11 [-0.66, +0.55] |
| mast3r/mono_depth − monst3r/mono_depth / car | -1 [-6, +4] | -0.07 [-0.58, +0.32] |
| mast3r/mono_depth − monst3r/mono_depth / pedestrian | -3 [-6, +1] | +0.03 [-0.61, +0.67] |
| cut3r/mono_depth − monst3r/mono_depth / car | +3 [-2, +9] | -0.31 [-0.74, +0.21] |
| cut3r/mono_depth − monst3r/mono_depth / pedestrian | -2 [-6, +4] | +0.14 [-0.32, +0.86] |
| mast3r/native − cut3r/native / car | -6 [-12, -2] | +0.27 [-0.40, +1.01] |
| mast3r/native − cut3r/native / pedestrian | -10 [-19, +1] | +0.35 [-0.46, +1.18] |
| mast3r/native − dav2_metric/native / car | -3 [-9, +1] | -0.14 [-0.82, +0.61] |
| mast3r/native − dav2_metric/native / pedestrian | +7 [-4, +22] | +0.05 [-1.22, +1.15] |
| cut3r/native − dav2_metric/native / car | +3 [-4, +10] | -0.41 [-0.97, +0.23] |
| cut3r/native − dav2_metric/native / pedestrian | +17 [+5, +31] | -0.31 [-1.28, +0.37] |

Detections after the range limit. `ignored` landed on an annotated object that is not scored (out of range, no LiDAR return, centre outside the image, or a compatible class such as a truck for "car") and count neither way. AP as in nuScenes.

| run / class | detections | ignored @2 m | precision @2 m | recall @2 m | AP @0.5 | AP @1 | AP @2 | AP @4 | mean AP |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 103 | 13 | 90% | 53% | 0.001 | 0.114 | 0.452 | 0.482 | 0.262 |
| lidar_oracle/native / pedestrian | 92 | 3 | 90% | 70% | 0.538 | 0.584 | 0.625 | 0.670 | 0.604 |
| vggt/lidar / car | 141 | 6 | 48% | 39% | 0.002 | 0.028 | 0.150 | 0.282 | 0.115 |
| vggt/lidar / pedestrian | 106 | 4 | 52% | 47% | 0.017 | 0.125 | 0.221 | 0.412 | 0.194 |
| mast3r/lidar / car | 123 | 12 | 52% | 37% | 0.000 | 0.027 | 0.141 | 0.306 | 0.118 |
| mast3r/lidar / pedestrian | 101 | 4 | 41% | 35% | 0.002 | 0.008 | 0.082 | 0.208 | 0.075 |
| cut3r/lidar / car | 147 | 5 | 35% | 30% | 0.000 | 0.007 | 0.087 | 0.235 | 0.082 |
| cut3r/lidar / pedestrian | 105 | 4 | 61% | 54% | 0.019 | 0.183 | 0.381 | 0.549 | 0.283 |
| monst3r/lidar / car | 135 | 9 | 51% | 39% | 0.000 | 0.022 | 0.168 | 0.342 | 0.133 |
| monst3r/lidar / pedestrian | 109 | 2 | 51% | 47% | 0.009 | 0.054 | 0.263 | 0.504 | 0.207 |
| vggt/ego_or_ground / car | 140 | 8 | 37% | 30% | 0.000 | 0.002 | 0.065 | 0.208 | 0.068 |
| vggt/ego_or_ground / pedestrian | 101 | 3 | 52% | 45% | 0.012 | 0.091 | 0.225 | 0.366 | 0.174 |
| mast3r/ego_or_ground / car | 126 | 10 | 51% | 37% | 0.000 | 0.036 | 0.144 | 0.295 | 0.119 |
| mast3r/ego_or_ground / pedestrian | 101 | 1 | 42% | 36% | 0.000 | 0.021 | 0.098 | 0.230 | 0.087 |
| cut3r/ego_or_ground / car | 148 | 7 | 33% | 28% | 0.000 | 0.004 | 0.071 | 0.233 | 0.077 |
| cut3r/ego_or_ground / pedestrian | 109 | 1 | 58% | 53% | 0.049 | 0.144 | 0.358 | 0.534 | 0.271 |
| monst3r/ego_or_ground / car | 134 | 13 | 41% | 31% | 0.000 | 0.007 | 0.097 | 0.316 | 0.105 |
| monst3r/ego_or_ground / pedestrian | 110 | 1 | 47% | 44% | 0.017 | 0.095 | 0.229 | 0.502 | 0.211 |
| vggt/mono_depth_focal / car | 139 | 10 | 37% | 30% | 0.000 | 0.011 | 0.083 | 0.264 | 0.089 |
| vggt/mono_depth_focal / pedestrian | 107 | 4 | 45% | 41% | 0.000 | 0.028 | 0.176 | 0.340 | 0.136 |
| mast3r/mono_depth_focal / car | 126 | 9 | 37% | 27% | 0.000 | 0.025 | 0.066 | 0.229 | 0.080 |
| mast3r/mono_depth_focal / pedestrian | 108 | 3 | 35% | 32% | 0.000 | 0.006 | 0.064 | 0.161 | 0.058 |
| cut3r/mono_depth_focal / car | 145 | 8 | 34% | 28% | 0.000 | 0.003 | 0.075 | 0.251 | 0.082 |
| cut3r/mono_depth_focal / pedestrian | 108 | 4 | 46% | 42% | 0.001 | 0.056 | 0.244 | 0.421 | 0.180 |
| monst3r/mono_depth_focal / car | 132 | 13 | 45% | 34% | 0.000 | 0.023 | 0.117 | 0.339 | 0.120 |
| monst3r/mono_depth_focal / pedestrian | 108 | 3 | 46% | 42% | 0.000 | 0.023 | 0.204 | 0.499 | 0.181 |
| vggt/ground_plane / car | 143 | 8 | 27% | 22% | 0.000 | 0.000 | 0.029 | 0.147 | 0.044 |
| vggt/ground_plane / pedestrian | 114 | 1 | 43% | 42% | 0.013 | 0.068 | 0.193 | 0.368 | 0.161 |
| mast3r/ground_plane / car | 124 | 10 | 40% | 28% | 0.000 | 0.002 | 0.085 | 0.225 | 0.078 |
| mast3r/ground_plane / pedestrian | 98 | 2 | 42% | 35% | 0.000 | 0.012 | 0.094 | 0.246 | 0.088 |
| cut3r/ground_plane / car | 151 | 5 | 19% | 16% | 0.000 | 0.000 | 0.010 | 0.117 | 0.032 |
| cut3r/ground_plane / pedestrian | 108 | 2 | 56% | 51% | 0.036 | 0.135 | 0.259 | 0.470 | 0.225 |
| monst3r/ground_plane / car | 142 | 9 | 34% | 27% | 0.000 | 0.001 | 0.064 | 0.257 | 0.080 |
| monst3r/ground_plane / pedestrian | 110 | 2 | 49% | 46% | 0.013 | 0.091 | 0.256 | 0.510 | 0.218 |
| vggt/mono_depth / car | 120 | 2 | 13% | 9% | 0.000 | 0.000 | 0.000 | 0.028 | 0.007 |
| vggt/mono_depth / pedestrian | 99 | 0 | 13% | 11% | 0.000 | 0.000 | 0.001 | 0.077 | 0.020 |
| mast3r/mono_depth / car | 117 | 1 | 11% | 7% | 0.000 | 0.000 | 0.000 | 0.035 | 0.009 |
| mast3r/mono_depth / pedestrian | 87 | 2 | 13% | 9% | 0.000 | 0.000 | 0.000 | 0.025 | 0.006 |
| cut3r/mono_depth / car | 127 | 7 | 16% | 11% | 0.000 | 0.000 | 0.001 | 0.099 | 0.025 |
| cut3r/mono_depth / pedestrian | 91 | 0 | 13% | 10% | 0.000 | 0.000 | 0.000 | 0.067 | 0.017 |
| monst3r/mono_depth / car | 115 | 2 | 12% | 8% | 0.000 | 0.000 | 0.000 | 0.067 | 0.017 |
| monst3r/mono_depth / pedestrian | 88 | 0 | 16% | 12% | 0.000 | 0.000 | 0.001 | 0.063 | 0.016 |
| mast3r/native / car | 157 | 2 | 3% | 3% | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| mast3r/native / pedestrian | 120 | 0 | 14% | 14% | 0.000 | 0.000 | 0.007 | 0.113 | 0.030 |
| cut3r/native / car | 149 | 5 | 11% | 9% | 0.000 | 0.000 | 0.000 | 0.029 | 0.007 |
| cut3r/native / pedestrian | 111 | 2 | 26% | 25% | 0.000 | 0.000 | 0.046 | 0.280 | 0.082 |
| dav2_metric/lidar / car | 143 | 10 | 49% | 40% | 0.000 | 0.028 | 0.170 | 0.357 | 0.139 |
| dav2_metric/lidar / pedestrian | 112 | 1 | 35% | 33% | 0.000 | 0.006 | 0.087 | 0.475 | 0.142 |
| dav2_metric/mono_depth_focal / car | 141 | 10 | 46% | 37% | 0.000 | 0.029 | 0.150 | 0.318 | 0.124 |
| dav2_metric/mono_depth_focal / pedestrian | 112 | 1 | 29% | 27% | 0.000 | 0.000 | 0.040 | 0.309 | 0.087 |
| dav2_metric/native / car | 118 | 6 | 9% | 6% | 0.000 | 0.000 | 0.000 | 0.055 | 0.014 |
| dav2_metric/native / pedestrian | 95 | 0 | 9% | 8% | 0.000 | 0.000 | 0.000 | 0.010 | 0.003 |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 23 | 96% | 83% | 87% | 96% | 96% | 0.29 | +0.25 | 0.07 |
| lidar_oracle/native / 10–20 | 72 | 89% | 46% | 72% | 83% | 89% | 0.45 | +0.11 | 0.20 |
| lidar_oracle/native / 20–30 | 106 | 63% | 33% | 46% | 62% | 63% | 0.46 | +0.14 | 0.14 |
| lidar_oracle/native / 30–50 | 92 | 30% | 9% | 20% | 30% | 30% | 0.77 | -0.50 | 0.20 |
| vggt/lidar / 0–10 | 23 | 61% | 26% | 43% | 61% | 61% | 0.53 | +0.44 | 0.12 |
| vggt/lidar / 10–20 | 72 | 78% | 33% | 64% | 71% | 78% | 0.58 | +0.11 | 0.15 |
| vggt/lidar / 20–30 | 106 | 58% | 11% | 21% | 41% | 58% | 1.37 | -0.40 | 0.21 |
| vggt/lidar / 30–50 | 92 | 28% | 3% | 7% | 16% | 28% | 1.87 | -1.01 | 0.22 |
| mast3r/lidar / 0–10 | 23 | 43% | 4% | 9% | 26% | 43% | 1.75 | +1.34 | 0.23 |
| mast3r/lidar / 10–20 | 72 | 68% | 21% | 38% | 56% | 68% | 0.78 | +0.01 | 0.19 |
| mast3r/lidar / 20–30 | 106 | 52% | 13% | 23% | 41% | 52% | 1.14 | -0.27 | 0.22 |
| mast3r/lidar / 30–50 | 92 | 33% | 3% | 4% | 17% | 33% | 1.84 | -1.62 | 0.22 |
| cut3r/lidar / 0–10 | 23 | 96% | 39% | 78% | 91% | 96% | 0.55 | +0.49 | 0.12 |
| cut3r/lidar / 10–20 | 72 | 82% | 19% | 47% | 75% | 82% | 0.79 | +0.01 | 0.22 |
| cut3r/lidar / 20–30 | 106 | 54% | 8% | 17% | 32% | 54% | 1.84 | -0.16 | 0.19 |
| cut3r/lidar / 30–50 | 92 | 20% | 1% | 3% | 8% | 20% | 2.49 | -0.16 | 0.74 |
| monst3r/lidar / 0–10 | 23 | 87% | 26% | 52% | 70% | 87% | 0.86 | +0.84 | 0.15 |
| monst3r/lidar / 10–20 | 72 | 82% | 19% | 35% | 74% | 82% | 1.12 | +0.16 | 0.26 |
| monst3r/lidar / 20–30 | 106 | 58% | 8% | 21% | 40% | 58% | 1.41 | -0.48 | 0.18 |
| monst3r/lidar / 30–50 | 92 | 33% | 4% | 11% | 15% | 33% | 2.09 | -0.38 | 0.15 |
| vggt/ego_or_ground / 0–10 | 23 | 65% | 43% | 57% | 57% | 65% | 0.33 | -0.18 | 0.07 |
| vggt/ego_or_ground / 10–20 | 72 | 76% | 17% | 38% | 60% | 76% | 1.05 | -0.45 | 0.18 |
| vggt/ego_or_ground / 20–30 | 106 | 48% | 7% | 15% | 38% | 48% | 1.37 | -0.59 | 0.19 |
| vggt/ego_or_ground / 30–50 | 92 | 25% | 0% | 3% | 10% | 25% | 2.33 | -2.19 | 0.19 |
| mast3r/ego_or_ground / 0–10 | 23 | 43% | 4% | 17% | 35% | 43% | 1.54 | +1.31 | 0.22 |
| mast3r/ego_or_ground / 10–20 | 72 | 61% | 10% | 33% | 54% | 61% | 0.78 | +0.11 | 0.24 |
| mast3r/ego_or_ground / 20–30 | 106 | 57% | 9% | 26% | 43% | 57% | 1.17 | -0.31 | 0.10 |
| mast3r/ego_or_ground / 30–50 | 92 | 34% | 8% | 11% | 14% | 34% | 2.07 | -1.73 | 0.30 |
| cut3r/ego_or_ground / 0–10 | 23 | 96% | 65% | 83% | 96% | 96% | 0.36 | +0.02 | 0.06 |
| cut3r/ego_or_ground / 10–20 | 72 | 83% | 22% | 42% | 69% | 83% | 1.14 | -0.40 | 0.24 |
| cut3r/ego_or_ground / 20–30 | 106 | 49% | 7% | 17% | 28% | 49% | 1.77 | -0.88 | 0.19 |
| cut3r/ego_or_ground / 30–50 | 92 | 21% | 1% | 3% | 11% | 21% | 2.00 | -1.07 | 0.37 |
| monst3r/ego_or_ground / 0–10 | 23 | 87% | 43% | 70% | 78% | 87% | 0.55 | +0.42 | 0.12 |
| monst3r/ego_or_ground / 10–20 | 72 | 82% | 11% | 26% | 65% | 82% | 1.32 | -0.80 | 0.26 |
| monst3r/ego_or_ground / 20–30 | 106 | 58% | 8% | 19% | 31% | 58% | 1.76 | -0.74 | 0.24 |
| monst3r/ego_or_ground / 30–50 | 92 | 27% | 5% | 9% | 10% | 27% | 2.44 | -0.49 | 0.28 |
| vggt/mono_depth_focal / 0–10 | 23 | 57% | 4% | 22% | 48% | 57% | 1.24 | +0.91 | 0.40 |
| vggt/mono_depth_focal / 10–20 | 72 | 78% | 15% | 38% | 65% | 78% | 1.06 | +0.16 | 0.26 |
| vggt/mono_depth_focal / 20–30 | 106 | 58% | 9% | 20% | 32% | 58% | 1.76 | -0.37 | 0.22 |
| vggt/mono_depth_focal / 30–50 | 92 | 18% | 3% | 4% | 9% | 18% | 2.04 | -1.07 | 0.25 |
| mast3r/mono_depth_focal / 0–10 | 23 | 39% | 4% | 9% | 22% | 39% | 1.59 | +1.34 | 0.20 |
| mast3r/mono_depth_focal / 10–20 | 72 | 61% | 21% | 39% | 51% | 61% | 0.75 | +0.08 | 0.29 |
| mast3r/mono_depth_focal / 20–30 | 106 | 50% | 9% | 18% | 30% | 50% | 1.38 | -0.28 | 0.17 |
| mast3r/mono_depth_focal / 30–50 | 92 | 25% | 1% | 7% | 12% | 25% | 2.27 | -1.23 | 0.30 |
| cut3r/mono_depth_focal / 0–10 | 23 | 87% | 17% | 43% | 74% | 87% | 1.11 | +1.08 | 0.17 |
| cut3r/mono_depth_focal / 10–20 | 72 | 83% | 11% | 35% | 68% | 83% | 1.20 | +0.01 | 0.24 |
| cut3r/mono_depth_focal / 20–30 | 106 | 51% | 9% | 17% | 28% | 51% | 1.83 | -0.21 | 0.22 |
| cut3r/mono_depth_focal / 30–50 | 92 | 13% | 1% | 1% | 3% | 13% | 3.29 | -1.82 | 0.82 |
| monst3r/mono_depth_focal / 0–10 | 23 | 83% | 4% | 35% | 65% | 83% | 1.41 | +1.41 | 0.17 |
| monst3r/mono_depth_focal / 10–20 | 72 | 85% | 18% | 43% | 65% | 85% | 0.97 | -0.03 | 0.28 |
| monst3r/mono_depth_focal / 20–30 | 106 | 57% | 5% | 16% | 35% | 57% | 1.76 | -0.79 | 0.21 |
| monst3r/mono_depth_focal / 30–50 | 92 | 24% | 4% | 7% | 12% | 24% | 1.88 | +0.18 | 0.31 |
| vggt/ground_plane / 0–10 | 23 | 65% | 43% | 57% | 61% | 65% | 0.33 | -0.18 | 0.07 |
| vggt/ground_plane / 10–20 | 72 | 79% | 11% | 29% | 56% | 79% | 1.46 | -1.30 | 0.20 |
| vggt/ground_plane / 20–30 | 106 | 44% | 5% | 8% | 25% | 44% | 1.95 | -1.35 | 0.17 |
| vggt/ground_plane / 30–50 | 92 | 13% | 0% | 0% | 8% | 13% | 1.89 | -1.28 | 0.27 |
| mast3r/ground_plane / 0–10 | 23 | 43% | 9% | 22% | 35% | 43% | 1.32 | +1.27 | 0.22 |
| mast3r/ground_plane / 10–20 | 72 | 71% | 10% | 26% | 54% | 71% | 1.35 | -0.66 | 0.26 |
| mast3r/ground_plane / 20–30 | 106 | 53% | 5% | 13% | 32% | 53% | 1.88 | -0.71 | 0.13 |
| mast3r/ground_plane / 30–50 | 92 | 17% | 2% | 4% | 10% | 17% | 1.92 | -1.57 | 0.21 |
| cut3r/ground_plane / 0–10 | 23 | 96% | 65% | 83% | 96% | 96% | 0.36 | -0.02 | 0.06 |
| cut3r/ground_plane / 10–20 | 72 | 82% | 12% | 25% | 56% | 82% | 1.64 | -1.39 | 0.19 |
| cut3r/ground_plane / 20–30 | 106 | 41% | 2% | 9% | 18% | 41% | 2.32 | -0.81 | 0.33 |
| cut3r/ground_plane / 30–50 | 92 | 12% | 1% | 3% | 8% | 12% | 1.93 | -0.78 | 0.89 |
| monst3r/ground_plane / 0–10 | 23 | 87% | 43% | 65% | 83% | 87% | 0.55 | +0.35 | 0.12 |
| monst3r/ground_plane / 10–20 | 72 | 81% | 19% | 35% | 67% | 81% | 1.26 | -0.42 | 0.25 |
| monst3r/ground_plane / 20–30 | 106 | 55% | 6% | 12% | 25% | 55% | 2.11 | -1.34 | 0.22 |
| monst3r/ground_plane / 30–50 | 92 | 22% | 1% | 3% | 9% | 22% | 2.34 | -0.91 | 0.28 |
| vggt/mono_depth / 0–10 | 23 | 26% | 0% | 0% | 4% | 26% | 3.17 | +2.60 | 1.04 |
| vggt/mono_depth / 10–20 | 72 | 28% | 1% | 3% | 8% | 28% | 2.73 | +1.80 | 0.61 |
| vggt/mono_depth / 20–30 | 106 | 24% | 1% | 5% | 9% | 24% | 2.40 | +0.44 | 0.72 |
| vggt/mono_depth / 30–50 | 92 | 24% | 1% | 3% | 13% | 24% | 3.22 | -0.57 | 1.48 |
| mast3r/mono_depth / 0–10 | 23 | 13% | 0% | 0% | 0% | 13% | 2.87 | +2.76 | 0.25 |
| mast3r/mono_depth / 10–20 | 72 | 29% | 0% | 4% | 10% | 29% | 2.56 | -0.19 | 0.29 |
| mast3r/mono_depth / 20–30 | 106 | 23% | 1% | 1% | 8% | 23% | 2.51 | -0.56 | 0.94 |
| mast3r/mono_depth / 30–50 | 92 | 16% | 2% | 2% | 10% | 16% | 2.79 | -0.10 | 1.57 |
| cut3r/mono_depth / 0–10 | 23 | 39% | 4% | 4% | 4% | 39% | 2.97 | +2.67 | 0.97 |
| cut3r/mono_depth / 10–20 | 72 | 36% | 1% | 4% | 12% | 36% | 2.72 | +1.95 | 0.38 |
| cut3r/mono_depth / 20–30 | 106 | 26% | 1% | 3% | 12% | 26% | 2.45 | -0.62 | 0.74 |
| cut3r/mono_depth / 30–50 | 92 | 28% | 1% | 5% | 10% | 28% | 2.25 | +0.56 | 0.60 |
| monst3r/mono_depth / 0–10 | 23 | 26% | 0% | 0% | 4% | 26% | 2.99 | +2.65 | 0.96 |
| monst3r/mono_depth / 10–20 | 72 | 35% | 0% | 1% | 17% | 35% | 2.28 | +1.78 | 0.40 |
| monst3r/mono_depth / 20–30 | 106 | 25% | 2% | 4% | 8% | 25% | 2.41 | +0.60 | 0.96 |
| monst3r/mono_depth / 30–50 | 92 | 23% | 0% | 2% | 7% | 23% | 2.75 | +1.25 | 1.60 |
| mast3r/native / 0–10 | 23 | 78% | 9% | 22% | 39% | 78% | 2.03 | -1.49 | 0.51 |
| mast3r/native / 10–20 | 72 | 44% | 3% | 6% | 14% | 44% | 2.69 | -1.82 | 0.91 |
| mast3r/native / 20–30 | 106 | 6% | 0% | 1% | 3% | 6% | 2.09 | -1.33 | 0.32 |
| mast3r/native / 30–50 | 92 | 2% | 0% | 0% | 0% | 2% | 3.53 | -0.77 | 3.25 |
| cut3r/native / 0–10 | 23 | 91% | 4% | 35% | 52% | 91% | 1.73 | +0.41 | 0.25 |
| cut3r/native / 10–20 | 72 | 71% | 1% | 10% | 35% | 71% | 2.18 | -1.75 | 0.24 |
| cut3r/native / 20–30 | 106 | 20% | 1% | 2% | 6% | 20% | 3.01 | -1.32 | 0.52 |
| cut3r/native / 30–50 | 92 | 3% | 0% | 0% | 2% | 3% | 1.82 | -0.37 | 1.78 |
| dav2_metric/lidar / 0–10 | 23 | 70% | 0% | 13% | 35% | 70% | 2.25 | +2.25 | 0.28 |
| dav2_metric/lidar / 10–20 | 72 | 78% | 10% | 36% | 53% | 78% | 1.06 | -0.02 | 0.30 |
| dav2_metric/lidar / 20–30 | 106 | 64% | 7% | 23% | 45% | 64% | 1.54 | -0.14 | 0.17 |
| dav2_metric/lidar / 30–50 | 92 | 32% | 2% | 7% | 16% | 32% | 2.21 | -1.00 | 0.51 |
| dav2_metric/mono_depth_focal / 0–10 | 23 | 57% | 0% | 9% | 26% | 57% | 2.48 | +2.48 | 0.21 |
| dav2_metric/mono_depth_focal / 10–20 | 72 | 78% | 12% | 35% | 57% | 78% | 1.23 | -0.15 | 0.29 |
| dav2_metric/mono_depth_focal / 20–30 | 106 | 58% | 4% | 18% | 37% | 58% | 1.70 | -0.70 | 0.15 |
| dav2_metric/mono_depth_focal / 30–50 | 92 | 23% | 1% | 5% | 12% | 23% | 1.89 | -0.69 | 0.55 |
| dav2_metric/native / 0–10 | 23 | 9% | 0% | 0% | 4% | 9% | 2.72 | +2.65 | 0.62 |
| dav2_metric/native / 10–20 | 72 | 28% | 0% | 3% | 6% | 28% | 2.71 | +2.18 | 0.45 |
| dav2_metric/native / 20–30 | 106 | 24% | 1% | 1% | 5% | 24% | 2.86 | +1.85 | 1.06 |
| dav2_metric/native / 30–50 | 92 | 21% | 0% | 3% | 11% | 21% | 2.39 | +0.82 | 0.80 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 48 | 17% | 6% | 8% | 17% | 17% | 1.04 | -0.01 | 0.81 |
| lidar_oracle/native / 40–60% | 33 | 24% | 12% | 21% | 21% | 24% | 0.59 | +0.30 | 0.43 |
| lidar_oracle/native / 60–80% | 40 | 60% | 28% | 57% | 60% | 60% | 0.52 | +0.11 | 0.25 |
| lidar_oracle/native / 80–100% | 172 | 82% | 45% | 61% | 80% | 82% | 0.39 | +0.14 | 0.14 |
| vggt/lidar / 0–40% | 48 | 29% | 4% | 17% | 25% | 29% | 0.92 | -0.35 | 0.52 |
| vggt/lidar / 40–60% | 33 | 21% | 12% | 12% | 15% | 21% | 0.43 | -0.34 | 0.37 |
| vggt/lidar / 60–80% | 40 | 55% | 20% | 38% | 45% | 55% | 0.67 | +0.11 | 0.32 |
| vggt/lidar / 80–100% | 172 | 67% | 18% | 33% | 51% | 67% | 1.07 | +0.06 | 0.14 |
| mast3r/lidar / 0–40% | 48 | 27% | 4% | 4% | 15% | 27% | 2.58 | -0.61 | 1.16 |
| mast3r/lidar / 40–60% | 33 | 30% | 9% | 9% | 15% | 30% | 2.15 | -0.13 | 0.49 |
| mast3r/lidar / 60–80% | 40 | 55% | 12% | 28% | 50% | 55% | 0.92 | +0.01 | 0.30 |
| mast3r/lidar / 80–100% | 172 | 58% | 13% | 24% | 42% | 58% | 1.22 | -0.27 | 0.16 |
| cut3r/lidar / 0–40% | 48 | 25% | 6% | 8% | 10% | 25% | 2.85 | -1.02 | 0.82 |
| cut3r/lidar / 40–60% | 33 | 30% | 9% | 18% | 24% | 30% | 0.90 | -0.05 | 0.61 |
| cut3r/lidar / 60–80% | 40 | 45% | 10% | 20% | 38% | 45% | 1.38 | -0.08 | 0.38 |
| cut3r/lidar / 80–100% | 172 | 67% | 13% | 32% | 51% | 67% | 1.20 | +0.18 | 0.15 |
| monst3r/lidar / 0–40% | 48 | 31% | 6% | 10% | 23% | 31% | 1.77 | +0.17 | 0.72 |
| monst3r/lidar / 40–60% | 33 | 30% | 9% | 12% | 27% | 30% | 1.07 | -0.07 | 0.33 |
| monst3r/lidar / 60–80% | 40 | 57% | 5% | 20% | 38% | 57% | 1.75 | +0.02 | 0.34 |
| monst3r/lidar / 80–100% | 172 | 71% | 15% | 30% | 52% | 71% | 1.26 | +0.03 | 0.14 |
| vggt/ego_or_ground / 0–40% | 48 | 25% | 2% | 2% | 12% | 25% | 2.10 | -0.86 | 0.94 |
| vggt/ego_or_ground / 40–60% | 33 | 15% | 0% | 6% | 12% | 15% | 1.05 | -0.41 | 0.22 |
| vggt/ego_or_ground / 60–80% | 40 | 55% | 10% | 20% | 42% | 55% | 1.42 | -0.73 | 0.36 |
| vggt/ego_or_ground / 80–100% | 172 | 61% | 14% | 28% | 45% | 61% | 1.21 | -0.59 | 0.12 |
| mast3r/ego_or_ground / 0–40% | 48 | 29% | 2% | 4% | 15% | 29% | 2.16 | +0.27 | 0.69 |
| mast3r/ego_or_ground / 40–60% | 33 | 30% | 9% | 9% | 18% | 30% | 1.50 | -0.31 | 0.35 |
| mast3r/ego_or_ground / 60–80% | 40 | 55% | 8% | 35% | 42% | 55% | 0.80 | +0.11 | 0.30 |
| mast3r/ego_or_ground / 80–100% | 172 | 58% | 10% | 27% | 44% | 58% | 1.11 | -0.24 | 0.12 |
| cut3r/ego_or_ground / 0–40% | 48 | 21% | 2% | 6% | 10% | 21% | 1.97 | -0.68 | 0.65 |
| cut3r/ego_or_ground / 40–60% | 33 | 21% | 9% | 12% | 21% | 21% | 0.95 | -0.20 | 0.19 |
| cut3r/ego_or_ground / 60–80% | 40 | 50% | 5% | 30% | 35% | 50% | 0.93 | -0.07 | 0.38 |
| cut3r/ego_or_ground / 80–100% | 172 | 67% | 19% | 30% | 50% | 67% | 1.35 | -0.47 | 0.14 |
| monst3r/ego_or_ground / 0–40% | 48 | 31% | 6% | 8% | 12% | 31% | 2.39 | -0.37 | 0.71 |
| monst3r/ego_or_ground / 40–60% | 33 | 24% | 6% | 9% | 21% | 24% | 1.14 | +0.27 | 0.31 |
| monst3r/ego_or_ground / 60–80% | 40 | 57% | 8% | 18% | 35% | 57% | 1.60 | -0.85 | 0.35 |
| monst3r/ego_or_ground / 80–100% | 172 | 69% | 14% | 28% | 47% | 69% | 1.32 | -0.30 | 0.15 |
| vggt/mono_depth_focal / 0–40% | 48 | 23% | 2% | 8% | 12% | 23% | 1.46 | +0.05 | 0.70 |
| vggt/mono_depth_focal / 40–60% | 33 | 21% | 3% | 3% | 12% | 21% | 1.38 | -0.33 | 0.13 |
| vggt/mono_depth_focal / 60–80% | 40 | 50% | 8% | 20% | 38% | 50% | 1.41 | +0.02 | 0.34 |
| vggt/mono_depth_focal / 80–100% | 172 | 63% | 12% | 26% | 44% | 63% | 1.37 | -0.08 | 0.21 |
| mast3r/mono_depth_focal / 0–40% | 48 | 19% | 2% | 4% | 8% | 19% | 2.24 | -1.23 | 0.81 |
| mast3r/mono_depth_focal / 40–60% | 33 | 24% | 3% | 12% | 12% | 24% | 1.88 | -0.15 | 0.35 |
| mast3r/mono_depth_focal / 60–80% | 40 | 48% | 10% | 25% | 35% | 48% | 0.74 | +0.19 | 0.33 |
| mast3r/mono_depth_focal / 80–100% | 172 | 54% | 12% | 23% | 37% | 54% | 1.24 | -0.08 | 0.19 |
| cut3r/mono_depth_focal / 0–40% | 48 | 21% | 6% | 8% | 10% | 21% | 1.87 | -0.12 | 0.81 |
| cut3r/mono_depth_focal / 40–60% | 33 | 30% | 3% | 6% | 15% | 30% | 1.68 | -0.01 | 0.58 |
| cut3r/mono_depth_focal / 60–80% | 40 | 42% | 5% | 20% | 30% | 42% | 1.44 | +0.37 | 0.38 |
| cut3r/mono_depth_focal / 80–100% | 172 | 63% | 10% | 23% | 45% | 63% | 1.31 | -0.07 | 0.21 |
| monst3r/mono_depth_focal / 0–40% | 48 | 31% | 2% | 6% | 17% | 31% | 2.01 | +0.03 | 0.72 |
| monst3r/mono_depth_focal / 40–60% | 33 | 27% | 6% | 12% | 15% | 27% | 1.99 | +1.80 | 0.24 |
| monst3r/mono_depth_focal / 60–80% | 40 | 50% | 8% | 22% | 38% | 50% | 1.12 | +0.17 | 0.42 |
| monst3r/mono_depth_focal / 80–100% | 172 | 69% | 10% | 27% | 48% | 69% | 1.42 | -0.20 | 0.18 |
| vggt/ground_plane / 0–40% | 48 | 15% | 2% | 2% | 6% | 15% | 2.25 | -2.25 | 0.43 |
| vggt/ground_plane / 40–60% | 33 | 12% | 0% | 0% | 12% | 12% | 1.53 | -1.51 | 0.16 |
| vggt/ground_plane / 60–80% | 40 | 48% | 8% | 12% | 28% | 48% | 1.70 | -1.36 | 0.37 |
| vggt/ground_plane / 80–100% | 172 | 59% | 11% | 21% | 40% | 59% | 1.36 | -1.05 | 0.14 |
| mast3r/ground_plane / 0–40% | 48 | 19% | 2% | 2% | 8% | 19% | 2.11 | +0.29 | 0.80 |
| mast3r/ground_plane / 40–60% | 33 | 18% | 3% | 3% | 3% | 18% | 3.12 | -1.32 | 0.78 |
| mast3r/ground_plane / 60–80% | 40 | 55% | 5% | 18% | 32% | 55% | 1.49 | -1.07 | 0.28 |
| mast3r/ground_plane / 80–100% | 172 | 56% | 7% | 19% | 42% | 56% | 1.50 | -0.51 | 0.16 |
| cut3r/ground_plane / 0–40% | 48 | 12% | 0% | 4% | 4% | 12% | 2.61 | -0.40 | 0.31 |
| cut3r/ground_plane / 40–60% | 33 | 24% | 3% | 9% | 15% | 24% | 1.80 | -1.06 | 0.50 |
| cut3r/ground_plane / 60–80% | 40 | 42% | 0% | 5% | 18% | 42% | 2.32 | -1.77 | 0.52 |
| cut3r/ground_plane / 80–100% | 172 | 60% | 15% | 25% | 43% | 60% | 1.47 | -0.81 | 0.15 |
| monst3r/ground_plane / 0–40% | 48 | 23% | 6% | 12% | 12% | 23% | 1.94 | +0.06 | 0.56 |
| monst3r/ground_plane / 40–60% | 33 | 30% | 0% | 12% | 24% | 30% | 1.45 | -0.20 | 0.55 |
| monst3r/ground_plane / 60–80% | 40 | 48% | 5% | 10% | 32% | 48% | 1.47 | -0.81 | 0.40 |
| monst3r/ground_plane / 80–100% | 172 | 67% | 15% | 24% | 44% | 67% | 1.52 | -0.62 | 0.17 |
| vggt/mono_depth / 0–40% | 48 | 29% | 2% | 4% | 4% | 29% | 2.95 | -1.26 | 1.41 |
| vggt/mono_depth / 40–60% | 33 | 39% | 0% | 3% | 18% | 39% | 2.01 | -0.96 | 0.98 |
| vggt/mono_depth / 60–80% | 40 | 18% | 0% | 0% | 12% | 18% | 2.81 | -0.41 | 1.54 |
| vggt/mono_depth / 80–100% | 172 | 23% | 1% | 4% | 9% | 23% | 2.84 | +1.93 | 0.59 |
| mast3r/mono_depth / 0–40% | 48 | 21% | 0% | 0% | 2% | 21% | 2.90 | -0.69 | 1.00 |
| mast3r/mono_depth / 40–60% | 33 | 33% | 0% | 3% | 15% | 33% | 2.53 | -0.19 | 1.20 |
| mast3r/mono_depth / 60–80% | 40 | 20% | 2% | 2% | 8% | 20% | 2.65 | +0.50 | 2.18 |
| mast3r/mono_depth / 80–100% | 172 | 20% | 1% | 2% | 9% | 20% | 2.52 | -0.48 | 0.39 |
| cut3r/mono_depth / 0–40% | 48 | 19% | 2% | 6% | 6% | 19% | 3.09 | -2.23 | 1.15 |
| cut3r/mono_depth / 40–60% | 33 | 39% | 0% | 3% | 15% | 39% | 2.28 | +0.43 | 1.04 |
| cut3r/mono_depth / 60–80% | 40 | 22% | 0% | 0% | 8% | 22% | 2.39 | -0.50 | 0.77 |
| cut3r/mono_depth / 80–100% | 172 | 34% | 2% | 5% | 12% | 34% | 2.41 | +2.01 | 0.34 |
| monst3r/mono_depth / 0–40% | 48 | 19% | 0% | 0% | 2% | 19% | 3.11 | +0.17 | 1.87 |
| monst3r/mono_depth / 40–60% | 33 | 33% | 0% | 0% | 6% | 33% | 3.08 | +1.59 | 1.74 |
| monst3r/mono_depth / 60–80% | 40 | 25% | 0% | 2% | 2% | 25% | 2.79 | -0.31 | 2.12 |
| monst3r/mono_depth / 80–100% | 172 | 28% | 1% | 3% | 14% | 28% | 2.29 | +1.62 | 0.42 |
| mast3r/native / 0–40% | 48 | 6% | 0% | 2% | 2% | 6% | 2.65 | -2.48 | 0.48 |
| mast3r/native / 40–60% | 33 | 9% | 0% | 0% | 3% | 9% | 3.23 | -1.92 | 1.74 |
| mast3r/native / 60–80% | 40 | 18% | 0% | 2% | 5% | 18% | 3.11 | -2.06 | 0.64 |
| mast3r/native / 80–100% | 172 | 26% | 2% | 5% | 10% | 26% | 2.36 | -1.51 | 0.50 |
| cut3r/native / 0–40% | 48 | 15% | 0% | 4% | 8% | 15% | 1.82 | -0.37 | 0.96 |
| cut3r/native / 40–60% | 33 | 12% | 0% | 0% | 0% | 12% | 2.54 | -2.16 | 0.45 |
| cut3r/native / 60–80% | 40 | 25% | 0% | 0% | 18% | 25% | 1.82 | -1.75 | 0.43 |
| cut3r/native / 80–100% | 172 | 44% | 2% | 9% | 20% | 44% | 2.29 | -1.13 | 0.24 |
| dav2_metric/lidar / 0–40% | 48 | 29% | 0% | 2% | 12% | 29% | 2.20 | +1.18 | 0.65 |
| dav2_metric/lidar / 40–60% | 33 | 42% | 6% | 15% | 27% | 42% | 1.72 | -0.34 | 0.61 |
| dav2_metric/lidar / 60–80% | 40 | 57% | 10% | 32% | 50% | 57% | 0.85 | -0.21 | 0.31 |
| dav2_metric/lidar / 80–100% | 172 | 69% | 6% | 23% | 43% | 69% | 1.65 | +0.01 | 0.17 |
| dav2_metric/mono_depth_focal / 0–40% | 48 | 23% | 0% | 2% | 6% | 23% | 2.38 | +1.55 | 0.60 |
| dav2_metric/mono_depth_focal / 40–60% | 33 | 33% | 3% | 9% | 21% | 33% | 1.49 | -0.78 | 0.73 |
| dav2_metric/mono_depth_focal / 60–80% | 40 | 48% | 8% | 18% | 40% | 48% | 1.17 | -0.14 | 0.34 |
| dav2_metric/mono_depth_focal / 80–100% | 172 | 64% | 6% | 23% | 41% | 64% | 1.61 | -0.39 | 0.17 |
| dav2_metric/native / 0–40% | 48 | 27% | 0% | 4% | 4% | 27% | 3.07 | +0.24 | 1.15 |
| dav2_metric/native / 40–60% | 33 | 24% | 0% | 3% | 12% | 24% | 2.08 | +0.27 | 1.41 |
| dav2_metric/native / 60–80% | 40 | 22% | 0% | 0% | 10% | 22% | 1.63 | +1.44 | 0.95 |
| dav2_metric/native / 80–100% | 172 | 21% | 1% | 2% | 6% | 21% | 2.85 | +2.34 | 0.38 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 133 | 44% | 11% | 31% | 42% | 44% | 0.73 | -0.54 | 0.40 |
| lidar_oracle/native / car, moving | 42 | 90% | 14% | 43% | 88% | 90% | 1.01 | -0.86 | 0.32 |
| lidar_oracle/native / pedestrian, static | 30 | 63% | 57% | 63% | 63% | 63% | 0.28 | +0.26 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 88 | 75% | 66% | 69% | 73% | 75% | 0.29 | +0.28 | 0.09 |
| vggt/lidar / car, static | 133 | 44% | 13% | 22% | 33% | 44% | 1.09 | -0.72 | 0.23 |
| vggt/lidar / car, moving | 42 | 67% | 12% | 26% | 57% | 67% | 1.20 | +0.09 | 0.21 |
| vggt/lidar / pedestrian, static | 30 | 60% | 30% | 47% | 50% | 60% | 0.49 | +0.21 | 0.17 |
| vggt/lidar / pedestrian, moving | 88 | 60% | 16% | 34% | 45% | 60% | 0.76 | +0.43 | 0.11 |
| mast3r/lidar / car, static | 133 | 47% | 11% | 21% | 35% | 47% | 1.27 | -0.71 | 0.27 |
| mast3r/lidar / car, moving | 42 | 57% | 7% | 21% | 40% | 57% | 1.59 | -0.38 | 0.18 |
| mast3r/lidar / pedestrian, static | 30 | 60% | 20% | 27% | 47% | 60% | 1.08 | +0.02 | 0.27 |
| mast3r/lidar / pedestrian, moving | 88 | 44% | 10% | 14% | 31% | 44% | 1.50 | +0.09 | 0.12 |
| cut3r/lidar / car, static | 133 | 35% | 5% | 14% | 24% | 35% | 1.63 | -0.55 | 0.36 |
| cut3r/lidar / car, moving | 42 | 74% | 5% | 21% | 48% | 74% | 1.56 | -0.79 | 0.27 |
| cut3r/lidar / pedestrian, static | 30 | 60% | 17% | 33% | 50% | 60% | 1.33 | +0.84 | 0.24 |
| cut3r/lidar / pedestrian, moving | 88 | 68% | 22% | 41% | 56% | 68% | 0.75 | +0.44 | 0.11 |
| monst3r/lidar / car, static | 133 | 45% | 8% | 20% | 33% | 45% | 1.12 | -0.64 | 0.30 |
| monst3r/lidar / car, moving | 42 | 81% | 10% | 24% | 60% | 81% | 1.64 | -0.85 | 0.27 |
| monst3r/lidar / pedestrian, static | 30 | 57% | 10% | 13% | 37% | 57% | 1.92 | +1.43 | 0.57 |
| monst3r/lidar / pedestrian, moving | 88 | 67% | 18% | 32% | 51% | 67% | 1.09 | +0.49 | 0.11 |
| vggt/ego_or_ground / car, static | 133 | 41% | 5% | 12% | 28% | 41% | 1.45 | -1.19 | 0.25 |
| vggt/ego_or_ground / car, moving | 42 | 60% | 2% | 14% | 36% | 60% | 1.47 | -1.21 | 0.23 |
| vggt/ego_or_ground / pedestrian, static | 30 | 57% | 23% | 30% | 50% | 57% | 0.95 | -0.15 | 0.08 |
| vggt/ego_or_ground / pedestrian, moving | 88 | 55% | 16% | 32% | 43% | 55% | 0.89 | -0.20 | 0.11 |
| mast3r/ego_or_ground / car, static | 133 | 47% | 11% | 23% | 33% | 47% | 1.06 | -0.24 | 0.30 |
| mast3r/ego_or_ground / car, moving | 42 | 57% | 5% | 26% | 48% | 57% | 1.14 | -0.32 | 0.22 |
| mast3r/ego_or_ground / pedestrian, static | 30 | 57% | 3% | 20% | 43% | 57% | 1.29 | +0.92 | 0.28 |
| mast3r/ego_or_ground / pedestrian, moving | 88 | 47% | 9% | 22% | 33% | 47% | 1.29 | -0.34 | 0.10 |
| cut3r/ego_or_ground / car, static | 133 | 32% | 5% | 14% | 23% | 32% | 1.32 | -1.04 | 0.38 |
| cut3r/ego_or_ground / car, moving | 42 | 79% | 10% | 14% | 45% | 79% | 1.88 | -1.64 | 0.24 |
| cut3r/ego_or_ground / pedestrian, static | 30 | 60% | 7% | 23% | 40% | 60% | 1.31 | +1.06 | 0.24 |
| cut3r/ego_or_ground / pedestrian, moving | 88 | 67% | 31% | 43% | 58% | 67% | 0.66 | -0.18 | 0.09 |
| monst3r/ego_or_ground / car, static | 133 | 41% | 5% | 14% | 26% | 41% | 1.33 | -0.89 | 0.35 |
| monst3r/ego_or_ground / car, moving | 42 | 83% | 7% | 21% | 48% | 83% | 1.78 | -1.53 | 0.27 |
| monst3r/ego_or_ground / pedestrian, static | 30 | 57% | 13% | 17% | 37% | 57% | 1.76 | +1.34 | 0.57 |
| monst3r/ego_or_ground / pedestrian, moving | 88 | 66% | 20% | 34% | 47% | 66% | 0.96 | +0.14 | 0.11 |
| vggt/mono_depth_focal / car, static | 133 | 40% | 5% | 14% | 25% | 40% | 1.44 | -0.82 | 0.21 |
| vggt/mono_depth_focal / car, moving | 42 | 67% | 17% | 26% | 45% | 67% | 1.39 | -0.18 | 0.22 |
| vggt/mono_depth_focal / pedestrian, static | 30 | 53% | 13% | 27% | 37% | 53% | 1.20 | +0.67 | 0.36 |
| vggt/mono_depth_focal / pedestrian, moving | 88 | 57% | 8% | 22% | 42% | 57% | 1.44 | +0.43 | 0.27 |
| mast3r/mono_depth_focal / car, static | 133 | 39% | 9% | 17% | 23% | 39% | 1.30 | -0.25 | 0.28 |
| mast3r/mono_depth_focal / car, moving | 42 | 55% | 12% | 33% | 40% | 55% | 0.91 | +0.04 | 0.20 |
| mast3r/mono_depth_focal / pedestrian, static | 30 | 53% | 17% | 23% | 47% | 53% | 1.23 | +0.25 | 0.29 |
| mast3r/mono_depth_focal / pedestrian, moving | 88 | 43% | 6% | 14% | 27% | 43% | 1.58 | +0.33 | 0.22 |
| cut3r/mono_depth_focal / car, static | 133 | 35% | 3% | 11% | 22% | 35% | 1.44 | +0.12 | 0.31 |
| cut3r/mono_depth_focal / car, moving | 42 | 74% | 12% | 21% | 48% | 74% | 1.46 | -1.28 | 0.23 |
| cut3r/mono_depth_focal / pedestrian, static | 30 | 43% | 7% | 13% | 23% | 43% | 1.64 | +1.04 | 0.29 |
| cut3r/mono_depth_focal / pedestrian, moving | 88 | 62% | 14% | 30% | 49% | 62% | 1.12 | +0.73 | 0.16 |
| monst3r/mono_depth_focal / car, static | 133 | 39% | 10% | 20% | 29% | 39% | 0.95 | -0.33 | 0.31 |
| monst3r/mono_depth_focal / car, moving | 42 | 83% | 7% | 26% | 52% | 83% | 1.42 | -0.97 | 0.29 |
| monst3r/mono_depth_focal / pedestrian, static | 30 | 53% | 7% | 7% | 30% | 53% | 2.19 | +1.74 | 0.50 |
| monst3r/mono_depth_focal / pedestrian, moving | 88 | 67% | 6% | 26% | 47% | 67% | 1.63 | +0.76 | 0.13 |
| vggt/ground_plane / car, static | 133 | 29% | 1% | 5% | 17% | 29% | 1.93 | -1.55 | 0.26 |
| vggt/ground_plane / car, moving | 42 | 62% | 5% | 7% | 36% | 62% | 1.64 | -1.48 | 0.31 |
| vggt/ground_plane / pedestrian, static | 30 | 57% | 13% | 20% | 40% | 57% | 1.47 | -1.12 | 0.27 |
| vggt/ground_plane / pedestrian, moving | 88 | 57% | 18% | 30% | 42% | 57% | 0.96 | -0.40 | 0.10 |
| mast3r/ground_plane / car, static | 133 | 38% | 5% | 11% | 23% | 38% | 1.84 | -1.03 | 0.26 |
| mast3r/ground_plane / car, moving | 42 | 57% | 7% | 14% | 45% | 57% | 1.43 | -0.27 | 0.26 |
| mast3r/ground_plane / pedestrian, static | 30 | 67% | 10% | 27% | 53% | 67% | 1.43 | -0.66 | 0.06 |
| mast3r/ground_plane / pedestrian, moving | 88 | 43% | 5% | 15% | 28% | 43% | 1.88 | +0.28 | 0.15 |
| cut3r/ground_plane / car, static | 133 | 26% | 0% | 2% | 11% | 26% | 2.33 | -1.66 | 0.40 |
| cut3r/ground_plane / car, moving | 42 | 60% | 2% | 7% | 31% | 60% | 1.97 | -1.55 | 0.26 |
| cut3r/ground_plane / pedestrian, static | 30 | 70% | 13% | 30% | 47% | 70% | 1.61 | -1.16 | 0.20 |
| cut3r/ground_plane / pedestrian, moving | 88 | 62% | 25% | 41% | 52% | 62% | 0.77 | -0.18 | 0.10 |
| monst3r/ground_plane / car, static | 133 | 38% | 5% | 10% | 23% | 38% | 1.54 | -1.33 | 0.32 |
| monst3r/ground_plane / car, moving | 42 | 74% | 10% | 17% | 40% | 74% | 1.88 | -1.79 | 0.26 |
| monst3r/ground_plane / pedestrian, static | 30 | 53% | 13% | 27% | 47% | 53% | 1.56 | +0.58 | 0.35 |
| monst3r/ground_plane / pedestrian, moving | 88 | 66% | 18% | 32% | 45% | 66% | 1.03 | +0.25 | 0.11 |
| vggt/mono_depth / car, static | 133 | 23% | 0% | 2% | 11% | 23% | 2.40 | -0.41 | 1.54 |
| vggt/mono_depth / car, moving | 42 | 17% | 0% | 2% | 5% | 17% | 2.44 | +2.43 | 0.40 |
| vggt/mono_depth / pedestrian, static | 30 | 13% | 0% | 0% | 3% | 13% | 2.91 | +0.92 | 2.50 |
| vggt/mono_depth / pedestrian, moving | 88 | 35% | 3% | 7% | 14% | 35% | 3.10 | +1.79 | 0.53 |
| mast3r/mono_depth / car, static | 133 | 23% | 0% | 0% | 8% | 23% | 2.75 | -0.11 | 1.39 |
| mast3r/mono_depth / car, moving | 42 | 19% | 0% | 5% | 7% | 19% | 2.29 | +0.41 | 0.25 |
| mast3r/mono_depth / pedestrian, static | 30 | 10% | 0% | 3% | 3% | 10% | 3.37 | +2.25 | 0.92 |
| mast3r/mono_depth / pedestrian, moving | 88 | 24% | 3% | 3% | 11% | 24% | 2.55 | -0.83 | 0.27 |
| cut3r/mono_depth / car, static | 133 | 28% | 0% | 2% | 9% | 28% | 2.37 | +0.35 | 1.03 |
| cut3r/mono_depth / car, moving | 42 | 45% | 5% | 10% | 19% | 45% | 2.11 | +2.07 | 0.31 |
| cut3r/mono_depth / pedestrian, static | 30 | 13% | 0% | 3% | 3% | 13% | 3.09 | +0.22 | 2.51 |
| cut3r/mono_depth / pedestrian, moving | 88 | 33% | 2% | 5% | 12% | 33% | 2.67 | +1.68 | 0.56 |
| monst3r/mono_depth / car, static | 133 | 23% | 0% | 0% | 5% | 23% | 2.93 | +0.25 | 1.92 |
| monst3r/mono_depth / car, moving | 42 | 36% | 0% | 0% | 19% | 36% | 1.94 | +1.94 | 0.34 |
| monst3r/mono_depth / pedestrian, static | 30 | 10% | 0% | 0% | 3% | 10% | 2.75 | +1.25 | 2.45 |
| monst3r/mono_depth / pedestrian, moving | 88 | 33% | 2% | 8% | 15% | 33% | 2.46 | +1.55 | 0.28 |
| mast3r/native / car, static | 133 | 7% | 0% | 1% | 1% | 7% | 2.61 | -1.85 | 1.83 |
| mast3r/native / car, moving | 42 | 24% | 2% | 2% | 10% | 24% | 2.42 | -0.61 | 0.55 |
| mast3r/native / pedestrian, static | 30 | 33% | 0% | 3% | 7% | 33% | 3.21 | -2.43 | 1.87 |
| mast3r/native / pedestrian, moving | 88 | 33% | 3% | 8% | 17% | 33% | 1.97 | -1.47 | 0.15 |
| cut3r/native / car, static | 133 | 15% | 0% | 0% | 7% | 15% | 2.21 | -1.98 | 0.36 |
| cut3r/native / car, moving | 42 | 43% | 2% | 10% | 17% | 43% | 2.48 | -1.16 | 0.30 |
| cut3r/native / pedestrian, static | 30 | 53% | 3% | 10% | 37% | 53% | 1.86 | -1.66 | 0.06 |
| cut3r/native / pedestrian, moving | 88 | 48% | 1% | 11% | 20% | 48% | 2.15 | -0.15 | 0.42 |
| dav2_metric/lidar / car, static | 133 | 44% | 7% | 23% | 34% | 44% | 1.00 | -0.44 | 0.31 |
| dav2_metric/lidar / car, moving | 42 | 81% | 7% | 26% | 60% | 81% | 1.19 | -0.85 | 0.23 |
| dav2_metric/lidar / pedestrian, static | 30 | 57% | 0% | 7% | 17% | 57% | 2.36 | +1.72 | 0.57 |
| dav2_metric/lidar / pedestrian, moving | 88 | 67% | 5% | 18% | 39% | 67% | 2.10 | +1.18 | 0.15 |
| dav2_metric/mono_depth_focal / car, static | 133 | 41% | 6% | 18% | 31% | 41% | 1.18 | -0.52 | 0.31 |
| dav2_metric/mono_depth_focal / car, moving | 42 | 79% | 10% | 36% | 57% | 79% | 1.29 | -0.70 | 0.21 |
| dav2_metric/mono_depth_focal / pedestrian, static | 30 | 47% | 0% | 7% | 10% | 47% | 2.77 | +2.40 | 0.32 |
| dav2_metric/mono_depth_focal / pedestrian, moving | 88 | 56% | 2% | 11% | 33% | 56% | 1.95 | +0.89 | 0.15 |
| dav2_metric/native / car, static | 133 | 23% | 0% | 2% | 6% | 23% | 2.69 | +1.43 | 1.30 |
| dav2_metric/native / car, moving | 42 | 38% | 0% | 2% | 7% | 38% | 3.19 | +2.60 | 0.38 |
| dav2_metric/native / pedestrian, static | 30 | 7% | 0% | 3% | 3% | 7% | 1.74 | +0.91 | 1.12 |
| dav2_metric/native / pedestrian, moving | 88 | 19% | 1% | 2% | 9% | 19% | 2.43 | +1.11 | 0.84 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 35 | 91% | 77% | 83% | 91% | 91% | 0.28 | +0.21 | 0.08 |
| lidar_oracle/native / 0.5–5 m/s | 130 | 62% | 29% | 47% | 58% | 62% | 0.53 | +0.01 | 0.22 |
| lidar_oracle/native / 5 m/s and more | 128 | 54% | 23% | 38% | 53% | 54% | 0.64 | -0.11 | 0.14 |
| vggt/lidar / under 0.5 m/s | 35 | 63% | 20% | 43% | 63% | 63% | 0.60 | +0.43 | 0.19 |
| vggt/lidar / 0.5–5 m/s | 130 | 58% | 19% | 32% | 45% | 58% | 0.90 | -0.21 | 0.19 |
| vggt/lidar / 5 m/s and more | 128 | 47% | 10% | 21% | 34% | 47% | 1.16 | -0.46 | 0.15 |
| mast3r/lidar / under 0.5 m/s | 35 | 29% | 3% | 3% | 14% | 29% | 2.00 | +1.80 | 0.43 |
| mast3r/lidar / 0.5–5 m/s | 130 | 54% | 12% | 22% | 42% | 54% | 1.20 | -0.22 | 0.27 |
| mast3r/lidar / 5 m/s and more | 128 | 50% | 13% | 22% | 36% | 50% | 1.36 | -0.38 | 0.11 |
| cut3r/lidar / under 0.5 m/s | 35 | 89% | 40% | 60% | 71% | 89% | 0.54 | +0.47 | 0.14 |
| cut3r/lidar / 0.5–5 m/s | 130 | 56% | 8% | 26% | 45% | 56% | 1.24 | -0.18 | 0.25 |
| cut3r/lidar / 5 m/s and more | 128 | 41% | 7% | 14% | 25% | 41% | 1.78 | -0.27 | 0.18 |
| monst3r/lidar / under 0.5 m/s | 35 | 80% | 23% | 37% | 63% | 80% | 1.17 | +0.88 | 0.20 |
| monst3r/lidar / 0.5–5 m/s | 130 | 58% | 12% | 23% | 47% | 58% | 1.25 | -0.12 | 0.29 |
| monst3r/lidar / 5 m/s and more | 128 | 52% | 8% | 20% | 33% | 52% | 1.61 | -0.33 | 0.14 |
| vggt/ego_or_ground / under 0.5 m/s | 35 | 60% | 31% | 43% | 54% | 60% | 0.42 | -0.36 | 0.10 |
| vggt/ego_or_ground / 0.5–5 m/s | 130 | 52% | 9% | 20% | 39% | 52% | 1.36 | -0.39 | 0.19 |
| vggt/ego_or_ground / 5 m/s and more | 128 | 43% | 5% | 14% | 27% | 43% | 1.37 | -1.09 | 0.17 |
| mast3r/ego_or_ground / under 0.5 m/s | 35 | 29% | 3% | 6% | 17% | 29% | 1.96 | +1.76 | 0.42 |
| mast3r/ego_or_ground / 0.5–5 m/s | 130 | 53% | 10% | 25% | 43% | 53% | 1.11 | +0.15 | 0.29 |
| mast3r/ego_or_ground / 5 m/s and more | 128 | 52% | 9% | 25% | 34% | 52% | 1.21 | -0.83 | 0.10 |
| cut3r/ego_or_ground / under 0.5 m/s | 35 | 86% | 54% | 71% | 77% | 86% | 0.39 | +0.02 | 0.08 |
| cut3r/ego_or_ground / 0.5–5 m/s | 130 | 57% | 11% | 25% | 42% | 57% | 1.39 | -0.54 | 0.31 |
| cut3r/ego_or_ground / 5 m/s and more | 128 | 38% | 5% | 10% | 24% | 38% | 1.79 | -1.04 | 0.16 |
| monst3r/ego_or_ground / under 0.5 m/s | 35 | 83% | 40% | 60% | 71% | 83% | 0.60 | +0.32 | 0.19 |
| monst3r/ego_or_ground / 0.5–5 m/s | 130 | 54% | 8% | 15% | 33% | 54% | 1.65 | -0.82 | 0.35 |
| monst3r/ego_or_ground / 5 m/s and more | 128 | 52% | 6% | 18% | 30% | 52% | 1.47 | -0.81 | 0.15 |
| vggt/mono_depth_focal / under 0.5 m/s | 35 | 66% | 9% | 20% | 46% | 66% | 1.50 | +1.16 | 0.49 |
| vggt/mono_depth_focal / 0.5–5 m/s | 130 | 52% | 5% | 18% | 37% | 52% | 1.41 | +0.13 | 0.31 |
| vggt/mono_depth_focal / 5 m/s and more | 128 | 44% | 12% | 20% | 28% | 44% | 1.17 | -0.32 | 0.14 |
| mast3r/mono_depth_focal / under 0.5 m/s | 35 | 23% | 3% | 6% | 9% | 23% | 2.56 | +2.40 | 0.42 |
| mast3r/mono_depth_focal / 0.5–5 m/s | 130 | 45% | 8% | 19% | 31% | 45% | 1.15 | +0.37 | 0.32 |
| mast3r/mono_depth_focal / 5 m/s and more | 128 | 48% | 12% | 22% | 33% | 48% | 1.28 | -0.66 | 0.11 |
| cut3r/mono_depth_focal / under 0.5 m/s | 35 | 86% | 14% | 46% | 69% | 86% | 1.09 | +0.94 | 0.22 |
| cut3r/mono_depth_focal / 0.5–5 m/s | 130 | 52% | 7% | 19% | 33% | 52% | 1.53 | +0.13 | 0.29 |
| cut3r/mono_depth_focal / 5 m/s and more | 128 | 38% | 7% | 10% | 25% | 38% | 1.46 | -0.40 | 0.16 |
| monst3r/mono_depth_focal / under 0.5 m/s | 35 | 86% | 3% | 29% | 57% | 86% | 1.64 | +1.29 | 0.28 |
| monst3r/mono_depth_focal / 0.5–5 m/s | 130 | 54% | 8% | 22% | 35% | 54% | 1.43 | -0.17 | 0.31 |
| monst3r/mono_depth_focal / 5 m/s and more | 128 | 48% | 9% | 18% | 34% | 48% | 1.39 | -0.35 | 0.13 |
| vggt/ground_plane / under 0.5 m/s | 35 | 60% | 31% | 43% | 54% | 60% | 0.42 | -0.36 | 0.10 |
| vggt/ground_plane / 0.5–5 m/s | 130 | 51% | 6% | 12% | 35% | 51% | 1.69 | -1.30 | 0.27 |
| vggt/ground_plane / 5 m/s and more | 128 | 34% | 3% | 9% | 18% | 34% | 1.94 | -1.32 | 0.14 |
| mast3r/ground_plane / under 0.5 m/s | 35 | 29% | 3% | 6% | 17% | 29% | 1.96 | +1.76 | 0.42 |
| mast3r/ground_plane / 0.5–5 m/s | 130 | 54% | 9% | 21% | 38% | 54% | 1.40 | -0.29 | 0.26 |
| mast3r/ground_plane / 5 m/s and more | 128 | 41% | 2% | 10% | 27% | 41% | 1.72 | -1.32 | 0.10 |
| cut3r/ground_plane / under 0.5 m/s | 35 | 86% | 54% | 71% | 77% | 86% | 0.39 | +0.02 | 0.08 |
| cut3r/ground_plane / 0.5–5 m/s | 130 | 49% | 5% | 12% | 32% | 49% | 1.72 | -1.55 | 0.30 |
| cut3r/ground_plane / 5 m/s and more | 128 | 32% | 1% | 8% | 15% | 32% | 2.21 | -1.30 | 0.20 |
| monst3r/ground_plane / under 0.5 m/s | 35 | 83% | 40% | 60% | 71% | 83% | 0.60 | +0.32 | 0.19 |
| monst3r/ground_plane / 0.5–5 m/s | 130 | 51% | 8% | 15% | 37% | 51% | 1.44 | -0.51 | 0.30 |
| monst3r/ground_plane / 5 m/s and more | 128 | 48% | 5% | 12% | 23% | 48% | 2.09 | -1.59 | 0.15 |
| vggt/mono_depth / under 0.5 m/s | 35 | 23% | 0% | 0% | 0% | 23% | 3.20 | +3.03 | 0.84 |
| vggt/mono_depth / 0.5–5 m/s | 130 | 29% | 1% | 5% | 12% | 29% | 2.42 | +0.92 | 0.58 |
| vggt/mono_depth / 5 m/s and more | 128 | 21% | 2% | 3% | 10% | 21% | 2.64 | -0.69 | 1.54 |
| mast3r/mono_depth / under 0.5 m/s | 35 | 3% | 0% | 0% | 0% | 3% | 3.24 | +3.24 | 0.18 |
| mast3r/mono_depth / 0.5–5 m/s | 130 | 30% | 2% | 4% | 10% | 30% | 2.58 | -0.79 | 0.46 |
| mast3r/mono_depth / 5 m/s and more | 128 | 18% | 1% | 1% | 9% | 18% | 2.49 | +0.47 | 1.35 |
| cut3r/mono_depth / under 0.5 m/s | 35 | 34% | 0% | 0% | 3% | 34% | 2.92 | +2.36 | 0.93 |
| cut3r/mono_depth / 0.5–5 m/s | 130 | 34% | 2% | 7% | 15% | 34% | 2.42 | +0.56 | 0.53 |
| cut3r/mono_depth / 5 m/s and more | 128 | 26% | 1% | 2% | 9% | 26% | 2.30 | +0.43 | 0.55 |
| monst3r/mono_depth / under 0.5 m/s | 35 | 17% | 0% | 0% | 3% | 17% | 2.92 | +2.53 | 1.02 |
| monst3r/mono_depth / 0.5–5 m/s | 130 | 35% | 2% | 3% | 14% | 35% | 2.46 | +1.48 | 0.56 |
| monst3r/mono_depth / 5 m/s and more | 128 | 21% | 0% | 2% | 7% | 21% | 2.76 | +1.09 | 1.19 |
| mast3r/native / under 0.5 m/s | 35 | 63% | 9% | 20% | 34% | 63% | 1.91 | -1.44 | 0.19 |
| mast3r/native / 0.5–5 m/s | 130 | 18% | 1% | 2% | 5% | 18% | 2.81 | -2.13 | 0.60 |
| mast3r/native / 5 m/s and more | 128 | 10% | 0% | 1% | 3% | 10% | 2.61 | -1.57 | 1.83 |
| cut3r/native / under 0.5 m/s | 35 | 71% | 3% | 26% | 37% | 71% | 1.73 | +0.42 | 0.48 |
| cut3r/native / 0.5–5 m/s | 130 | 32% | 1% | 4% | 16% | 32% | 2.17 | -1.78 | 0.33 |
| cut3r/native / 5 m/s and more | 128 | 23% | 1% | 2% | 9% | 23% | 2.48 | -0.48 | 0.20 |
| dav2_metric/lidar / under 0.5 m/s | 35 | 77% | 0% | 11% | 34% | 77% | 2.26 | +2.18 | 0.19 |
| dav2_metric/lidar / 0.5–5 m/s | 130 | 62% | 5% | 26% | 42% | 62% | 1.45 | -0.18 | 0.31 |
| dav2_metric/lidar / 5 m/s and more | 128 | 48% | 7% | 16% | 33% | 48% | 1.65 | -0.55 | 0.21 |
| dav2_metric/mono_depth_focal / under 0.5 m/s | 35 | 63% | 0% | 6% | 26% | 63% | 2.51 | +2.20 | 0.24 |
| dav2_metric/mono_depth_focal / 0.5–5 m/s | 130 | 51% | 8% | 22% | 37% | 51% | 1.29 | -0.37 | 0.32 |
| dav2_metric/mono_depth_focal / 5 m/s and more | 128 | 49% | 3% | 16% | 31% | 49% | 1.68 | -0.70 | 0.15 |
| dav2_metric/native / under 0.5 m/s | 35 | 3% | 0% | 0% | 0% | 3% | 3.78 | -3.62 | 1.09 |
| dav2_metric/native / 0.5–5 m/s | 130 | 31% | 0% | 3% | 8% | 31% | 2.75 | +2.02 | 0.56 |
| dav2_metric/native / 5 m/s and more | 128 | 20% | 1% | 2% | 8% | 20% | 2.43 | +1.11 | 1.06 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 47% | 13% | 38% | 47% | 47% | 0.73 | -0.45 | 0.52 |
| lidar_oracle/native / up to 2% | 34 | 53% | 18% | 41% | 53% | 53% | 0.68 | -0.62 | 0.16 |
| lidar_oracle/native / over 2% | 206 | 67% | 40% | 51% | 65% | 67% | 0.38 | +0.20 | 0.13 |
| vggt/lidar / none | 53 | 45% | 13% | 32% | 38% | 45% | 0.69 | -0.40 | 0.26 |
| vggt/lidar / up to 2% | 34 | 53% | 24% | 29% | 38% | 53% | 0.68 | +0.01 | 0.14 |
| vggt/lidar / over 2% | 206 | 56% | 15% | 28% | 44% | 56% | 1.08 | +0.07 | 0.17 |
| mast3r/lidar / none | 53 | 53% | 17% | 26% | 42% | 53% | 0.99 | -0.25 | 0.28 |
| mast3r/lidar / up to 2% | 34 | 47% | 12% | 24% | 35% | 47% | 0.97 | -0.08 | 0.13 |
| mast3r/lidar / over 2% | 206 | 49% | 10% | 17% | 34% | 49% | 1.37 | -0.27 | 0.20 |
| cut3r/lidar / none | 53 | 38% | 8% | 23% | 34% | 38% | 0.82 | -0.20 | 0.32 |
| cut3r/lidar / up to 2% | 34 | 44% | 9% | 12% | 35% | 44% | 1.34 | -1.01 | 0.14 |
| cut3r/lidar / over 2% | 206 | 59% | 13% | 28% | 42% | 59% | 1.24 | +0.27 | 0.18 |
| monst3r/lidar / none | 53 | 45% | 11% | 26% | 36% | 45% | 0.83 | -0.31 | 0.24 |
| monst3r/lidar / up to 2% | 34 | 44% | 6% | 24% | 41% | 44% | 0.99 | -0.69 | 0.14 |
| monst3r/lidar / over 2% | 206 | 64% | 12% | 23% | 45% | 64% | 1.46 | +0.16 | 0.20 |
| vggt/ego_or_ground / none | 53 | 43% | 8% | 21% | 34% | 43% | 1.20 | -1.05 | 0.25 |
| vggt/ego_or_ground / up to 2% | 34 | 50% | 9% | 18% | 29% | 50% | 1.55 | +0.36 | 0.15 |
| vggt/ego_or_ground / over 2% | 206 | 50% | 11% | 20% | 37% | 50% | 1.26 | -0.59 | 0.15 |
| mast3r/ego_or_ground / none | 53 | 53% | 11% | 32% | 40% | 53% | 0.81 | -0.09 | 0.27 |
| mast3r/ego_or_ground / up to 2% | 34 | 47% | 12% | 26% | 35% | 47% | 0.76 | +0.17 | 0.14 |
| mast3r/ego_or_ground / over 2% | 206 | 49% | 7% | 19% | 35% | 49% | 1.42 | -0.24 | 0.21 |
| cut3r/ego_or_ground / none | 53 | 34% | 6% | 21% | 30% | 34% | 0.76 | -0.45 | 0.37 |
| cut3r/ego_or_ground / up to 2% | 34 | 44% | 9% | 18% | 26% | 44% | 1.56 | -0.75 | 0.15 |
| cut3r/ego_or_ground / over 2% | 206 | 58% | 16% | 26% | 42% | 58% | 1.35 | -0.35 | 0.18 |
| monst3r/ego_or_ground / none | 53 | 43% | 9% | 19% | 32% | 43% | 1.31 | -0.92 | 0.25 |
| monst3r/ego_or_ground / up to 2% | 34 | 47% | 3% | 18% | 29% | 47% | 1.21 | -0.41 | 0.12 |
| monst3r/ego_or_ground / over 2% | 206 | 61% | 13% | 23% | 39% | 61% | 1.53 | -0.17 | 0.23 |
| vggt/mono_depth_focal / none | 53 | 51% | 9% | 25% | 40% | 51% | 1.22 | -0.14 | 0.24 |
| vggt/mono_depth_focal / up to 2% | 34 | 50% | 9% | 15% | 32% | 50% | 1.60 | -0.13 | 0.18 |
| vggt/mono_depth_focal / over 2% | 206 | 50% | 8% | 19% | 33% | 50% | 1.46 | +0.05 | 0.28 |
| mast3r/mono_depth_focal / none | 53 | 53% | 19% | 30% | 36% | 53% | 0.67 | -0.08 | 0.29 |
| mast3r/mono_depth_focal / up to 2% | 34 | 44% | 3% | 15% | 29% | 44% | 1.29 | -0.30 | 0.10 |
| mast3r/mono_depth_focal / over 2% | 206 | 42% | 8% | 17% | 27% | 42% | 1.33 | +0.16 | 0.27 |
| cut3r/mono_depth_focal / none | 53 | 43% | 4% | 19% | 28% | 43% | 1.36 | +0.50 | 0.31 |
| cut3r/mono_depth_focal / up to 2% | 34 | 44% | 9% | 15% | 26% | 44% | 1.46 | -0.47 | 0.15 |
| cut3r/mono_depth_focal / over 2% | 206 | 52% | 9% | 19% | 36% | 52% | 1.42 | -0.07 | 0.24 |
| monst3r/mono_depth_focal / none | 53 | 43% | 15% | 30% | 40% | 43% | 0.64 | -0.10 | 0.24 |
| monst3r/mono_depth_focal / up to 2% | 34 | 47% | 9% | 15% | 32% | 47% | 1.63 | -0.68 | 0.12 |
| monst3r/mono_depth_focal / over 2% | 206 | 60% | 6% | 20% | 38% | 60% | 1.68 | +0.04 | 0.26 |
| vggt/ground_plane / none | 53 | 36% | 0% | 6% | 19% | 36% | 2.37 | -2.36 | 0.24 |
| vggt/ground_plane / up to 2% | 34 | 41% | 15% | 21% | 32% | 41% | 1.03 | -0.69 | 0.15 |
| vggt/ground_plane / over 2% | 206 | 48% | 9% | 16% | 32% | 48% | 1.47 | -1.04 | 0.17 |
| mast3r/ground_plane / none | 53 | 42% | 8% | 13% | 26% | 42% | 1.53 | -1.11 | 0.26 |
| mast3r/ground_plane / up to 2% | 34 | 47% | 3% | 18% | 32% | 47% | 1.50 | -0.28 | 0.12 |
| mast3r/ground_plane / over 2% | 206 | 46% | 5% | 14% | 32% | 46% | 1.67 | -0.41 | 0.22 |
| cut3r/ground_plane / none | 53 | 32% | 0% | 2% | 15% | 32% | 2.37 | -1.68 | 0.42 |
| cut3r/ground_plane / up to 2% | 34 | 24% | 0% | 3% | 6% | 24% | 2.34 | -2.34 | 0.07 |
| cut3r/ground_plane / over 2% | 206 | 53% | 13% | 23% | 38% | 53% | 1.41 | -0.73 | 0.19 |
| monst3r/ground_plane / none | 53 | 43% | 6% | 9% | 28% | 43% | 1.47 | -1.36 | 0.21 |
| monst3r/ground_plane / up to 2% | 34 | 50% | 9% | 15% | 26% | 50% | 1.80 | -0.52 | 0.13 |
| monst3r/ground_plane / over 2% | 206 | 56% | 12% | 22% | 38% | 56% | 1.52 | -0.24 | 0.21 |
| vggt/mono_depth / none | 53 | 17% | 0% | 0% | 4% | 17% | 2.64 | -0.96 | 1.59 |
| vggt/mono_depth / up to 2% | 34 | 21% | 0% | 0% | 9% | 21% | 2.64 | -1.30 | 2.32 |
| vggt/mono_depth / over 2% | 206 | 28% | 1% | 5% | 12% | 28% | 2.60 | +1.11 | 0.69 |
| mast3r/mono_depth / none | 53 | 23% | 0% | 0% | 2% | 23% | 3.17 | +0.15 | 2.12 |
| mast3r/mono_depth / up to 2% | 34 | 18% | 0% | 0% | 6% | 18% | 2.55 | -1.12 | 1.82 |
| mast3r/mono_depth / over 2% | 206 | 22% | 1% | 3% | 10% | 22% | 2.49 | -0.10 | 0.46 |
| cut3r/mono_depth / none | 53 | 25% | 0% | 2% | 6% | 25% | 2.30 | +0.43 | 0.45 |
| cut3r/mono_depth / up to 2% | 34 | 24% | 0% | 0% | 6% | 24% | 2.66 | -0.63 | 1.01 |
| cut3r/mono_depth / over 2% | 206 | 33% | 2% | 5% | 13% | 33% | 2.45 | +1.56 | 0.56 |
| monst3r/mono_depth / none | 53 | 23% | 0% | 0% | 2% | 23% | 3.05 | +0.02 | 2.22 |
| monst3r/mono_depth / up to 2% | 34 | 21% | 0% | 0% | 0% | 21% | 2.93 | +1.30 | 1.92 |
| monst3r/mono_depth / over 2% | 206 | 29% | 1% | 3% | 13% | 29% | 2.36 | +1.61 | 0.47 |
| mast3r/native / none | 53 | 8% | 0% | 2% | 2% | 8% | 3.34 | -0.64 | 2.46 |
| mast3r/native / up to 2% | 34 | 21% | 0% | 3% | 9% | 21% | 2.36 | -1.73 | 0.08 |
| mast3r/native / over 2% | 206 | 23% | 2% | 4% | 9% | 23% | 2.61 | -1.50 | 0.53 |
| cut3r/native / none | 53 | 17% | 0% | 0% | 6% | 17% | 2.27 | -2.14 | 0.38 |
| cut3r/native / up to 2% | 34 | 21% | 0% | 3% | 9% | 21% | 2.67 | -2.67 | 0.07 |
| cut3r/native / over 2% | 206 | 39% | 1% | 8% | 19% | 39% | 2.14 | -0.83 | 0.33 |
| dav2_metric/lidar / none | 53 | 51% | 11% | 38% | 47% | 51% | 0.69 | -0.31 | 0.30 |
| dav2_metric/lidar / up to 2% | 34 | 47% | 9% | 12% | 29% | 47% | 1.64 | -1.11 | 0.12 |
| dav2_metric/lidar / over 2% | 206 | 61% | 3% | 17% | 36% | 61% | 1.89 | +0.31 | 0.29 |
| dav2_metric/mono_depth_focal / none | 53 | 49% | 11% | 30% | 43% | 49% | 0.82 | -0.01 | 0.26 |
| dav2_metric/mono_depth_focal / up to 2% | 34 | 44% | 0% | 12% | 21% | 44% | 2.11 | -0.88 | 0.12 |
| dav2_metric/mono_depth_focal / over 2% | 206 | 53% | 4% | 15% | 33% | 53% | 1.78 | -0.46 | 0.27 |
| dav2_metric/native / none | 53 | 17% | 0% | 0% | 2% | 17% | 2.69 | +1.43 | 1.96 |
| dav2_metric/native / up to 2% | 34 | 21% | 0% | 0% | 6% | 21% | 2.75 | +0.82 | 1.30 |
| dav2_metric/native / over 2% | 206 | 24% | 0% | 3% | 8% | 24% | 2.79 | +1.88 | 0.51 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 234 | 63% | 33% | 50% | 62% | 63% | 0.41 | +0.13 | 0.16 |
| lidar_oracle/native / night | 59 | 58% | 29% | 39% | 54% | 58% | 0.49 | +0.26 | 0.15 |
| vggt/lidar / day | 234 | 53% | 16% | 30% | 42% | 53% | 0.76 | -0.13 | 0.19 |
| vggt/lidar / night | 59 | 59% | 12% | 24% | 41% | 59% | 1.42 | -0.20 | 0.12 |
| mast3r/lidar / day | 234 | 51% | 12% | 22% | 37% | 51% | 1.22 | -0.16 | 0.22 |
| mast3r/lidar / night | 59 | 42% | 7% | 10% | 32% | 42% | 1.34 | -0.61 | 0.17 |
| cut3r/lidar / day | 234 | 53% | 12% | 26% | 40% | 53% | 1.18 | +0.04 | 0.21 |
| cut3r/lidar / night | 59 | 54% | 7% | 19% | 37% | 54% | 1.68 | -0.13 | 0.12 |
| monst3r/lidar / day | 234 | 58% | 11% | 25% | 43% | 58% | 1.30 | +0.06 | 0.23 |
| monst3r/lidar / night | 59 | 59% | 12% | 19% | 41% | 59% | 1.32 | -0.15 | 0.12 |
| vggt/ego_or_ground / day | 234 | 50% | 12% | 22% | 38% | 50% | 1.22 | -0.60 | 0.17 |
| vggt/ego_or_ground / night | 59 | 47% | 2% | 14% | 29% | 47% | 1.77 | -0.77 | 0.15 |
| mast3r/ego_or_ground / day | 234 | 50% | 9% | 24% | 37% | 50% | 1.11 | -0.09 | 0.22 |
| mast3r/ego_or_ground / night | 59 | 49% | 8% | 19% | 34% | 49% | 1.38 | -0.58 | 0.13 |
| cut3r/ego_or_ground / day | 234 | 51% | 15% | 26% | 38% | 51% | 1.00 | -0.29 | 0.19 |
| cut3r/ego_or_ground / night | 59 | 56% | 5% | 14% | 37% | 56% | 1.79 | -1.31 | 0.20 |
| monst3r/ego_or_ground / day | 234 | 57% | 12% | 24% | 40% | 57% | 1.32 | -0.37 | 0.24 |
| monst3r/ego_or_ground / night | 59 | 53% | 7% | 14% | 22% | 53% | 2.18 | -0.06 | 0.18 |
| vggt/mono_depth_focal / day | 234 | 51% | 9% | 21% | 35% | 51% | 1.33 | -0.02 | 0.25 |
| vggt/mono_depth_focal / night | 59 | 46% | 7% | 12% | 29% | 46% | 1.81 | -0.27 | 0.26 |
| mast3r/mono_depth_focal / day | 234 | 47% | 11% | 22% | 32% | 47% | 1.19 | -0.05 | 0.22 |
| mast3r/mono_depth_focal / night | 59 | 31% | 2% | 7% | 17% | 31% | 2.10 | +0.11 | 0.65 |
| cut3r/mono_depth_focal / day | 234 | 51% | 9% | 21% | 35% | 51% | 1.34 | +0.12 | 0.23 |
| cut3r/mono_depth_focal / night | 59 | 44% | 3% | 8% | 31% | 44% | 1.50 | -0.60 | 0.23 |
| monst3r/mono_depth_focal / day | 234 | 56% | 8% | 22% | 38% | 56% | 1.46 | -0.04 | 0.26 |
| monst3r/mono_depth_focal / night | 59 | 51% | 7% | 19% | 34% | 51% | 1.33 | -0.36 | 0.17 |
| vggt/ground_plane / day | 234 | 41% | 9% | 15% | 28% | 41% | 1.45 | -1.21 | 0.19 |
| vggt/ground_plane / night | 59 | 58% | 3% | 12% | 36% | 58% | 1.84 | -1.09 | 0.13 |
| mast3r/ground_plane / day | 234 | 46% | 6% | 15% | 31% | 46% | 1.67 | -0.65 | 0.21 |
| mast3r/ground_plane / night | 59 | 42% | 5% | 12% | 31% | 42% | 1.58 | +0.39 | 0.21 |
| cut3r/ground_plane / day | 234 | 46% | 10% | 18% | 29% | 46% | 1.64 | -1.07 | 0.15 |
| cut3r/ground_plane / night | 59 | 46% | 7% | 15% | 32% | 46% | 1.56 | -0.59 | 0.29 |
| monst3r/ground_plane / day | 234 | 54% | 12% | 21% | 36% | 54% | 1.48 | -0.45 | 0.21 |
| monst3r/ground_plane / night | 59 | 49% | 7% | 12% | 31% | 49% | 1.62 | -0.57 | 0.17 |
| vggt/mono_depth / day | 234 | 21% | 1% | 2% | 6% | 21% | 2.83 | +0.25 | 1.29 |
| vggt/mono_depth / night | 59 | 39% | 2% | 8% | 24% | 39% | 1.79 | +1.10 | 0.53 |
| mast3r/mono_depth / day | 234 | 18% | 0% | 1% | 6% | 18% | 2.66 | +0.52 | 1.24 |
| mast3r/mono_depth / night | 59 | 36% | 3% | 7% | 19% | 36% | 2.55 | -1.69 | 0.26 |
| cut3r/mono_depth / day | 234 | 28% | 0% | 2% | 9% | 28% | 2.43 | +1.80 | 0.57 |
| cut3r/mono_depth / night | 59 | 41% | 5% | 12% | 20% | 41% | 2.33 | +0.05 | 0.32 |
| monst3r/mono_depth / day | 234 | 22% | 0% | 1% | 6% | 22% | 2.79 | +1.65 | 1.05 |
| monst3r/mono_depth / night | 59 | 44% | 3% | 7% | 22% | 44% | 2.29 | +1.26 | 0.46 |
| mast3r/native / day | 234 | 24% | 2% | 4% | 9% | 24% | 2.48 | -1.57 | 0.53 |
| mast3r/native / night | 59 | 5% | 0% | 0% | 0% | 5% | 2.81 | -2.48 | 1.33 |
| cut3r/native / day | 234 | 36% | 1% | 7% | 18% | 36% | 2.09 | -1.13 | 0.28 |
| cut3r/native / night | 59 | 20% | 0% | 2% | 5% | 20% | 3.33 | -2.67 | 0.60 |
| dav2_metric/lidar / day | 234 | 57% | 6% | 21% | 36% | 57% | 1.53 | -0.19 | 0.27 |
| dav2_metric/lidar / night | 59 | 61% | 2% | 19% | 41% | 61% | 1.64 | +0.52 | 0.20 |
| dav2_metric/mono_depth_focal / day | 234 | 52% | 5% | 18% | 32% | 52% | 1.66 | -0.19 | 0.21 |
| dav2_metric/mono_depth_focal / night | 59 | 51% | 3% | 15% | 37% | 51% | 1.57 | -0.64 | 0.24 |
| dav2_metric/native / day | 234 | 20% | 0% | 2% | 6% | 20% | 2.71 | +1.34 | 0.70 |
| dav2_metric/native / night | 59 | 34% | 0% | 3% | 12% | 34% | 2.83 | +1.94 | 0.71 |

