# Fine-tuned UniDepth V2: traincal head on full val

S14's single-image unidepth_v2_ft uses native scale. Its depth fine-tuning used official train scenes outside traincal and LiDAR depth supervision. The lifting head uses traincal only, primary features, CAN speed, and five scene-grouped training folds. GBT settings are selected using training CV only; val is reporting only. Zero-shot UniDepth uses the frozen primary traincal head.

Oracle masks are privileged inputs for both lifting heads. Both are LiDAR-free at inference, with LiDAR-supervised depth fine-tuning explicitly distinguished from zero-shot depth. PGD and FCOS3D use their original camera detector outputs. All methods use S4's frozen detection matching on the same 2,887 val clips / 150 scenes, 5,767 cars and 2,143 pedestrians. Every eligible GT object remains in recall denominators, including missing estimates. Error medians condition on 4 m matches. Intervals use 1,000 paired val-scene draws, seed 0, including empty scenes.

| range m | class | N GT | fine-tuned R@2 [95%] | zero-shot R@2 [95%] | paired FT minus zero points [95%] | PGD R@2 [95%] | FCOS3D R@2 [95%] | fine-tuned matched median m [95%] |
|---|---|---|---|---|---|---|---|---|
| all | car | 5767 | 65.7 [63.7, 67.8]% | 76.5 [74.3, 78.6]% | -10.803 [-12.958, -8.807] | 89.0 [87.1, 90.8]% | 89.9 [88.2, 91.4]% | 0.953 [0.859, 1.041] |
| all | pedestrian | 2143 | 70.3 [65.8, 74.5]% | 75.7 [72.3, 78.9]% | -5.413 [-7.812, -2.978] | 84.9 [81.6, 87.8]% | 85.1 [81.7, 88.2]% | 0.946 [0.816, 1.062] |
| 0-10 | car | 160 | 100.0 [100.0, 100.0]% | 100.0 [100.0, 100.0]% | +0.000 [+0.000, +0.000] | 100.0 [100.0, 100.0]% | 100.0 [100.0, 100.0]% | 0.290 [0.227, 0.429] |
| 0-10 | pedestrian | 113 | 100.0 [100.0, 100.0]% | 100.0 [100.0, 100.0]% | +0.000 [+0.000, +0.000] | 100.0 [100.0, 100.0]% | 100.0 [100.0, 100.0]% | 0.194 [0.144, 0.251] |
| 10-20 | car | 1129 | 92.0 [88.2, 95.5]% | 92.6 [88.7, 96.0]% | -0.531 [-1.526, +0.519] | 97.0 [94.5, 98.9]% | 95.7 [91.9, 98.5]% | 0.354 [0.309, 0.408] |
| 10-20 | pedestrian | 504 | 90.1 [86.0, 93.4]% | 91.7 [88.3, 94.4]% | -1.587 [-4.567, +1.142] | 96.8 [94.4, 98.6]% | 97.2 [95.1, 98.7]% | 0.515 [0.455, 0.585] |
| 20-30 | car | 1487 | 77.1 [73.9, 80.2]% | 82.0 [77.9, 86.3]% | -4.909 [-8.721, -1.433] | 94.5 [92.4, 96.3]% | 95.0 [93.6, 96.4]% | 0.890 [0.814, 0.974] |
| 20-30 | pedestrian | 731 | 67.4 [62.7, 72.1]% | 76.9 [73.3, 80.6]% | -9.439 [-13.359, -5.685] | 89.2 [85.5, 92.1]% | 86.9 [82.6, 90.6]% | 1.140 [1.045, 1.297] |
| 30-40 | car | 1592 | 53.0 [49.4, 56.5]% | 71.1 [67.1, 74.9]% | -18.090 [-22.290, -14.069] | 87.9 [85.2, 90.2]% | 88.1 [85.6, 90.3]% | 1.614 [1.509, 1.752] |
| 30-40 | pedestrian | 795 | 56.2 [51.6, 60.7]% | 61.1 [57.5, 65.0]% | -4.906 [-9.018, -0.852] | 71.3 [65.9, 75.9]% | 73.7 [68.4, 78.0]% | 1.336 [1.215, 1.460] |
| 40+ | car | 1399 | 42.9 [39.5, 46.0]% | 61.2 [58.2, 64.0]% | -18.299 [-21.760, -14.846] | 76.8 [72.5, 80.8]% | 80.7 [77.1, 84.2]% | 1.619 [1.524, 1.744] |
| 40+ | pedestrian | 0 | -- | -- | -- | -- | -- | -- |
