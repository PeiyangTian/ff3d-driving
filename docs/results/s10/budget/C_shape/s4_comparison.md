> Historical experiment record. Current front-camera end-to-end detector references use `nms_front` in [Q_front_reference.md](/docs/results/s10/budget/Q_front_reference.md); native/raw detector rows here are not the current headline comparison.

# E6 against PGD and FCOS3D on identical full-val GT objects

2,887 clips, 150 scenes; 5,767 cars and 2,143 pedestrians. Intervals use 1,000 paired scene draws, seed 0, including empty scene clusters. The primary comparison calls S4's frozen shared scorer in detection mode: score-ordered greedy matching is repeated independently at 0.5/1/2/4 m, predicted ranges are filtered, and error medians condition on matches at 4 m. Every eligible GT object remains in recall denominators. The fixed-identity oracle diagnostic is separate, and its unbounded errors must not be compared directly with S4's matched medians. LiDAR-free head rows include CAN ego speed; PGD/FCOS3D use camera/calibration inputs. All fitted choices use training scenes only.

Oracle masks supply privileged detection/segmentation; these rows are not end to end detector results. Oracle scores are tied at 1 and preserve deterministic annotation order.

| method/key | tier | matching | class | N GT | R@0.5 | R@1 | R@2 | R@4 | median BEV m | radial m |
|---|---|---|---|---|---|---|---|---|---|---|
| pgd | lidar_free | S4 detection | car | 5767 | 58.8 [55.8, 61.3]% | 76.5 [73.8, 78.8]% | 89.0 [87.1, 90.8]% | 95.6 [94.4, 96.6]% | 0.669 [0.619, 0.735] | +0.009 [-0.057, +0.063] |
| pgd | lidar_free | S4 detection | pedestrian | 2143 | 55.0 [50.7, 59.0]% | 71.2 [67.0, 74.9]% | 84.9 [81.6, 87.8]% | 91.7 [89.5, 93.6]% | 1.042 [0.941, 1.118] | -0.059 [-0.162, +0.052] |
| fcos3d | lidar_free | S4 detection | car | 5767 | 59.7 [56.9, 62.3]% | 77.3 [75.0, 79.5]% | 89.9 [88.2, 91.4]% | 96.0 [95.0, 96.9]% | 0.782 [0.730, 0.846] | +0.064 [-0.008, +0.141] |
| fcos3d | lidar_free | S4 detection | pedestrian | 2143 | 57.7 [54.2, 61.0]% | 72.8 [68.7, 76.7]% | 85.1 [81.7, 88.2]% | 92.2 [89.7, 94.1]% | 1.078 [0.991, 1.144] | -0.045 [-0.151, +0.078] |
| vggt_ft_shape/mono_depth.unidepth_v2/center | lidar_free | S4 detection | car | 5767 | 7.6 [6.2, 9.0]% | 21.5 [18.6, 24.3]% | 52.6 [48.8, 55.7]% | 72.5 [69.0, 75.5]% | 1.537 [1.462, 1.602] | -1.282 [-1.387, -1.186] |
| vggt_ft_shape/mono_depth.unidepth_v2/center | lidar_free | S4 detection | pedestrian | 2143 | 25.3 [20.7, 30.6]% | 40.5 [34.9, 46.4]% | 58.0 [52.6, 63.5]% | 73.8 [69.4, 78.0]% | 0.969 [0.833, 1.124] | -0.093 [-0.205, +0.026] |
| vggt_ft_shape/mono_depth.unidepth_v2/center | lidar_free | oracle identity | car | 5767 | 7.4 [5.9, 8.7]% | 20.3 [17.5, 23.2]% | 51.6 [47.7, 54.8]% | 71.3 [67.4, 74.6]% | 1.948 [1.808, 2.104] | -1.719 [-1.867, -1.630] |
| vggt_ft_shape/mono_depth.unidepth_v2/center | lidar_free | oracle identity | pedestrian | 2143 | 23.7 [19.2, 28.7]% | 37.8 [32.4, 43.7]% | 55.7 [49.8, 61.7]% | 73.8 [69.1, 78.2]% | 1.610 [1.293, 2.003] | -0.281 [-0.565, -0.098] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_prior | lidar_free | S4 detection | car | 5767 | 18.2 [16.4, 20.0]% | 41.2 [37.8, 44.2]% | 61.2 [57.6, 64.5]% | 75.8 [72.3, 78.5]% | 0.952 [0.889, 1.025] | -0.441 [-0.526, -0.350] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_prior | lidar_free | S4 detection | pedestrian | 2143 | 21.5 [18.0, 25.3]% | 38.9 [33.5, 44.6]% | 58.5 [53.3, 64.0]% | 74.1 [69.9, 78.1]% | 1.038 [0.869, 1.176] | +0.161 [+0.069, +0.286] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_prior | lidar_free | oracle identity | car | 5767 | 17.6 [15.7, 19.4]% | 40.9 [37.5, 43.9]% | 60.5 [56.9, 63.9]% | 75.2 [71.5, 78.2]% | 1.310 [1.174, 1.498] | -0.741 [-0.889, -0.653] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_prior | lidar_free | oracle identity | pedestrian | 2143 | 20.1 [16.6, 23.7]% | 36.3 [31.1, 41.8]% | 56.5 [50.7, 62.3]% | 74.3 [69.9, 78.6]% | 1.629 [1.333, 1.960] | +0.059 [-0.225, +0.242] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_extent | lidar_free | S4 detection | car | 5767 | 17.3 [15.2, 19.5]% | 38.5 [35.7, 41.3]% | 61.6 [58.2, 64.4]% | 76.9 [73.7, 79.5]% | 1.040 [0.972, 1.120] | +0.515 [+0.442, +0.583] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_extent | lidar_free | S4 detection | pedestrian | 2143 | 22.5 [18.9, 26.2]% | 39.1 [33.8, 44.7]% | 58.5 [53.3, 64.1]% | 74.0 [69.8, 78.2]% | 1.023 [0.859, 1.160] | +0.106 [-0.010, +0.223] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_extent | lidar_free | oracle identity | car | 5767 | 17.2 [15.1, 19.4]% | 38.4 [35.6, 41.3]% | 61.2 [57.9, 64.2]% | 77.0 [73.4, 79.8]% | 1.417 [1.292, 1.545] | +0.290 [+0.134, +0.388] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_extent | lidar_free | oracle identity | pedestrian | 2143 | 21.0 [17.3, 25.0]% | 36.4 [31.2, 41.9]% | 56.4 [50.8, 62.2]% | 74.2 [69.6, 78.6]% | 1.617 [1.327, 1.956] | -0.045 [-0.351, +0.152] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_q | lidar_free | S4 detection | car | 5767 | 17.3 [15.2, 19.5]% | 38.5 [35.7, 41.3]% | 61.6 [58.2, 64.4]% | 76.9 [73.7, 79.5]% | 1.040 [0.972, 1.120] | +0.515 [+0.442, +0.583] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_q | lidar_free | S4 detection | pedestrian | 2143 | 22.5 [18.9, 26.2]% | 39.1 [33.8, 44.7]% | 58.5 [53.3, 64.1]% | 74.0 [69.8, 78.2]% | 1.023 [0.859, 1.160] | +0.106 [-0.010, +0.223] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_q | lidar_free | oracle identity | car | 5767 | 17.2 [15.1, 19.4]% | 38.4 [35.6, 41.3]% | 61.2 [57.9, 64.2]% | 77.0 [73.4, 79.8]% | 1.417 [1.292, 1.545] | +0.290 [+0.134, +0.388] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_q | lidar_free | oracle identity | pedestrian | 2143 | 21.0 [17.3, 25.0]% | 36.4 [31.2, 41.9]% | 56.4 [50.8, 62.2]% | 74.2 [69.6, 78.6]% | 1.617 [1.327, 1.956] | -0.045 [-0.351, +0.152] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_head | lidar_free | S4 detection | car | 5767 | 30.6 [27.9, 33.3]% | 50.1 [47.2, 53.1]% | 69.9 [67.5, 72.1]% | 87.0 [85.5, 88.6]% | 0.827 [0.752, 0.913] | +0.078 [+0.003, +0.151] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_head | lidar_free | S4 detection | pedestrian | 2143 | 31.7 [27.9, 36.0]% | 50.6 [46.0, 55.4]% | 71.4 [67.0, 75.4]% | 88.7 [86.3, 90.9]% | 0.886 [0.780, 0.997] | -0.061 [-0.148, +0.017] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_head | lidar_free | oracle identity | car | 5767 | 30.4 [27.7, 33.2]% | 49.8 [46.9, 52.9]% | 69.3 [66.8, 71.5]% | 87.2 [85.6, 88.8]% | 1.005 [0.904, 1.108] | +0.059 [-0.028, +0.139] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_head | lidar_free | oracle identity | pedestrian | 2143 | 28.9 [25.0, 33.4]% | 48.2 [43.4, 53.1]% | 70.3 [65.8, 74.6]% | 88.9 [86.2, 91.2]% | 1.066 [0.908, 1.231] | -0.101 [-0.241, +0.008] |

## Paired differences versus the trained detectors

Recall differences use all GT observations. Error differences condition on objects with finite 4 m matched errors in both methods; N paired is reported.

| head / detector | class | N GT | ΔR@2 points [95%] | N error pairs | Δmedian BEV m [95%] |
|---|---|---|---|---|---|
| vggt_ft_shape/mono_depth.unidepth_v2/center_head / pgd | car | 5767 | -19.161 [-21.758, -16.738] | 4887 | +0.213 [+0.152, +0.278] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_head / pgd | pedestrian | 2143 | -13.486 [-16.909, -9.600] | 1802 | -0.116 [-0.208, -0.026] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_head / fcos3d | car | 5767 | -19.993 [-22.344, -17.795] | 4894 | +0.106 [+0.058, +0.171] |
| vggt_ft_shape/mono_depth.unidepth_v2/center_head / fcos3d | pedestrian | 2143 | -13.672 [-17.175, -9.867] | 1807 | -0.162 [-0.260, -0.043] |
