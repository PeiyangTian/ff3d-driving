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
| vggt_ft_metric/native/center | lidar_free | S4 detection | car | 5767 | 5.2 [4.3, 6.1]% | 16.9 [14.6, 19.1]% | 48.2 [44.5, 51.4]% | 75.3 [71.5, 78.2]% | 1.726 [1.659, 1.792] | -1.550 [-1.644, -1.458] |
| vggt_ft_metric/native/center | lidar_free | S4 detection | pedestrian | 2143 | 26.6 [22.9, 30.7]% | 42.5 [37.4, 47.6]% | 60.1 [55.1, 65.0]% | 76.2 [72.6, 79.4]% | 0.932 [0.805, 1.076] | -0.284 [-0.383, -0.150] |
| vggt_ft_metric/native/center | lidar_free | oracle identity | car | 5767 | 4.9 [4.0, 5.8]% | 15.9 [13.6, 18.0]% | 47.0 [43.1, 50.4]% | 74.8 [70.8, 78.0]% | 2.087 [1.989, 2.209] | -1.871 [-2.005, -1.754] |
| vggt_ft_metric/native/center | lidar_free | oracle identity | pedestrian | 2143 | 25.1 [21.5, 29.3]% | 40.9 [35.6, 46.2]% | 58.7 [53.2, 64.1]% | 76.6 [72.8, 80.0]% | 1.445 [1.178, 1.756] | -0.440 [-0.610, -0.250] |
| vggt_ft_metric/native/center_prior | lidar_free | S4 detection | car | 5767 | 15.3 [13.3, 17.3]% | 37.8 [34.6, 40.8]% | 64.1 [60.2, 67.4]% | 78.2 [74.7, 80.9]% | 1.063 [1.008, 1.124] | -0.688 [-0.760, -0.590] |
| vggt_ft_metric/native/center_prior | lidar_free | S4 detection | pedestrian | 2143 | 26.3 [21.9, 30.9]% | 43.9 [38.7, 49.2]% | 60.9 [55.9, 65.9]% | 76.6 [73.1, 79.8]% | 0.861 [0.746, 1.047] | -0.023 [-0.132, +0.118] |
| vggt_ft_metric/native/center_prior | lidar_free | oracle identity | car | 5767 | 14.6 [12.6, 16.6]% | 37.2 [34.0, 40.2]% | 63.3 [59.2, 66.7]% | 78.2 [74.2, 81.3]% | 1.334 [1.220, 1.490] | -0.893 [-1.027, -0.778] |
| vggt_ft_metric/native/center_prior | lidar_free | oracle identity | pedestrian | 2143 | 24.5 [20.5, 28.9]% | 42.0 [36.9, 47.3]% | 59.4 [54.0, 64.5]% | 76.9 [73.3, 80.5]% | 1.360 [1.104, 1.748] | -0.100 [-0.270, +0.090] |
| vggt_ft_metric/native/center_extent | lidar_free | S4 detection | car | 5767 | 24.3 [21.8, 26.8]% | 46.1 [43.0, 49.0]% | 66.0 [62.4, 69.1]% | 79.8 [76.3, 82.4]% | 0.856 [0.801, 0.925] | +0.269 [+0.218, +0.348] |
| vggt_ft_metric/native/center_extent | lidar_free | S4 detection | pedestrian | 2143 | 26.2 [22.0, 30.8]% | 43.2 [37.9, 48.7]% | 60.8 [55.7, 65.8]% | 76.4 [73.0, 79.6]% | 0.885 [0.754, 1.060] | -0.061 [-0.172, +0.054] |
| vggt_ft_metric/native/center_extent | lidar_free | oracle identity | car | 5767 | 24.2 [21.6, 26.7]% | 45.8 [42.7, 48.8]% | 65.6 [62.0, 68.8]% | 79.9 [75.9, 82.8]% | 1.140 [1.050, 1.272] | +0.167 [+0.054, +0.245] |
| vggt_ft_metric/native/center_extent | lidar_free | oracle identity | pedestrian | 2143 | 24.6 [20.7, 28.9]% | 41.4 [36.2, 46.7]% | 59.4 [53.9, 64.8]% | 76.7 [73.0, 80.1]% | 1.367 [1.125, 1.751] | -0.165 [-0.341, +0.007] |
| vggt_ft_metric/native/center_q | lidar_free | S4 detection | car | 5767 | 24.3 [21.8, 26.8]% | 46.1 [43.0, 49.0]% | 66.0 [62.4, 69.1]% | 79.8 [76.3, 82.4]% | 0.856 [0.801, 0.925] | +0.269 [+0.218, +0.348] |
| vggt_ft_metric/native/center_q | lidar_free | S4 detection | pedestrian | 2143 | 26.2 [22.0, 30.8]% | 43.2 [37.9, 48.7]% | 60.8 [55.7, 65.8]% | 76.4 [73.0, 79.6]% | 0.885 [0.754, 1.060] | -0.061 [-0.172, +0.054] |
| vggt_ft_metric/native/center_q | lidar_free | oracle identity | car | 5767 | 24.2 [21.6, 26.7]% | 45.8 [42.7, 48.8]% | 65.6 [62.0, 68.8]% | 79.9 [75.9, 82.8]% | 1.140 [1.050, 1.272] | +0.167 [+0.054, +0.245] |
| vggt_ft_metric/native/center_q | lidar_free | oracle identity | pedestrian | 2143 | 24.6 [20.7, 28.9]% | 41.4 [36.2, 46.7]% | 59.4 [53.9, 64.8]% | 76.7 [73.0, 80.1]% | 1.367 [1.125, 1.751] | -0.165 [-0.341, +0.007] |
| vggt_ft_metric/native/center_head | lidar_free | S4 detection | car | 5767 | 32.2 [29.7, 34.9]% | 52.1 [49.3, 55.0]% | 71.4 [69.0, 73.8]% | 87.4 [85.7, 89.1]% | 0.775 [0.710, 0.841] | +0.089 [+0.024, +0.156] |
| vggt_ft_metric/native/center_head | lidar_free | S4 detection | pedestrian | 2143 | 33.5 [29.1, 37.9]% | 52.8 [48.1, 57.3]% | 73.8 [69.8, 77.5]% | 90.4 [88.4, 92.3]% | 0.867 [0.723, 0.992] | -0.042 [-0.149, +0.049] |
| vggt_ft_metric/native/center_head | lidar_free | oracle identity | car | 5767 | 32.0 [29.5, 34.8]% | 51.7 [48.9, 54.7]% | 70.8 [68.4, 73.4]% | 87.6 [85.8, 89.3]% | 0.943 [0.842, 1.043] | +0.083 [+0.013, +0.162] |
| vggt_ft_metric/native/center_head | lidar_free | oracle identity | pedestrian | 2143 | 30.8 [26.7, 35.1]% | 50.0 [45.4, 54.7]% | 73.2 [69.0, 77.1]% | 90.2 [87.9, 92.4]% | 0.999 [0.849, 1.161] | -0.108 [-0.230, +0.025] |

## Paired differences versus the trained detectors

Recall differences use all GT observations. Error differences condition on objects with finite 4 m matched errors in both methods; N paired is reported.

| head / detector | class | N GT | ΔR@2 points [95%] | N error pairs | Δmedian BEV m [95%] |
|---|---|---|---|---|---|
| vggt_ft_metric/native/center_head / pgd | car | 5767 | -17.669 [-20.196, -15.218] | 4906 | +0.151 [+0.102, +0.199] |
| vggt_ft_metric/native/center_head / pgd | pedestrian | 2143 | -11.153 [-14.661, -7.139] | 1837 | -0.157 [-0.273, -0.059] |
| vggt_ft_metric/native/center_head / fcos3d | car | 5767 | -18.502 [-21.023, -16.246] | 4922 | +0.043 [+0.003, +0.099] |
| vggt_ft_metric/native/center_head / fcos3d | pedestrian | 2143 | -11.339 [-15.035, -7.265] | 1838 | -0.195 [-0.328, -0.080] |
