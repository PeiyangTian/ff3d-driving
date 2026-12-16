# Depth against LiDAR, masks = oracle_gt, 47 reference frames

Predicted depth is multiplied by the scale used for lifting. `median ratio` is predicted / LiDAR.

## vggt/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.099 | 88.0% | 1.000 |
| background / 0–10 | 56961 | 0.056 | 99.3% | 1.038 |
| background / 10–20 | 30260 | 0.060 | 98.1% | 0.969 |
| background / 20–30 | 14860 | 0.120 | 87.0% | 0.918 |
| background / 30–50 | 14546 | 0.198 | 57.9% | 0.826 |
| objects / 0–80 | 8863 | 0.352 | 69.3% | 1.030 |
| objects / 0–10 | 3804 | 0.558 | 60.0% | 1.143 |
| objects / 10–20 | 3143 | 0.180 | 83.9% | 1.006 |
| objects / 20–30 | 1178 | 0.145 | 81.9% | 0.904 |
| objects / 30–50 | 553 | 0.274 | 44.8% | 0.767 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.114 | 0.086 | 0.079 | 0.123 | 0.093 |

## mast3r/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.086 | 90.1% | 1.000 |
| background / 0–10 | 56961 | 0.039 | 98.0% | 1.010 |
| background / 10–20 | 30260 | 0.075 | 94.8% | 0.989 |
| background / 20–30 | 14860 | 0.143 | 83.3% | 0.975 |
| background / 30–50 | 14546 | 0.172 | 71.0% | 0.964 |
| objects / 0–80 | 8863 | 0.298 | 72.1% | 1.026 |
| objects / 0–10 | 3804 | 0.422 | 75.1% | 1.049 |
| objects / 10–20 | 3143 | 0.178 | 78.5% | 1.025 |
| objects / 20–30 | 1178 | 0.169 | 69.9% | 0.959 |
| objects / 30–50 | 553 | 0.309 | 42.0% | 0.767 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.078 | 0.060 | 0.054 | 0.085 | 0.151 |

## cut3r/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.116 | 84.6% | 1.000 |
| background / 0–10 | 56961 | 0.068 | 97.2% | 1.042 |
| background / 10–20 | 30260 | 0.078 | 95.6% | 0.975 |
| background / 20–30 | 14860 | 0.147 | 75.1% | 0.904 |
| background / 30–50 | 14546 | 0.222 | 50.7% | 0.810 |
| objects / 0–80 | 8863 | 0.129 | 84.8% | 0.999 |
| objects / 0–10 | 3804 | 0.082 | 95.5% | 1.036 |
| objects / 10–20 | 3143 | 0.095 | 91.2% | 0.986 |
| objects / 20–30 | 1178 | 0.183 | 70.1% | 0.889 |
| objects / 30–50 | 553 | 0.348 | 33.6% | 0.694 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.120 | 0.071 | 0.069 | 0.175 | 0.135 |

## monst3r/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.099 | 88.4% | 1.000 |
| background / 0–10 | 56961 | 0.056 | 97.5% | 1.017 |
| background / 10–20 | 30260 | 0.099 | 92.4% | 0.983 |
| background / 20–30 | 14860 | 0.141 | 84.2% | 0.949 |
| background / 30–50 | 14546 | 0.151 | 75.4% | 0.905 |
| objects / 0–80 | 8863 | 0.167 | 80.1% | 1.018 |
| objects / 0–10 | 3804 | 0.182 | 82.6% | 1.057 |
| objects / 10–20 | 3143 | 0.098 | 90.6% | 1.005 |
| objects / 20–30 | 1178 | 0.182 | 70.5% | 0.966 |
| objects / 30–50 | 553 | 0.282 | 49.2% | 0.812 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.104 | 0.076 | 0.073 | 0.117 | 0.124 |

## vggt/ego_or_ground

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.139 | 79.8% | 0.929 |
| background / 0–10 | 56961 | 0.084 | 96.7% | 0.965 |
| background / 10–20 | 30260 | 0.116 | 84.5% | 0.914 |
| background / 20–30 | 14860 | 0.164 | 72.3% | 0.896 |
| background / 30–50 | 14546 | 0.249 | 42.6% | 0.791 |
| objects / 0–80 | 8863 | 0.356 | 67.8% | 0.996 |
| objects / 0–10 | 3804 | 0.536 | 62.4% | 1.094 |
| objects / 10–20 | 3143 | 0.202 | 80.0% | 0.982 |
| objects / 20–30 | 1178 | 0.174 | 76.2% | 0.885 |
| objects / 30–50 | 553 | 0.298 | 39.8% | 0.715 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.139 | 0.099 | 0.178 | 0.145 | 0.145 |

## mast3r/ego_or_ground

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.112 | 87.6% | 0.996 |
| background / 0–10 | 56961 | 0.063 | 96.4% | 1.002 |
| background / 10–20 | 30260 | 0.097 | 92.0% | 0.994 |
| background / 20–30 | 14860 | 0.178 | 77.6% | 0.976 |
| background / 30–50 | 14546 | 0.213 | 68.2% | 0.985 |
| objects / 0–80 | 8863 | 0.316 | 72.5% | 1.044 |
| objects / 0–10 | 3804 | 0.441 | 77.9% | 1.079 |
| objects / 10–20 | 3143 | 0.194 | 76.4% | 1.056 |
| objects / 20–30 | 1178 | 0.192 | 70.0% | 0.970 |
| objects / 30–50 | 553 | 0.318 | 41.0% | 0.765 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.091 | 0.075 | 0.056 | 0.136 | 0.192 |

## cut3r/ego_or_ground

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.143 | 80.3% | 0.953 |
| background / 0–10 | 56961 | 0.092 | 95.7% | 1.015 |
| background / 10–20 | 30260 | 0.119 | 87.3% | 0.934 |
| background / 20–30 | 14860 | 0.171 | 65.8% | 0.880 |
| background / 30–50 | 14546 | 0.239 | 47.5% | 0.790 |
| objects / 0–80 | 8863 | 0.158 | 82.0% | 0.941 |
| objects / 0–10 | 3804 | 0.113 | 93.7% | 1.003 |
| objects / 10–20 | 3143 | 0.130 | 88.1% | 0.922 |
| objects / 20–30 | 1178 | 0.200 | 65.5% | 0.857 |
| objects / 30–50 | 553 | 0.359 | 28.8% | 0.699 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.153 | 0.087 | 0.118 | 0.196 | 0.155 |

## monst3r/ego_or_ground

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.115 | 85.7% | 0.970 |
| background / 0–10 | 56961 | 0.060 | 98.9% | 0.990 |
| background / 10–20 | 30260 | 0.117 | 90.3% | 0.959 |
| background / 20–30 | 14860 | 0.164 | 77.4% | 0.935 |
| background / 30–50 | 14546 | 0.195 | 60.8% | 0.861 |
| objects / 0–80 | 8863 | 0.168 | 81.3% | 0.974 |
| objects / 0–10 | 3804 | 0.152 | 90.7% | 1.020 |
| objects / 10–20 | 3143 | 0.123 | 88.9% | 0.953 |
| objects / 20–30 | 1178 | 0.204 | 61.5% | 0.923 |
| objects / 30–50 | 553 | 0.308 | 41.8% | 0.769 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.111 | 0.101 | 0.097 | 0.129 | 0.134 |

## vggt/mono_depth_focal

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.136 | 80.8% | 1.010 |
| background / 0–10 | 56961 | 0.106 | 92.7% | 1.062 |
| background / 10–20 | 30260 | 0.095 | 91.4% | 0.997 |
| background / 20–30 | 14860 | 0.140 | 80.9% | 0.896 |
| background / 30–50 | 14546 | 0.222 | 44.8% | 0.788 |
| objects / 0–80 | 8863 | 0.397 | 62.1% | 1.031 |
| objects / 0–10 | 3804 | 0.626 | 53.7% | 1.212 |
| objects / 10–20 | 3143 | 0.204 | 79.4% | 1.005 |
| objects / 20–30 | 1178 | 0.186 | 64.6% | 0.871 |
| objects / 30–50 | 553 | 0.305 | 36.0% | 0.725 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.151 | 0.106 | 0.113 | 0.147 | 0.162 |

## mast3r/mono_depth_focal

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.124 | 85.2% | 1.016 |
| background / 0–10 | 56961 | 0.087 | 94.4% | 1.039 |
| background / 10–20 | 30260 | 0.121 | 88.6% | 1.018 |
| background / 20–30 | 14860 | 0.156 | 80.2% | 0.943 |
| background / 30–50 | 14546 | 0.191 | 63.4% | 0.878 |
| objects / 0–80 | 8863 | 0.367 | 62.0% | 1.019 |
| objects / 0–10 | 3804 | 0.526 | 63.6% | 1.111 |
| objects / 10–20 | 3143 | 0.220 | 69.5% | 1.011 |
| objects / 20–30 | 1178 | 0.227 | 58.2% | 0.882 |
| objects / 30–50 | 553 | 0.341 | 34.5% | 0.688 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.098 | 0.093 | 0.113 | 0.104 | 0.215 |

## cut3r/mono_depth_focal

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.149 | 80.9% | 1.017 |
| background / 0–10 | 56961 | 0.118 | 92.7% | 1.079 |
| background / 10–20 | 30260 | 0.113 | 89.6% | 1.014 |
| background / 20–30 | 14860 | 0.151 | 77.1% | 0.895 |
| background / 30–50 | 14546 | 0.233 | 46.4% | 0.793 |
| objects / 0–80 | 8863 | 0.176 | 79.4% | 0.998 |
| objects / 0–10 | 3804 | 0.162 | 88.0% | 1.098 |
| objects / 10–20 | 3143 | 0.123 | 88.9% | 0.987 |
| objects / 20–30 | 1178 | 0.199 | 64.9% | 0.870 |
| objects / 30–50 | 553 | 0.369 | 23.7% | 0.673 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.146 | 0.091 | 0.095 | 0.216 | 0.181 |

## monst3r/mono_depth_focal

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.121 | 84.9% | 1.005 |
| background / 0–10 | 56961 | 0.071 | 98.4% | 1.034 |
| background / 10–20 | 30260 | 0.125 | 88.1% | 0.992 |
| background / 20–30 | 14860 | 0.176 | 73.5% | 0.926 |
| background / 30–50 | 14546 | 0.187 | 61.2% | 0.867 |
| objects / 0–80 | 8863 | 0.172 | 81.0% | 1.009 |
| objects / 0–10 | 3804 | 0.178 | 87.3% | 1.088 |
| objects / 10–20 | 3143 | 0.109 | 89.8% | 0.972 |
| objects / 20–30 | 1178 | 0.193 | 68.4% | 0.906 |
| objects / 30–50 | 553 | 0.307 | 41.0% | 0.753 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.117 | 0.094 | 0.106 | 0.127 | 0.158 |

## vggt/ground_plane

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.167 | 72.3% | 0.875 |
| background / 0–10 | 56961 | 0.097 | 96.7% | 0.913 |
| background / 10–20 | 30260 | 0.162 | 68.9% | 0.842 |
| background / 20–30 | 14860 | 0.206 | 52.6% | 0.807 |
| background / 30–50 | 14546 | 0.272 | 35.5% | 0.725 |
| objects / 0–80 | 8863 | 0.350 | 59.9% | 0.914 |
| objects / 0–10 | 3804 | 0.485 | 64.1% | 1.006 |
| objects / 10–20 | 3143 | 0.214 | 69.9% | 0.868 |
| objects / 20–30 | 1178 | 0.229 | 45.3% | 0.787 |
| objects / 30–50 | 553 | 0.355 | 24.4% | 0.665 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.171 | 0.179 | 0.178 | 0.181 | 0.129 |

## mast3r/ground_plane

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.117 | 86.8% | 0.962 |
| background / 0–10 | 56961 | 0.054 | 98.9% | 0.974 |
| background / 10–20 | 30260 | 0.103 | 92.6% | 0.951 |
| background / 20–30 | 14860 | 0.198 | 74.1% | 0.925 |
| background / 30–50 | 14546 | 0.252 | 60.4% | 0.916 |
| objects / 0–80 | 8863 | 0.317 | 71.6% | 1.007 |
| objects / 0–10 | 3804 | 0.433 | 77.9% | 1.065 |
| objects / 10–20 | 3143 | 0.194 | 75.6% | 0.987 |
| objects / 20–30 | 1178 | 0.208 | 67.1% | 0.938 |
| objects / 30–50 | 553 | 0.353 | 35.8% | 0.711 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.097 | 0.104 | 0.056 | 0.120 | 0.205 |

## cut3r/ground_plane

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.185 | 67.5% | 0.869 |
| background / 0–10 | 56961 | 0.107 | 90.8% | 0.915 |
| background / 10–20 | 30260 | 0.177 | 63.5% | 0.842 |
| background / 20–30 | 14860 | 0.253 | 40.9% | 0.759 |
| background / 30–50 | 14546 | 0.310 | 36.4% | 0.693 |
| objects / 0–80 | 8863 | 0.190 | 70.4% | 0.878 |
| objects / 0–10 | 3804 | 0.115 | 91.9% | 0.936 |
| objects / 10–20 | 3143 | 0.175 | 70.3% | 0.853 |
| objects / 20–30 | 1178 | 0.274 | 39.0% | 0.743 |
| objects / 30–50 | 553 | 0.442 | 14.1% | 0.556 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.151 | 0.154 | 0.118 | 0.295 | 0.188 |

## monst3r/ground_plane

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.132 | 80.7% | 0.929 |
| background / 0–10 | 56961 | 0.072 | 98.2% | 0.952 |
| background / 10–20 | 30260 | 0.137 | 85.3% | 0.916 |
| background / 20–30 | 14860 | 0.185 | 64.4% | 0.877 |
| background / 30–50 | 14546 | 0.223 | 48.3% | 0.805 |
| objects / 0–80 | 8863 | 0.163 | 79.5% | 0.942 |
| objects / 0–10 | 3804 | 0.131 | 91.3% | 0.996 |
| objects / 10–20 | 3143 | 0.125 | 86.4% | 0.924 |
| objects / 20–30 | 1178 | 0.211 | 58.5% | 0.868 |
| objects / 30–50 | 553 | 0.347 | 30.4% | 0.699 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.122 | 0.132 | 0.097 | 0.148 | 0.159 |

## vggt/mono_depth

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.382 | 26.3% | 1.392 |
| background / 0–10 | 56961 | 0.485 | 6.5% | 1.464 |
| background / 10–20 | 30260 | 0.384 | 18.4% | 1.376 |
| background / 20–30 | 14860 | 0.277 | 52.7% | 1.234 |
| background / 30–50 | 14546 | 0.169 | 77.1% | 1.086 |
| objects / 0–80 | 8863 | 0.759 | 20.0% | 1.419 |
| objects / 0–10 | 3804 | 1.207 | 3.7% | 1.672 |
| objects / 10–20 | 3143 | 0.526 | 18.0% | 1.383 |
| objects / 20–30 | 1178 | 0.240 | 57.2% | 1.202 |
| objects / 30–50 | 553 | 0.222 | 62.6% | 0.997 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.443 | 0.280 | 0.471 | 0.421 | 0.297 |

## mast3r/mono_depth

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.403 | 18.2% | 1.399 |
| background / 0–10 | 56961 | 0.434 | 4.0% | 1.430 |
| background / 10–20 | 30260 | 0.430 | 12.5% | 1.402 |
| background / 20–30 | 14860 | 0.369 | 36.6% | 1.301 |
| background / 30–50 | 14546 | 0.313 | 51.7% | 1.212 |
| objects / 0–80 | 8863 | 0.676 | 15.9% | 1.404 |
| objects / 0–10 | 3804 | 0.979 | 8.4% | 1.527 |
| objects / 10–20 | 3143 | 0.519 | 12.0% | 1.391 |
| objects / 20–30 | 1178 | 0.324 | 36.8% | 1.218 |
| objects / 30–50 | 553 | 0.297 | 45.9% | 0.946 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.441 | 0.281 | 0.529 | 0.414 | 0.359 |

## cut3r/mono_depth

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.407 | 23.4% | 1.405 |
| background / 0–10 | 56961 | 0.505 | 4.6% | 1.492 |
| background / 10–20 | 30260 | 0.416 | 19.0% | 1.400 |
| background / 20–30 | 14860 | 0.289 | 51.2% | 1.236 |
| background / 30–50 | 14546 | 0.188 | 69.7% | 1.090 |
| objects / 0–80 | 8863 | 0.426 | 22.8% | 1.374 |
| objects / 0–10 | 3804 | 0.507 | 15.7% | 1.521 |
| objects / 10–20 | 3143 | 0.409 | 17.3% | 1.358 |
| objects / 20–30 | 1178 | 0.272 | 46.7% | 1.200 |
| objects / 30–50 | 553 | 0.254 | 56.6% | 0.925 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.442 | 0.296 | 0.446 | 0.489 | 0.351 |

## monst3r/mono_depth

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.393 | 23.0% | 1.387 |
| background / 0–10 | 56961 | 0.438 | 4.6% | 1.425 |
| background / 10–20 | 30260 | 0.432 | 17.8% | 1.369 |
| background / 20–30 | 14860 | 0.375 | 43.6% | 1.279 |
| background / 30–50 | 14546 | 0.262 | 59.2% | 1.195 |
| objects / 0–80 | 8863 | 0.463 | 17.8% | 1.390 |
| objects / 0–10 | 3804 | 0.597 | 2.5% | 1.497 |
| objects / 10–20 | 3143 | 0.379 | 22.0% | 1.345 |
| objects / 20–30 | 1178 | 0.339 | 41.2% | 1.249 |
| objects / 30–50 | 553 | 0.291 | 48.8% | 1.035 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.435 | 0.288 | 0.473 | 0.429 | 0.337 |

## mast3r/native

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.557 | 1.7% | 0.382 |
| background / 0–10 | 56961 | 0.550 | 1.4% | 0.376 |
| background / 10–20 | 30260 | 0.559 | 1.4% | 0.379 |
| background / 20–30 | 14860 | 0.515 | 3.9% | 0.485 |
| background / 30–50 | 14546 | 0.585 | 1.7% | 0.379 |
| objects / 0–80 | 8863 | 0.554 | 7.1% | 0.446 |
| objects / 0–10 | 3804 | 0.562 | 7.8% | 0.445 |
| objects / 10–20 | 3143 | 0.495 | 10.0% | 0.487 |
| objects / 20–30 | 1178 | 0.596 | 1.6% | 0.338 |
| objects / 30–50 | 553 | 0.661 | 0.0% | 0.319 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.592 | 0.343 | 0.657 | 0.470 | 0.747 |

## cut3r/native

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.277 | 39.1% | 0.772 |
| background / 0–10 | 56961 | 0.208 | 56.2% | 0.829 |
| background / 10–20 | 30260 | 0.269 | 31.7% | 0.752 |
| background / 20–30 | 14860 | 0.322 | 22.0% | 0.675 |
| background / 30–50 | 14546 | 0.416 | 14.5% | 0.555 |
| objects / 0–80 | 8863 | 0.298 | 35.8% | 0.767 |
| objects / 0–10 | 3804 | 0.238 | 49.1% | 0.836 |
| objects / 10–20 | 3143 | 0.279 | 35.4% | 0.756 |
| objects / 20–30 | 1178 | 0.380 | 12.6% | 0.622 |
| objects / 30–50 | 553 | 0.497 | 7.6% | 0.489 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.228 | 0.190 | 0.251 | 0.358 | 0.345 |

## dav2_metric/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.111 | 84.6% | 1.000 |
| background / 0–10 | 56961 | 0.056 | 97.0% | 1.017 |
| background / 10–20 | 30260 | 0.099 | 91.7% | 0.991 |
| background / 20–30 | 14860 | 0.136 | 83.6% | 0.931 |
| background / 30–50 | 14546 | 0.196 | 57.4% | 0.833 |
| objects / 0–80 | 8863 | 0.172 | 74.0% | 1.022 |
| objects / 0–10 | 3804 | 0.196 | 69.8% | 1.079 |
| objects / 10–20 | 3143 | 0.088 | 90.3% | 1.002 |
| objects / 20–30 | 1178 | 0.165 | 74.7% | 0.922 |
| objects / 30–50 | 553 | 0.338 | 33.3% | 0.711 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.130 | 0.097 | 0.074 | 0.110 | 0.144 |

## dav2_metric/mono_depth_focal

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.137 | 81.9% | 1.020 |
| background / 0–10 | 56961 | 0.084 | 97.9% | 1.058 |
| background / 10–20 | 30260 | 0.133 | 88.0% | 1.024 |
| background / 20–30 | 14860 | 0.160 | 77.0% | 0.917 |
| background / 30–50 | 14546 | 0.221 | 44.8% | 0.786 |
| objects / 0–80 | 8863 | 0.185 | 75.6% | 1.021 |
| objects / 0–10 | 3804 | 0.201 | 78.3% | 1.117 |
| objects / 10–20 | 3143 | 0.106 | 87.8% | 0.981 |
| objects / 20–30 | 1178 | 0.191 | 67.5% | 0.884 |
| objects / 30–50 | 553 | 0.355 | 30.6% | 0.661 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.148 | 0.108 | 0.126 | 0.134 | 0.173 |

## dav2_metric/native

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.405 | 21.3% | 1.406 |
| background / 0–10 | 56961 | 0.478 | 1.3% | 1.460 |
| background / 10–20 | 30260 | 0.463 | 14.5% | 1.412 |
| background / 20–30 | 14860 | 0.331 | 43.7% | 1.267 |
| background / 30–50 | 14546 | 0.178 | 72.2% | 1.083 |
| objects / 0–80 | 8863 | 0.481 | 15.7% | 1.405 |
| objects / 0–10 | 3804 | 0.642 | 1.3% | 1.535 |
| objects / 10–20 | 3143 | 0.392 | 15.9% | 1.355 |
| objects / 20–30 | 1178 | 0.289 | 49.7% | 1.218 |
| objects / 30–50 | 553 | 0.287 | 44.3% | 0.910 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.453 | 0.300 | 0.500 | 0.429 | 0.348 |

## vggt/ego_motion

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 98710 | 0.132 | 81.6% | 0.947 |
| background / 0–10 | 43876 | 0.071 | 98.2% | 0.987 |
| background / 10–20 | 23549 | 0.093 | 92.7% | 0.935 |
| background / 20–30 | 13821 | 0.159 | 74.7% | 0.904 |
| background / 30–50 | 12111 | 0.268 | 38.2% | 0.775 |
| objects / 0–80 | 7192 | 0.315 | 68.9% | 0.995 |
| objects / 0–10 | 2680 | 0.489 | 61.3% | 1.069 |
| objects / 10–20 | 2808 | 0.188 | 82.4% | 0.988 |
| objects / 20–30 | 1041 | 0.174 | 76.0% | 0.890 |
| objects / 30–50 | 503 | 0.297 | 40.4% | 0.716 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0916 | scene-1094 |
|---|---|---|---|---|
| | 0.139 | 0.099 | 0.145 | 0.152 |

## mast3r/ego_motion

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 98710 | 0.121 | 85.5% | 0.997 |
| background / 0–10 | 43876 | 0.070 | 95.7% | 1.011 |
| background / 10–20 | 23549 | 0.102 | 90.6% | 0.990 |
| background / 20–30 | 13821 | 0.184 | 76.3% | 0.975 |
| background / 30–50 | 12111 | 0.215 | 65.8% | 0.954 |
| objects / 0–80 | 7192 | 0.178 | 79.2% | 1.022 |
| objects / 0–10 | 2680 | 0.134 | 93.1% | 1.038 |
| objects / 10–20 | 2808 | 0.163 | 81.7% | 1.040 |
| objects / 20–30 | 1041 | 0.192 | 68.6% | 0.962 |
| objects / 30–50 | 503 | 0.325 | 38.4% | 0.743 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0916 | scene-1094 |
|---|---|---|---|---|
| | 0.091 | 0.075 | 0.136 | 0.192 |

## cut3r/ego_motion

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 98710 | 0.150 | 78.9% | 0.974 |
| background / 0–10 | 43876 | 0.096 | 94.7% | 1.044 |
| background / 10–20 | 23549 | 0.116 | 87.6% | 0.952 |
| background / 20–30 | 13821 | 0.169 | 66.8% | 0.884 |
| background / 30–50 | 12111 | 0.262 | 42.9% | 0.763 |
| objects / 0–80 | 7192 | 0.159 | 80.9% | 0.926 |
| objects / 0–10 | 2680 | 0.109 | 94.1% | 1.002 |
| objects / 10–20 | 2808 | 0.127 | 88.5% | 0.923 |
| objects / 20–30 | 1041 | 0.203 | 64.2% | 0.852 |
| objects / 30–50 | 503 | 0.360 | 27.6% | 0.697 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0916 | scene-1094 |
|---|---|---|---|---|
| | 0.153 | 0.087 | 0.196 | 0.162 |

## monst3r/ego_motion

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 98710 | 0.113 | 86.4% | 0.981 |
| background / 0–10 | 43876 | 0.059 | 98.9% | 1.002 |
| background / 10–20 | 23549 | 0.115 | 89.7% | 0.968 |
| background / 20–30 | 13821 | 0.164 | 78.0% | 0.940 |
| background / 30–50 | 12111 | 0.171 | 70.0% | 0.885 |
| objects / 0–80 | 7192 | 0.156 | 82.7% | 0.967 |
| objects / 0–10 | 2680 | 0.123 | 93.4% | 1.018 |
| objects / 10–20 | 2808 | 0.123 | 89.5% | 0.954 |
| objects / 20–30 | 1041 | 0.196 | 67.0% | 0.944 |
| objects / 30–50 | 503 | 0.292 | 45.9% | 0.790 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0916 | scene-1094 |
|---|---|---|---|---|
| | 0.111 | 0.101 | 0.129 | 0.112 |

## vggt_n1/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.120 | 83.8% | 1.000 |
| background / 0–10 | 56961 | 0.072 | 98.4% | 1.053 |
| background / 10–20 | 30260 | 0.069 | 97.1% | 0.965 |
| background / 20–30 | 14860 | 0.158 | 75.4% | 0.876 |
| background / 30–50 | 14546 | 0.237 | 42.9% | 0.776 |
| objects / 0–80 | 8863 | 0.346 | 68.5% | 1.037 |
| objects / 0–10 | 3804 | 0.559 | 58.8% | 1.177 |
| objects / 10–20 | 3143 | 0.151 | 86.0% | 1.003 |
| objects / 20–30 | 1178 | 0.163 | 77.0% | 0.880 |
| objects / 30–50 | 553 | 0.300 | 40.0% | 0.737 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.135 | 0.114 | 0.076 | 0.151 | 0.120 |

## vggt_n2/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.118 | 84.1% | 1.000 |
| background / 0–10 | 56961 | 0.070 | 98.7% | 1.053 |
| background / 10–20 | 30260 | 0.070 | 97.1% | 0.964 |
| background / 20–30 | 14860 | 0.154 | 75.6% | 0.880 |
| background / 30–50 | 14546 | 0.232 | 44.7% | 0.783 |
| objects / 0–80 | 8863 | 0.349 | 68.4% | 1.034 |
| objects / 0–10 | 3804 | 0.561 | 59.0% | 1.167 |
| objects / 10–20 | 3143 | 0.158 | 85.7% | 1.000 |
| objects / 20–30 | 1178 | 0.165 | 76.0% | 0.875 |
| objects / 30–50 | 553 | 0.291 | 40.5% | 0.743 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.131 | 0.112 | 0.077 | 0.151 | 0.116 |

## vggt_n4/lidar

| where / range (m) | LiDAR points | AbsRel | δ<1.25 | median ratio |
|---|---|---|---|---|
| background / 0–80 | 123133 | 0.109 | 86.1% | 1.000 |
| background / 0–10 | 56961 | 0.063 | 99.0% | 1.044 |
| background / 10–20 | 30260 | 0.065 | 97.7% | 0.967 |
| background / 20–30 | 14860 | 0.132 | 83.2% | 0.901 |
| background / 30–50 | 14546 | 0.216 | 50.3% | 0.802 |
| objects / 0–80 | 8863 | 0.354 | 68.1% | 1.030 |
| objects / 0–10 | 3804 | 0.573 | 59.3% | 1.159 |
| objects / 10–20 | 3143 | 0.165 | 83.5% | 1.000 |
| objects / 20–30 | 1178 | 0.154 | 77.7% | 0.891 |
| objects / 30–50 | 553 | 0.285 | 42.5% | 0.739 |

| background AbsRel by scene | scene-0061 | scene-0103 | scene-0553 | scene-0916 | scene-1094 |
|---|---|---|---|---|---|
| | 0.121 | 0.101 | 0.077 | 0.140 | 0.101 |

