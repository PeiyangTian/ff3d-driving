# Heads on final S3 detector masks

Frozen S4 matching; every eligible GT object remains in recall denominators. Native 150/700-scene transfer tables also remain under detector_transfer/unidepth_curve.

| source | head training masks | tier | class | N GT | R@2 [95%] | matched median m [95%] |
|---|---|---|---|---|---|---|
| unidepth_v2/native | oracle | lidar_free | car | 5767 | 70.7 [67.9, 73.6]% | 0.831 [0.761, 0.917] |
| unidepth_v2/native | oracle | lidar_free | pedestrian | 2143 | 65.7 [61.0, 70.2]% | 0.860 [0.756, 0.992] |
| unidepth_v2/native | detector | lidar_free | car | 5767 | 72.7 [69.9, 75.4]% | 0.723 [0.654, 0.799] |
| unidepth_v2/native | detector | lidar_free | pedestrian | 2143 | 69.3 [64.9, 73.4]% | 0.775 [0.673, 0.897] |
| pi3/lidar | oracle | lidar | car | 5767 | 65.6 [62.8, 68.3]% | 0.918 [0.839, 1.001] |
| pi3/lidar | oracle | lidar | pedestrian | 2143 | 63.1 [58.5, 67.3]% | 0.930 [0.807, 1.048] |
| pi3/lidar | detector | lidar | car | 5767 | 68.1 [65.4, 70.8]% | 0.825 [0.745, 0.925] |
| pi3/lidar | detector | lidar | pedestrian | 2143 | 67.9 [63.3, 72.2]% | 0.791 [0.702, 0.912] |
| pi3/mono_depth.unidepth_v2 | oracle | lidar_free | car | 5767 | 65.4 [62.8, 68.2]% | 0.941 [0.872, 1.022] |
| pi3/mono_depth.unidepth_v2 | oracle | lidar_free | pedestrian | 2143 | 63.2 [59.0, 67.1]% | 0.976 [0.860, 1.090] |
| pi3/mono_depth.unidepth_v2 | detector | lidar_free | car | 5767 | 68.3 [65.7, 71.0]% | 0.861 [0.799, 0.934] |
| pi3/mono_depth.unidepth_v2 | detector | lidar_free | pedestrian | 2143 | 67.9 [63.4, 72.3]% | 0.819 [0.709, 0.919] |
| vggt/lidar | oracle | lidar | car | 5767 | 58.2 [55.8, 60.9]% | 1.146 [1.059, 1.231] |
| vggt/lidar | oracle | lidar | pedestrian | 2143 | 58.4 [53.6, 62.8]% | 1.039 [0.922, 1.150] |
| vggt/lidar | detector | lidar | car | 5767 | 61.3 [58.6, 64.0]% | 1.059 [0.974, 1.156] |
| vggt/lidar | detector | lidar | pedestrian | 2143 | 64.2 [59.1, 68.9]% | 0.950 [0.836, 1.089] |
| vggt/mono_depth.unidepth_v2 | oracle | lidar_free | car | 5767 | 57.8 [55.2, 60.7]% | 1.209 [1.138, 1.304] |
| vggt/mono_depth.unidepth_v2 | oracle | lidar_free | pedestrian | 2143 | 58.7 [53.9, 63.3]% | 1.006 [0.871, 1.154] |
| vggt/mono_depth.unidepth_v2 | detector | lidar_free | car | 5767 | 59.5 [56.9, 62.1]% | 1.136 [1.053, 1.218] |
| vggt/mono_depth.unidepth_v2 | detector | lidar_free | pedestrian | 2143 | 63.9 [59.2, 68.2]% | 0.946 [0.851, 1.072] |
| lidar_oracle/native | oracle | lidar | car | 5767 | 64.2 [61.5, 66.9]% | 0.483 [0.437, 0.535] |
| lidar_oracle/native | oracle | lidar | pedestrian | 2143 | 68.2 [64.5, 72.0]% | 0.170 [0.160, 0.183] |
| lidar_oracle/native | detector | lidar | car | 5767 | 65.7 [63.2, 68.4]% | 0.378 [0.344, 0.422] |
| lidar_oracle/native | detector | lidar | pedestrian | 2143 | 72.0 [68.5, 75.3]% | 0.142 [0.132, 0.152] |
