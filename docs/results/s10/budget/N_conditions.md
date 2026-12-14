> Historical experiment record. Current front-camera end-to-end detector references use `nms_front` in [Q_front_reference.md](/docs/results/s10/budget/Q_front_reference.md); native/raw detector rows here are not the current headline comparison.

# Results by weather and lighting

Cached predictions only: no inference, fitting or choices. Full val has 2887 clips and 150 scenes. Conditions use the existing S1/frozen S4 `nuscenes_io.scene_conditions` metadata rule: whole-word night/nighttime and rain/rainy/raining/rainfall/rains; night takes precedence over rain. 3 val scenes match both and belong to night. Day clear means neither description flag, rather than a measured weather state. Brackets are 95% scene-bootstrap intervals (1000 draws, seed 0), resampling only scenes within the stated condition, including empty class clusters. † marks fewer than 50 GT objects: too small to interpret; every affected object-count/metric cell is marked. Zero-GT bootstrap draws are excluded from intervals.

## N1. Object and scene counts

| condition | scenes | clips | cars | pedestrians |
|---|---|---|---|---|
| day_clear | 111 | 2136 | 4056 | 2046 |
| rain | 24 | 464 | 1213 | 87 |
| night | 15 | 287 | 498 | 10 † |

## Car R@2 summary

| condition | VGGT LiDAR scale | UniDepth head150 | Metric3D head150 | Metric3D head700 | PGD R1 |
|---|---|---|---|---|---|
| day_clear | 40.1 [36.6, 43.7]% | 76.8 [74.3, 79.5]% | 81.5 [79.0, 83.8]% | 82.5 [80.1, 84.8]% | 71.8 [68.1, 75.5]% |
| rain | 31.6 [25.4, 37.9]% | 77.0 [72.8, 80.5]% | 81.5 [77.6, 85.2]% | 82.9 [78.7, 86.3]% | 68.6 [62.0, 74.5]% |
| night | 58.0 [49.2, 67.4]% | 67.3 [56.7, 76.8]% | 76.9 [68.1, 85.3]% | 77.7 [66.5, 86.0]% | 67.7 [58.4, 77.5]% |

## End-to-end car AP@2 summary

| condition | Metric3D150 | UniDepth150 | PGD | FCOS3D |
|---|---|---|---|---|
| day_clear | 72.3 [68.2, 75.8]% | 66.8 [62.8, 70.8]% | 69.6 [65.7, 73.1]% | 65.3 [61.4, 69.3]% |
| rain | 71.9 [65.1, 76.8]% | 63.6 [55.7, 69.6]% | 68.7 [59.9, 75.5]% | 62.6 [54.0, 69.7]% |
| night | 62.3 [48.7, 74.2]% | 53.7 [39.9, 66.1]% | 63.6 [49.9, 76.1]% | 59.9 [47.1, 73.1]% |

## N2. One estimate per oracle-mask object

Identities come from cached gt_ann_token lifts and F/M per-object rows; absent estimates miss. Medians condition on finite estimates and include errors beyond 4 m. Multi-frame rows use LiDAR-fitted scale and the fixed offset. UniDepth fixed offset uses native scale. LiDAR in-mask uses S2's traincal-frozen car center_extent / pedestrian center_q rule. Metric3D150 is the S16 primary traincal head; Metric3D700 is the declared no-S2 learning-curve head. LiDAR-free head rows use CAN speed. A model with incomplete cached clip coverage is unavailable for this full-val table; uncomputed clips are not presented as measured failures.

| condition | class | method | tier | N GT | finite estimates | R@2 | median m |
|---|---|---|---|---|---|---|---|
| day_clear | car | UniDepth head150 | LiDAR-free | 4056 | 4056 | 76.8 [74.3, 79.5]% | 0.834 [0.723, 0.935] |
| day_clear | car | Metric3D head150 primary | LiDAR-free | 4056 | 4056 | 81.5 [79.0, 83.8]% | 0.715 [0.637, 0.789] |
| day_clear | car | Metric3D head700 curve | LiDAR-free | 4056 | 4056 | 82.5 [80.1, 84.8]% | 0.687 [0.626, 0.749] |
| day_clear | car | PGD R1 | LiDAR-free | 4056 | 3768 | 71.8 [68.1, 75.5]% | 0.697 [0.622, 0.802] |
| day_clear | car | FCOS3D R1 | LiDAR-free | 4056 | 3797 | 72.0 [68.7, 75.6]% | 0.787 [0.714, 0.877] |
| day_clear | car | vggt/lidar fixed offset | LiDAR | 4056 | 4056 | 40.1 [36.6, 43.7]% | 2.850 [2.488, 3.200] |
| day_clear | car | cut3r/lidar fixed offset | LiDAR | 4056 | 4056 | 33.8 [30.2, 38.2]% | 3.645 [3.163, 4.205] |
| day_clear | car | mast3r/lidar fixed offset | LiDAR | 4056 | 4056 | 52.8 [49.9, 55.6]% | 1.790 [1.616, 2.004] |
| day_clear | car | monst3r/lidar fixed offset | LiDAR | 4056 | 4056 | 49.4 [45.9, 52.8]% | 2.021 [1.819, 2.257] |
| day_clear | car | pi3/lidar fixed offset | LiDAR | 4056 | 4056 | 64.8 [61.5, 68.3]% | 1.300 [1.168, 1.431] |
| day_clear | car | unidepth_v2/native fixed offset | LiDAR-free | 4056 | 4056 | 74.5 [71.0, 77.9]% | 1.081 [0.996, 1.178] |
| day_clear | car | lidar_oracle/native S2 geometric rule | LiDAR | 4056 | 3619 | 68.4 [65.2, 71.9]% | 0.590 [0.501, 0.711] |
| day_clear | pedestrian | UniDepth head150 | LiDAR-free | 2046 | 2046 | 75.3 [71.4, 79.2]% | 0.930 [0.806, 1.104] |
| day_clear | pedestrian | Metric3D head150 primary | LiDAR-free | 2046 | 2046 | 80.5 [77.0, 84.0]% | 0.782 [0.687, 0.892] |
| day_clear | pedestrian | Metric3D head700 curve | LiDAR-free | 2046 | 2046 | 82.2 [78.4, 85.6]% | 0.743 [0.651, 0.863] |
| day_clear | pedestrian | PGD R1 | LiDAR-free | 2046 | 1889 | 69.6 [65.4, 73.1]% | 0.976 [0.879, 1.089] |
| day_clear | pedestrian | FCOS3D R1 | LiDAR-free | 2046 | 1887 | 68.5 [63.3, 72.7]% | 1.011 [0.867, 1.117] |
| day_clear | pedestrian | vggt/lidar fixed offset | LiDAR | 2046 | 2046 | 48.6 [43.7, 52.8]% | 2.111 [1.788, 2.515] |
| day_clear | pedestrian | cut3r/lidar fixed offset | LiDAR | 2046 | 2046 | 45.0 [38.9, 51.1]% | 2.414 [1.944, 2.952] |
| day_clear | pedestrian | mast3r/lidar fixed offset | LiDAR | 2046 | 2046 | 40.0 [34.4, 45.2]% | 2.816 [2.383, 3.491] |
| day_clear | pedestrian | monst3r/lidar fixed offset | LiDAR | 2046 | 2046 | 39.2 [33.6, 44.2]% | 2.819 [2.379, 3.347] |
| day_clear | pedestrian | pi3/lidar fixed offset | LiDAR | 2046 | 2046 | 65.2 [60.8, 69.8]% | 1.270 [1.052, 1.498] |
| day_clear | pedestrian | unidepth_v2/native fixed offset | LiDAR-free | 2046 | 2046 | 64.0 [59.1, 68.5]% | 1.263 [1.061, 1.468] |
| day_clear | pedestrian | lidar_oracle/native S2 geometric rule | LiDAR | 2046 | 1868 | 80.2 [76.6, 83.3]% | 0.313 [0.298, 0.329] |
| rain | car | UniDepth head150 | LiDAR-free | 1213 | 1213 | 77.0 [72.8, 80.5]% | 0.916 [0.798, 1.058] |
| rain | car | Metric3D head150 primary | LiDAR-free | 1213 | 1213 | 81.5 [77.6, 85.2]% | 0.802 [0.695, 0.895] |
| rain | car | Metric3D head700 curve | LiDAR-free | 1213 | 1213 | 82.9 [78.7, 86.3]% | 0.772 [0.682, 0.894] |
| rain | car | PGD R1 | LiDAR-free | 1213 | 1166 | 68.6 [62.0, 74.5]% | 0.988 [0.832, 1.220] |
| rain | car | FCOS3D R1 | LiDAR-free | 1213 | 1154 | 66.7 [60.6, 72.5]% | 1.106 [0.913, 1.352] |
| rain | car | vggt/lidar fixed offset | LiDAR | 1213 | 1213 | 31.6 [25.4, 37.9]% | 3.590 [2.954, 4.420] |
| rain | car | cut3r/lidar fixed offset | LiDAR | 1213 | 1213 | 26.5 [20.7, 33.3]% | 4.863 [3.665, 5.633] |
| rain | car | mast3r/lidar fixed offset | LiDAR | 1213 | 1213 | 44.4 [37.2, 51.2]% | 2.422 [1.916, 2.950] |
| rain | car | monst3r/lidar fixed offset | LiDAR | 1213 | 1213 | 35.8 [30.0, 42.0]% | 3.007 [2.478, 3.497] |
| rain | car | pi3/lidar fixed offset | LiDAR | 1213 | 1213 | 67.9 [62.9, 72.9]% | 1.200 [1.036, 1.382] |
| rain | car | unidepth_v2/native fixed offset | LiDAR-free | 1213 | 1213 | 69.8 [64.1, 74.3]% | 1.161 [1.049, 1.367] |
| rain | car | lidar_oracle/native S2 geometric rule | LiDAR | 1213 | 1042 | 58.5 [54.7, 62.3]% | 0.676 [0.549, 0.929] |
| rain | pedestrian | UniDepth head150 | LiDAR-free | 87 | 87 | 64.4 [53.8, 74.8]% | 1.335 [0.755, 1.528] |
| rain | pedestrian | Metric3D head150 primary | LiDAR-free | 87 | 87 | 72.4 [65.9, 79.7]% | 1.243 [0.831, 1.541] |
| rain | pedestrian | Metric3D head700 curve | LiDAR-free | 87 | 87 | 71.3 [63.0, 80.6]% | 0.953 [0.689, 1.206] |
| rain | pedestrian | PGD R1 | LiDAR-free | 87 | 69 | 46.0 [36.8, 58.0]% | 1.257 [0.847, 2.398] |
| rain | pedestrian | FCOS3D R1 | LiDAR-free | 87 | 69 | 44.8 [34.4, 59.2]% | 1.686 [0.821, 2.521] |
| rain | pedestrian | vggt/lidar fixed offset | LiDAR | 87 | 87 | 44.8 [29.6, 54.2]% | 2.240 [1.604, 4.353] |
| rain | pedestrian | cut3r/lidar fixed offset | LiDAR | 87 | 87 | 51.7 [32.1, 73.2]% | 1.915 [1.090, 3.938] |
| rain | pedestrian | mast3r/lidar fixed offset | LiDAR | 87 | 87 | 37.9 [22.5, 53.6]% | 3.218 [1.717, 5.003] |
| rain | pedestrian | monst3r/lidar fixed offset | LiDAR | 87 | 87 | 40.2 [25.9, 51.6]% | 3.092 [1.921, 5.161] |
| rain | pedestrian | pi3/lidar fixed offset | LiDAR | 87 | 87 | 48.3 [41.0, 54.3]% | 2.164 [1.701, 3.224] |
| rain | pedestrian | unidepth_v2/native fixed offset | LiDAR-free | 87 | 87 | 42.5 [36.9, 47.7]% | 2.785 [2.428, 4.548] |
| rain | pedestrian | lidar_oracle/native S2 geometric rule | LiDAR | 87 | 78 | 77.0 [65.1, 88.1]% | 0.265 [0.184, 0.339] |
| night | car | UniDepth head150 | LiDAR-free | 498 | 498 | 67.3 [56.7, 76.8]% | 0.866 [0.621, 1.651] |
| night | car | Metric3D head150 primary | LiDAR-free | 498 | 498 | 76.9 [68.1, 85.3]% | 0.648 [0.491, 0.960] |
| night | car | Metric3D head700 curve | LiDAR-free | 498 | 498 | 77.7 [66.5, 86.0]% | 0.667 [0.522, 1.059] |
| night | car | PGD R1 | LiDAR-free | 498 | 473 | 67.7 [58.4, 77.5]% | 0.754 [0.524, 1.232] |
| night | car | FCOS3D R1 | LiDAR-free | 498 | 478 | 66.7 [56.6, 78.4]% | 0.917 [0.710, 1.283] |
| night | car | vggt/lidar fixed offset | LiDAR | 498 | 498 | 58.0 [49.2, 67.4]% | 1.358 [1.018, 2.061] |
| night | car | cut3r/lidar fixed offset | LiDAR | 498 | 498 | 53.0 [45.5, 61.0]% | 1.706 [1.153, 2.990] |
| night | car | mast3r/lidar fixed offset | LiDAR | 498 | 498 | 40.6 [26.0, 55.4]% | 3.187 [1.609, 6.350] |
| night | car | monst3r/lidar fixed offset | LiDAR | 498 | 498 | 42.2 [33.5, 51.0]% | 2.880 [1.941, 4.358] |
| night | car | pi3/lidar fixed offset | LiDAR | 498 | 498 | 60.4 [48.5, 72.3]% | 1.177 [0.932, 2.273] |
| night | car | unidepth_v2/native fixed offset | LiDAR-free | 498 | 498 | 63.3 [50.8, 74.3]% | 1.013 [0.702, 1.902] |
| night | car | lidar_oracle/native S2 geometric rule | LiDAR | 498 | 474 | 75.9 [67.8, 84.8]% | 0.502 [0.442, 0.606] |
| night | pedestrian | UniDepth head150 | LiDAR-free | 10 † | 10 † | 50.0 [20.0, 100.0]% † | 2.351 [0.477, 3.688] † |
| night | pedestrian | Metric3D head150 primary | LiDAR-free | 10 † | 10 † | 40.0 [0.0, 100.0]% † | 2.291 [0.705, 2.898] † |
| night | pedestrian | Metric3D head700 curve | LiDAR-free | 10 † | 10 † | 70.0 [40.0, 100.0]% † | 1.861 [0.485, 2.675] † |
| night | pedestrian | PGD R1 | LiDAR-free | 10 † | 9 † | 40.0 [0.0, 66.7]% † | 2.531 [1.713, 5.781] † |
| night | pedestrian | FCOS3D R1 | LiDAR-free | 10 † | 9 † | 40.0 [0.0, 66.7]% † | 2.353 [1.512, 4.544] † |
| night | pedestrian | vggt/lidar fixed offset | LiDAR | 10 † | 10 † | 30.0 [0.0, 40.0]% † | 2.332 [2.104, 5.385] † |
| night | pedestrian | cut3r/lidar fixed offset | LiDAR | 10 † | 10 † | 50.0 [0.0, 100.0]% † | 1.537 [0.641, 3.172] † |
| night | pedestrian | mast3r/lidar fixed offset | LiDAR | 10 † | 10 † | 30.0 [0.0, 40.0]% † | 4.269 [3.573, 5.095] † |
| night | pedestrian | monst3r/lidar fixed offset | LiDAR | 10 † | 10 † | 10.0 [0.0, 20.0]% † | 4.223 [2.653, 6.907] † |
| night | pedestrian | pi3/lidar fixed offset | LiDAR | 10 † | 10 † | 50.0 [0.0, 100.0]% † | 2.184 [0.410, 6.757] † |
| night | pedestrian | unidepth_v2/native fixed offset | LiDAR-free | 10 † | 10 † | 40.0 [0.0, 100.0]% † | 4.489 [1.447, 8.132] † |
| night | pedestrian | lidar_oracle/native S2 geometric rule | LiDAR | 10 † | 10 † | 80.0 [0.0, 100.0]% † | 0.431 [0.394, 8.611] † |

Paired contrasts compare Metric3D and PGD R1 on the same objects within each condition; no night-minus-day or rain-minus-day contrast is labelled paired.

| condition | class | head minus PGD R1 | N GT | paired R@2 difference pp |
|---|---|---|---|---|
| day_clear | car | Metric3D head150 primary | 4056 | 9.7 [7.6, 11.6]% |
| day_clear | car | Metric3D head700 curve | 4056 | 10.7 [8.2, 13.1]% |
| day_clear | pedestrian | Metric3D head150 primary | 2046 | 11.0 [8.5, 13.9]% |
| day_clear | pedestrian | Metric3D head700 curve | 2046 | 12.6 [10.2, 15.5]% |
| rain | car | Metric3D head150 primary | 1213 | 12.9 [8.4, 17.4]% |
| rain | car | Metric3D head700 curve | 1213 | 14.3 [9.5, 19.4]% |
| rain | pedestrian | Metric3D head150 primary | 87 | 26.4 [17.6, 32.8]% |
| rain | pedestrian | Metric3D head700 curve | 87 | 25.3 [17.8, 32.0]% |
| night | car | Metric3D head150 primary | 498 | 9.2 [4.8, 14.4]% |
| night | car | Metric3D head700 curve | 498 | 10.0 [1.9, 16.8]% |
| night | pedestrian | Metric3D head150 primary | 10 † | 0.0 [-20.0, 33.3]% † |
| night | pedestrian | Metric3D head700 curve | 10 † | 30.0 [0.0, 100.0]% † |

## N3. End-to-end detection

H's training-selected box threshold is 015 (0.15); Metric3D and UniDepth both use 150-scene detector-mask-trained heads and learned confidence. Duplicate radii are M=0, H=0 m, fixed from training. Cached per-image TP/FP/ignore assignments are retained; confidence-ranked AP is recomputed within each condition using the frozen S4 range/ignore/AP rules. All GT objects remain in each denominator. All end-to-end rows are LiDAR-free at inference.

| condition | class | method | N GT | AP@2 | recall at precision 0.7 |
|---|---|---|---|---|---|
| day_clear | car | Metric3D pipeline150 | 4056 | 72.3 [68.2, 75.8]% | 76.8% |
| day_clear | car | UniDepth pipeline150 | 4056 | 66.8 [62.8, 70.8]% | 72.1% |
| day_clear | car | PGD | 4056 | 69.6 [65.7, 73.1]% | 72.1% |
| day_clear | car | FCOS3D | 4056 | 65.3 [61.4, 69.3]% | 69.9% |
| day_clear | pedestrian | Metric3D pipeline150 | 2046 | 63.7 [58.0, 69.7]% | 73.3% |
| day_clear | pedestrian | UniDepth pipeline150 | 2046 | 57.1 [50.9, 64.0]% | 64.7% |
| day_clear | pedestrian | PGD | 2046 | 49.7 [43.7, 55.5]% | 49.2% |
| day_clear | pedestrian | FCOS3D | 2046 | 47.0 [40.2, 53.2]% | 43.9% |
| rain | car | Metric3D pipeline150 | 1213 | 71.9 [65.1, 76.8]% | 77.9% |
| rain | car | UniDepth pipeline150 | 1213 | 63.6 [55.7, 69.6]% | 69.7% |
| rain | car | PGD | 1213 | 68.7 [59.9, 75.5]% | 71.2% |
| rain | car | FCOS3D | 1213 | 62.6 [54.0, 69.7]% | 65.6% |
| rain | pedestrian | Metric3D pipeline150 | 87 | 42.5 [28.2, 59.1]% | 50.6% |
| rain | pedestrian | UniDepth pipeline150 | 87 | 33.7 [21.2, 48.1]% | 40.2% |
| rain | pedestrian | PGD | 87 | 18.5 [11.7, 30.5]% | 14.9% |
| rain | pedestrian | FCOS3D | 87 | 16.5 [9.3, 32.9]% | 12.6% |
| night | car | Metric3D pipeline150 | 498 | 62.3 [48.7, 74.2]% | 66.5% |
| night | car | UniDepth pipeline150 | 498 | 53.7 [39.9, 66.1]% | 59.8% |
| night | car | PGD | 498 | 63.6 [49.9, 76.1]% | 66.9% |
| night | car | FCOS3D | 498 | 59.9 [47.1, 73.1]% | 65.3% |
| night | pedestrian | Metric3D pipeline150 | 10 † | 29.4 [0.0, 92.0]% † | 40.0% † |
| night | pedestrian | UniDepth pipeline150 | 10 † | 25.8 [0.0, 81.5]% † | 40.0% † |
| night | pedestrian | PGD | 10 † | 21.1 [0.0, 45.6]% † | 40.0% † |
| night | pedestrian | FCOS3D | 10 † | 8.4 [0.0, 45.9]% † | 10.0% † |

Detector-mask coverage uses the cached H/G4 implementation of the 2D R2 criterion: same-class prompt-box versus oracle-mask bounding-box IoU >=0.3, with a nonempty SAM mask, at the selected threshold. F's trained-3D-detector R2 uses the projected 3D-box rectangle. Missing-mask shares below are common to the two head pipelines and are measured before any head correction or suppression.

| condition | class | N GT | without associated detector mask | missing share |
|---|---|---|---|---|
| day_clear | car | 4056 | 138 | 3.4 [2.2, 4.8]% |
| day_clear | pedestrian | 2046 | 262 | 12.8 [9.9, 16.5]% |
| rain | car | 1213 | 40 | 3.3 [1.7, 5.4]% |
| rain | pedestrian | 87 | 26 | 29.9 [17.5, 40.6]% |
| night | car | 498 | 60 | 12.0 [5.2, 20.8]% |
| night | pedestrian | 10 † | 2 † | 20.0 [0.0, 100.0]% † |

## Cached model availability

| method | cached clips / 2887 | status |
|---|---|---|
| vggt/lidar fixed offset | 2887 | complete cached clip support; missing object estimates count as misses |
| cut3r/lidar fixed offset | 2887 | complete cached clip support; missing object estimates count as misses |
| mast3r/lidar fixed offset | 2887 | complete cached clip support; missing object estimates count as misses |
| monst3r/lidar fixed offset | 2887 | complete cached clip support; missing object estimates count as misses |
| pi3/lidar fixed offset | 2887 | complete cached clip support; missing object estimates count as misses |
| unidepth_v2/native fixed offset | 2887 | complete cached clip support; missing object estimates count as misses |
| lidar_oracle/native S2 geometric rule | 2887 | complete cached clip support; missing object estimates count as misses |
