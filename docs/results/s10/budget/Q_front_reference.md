# Front-camera detector references with standard post-processing

Native CAM_FRONT outputs already received the released model's per-image post-NMS test path (PGD score floor0.01,FCOS3D0.05,max200/image), and geometry/det3d.py only converted their gravity centres without invoking the nuScenes camera formatter. The official six-camera files additionally received the formatter's class-range filtering and stricter class-wise rotated BEV NMS; nms_front applies that exact installed second NMS to CAM_FRONT alone, retaining original coordinates and testing its effect separately from six-camera inputs/serialization.

Installed NuScenesMetric._format_camera_bbox -> `mmdet3d.models.layers.box3d_multiclass_nms` / `installed nms_bev -> mmcv.ops.nms_rotated, CPU tensors`; MMDetection3D1.4.0,MMCV2.2.0,Torch2.5.1+cu124. Exact installed configuration: `{'use_rotate_nms': True, 'nms_across_levels': False, 'nms_pre': 4096, 'nms_thr': 0.05, 'score_thr': 0.01, 'min_bbox_size': 0, 'max_per_frame': 500}`. All tensors stay on CPU. The standard ego-range filter precedes NMS; selected original objects are retained by index.

Native released per-image test configurations: `{'pgd': {'use_rotate_nms': True, 'nms_across_levels': False, 'nms_pre': 1000, 'nms_thr': 0.8, 'score_thr': 0.01, 'min_bbox_size': 0, 'max_per_img': 200}, 'fcos3d': {'use_rotate_nms': True, 'nms_across_levels': False, 'nms_pre': 1000, 'nms_thr': 0.8, 'score_thr': 0.05, 'min_bbox_size': 0, 'max_per_img': 200}}`.

Full unchanged front protocol:2887 frames/150 scenes;5767 cars within50m,2143 pedestrians within40m. Frozen S4 matching/ignore/AP; 95% scene bootstrap1000 draws,seed0,shared across methods. Raw reproduces all four cached F AP values and recall/P.7 exactly. Our Metric3D detector-mask pipelines remain unchanged at training-selected t=.15,radius0; applying another BEV suppression to them would require training-scene selection and is not performed on val.

The planner fixes nms_front as the detector reference for the end-to-end report; official is a separate check.

## Tasks1–3: headline AP@2

| method | class | N GT | AP@2 [95%] | recall/P.7 [95%] |
|---|---|---|---|---|
| pgd/raw | car | 5767 | 68.8 [65.5, 71.9]% | 71.6 [67.8, 75.0]% |
| pgd/raw | pedestrian | 2143 | 48.3 [42.5, 53.4]% | 47.7 [40.2, 53.6]% |
| pgd/nms_front | car | 5767 | 72.7 [69.5, 75.6]% | 79.1 [76.2, 81.7]% |
| pgd/nms_front | pedestrian | 2143 | 57.7 [51.9, 62.6]% | 62.9 [56.0, 67.8]% |
| pgd/official | car | 5767 | 71.9 [68.6, 74.9]% | 78.4 [75.3, 81.2]% |
| pgd/official | pedestrian | 2143 | 57.2 [51.9, 62.1]% | 60.9 [52.8, 66.8]% |
| fcos3d/raw | car | 5767 | 64.2 [60.6, 67.7]% | 68.6 [64.9, 71.8]% |
| fcos3d/raw | pedestrian | 2143 | 45.4 [39.2, 51.5]% | 42.5 [35.4, 48.9]% |
| fcos3d/nms_front | car | 5767 | 68.2 [64.6, 71.3]% | 76.0 [72.7, 78.9]% |
| fcos3d/nms_front | pedestrian | 2143 | 54.2 [47.6, 60.1]% | 58.3 [48.3, 63.8]% |
| fcos3d/official | car | 5767 | 66.2 [62.8, 69.5]% | 74.6 [71.5, 77.7]% |
| fcos3d/official | pedestrian | 2143 | 54.0 [47.8, 59.6]% | 57.3 [44.5, 63.8]% |
| sparse4dv3/official | car | 5767 | 76.3 [73.1, 79.0]% | 77.3 [74.1, 80.0]% |
| sparse4dv3/official | pedestrian | 2143 | 60.9 [55.1, 67.0]% | 60.7 [55.0, 66.8]% |
| Metric3D/150 | car | 5767 | 71.3 [68.2, 74.2]% | 76.1 [73.1, 79.0]% |
| Metric3D/150 | pedestrian | 2143 | 63.2 [57.0, 68.6]% | 72.0 [65.7, 76.8]% |
| Metric3D/700 | car | 5767 | 72.9 [69.7, 75.9]% | 77.7 [74.6, 80.6]% |
| Metric3D/700 | pedestrian | 2143 | 63.5 [57.7, 69.4]% | 72.0 [66.3, 76.7]% |

## All fixed distances and prediction counts

| method | class | AP.5 | AP1 | AP2 | AP4 | R/P.7 | outputs before range/frame | outputs after range/frame | N after range |
|---|---|---|---|---|---|---|---|---|---|
| pgd/raw | car | 18.8 [15.9, 21.8]% | 45.5 [41.5, 49.2]% | 68.8 [65.5, 71.9]% | 80.9 [78.7, 83.1]% | 71.6 [67.8, 75.0]% | 43.583 | 17.387 | 50195 |
| pgd/raw | pedestrian | 5.9 [3.6, 8.4]% | 24.4 [19.6, 29.4]% | 48.3 [42.5, 53.4]% | 61.6 [57.0, 65.6]% | 47.7 [40.2, 53.6]% | 27.548 | 15.921 | 45964 |
| pgd/nms_front | car | 16.9 [14.3, 19.8]% | 45.0 [41.0, 48.5]% | 72.7 [69.5, 75.6]% | 87.1 [84.9, 89.1]% | 79.1 [76.2, 81.7]% | 4.731 | 4.731 | 13658 |
| pgd/nms_front | pedestrian | 7.9 [5.2, 11.1]% | 31.0 [25.8, 36.4]% | 57.7 [51.9, 62.6]% | 74.8 [70.1, 78.9]% | 62.9 [56.0, 67.8]% | 3.727 | 3.727 | 10759 |
| pgd/official | car | 14.4 [11.7, 17.0]% | 42.3 [38.6, 46.1]% | 71.9 [68.6, 74.9]% | 86.8 [84.8, 88.9]% | 78.4 [75.3, 81.2]% | 5.207 | 5.149 | 14865 |
| pgd/official | pedestrian | 9.1 [6.2, 12.5]% | 31.2 [25.6, 36.6]% | 57.2 [51.9, 62.1]% | 73.7 [69.5, 77.4]% | 60.9 [52.8, 66.8]% | 4.633 | 4.579 | 13221 |
| fcos3d/raw | car | 12.6 [10.6, 14.8]% | 36.2 [32.8, 39.5]% | 64.2 [60.6, 67.7]% | 78.1 [75.6, 80.6]% | 68.6 [64.9, 71.8]% | 35.393 | 18.236 | 52648 |
| fcos3d/raw | pedestrian | 6.1 [4.2, 8.5]% | 22.8 [18.0, 27.9]% | 45.4 [39.2, 51.5]% | 61.2 [56.3, 66.1]% | 42.5 [35.4, 48.9]% | 20.621 | 11.077 | 31978 |
| fcos3d/nms_front | car | 10.4 [8.6, 12.4]% | 34.7 [31.5, 37.9]% | 68.2 [64.6, 71.3]% | 85.3 [83.1, 87.5]% | 76.0 [72.7, 78.9]% | 4.858 | 4.858 | 14024 |
| fcos3d/nms_front | pedestrian | 8.9 [6.7, 11.6]% | 28.1 [22.9, 33.8]% | 54.2 [47.6, 60.1]% | 73.5 [68.7, 77.9]% | 58.3 [48.3, 63.8]% | 3.005 | 3.005 | 8676 |
| fcos3d/official | car | 8.6 [6.9, 10.7]% | 33.2 [29.9, 36.7]% | 66.2 [62.8, 69.5]% | 85.3 [83.1, 87.5]% | 74.6 [71.5, 77.7]% | 5.207 | 5.151 | 14872 |
| fcos3d/official | pedestrian | 8.5 [6.2, 11.3]% | 28.9 [24.0, 34.1]% | 54.0 [47.8, 59.6]% | 72.2 [67.6, 76.4]% | 57.3 [44.5, 63.8]% | 3.598 | 3.554 | 10260 |
| sparse4dv3/official | car | 21.9 [17.8, 26.4]% | 52.3 [48.2, 56.4]% | 76.3 [73.1, 79.0]% | 85.5 [83.2, 87.5]% | 77.3 [74.1, 80.0]% | 23.035 | 22.778 | 65759 |
| sparse4dv3/official | pedestrian | 13.4 [8.7, 20.1]% | 36.8 [30.0, 43.8]% | 60.9 [55.1, 67.0]% | 74.2 [69.1, 78.7]% | 60.7 [55.0, 66.8]% | 12.650 | 12.461 | 35976 |
| Metric3D/150 | car | 13.5 [10.7, 16.7]% | 41.7 [37.5, 45.7]% | 71.3 [68.2, 74.2]% | 84.9 [82.5, 87.3]% | 76.1 [73.1, 79.0]% | NA (cached pipeline) | 4.802 | 13863 |
| Metric3D/150 | pedestrian | 12.2 [8.1, 16.2]% | 36.5 [30.6, 42.9]% | 63.2 [57.0, 68.6]% | 74.4 [69.3, 78.9]% | 72.0 [65.7, 76.8]% | NA (cached pipeline) | 0.977 | 2821 |
| Metric3D/700 | car | 14.9 [11.7, 18.3]% | 44.7 [40.4, 48.9]% | 72.9 [69.7, 75.9]% | 85.9 [83.5, 88.4]% | 77.7 [74.6, 80.6]% | NA (cached pipeline) | 5.182 | 14959 |
| Metric3D/700 | pedestrian | 12.9 [8.7, 17.4]% | 38.4 [32.8, 44.5]% | 63.5 [57.7, 69.4]% | 75.2 [70.1, 79.7]% | 72.0 [66.3, 76.7]% | NA (cached pipeline) | 1.006 | 2904 |

## Paired pipeline minus each detector variant (percentage points)

| head scenes | reference | class | distance m | delta AP [95%] |
|---|---|---|---|---|
| 150 | pgd/raw | car | 0.5 | -5.2 [-7.9, -2.5]% |
| 150 | pgd/raw | car | 1.0 | -3.9 [-7.4, -0.6]% |
| 150 | pgd/raw | car | 2.0 | 2.5 [0.2, 5.0]% |
| 150 | pgd/raw | car | 4.0 | 4.0 [2.6, 5.6]% |
| 150 | pgd/raw | pedestrian | 0.5 | 6.4 [3.4, 9.2]% |
| 150 | pgd/raw | pedestrian | 1.0 | 12.1 [7.8, 16.3]% |
| 150 | pgd/raw | pedestrian | 2.0 | 14.9 [10.2, 19.4]% |
| 150 | pgd/raw | pedestrian | 4.0 | 12.8 [9.0, 16.4]% |
| 150 | pgd/nms_front | car | 0.5 | -3.4 [-5.9, -0.6]% |
| 150 | pgd/nms_front | car | 1.0 | -3.3 [-7.1, 0.2]% |
| 150 | pgd/nms_front | car | 2.0 | -1.4 [-4.2, 1.3]% |
| 150 | pgd/nms_front | car | 4.0 | -2.2 [-3.8, -0.5]% |
| 150 | pgd/nms_front | pedestrian | 0.5 | 4.3 [1.5, 6.9]% |
| 150 | pgd/nms_front | pedestrian | 1.0 | 5.5 [0.9, 10.3]% |
| 150 | pgd/nms_front | pedestrian | 2.0 | 5.5 [1.1, 9.8]% |
| 150 | pgd/nms_front | pedestrian | 4.0 | -0.5 [-3.2, 2.2]% |
| 150 | pgd/official | car | 0.5 | -0.9 [-3.3, 1.8]% |
| 150 | pgd/official | car | 1.0 | -0.6 [-4.8, 3.1]% |
| 150 | pgd/official | car | 2.0 | -0.6 [-3.5, 2.5]% |
| 150 | pgd/official | car | 4.0 | -2.0 [-3.6, -0.4]% |
| 150 | pgd/official | pedestrian | 0.5 | 3.2 [-0.2, 6.0]% |
| 150 | pgd/official | pedestrian | 1.0 | 5.4 [0.4, 10.3]% |
| 150 | pgd/official | pedestrian | 2.0 | 6.0 [1.4, 10.6]% |
| 150 | pgd/official | pedestrian | 4.0 | 0.6 [-2.2, 3.5]% |
| 150 | fcos3d/raw | car | 0.5 | 1.0 [-1.5, 3.7]% |
| 150 | fcos3d/raw | car | 1.0 | 5.5 [1.5, 9.0]% |
| 150 | fcos3d/raw | car | 2.0 | 7.1 [4.5, 9.7]% |
| 150 | fcos3d/raw | car | 4.0 | 6.7 [5.0, 8.7]% |
| 150 | fcos3d/raw | pedestrian | 0.5 | 6.1 [2.9, 9.0]% |
| 150 | fcos3d/raw | pedestrian | 1.0 | 13.8 [9.4, 18.1]% |
| 150 | fcos3d/raw | pedestrian | 2.0 | 17.8 [13.1, 22.1]% |
| 150 | fcos3d/raw | pedestrian | 4.0 | 13.1 [9.8, 16.2]% |
| 150 | fcos3d/nms_front | car | 0.5 | 3.1 [0.7, 5.7]% |
| 150 | fcos3d/nms_front | car | 1.0 | 7.0 [2.7, 10.7]% |
| 150 | fcos3d/nms_front | car | 2.0 | 3.1 [0.1, 6.1]% |
| 150 | fcos3d/nms_front | car | 4.0 | -0.5 [-2.5, 1.6]% |
| 150 | fcos3d/nms_front | pedestrian | 0.5 | 3.3 [0.1, 6.3]% |
| 150 | fcos3d/nms_front | pedestrian | 1.0 | 8.4 [3.9, 13.4]% |
| 150 | fcos3d/nms_front | pedestrian | 2.0 | 8.9 [4.6, 13.6]% |
| 150 | fcos3d/nms_front | pedestrian | 4.0 | 0.8 [-1.6, 3.1]% |
| 150 | fcos3d/official | car | 0.5 | 4.9 [2.5, 7.5]% |
| 150 | fcos3d/official | car | 1.0 | 8.5 [4.0, 12.3]% |
| 150 | fcos3d/official | car | 2.0 | 5.1 [1.7, 8.2]% |
| 150 | fcos3d/official | car | 4.0 | -0.4 [-2.4, 1.5]% |
| 150 | fcos3d/official | pedestrian | 0.5 | 3.7 [-0.1, 7.0]% |
| 150 | fcos3d/official | pedestrian | 1.0 | 7.6 [3.1, 12.1]% |
| 150 | fcos3d/official | pedestrian | 2.0 | 9.2 [4.8, 13.6]% |
| 150 | fcos3d/official | pedestrian | 4.0 | 2.2 [-0.4, 4.8]% |
| 150 | sparse4dv3/official | car | 0.5 | -8.4 [-11.8, -4.6]% |
| 150 | sparse4dv3/official | car | 1.0 | -10.7 [-14.7, -6.7]% |
| 150 | sparse4dv3/official | car | 2.0 | -5.0 [-7.7, -2.1]% |
| 150 | sparse4dv3/official | car | 4.0 | -0.6 [-2.2, 1.4]% |
| 150 | sparse4dv3/official | pedestrian | 0.5 | -1.1 [-5.9, 2.0]% |
| 150 | sparse4dv3/official | pedestrian | 1.0 | -0.3 [-5.7, 4.5]% |
| 150 | sparse4dv3/official | pedestrian | 2.0 | 2.3 [-2.5, 6.3]% |
| 150 | sparse4dv3/official | pedestrian | 4.0 | 0.2 [-2.6, 3.2]% |
| 700 | pgd/raw | car | 0.5 | -3.9 [-6.8, -1.0]% |
| 700 | pgd/raw | car | 1.0 | -0.8 [-4.2, 2.3]% |
| 700 | pgd/raw | car | 2.0 | 4.1 [2.1, 6.3]% |
| 700 | pgd/raw | car | 4.0 | 5.0 [3.7, 6.7]% |
| 700 | pgd/raw | pedestrian | 0.5 | 7.0 [4.1, 10.1]% |
| 700 | pgd/raw | pedestrian | 1.0 | 14.1 [10.2, 18.0]% |
| 700 | pgd/raw | pedestrian | 2.0 | 15.2 [11.0, 20.0]% |
| 700 | pgd/raw | pedestrian | 4.0 | 13.6 [10.1, 16.9]% |
| 700 | pgd/nms_front | car | 0.5 | -2.1 [-4.8, 0.8]% |
| 700 | pgd/nms_front | car | 1.0 | -0.3 [-3.7, 3.0]% |
| 700 | pgd/nms_front | car | 2.0 | 0.2 [-2.3, 2.8]% |
| 700 | pgd/nms_front | car | 4.0 | -1.1 [-2.7, 0.5]% |
| 700 | pgd/nms_front | pedestrian | 0.5 | 5.0 [2.4, 7.7]% |
| 700 | pgd/nms_front | pedestrian | 1.0 | 7.4 [3.5, 11.6]% |
| 700 | pgd/nms_front | pedestrian | 2.0 | 5.8 [1.8, 10.6]% |
| 700 | pgd/nms_front | pedestrian | 4.0 | 0.3 [-2.4, 2.9]% |
| 700 | pgd/official | car | 0.5 | 0.5 [-2.3, 3.3]% |
| 700 | pgd/official | car | 1.0 | 2.4 [-1.6, 6.1]% |
| 700 | pgd/official | car | 2.0 | 1.0 [-1.6, 3.8]% |
| 700 | pgd/official | car | 4.0 | -0.9 [-2.5, 0.7]% |
| 700 | pgd/official | pedestrian | 0.5 | 3.8 [0.6, 6.8]% |
| 700 | pgd/official | pedestrian | 1.0 | 7.3 [3.1, 11.7]% |
| 700 | pgd/official | pedestrian | 2.0 | 6.3 [2.2, 11.1]% |
| 700 | pgd/official | pedestrian | 4.0 | 1.4 [-1.2, 4.1]% |
| 700 | fcos3d/raw | car | 0.5 | 2.3 [-0.4, 5.0]% |
| 700 | fcos3d/raw | car | 1.0 | 8.5 [4.5, 12.3]% |
| 700 | fcos3d/raw | car | 2.0 | 8.6 [6.3, 11.0]% |
| 700 | fcos3d/raw | car | 4.0 | 7.8 [6.1, 9.7]% |
| 700 | fcos3d/raw | pedestrian | 0.5 | 6.8 [3.5, 9.9]% |
| 700 | fcos3d/raw | pedestrian | 1.0 | 15.7 [11.8, 19.5]% |
| 700 | fcos3d/raw | pedestrian | 2.0 | 18.1 [13.9, 22.8]% |
| 700 | fcos3d/raw | pedestrian | 4.0 | 14.0 [10.9, 16.7]% |
| 700 | fcos3d/nms_front | car | 0.5 | 4.5 [1.8, 7.2]% |
| 700 | fcos3d/nms_front | car | 1.0 | 10.0 [5.8, 14.0]% |
| 700 | fcos3d/nms_front | car | 2.0 | 4.7 [1.9, 7.4]% |
| 700 | fcos3d/nms_front | car | 4.0 | 0.6 [-1.5, 2.8]% |
| 700 | fcos3d/nms_front | pedestrian | 0.5 | 4.0 [0.7, 7.2]% |
| 700 | fcos3d/nms_front | pedestrian | 1.0 | 10.3 [6.4, 14.3]% |
| 700 | fcos3d/nms_front | pedestrian | 2.0 | 9.3 [5.1, 14.4]% |
| 700 | fcos3d/nms_front | pedestrian | 4.0 | 1.6 [-1.0, 4.0]% |
| 700 | fcos3d/official | car | 0.5 | 6.2 [3.3, 9.1]% |
| 700 | fcos3d/official | car | 1.0 | 11.5 [7.0, 15.6]% |
| 700 | fcos3d/official | car | 2.0 | 6.7 [3.6, 9.8]% |
| 700 | fcos3d/official | car | 4.0 | 0.7 [-1.3, 2.5]% |
| 700 | fcos3d/official | pedestrian | 0.5 | 4.4 [0.8, 7.8]% |
| 700 | fcos3d/official | pedestrian | 1.0 | 9.5 [5.7, 13.3]% |
| 700 | fcos3d/official | pedestrian | 2.0 | 9.5 [5.4, 14.3]% |
| 700 | fcos3d/official | pedestrian | 4.0 | 3.0 [0.4, 5.4]% |
| 700 | sparse4dv3/official | car | 0.5 | -7.0 [-10.7, -3.2]% |
| 700 | sparse4dv3/official | car | 1.0 | -7.7 [-11.4, -3.8]% |
| 700 | sparse4dv3/official | car | 2.0 | -3.4 [-5.9, -0.7]% |
| 700 | sparse4dv3/official | car | 4.0 | 0.5 [-1.2, 2.5]% |
| 700 | sparse4dv3/official | pedestrian | 0.5 | -0.5 [-5.1, 3.0]% |
| 700 | sparse4dv3/official | pedestrian | 1.0 | 1.7 [-3.4, 6.0]% |
| 700 | sparse4dv3/official | pedestrian | 2.0 | 2.6 [-1.8, 7.0]% |
| 700 | sparse4dv3/official | pedestrian | 4.0 | 1.0 [-1.9, 3.9]% |

The change nms_front−raw isolates the added standard post-processing on the same cached camera outputs. Official−nms_front also includes the other cameras, global/common-pose serialization and the requested centre-in-front-image filter; it is not solely a suppression effect. Native inputs do not recover boxes below their original model score floors. Output counts include ignored predictions; AP removes the frozen scorer's ignored rows.

## Task4: car weather groups

Day clear111 scenes,rain24,night15; night takes precedence over rain. Differences pair methods on the same resampled scenes within a condition.

| condition | PGD variant | N cars | PGD AP2 [95%] | Metric3D150 minus PGD AP2 pp |
|---|---|---|---|---|
| day_clear | pgd/nms_front | 4056 | 74.0 [70.5, 77.5]% | -1.7 [-4.8, 1.3]% |
| rain | pgd/nms_front | 1213 | 71.5 [63.1, 78.5]% | 0.4 [-6.8, 7.2]% |
| night | pgd/nms_front | 498 | 64.6 [51.4, 76.1]% | -2.3 [-7.2, 2.6]% |
| day_clear | pgd/official | 4056 | 73.6 [70.1, 77.0]% | -1.3 [-4.5, 1.8]% |
| rain | pgd/official | 1213 | 69.8 [61.0, 76.7]% | 2.1 [-5.4, 9.6]% |
| night | pgd/official | 498 | 63.5 [50.0, 74.5]% | -1.2 [-4.5, 2.7]% |

## Task5: one estimate per oracle-mask object (F rule R1)

Highest-scoring same-class projected centre inside the oracle mask; no output means a miss. Metric3D150 here is the cached oracle-mask primary head; AP tables above use the detector-mask-trained end-to-end heads.

| method | class | N GT | R@2 [95%] | no inside-mask output share [95%] | oracle Metric3D150 minus reference R@2 pp |
|---|---|---|---|---|---|
| pgd/nms_front | car | 5767 | 69.8 [66.9, 72.8]% | 11.0 [9.3, 12.9]% | 11.3 [9.5, 13.1]% |
| pgd/nms_front | pedestrian | 2143 | 66.2 [62.2, 70.1]% | 13.4 [10.9, 16.0]% | 13.8 [11.1, 16.8]% |
| fcos3d/nms_front | car | 5767 | 69.1 [66.3, 72.1]% | 10.3 [8.7, 12.0]% | 12.0 [10.0, 13.9]% |
| fcos3d/nms_front | pedestrian | 2143 | 64.3 [60.2, 68.1]% | 14.0 [11.6, 16.4]% | 15.7 [13.5, 18.5]% |
| pgd/official | car | 5767 | 69.9 [66.9, 72.9]% | 10.2 [8.5, 12.1]% | 11.2 [9.4, 13.1]% |
| pgd/official | pedestrian | 2143 | 66.4 [62.4, 70.2]% | 13.3 [10.9, 16.0]% | 13.7 [11.0, 16.7]% |
| fcos3d/official | car | 5767 | 69.0 [66.4, 71.9]% | 9.5 [7.9, 11.2]% | 12.1 [10.2, 14.0]% |
| fcos3d/official | pedestrian | 2143 | 64.9 [60.7, 68.5]% | 13.8 [11.8, 16.2]% | 15.1 [12.8, 18.2]% |
| sparse4dv3/official | car | 5767 | 71.6 [68.7, 74.4]% | 6.5 [5.4, 7.7]% | 9.5 [7.6, 11.6]% |
| sparse4dv3/official | pedestrian | 2143 | 63.9 [59.6, 68.1]% | 11.6 [9.5, 14.2]% | 16.1 [13.0, 19.2]% |

## Task6: precision–recall arrays

`Q_front_reference.json` contains `plot[method][class]` with `recall`, `precision`, `threshold`, and `at_precision` in the existing curve-file format; both nms_front and official PGD/FCOS3D variants are present.
