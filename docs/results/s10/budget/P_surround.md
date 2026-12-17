# Official six-camera nuScenes centre-distance AP

Full official val:6019 samples; detection_cvpr_2019 class ranges, GT filtering and 500-box cap unchanged. Only car/pedestrian AP is reported. Every point agrees with the devkit within 0.1 percentage point. 95% scene bootstrap:1000 draws,seed0; paired draws shared across methods. Point-only submissions use dummy size/rotation/velocity/attributes, so no NDS or box-quality claim is made.

| method | class | AP.5 | AP1 | AP2 | AP4 | mean |
|---|---|---|---|---|---|---|
| fcos3d | car | 11.9 [10.5, 13.4]% | 37.0 [34.7, 39.2]% | 65.1 [63.2, 67.0]% | 80.7 [78.8, 82.3]% | 48.7 [47.1, 50.2]% |
| fcos3d | pedestrian | 9.2 [7.8, 10.6]% | 30.1 [27.5, 32.3]% | 54.4 [51.3, 57.0]% | 70.8 [67.7, 73.3]% | 41.1 [38.8, 43.1]% |
| pgd | car | 17.2 [15.5, 19.0]% | 45.0 [42.7, 47.0]% | 70.3 [68.4, 71.9]% | 82.8 [81.3, 84.0]% | 53.8 [52.2, 55.3]% |
| pgd | pedestrian | 10.6 [9.0, 12.2]% | 33.0 [30.3, 35.4]% | 56.9 [53.7, 59.3]% | 72.1 [69.0, 74.5]% | 43.1 [40.8, 45.2]% |
| sparse4dv3 | car | 38.7 [35.6, 41.7]% | 64.4 [61.8, 66.9]% | 79.0 [77.0, 80.9]% | 85.1 [83.3, 86.8]% | 66.8 [64.7, 69.0]% |
| sparse4dv3 | pedestrian | 22.2 [19.4, 25.0]% | 50.7 [47.4, 53.7]% | 71.0 [68.0, 73.7]% | 80.0 [77.0, 82.5]% | 56.0 [53.3, 58.4]% |
| P1_150 | car | 8.0 [6.5, 9.7]% | 32.2 [29.4, 35.2]% | 55.8 [53.2, 58.3]% | 68.0 [66.1, 70.2]% | 41.0 [38.9, 43.3]% |
| P1_150 | pedestrian | 14.7 [12.8, 16.6]% | 37.0 [34.2, 39.2]% | 56.4 [54.0, 58.8]% | 67.1 [64.3, 69.4]% | 43.8 [41.6, 45.9]% |
| P1_700 | car | 8.5 [7.0, 10.4]% | 32.7 [29.9, 35.8]% | 56.1 [53.4, 58.6]% | 67.9 [65.8, 70.0]% | 41.3 [39.1, 43.6]% |
| P1_700 | pedestrian | 15.4 [13.5, 17.7]% | 38.4 [35.9, 41.0]% | 57.9 [55.3, 60.1]% | 67.8 [65.2, 70.2]% | 44.9 [42.7, 47.1]% |
| P2 | car | 10.7 [8.9, 12.8]% | 36.8 [33.9, 40.0]% | 62.1 [59.4, 64.8]% | 74.7 [72.4, 76.8]% | 46.1 [43.7, 48.4]% |
| P2 | pedestrian | 14.9 [12.9, 17.0]% | 37.9 [35.5, 40.6]% | 58.5 [55.9, 61.1]% | 69.2 [66.2, 71.6]% | 45.1 [42.9, 47.3]% |

## P2 minus other methods

| reference | class | threshold | paired AP difference pp |
|---|---|---|---|
| fcos3d | car | 0.5 | -1.2 [-2.9, 0.4]% |
| fcos3d | car | 1.0 | -0.1 [-2.6, 2.5]% |
| fcos3d | car | 2.0 | -3.1 [-5.0, -1.2]% |
| fcos3d | car | 4.0 | -6.0 [-7.4, -4.6]% |
| fcos3d | car | mean | -2.6 [-4.2, -0.9]% |
| fcos3d | pedestrian | 0.5 | 5.7 [4.2, 7.2]% |
| fcos3d | pedestrian | 1.0 | 7.9 [6.1, 10.1]% |
| fcos3d | pedestrian | 2.0 | 4.0 [2.3, 6.0]% |
| fcos3d | pedestrian | 4.0 | -1.6 [-3.5, -0.1]% |
| fcos3d | pedestrian | mean | 4.0 [2.7, 5.5]% |
| pgd | car | 0.5 | -6.5 [-8.2, -4.7]% |
| pgd | car | 1.0 | -8.1 [-10.5, -5.7]% |
| pgd | car | 2.0 | -8.2 [-10.2, -6.0]% |
| pgd | car | 4.0 | -8.1 [-9.5, -6.6]% |
| pgd | car | mean | -7.7 [-9.3, -6.0]% |
| pgd | pedestrian | 0.5 | 4.2 [2.9, 5.8]% |
| pgd | pedestrian | 1.0 | 4.9 [3.4, 7.2]% |
| pgd | pedestrian | 2.0 | 1.6 [-0.1, 3.9]% |
| pgd | pedestrian | 4.0 | -2.9 [-4.8, -1.3]% |
| pgd | pedestrian | mean | 2.0 [0.5, 3.7]% |
| sparse4dv3 | car | 0.5 | -28.0 [-31.3, -24.7]% |
| sparse4dv3 | car | 1.0 | -27.6 [-31.3, -24.5]% |
| sparse4dv3 | car | 2.0 | -17.0 [-19.2, -14.6]% |
| sparse4dv3 | car | 4.0 | -10.4 [-12.0, -8.9]% |
| sparse4dv3 | car | mean | -20.7 [-23.2, -18.5]% |
| sparse4dv3 | pedestrian | 0.5 | -7.4 [-9.6, -5.1]% |
| sparse4dv3 | pedestrian | 1.0 | -12.8 [-15.2, -9.7]% |
| sparse4dv3 | pedestrian | 2.0 | -12.6 [-14.5, -10.3]% |
| sparse4dv3 | pedestrian | 4.0 | -10.8 [-12.8, -9.0]% |
| sparse4dv3 | pedestrian | mean | -10.9 [-12.7, -8.9]% |
| P1_150 | car | 0.5 | 2.8 [1.9, 3.7]% |
| P1_150 | car | 1.0 | 4.6 [3.6, 5.6]% |
| P1_150 | car | 2.0 | 6.3 [5.7, 7.0]% |
| P1_150 | car | 4.0 | 6.7 [5.9, 7.2]% |
| P1_150 | car | mean | 5.1 [4.5, 5.7]% |
| P1_150 | pedestrian | 0.5 | 0.1 [-0.5, 1.0]% |
| P1_150 | pedestrian | 1.0 | 0.9 [0.3, 2.2]% |
| P1_150 | pedestrian | 2.0 | 2.1 [1.2, 3.1]% |
| P1_150 | pedestrian | 4.0 | 2.1 [0.9, 3.2]% |
| P1_150 | pedestrian | mean | 1.3 [0.7, 2.1]% |
| P1_700 | car | 0.5 | 2.2 [1.4, 3.0]% |
| P1_700 | car | 1.0 | 4.1 [3.1, 5.1]% |
| P1_700 | car | 2.0 | 6.0 [5.4, 6.7]% |
| P1_700 | car | 4.0 | 6.8 [6.1, 7.3]% |
| P1_700 | car | mean | 4.8 [4.2, 5.3]% |
| P1_700 | pedestrian | 0.5 | -0.6 [-1.3, -0.0]% |
| P1_700 | pedestrian | 1.0 | -0.5 [-1.3, 0.5]% |
| P1_700 | pedestrian | 2.0 | 0.5 [-0.1, 1.8]% |
| P1_700 | pedestrian | 4.0 | 1.4 [0.0, 2.3]% |
| P1_700 | pedestrian | mean | 0.2 [-0.5, 1.0]% |

## CAM_FRONT conversion: unchanged F R1 and G/F2

| method | class | N GT | R1 R@2 | AP@2 | recall/P.7 | conversion deltas AP/R1 (pp) |
|---|---|---|---|---|---|---|
| fcos3d | car | 5767 | 69.0 [66.4, 71.9]% | 66.195% | 74.649% | +1.966 / -1.405 |
| fcos3d | pedestrian | 2143 | 64.9 [60.7, 68.5]% | 54.015% | 57.303% | +8.586 / -2.473 |
| pgd | car | 5767 | 69.9 [66.9, 72.9]% | 71.885% | 78.429% | +3.133 / -0.902 |
| pgd | pedestrian | 2143 | 66.4 [62.4, 70.2]% | 57.171% | 60.943% | +8.895 / -2.100 |
| sparse4dv3 | car | 5767 | 71.6 [68.7, 74.4]% | 76.272% | 77.267% | NA |
| sparse4dv3 | pedestrian | 2143 | 63.9 [59.6, 68.1]% | 60.908% | 60.709% | NA |
| Metric3D150 (cached F1/F2 rows) | car | 5767 | 81.1 [79.0, 83.3]% | 71.293% | 76.140% | NA |
| Metric3D150 (cached F1/F2 rows) | pedestrian | 2143 | 80.0 [76.8, 83.4]% | 63.187% | 72.049% | NA |
| Metric3D700 (cached F1/F2 rows) | car | 5767 | 82.2 [80.0, 84.2]% | 72.875% | 77.735% | NA |
| Metric3D700 (cached F1/F2 rows) | pedestrian | 2143 | 81.7 [78.1, 84.9]% | 63.505% | 71.955% | NA |

PGD/FCOS3D conversion deltas compare six-camera-file front projections with cached native CAM_FRONT rows. Cross-camera suppression may change these values. Paired head-minus-reference R1 results are in front_protocol.json.

## Training, cameras, frames and backbone

| method | nuScenes 3D-box training | cameras / RGB frames | backbone / supplied metadata |
|---|---|---|---|
| fcos3d | not supplied by reference stream | 6 / 1 | R101-DCN |
| pgd | not supplied by reference stream | 6 / 1 | R101-DCN |
| sparse4dv3 | not supplied by reference stream | 6 / causal recurrent keyframe bank; max gap 2 seconds | ResNet-50 |
| P1_150 | nuScenes 3D boxes: yes, head only; frozen depth/Grounding DINO/SAM2 | 6 / 1 | Frozen Metric3D v2: {"model": "Metric3D v2", "backbone_size": "not supplied; see S16 checkpoint metadata"} |
| P1_700 | nuScenes 3D boxes: yes, head only; frozen depth/Grounding DINO/SAM2 | 6 / 1 | Frozen Metric3D v2: {"model": "Metric3D v2", "backbone_size": "not supplied; see S16 checkpoint metadata"} |
| P2 | nuScenes 3D boxes: yes, head only; frozen depth/Grounding DINO/SAM2 | 6 / 1 | Frozen Metric3D v2: {"model": "Metric3D v2", "backbone_size": "not supplied; see S16 checkpoint metadata"} |

GT positive control: {"pass_control":true,"AP":1.0,"samples":6019,"classes":["car","pedestrian"]}


CAM_FRONT 2887-clip regression: {"pass_control":true,"controls":{"P1_150":{"car":{"delta_AP2":0.0,"delta_R_P07":0.0},"pedestrian":{"delta_AP2":0.0,"delta_R_P07":0.0}},"P1_700":{"car":{"delta_AP2":0.0,"delta_R_P07":0.0},"pedestrian":{"delta_AP2":0.0,"delta_R_P07":0.0}}},"tolerance_percentage_points":0.1}


Training-only globally dropped columns: {"log_ratio_iqr": ["CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"], "ground_inlier_share": ["CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"], "ego_frames_used": ["CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"], "focal_pred_over_true": ["CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"], "fusion_n": ["CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"], "fusion_log_spread": ["CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"]}

P1 applies the frozen CAM_FRONT detector-mask-trained 150/700-scene Metric3D heads unchanged to every camera; no duplicate suppression. P2 uses six-camera traincal detector masks, five grouped folds, and a training-only cross-camera radius in {0,.5,1,2} m. Both use native Metric3D depth and CAN speed; global aggregation uses each camera's dataset ego pose (odometry upper-bound alignment). Sizes are fixed dummy car1.8x4x1.5/ped.6x.6x1.7m; rotation identity, velocity0 and fixed attributes. Only centre-distance AP is meaningful. The standard top500 cap per sample remains. Six-camera oracle-val R@2 is omitted: no complete reusable oracle-mask set; generating36114 additional masks is outside the fast optional path. Traincal oracle masks are reused from G1 where packed masks exist, otherwise generated with frozen SAM2 GT-box prompts. Reference arrivals after 2026-12-15 13:00 Asia/Shanghai are excluded from this fixed deadline snapshot.

P2 frozen training choice: 150 traincal scenes / 36192 images, six cameras; box threshold 0.15, cross-camera-only duplicate radius 2.0 m selected by grouped training OOF AP@2 before val. Globally dropped undefined inputs: log_ratio_iqr, ground_inlier_share, ego_frames_used, focal_pred_over_true, fusion_n, fusion_log_spread.
