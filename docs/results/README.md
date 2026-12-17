# Result records

Folders retain their original paths because the analysis code refers to them. Report references are traced through the merged report source manifest and generated numeric macros.

| Folder | Experiment | Report table or figure |
|---|---|---|
| `g1/` | Camera and dataset transfer | tab:data; tab:transfer |
| `s10/budget/` | Lifting-head, confidence-head and training-budget comparisons | tab:additional-ap; tab:conditions; tab:e2e; tab:main; tab:surround |
| `s10/budget/C_metric/` | Metric-depth feature transfer for detector masks | Not referenced by the report source manifest |
| `s10/budget/C_shape/` | Depth-shape feature transfer for detector masks | Not referenced by the report source manifest |
| `s10/controls/` | Positive and negative controls for learned lifting | Not referenced by the report source manifest |
| `s10/learning_curves/lidar_oracle_native/` | Training-scene learning curves for LiDAR points, native metric scale | Not referenced by the report source manifest |
| `s10/learning_curves/pi3_lidar/` | Training-scene learning curves for Pi3, LiDAR-fitted scale | Not referenced by the report source manifest |
| `s10/learning_curves/pi3_mono_depth.unidepth_v2/` | Training-scene learning curves for Pi3, metric-depth scale | Not referenced by the report source manifest |
| `s10/learning_curves/vggt_lidar/` | Training-scene learning curves for VGGT, LiDAR-fitted scale | Not referenced by the report source manifest |
| `s10/learning_curves/vggt_mono_depth.unidepth_v2/` | Training-scene learning curves for VGGT, metric-depth scale | Not referenced by the report source manifest |
| `s10/priority/lidar_oracle/` | Learned center correction with LiDAR points | tab:main |
| `s10/priority/pi3/` | Learned center correction with Pi3 | Not referenced by the report source manifest |
| `s10/priority/unidepth_v2/` | Learned center correction with UniDepth V2 | Not referenced by the report source manifest |
| `s10/priority/vggt/` | Learned center correction with VGGT | Not referenced by the report source manifest |
| `s12/full_val_vggt_localization/` | Validation parallax and localization comparisons with VGGT | Not referenced by the report source manifest |
| `s12/order/cut3r/` | Frame-order controls with CUT3R | Not referenced by the report source manifest |
| `s12/order/pi3/` | Frame-order controls with Pi3 | Not referenced by the report source manifest |
| `s12/order/vggt/` | Frame-order controls with VGGT | Not referenced by the report source manifest |
| `s12/s2_selected/cut3r/` | Training-selected geometry under parallax interventions with CUT3R | Not referenced by the report source manifest |
| `s12/s2_selected/pi3/` | Training-selected geometry under parallax interventions with Pi3 | Not referenced by the report source manifest |
| `s12/s2_selected/vggt/` | Training-selected geometry under parallax interventions with VGGT | Not referenced by the report source manifest |
| `s12/val/` | Validation parallax and localization comparisons | Not referenced by the report source manifest |
| `s12/val/cut3r/` | Validation parallax and localization comparisons with CUT3R | Not referenced by the report source manifest |
| `s12/val/pi3/` | Validation parallax and localization comparisons with Pi3 | Not referenced by the report source manifest |
| `s12/val/vggt/` | Validation parallax and localization comparisons with VGGT | Not referenced by the report source manifest |
| `s15/` | Object zoom | Not referenced by the report source manifest |
| `s16/` | Metric-depth backbones | tab:main; tab:transfer |
| `s2/` | Scale recovery and lifting calibration | tab:scale-controls |
| `s2/early_ceiling/` | Localization ceiling controls | Not referenced by the report source manifest |
| `s2/positive_control/` | Ground-truth geometry positive controls | Not referenced by the report source manifest |
| `s4/` | Released 3D detector references | Not referenced by the report source manifest |
| `s5/val/` | Additional reconstruction baselines on validation scenes | Not referenced by the report source manifest |
| `s6/` | Frame-budget and range comparisons | Not referenced by the report source manifest |
| `s6/transfer/306a8b6f9ff7ebd5e6a6d51d7f17d57240b7084421b62a78e9e154fca7975386/` | Cross-camera transfer comparisons | Not referenced by the report source manifest |
| `s6/transfer/4adde8d8f31f439664bc3a9c5e3a3e0bce2bd8f871485f792495abc4e26d455f/` | Cross-camera transfer comparisons | Not referenced by the report source manifest |
| `s6/transfer/7806f3547c50b9367f9ccd03fcf0a8084d2d4e89280e6f3ffa8cc26536b2262a/` | Cross-camera transfer comparisons | Not referenced by the report source manifest |
| `s6/transfer/c6144db630f09eb886195b817661df2739f8470b6b2c61ba966e6235e3e3b362/` | Cross-camera transfer comparisons | Not referenced by the report source manifest |
| `s8/` | Temporal fusion | Not referenced by the report source manifest |
| `s8/diagnosis/` | Temporal-fusion failure diagnosis | Not referenced by the report source manifest |
| `s8/val_control/` | Frozen temporal-fusion validation controls | Not referenced by the report source manifest |
| `s9/val/cut3r_det_all_mean_full_phase2/cut3r_s9_det_all_mean/` | Detector masks with mean-filled background context with CUT3R | Not referenced by the report source manifest |
| `s9/val/vggt_full_phase2/fill_sensitivity/tables/vggt_blur_minus_mean/` | Background blur versus mean-filled context with VGGT | Not referenced by the report source manifest |
| `s9/val/vggt_full_phase2/fill_sensitivity/tables/vggt_blur_minus_unmasked/` | Background blur versus unmasked inputs with VGGT | Not referenced by the report source manifest |
| `s9/val/vggt_full_phase2/fill_sensitivity/tables/vggt_mean_minus_unmasked/` | Mean-filled context versus unmasked inputs with VGGT | Not referenced by the report source manifest |
| `s9/val/vggt_full_phase2/vggt_s9_det_all_blur/` | Detector masks with blurred background context with VGGT | Not referenced by the report source manifest |
| `s9/val/vggt_full_phase2/vggt_s9_det_all_mean/` | Detector masks with mean-filled background context with VGGT | Not referenced by the report source manifest |

## Current detector-reference records

| Record | Experiment | Report use |
|---|---|---|
| [P_surround.md](s10/budget/P_surround.md), [JSON](s10/budget/P_surround.json) | Official all-six-camera comparison; full validation | Table 5 (`tab:surround`) |
| [Q_front_reference.md](s10/budget/Q_front_reference.md), [JSON](s10/budget/Q_front_reference.json) | Front-camera detector references with standard duplicate suppression (`nms_front`) | Table 3 (`tab:e2e`), corrected detector curves |
| [P2_choice.json](s10/budget/P2_choice.json) | Six-camera heads and cross-camera duplicate radius chosen by training-scene OOF AP; frozen scene-list hashes | Table 5 (`tab:surround`), Section 4.6 |
| [NATIVE_POSTPROC.md](s4/NATIVE_POSTPROC.md) | Missing formatter suppression in the historical native-front path | Post-processing protocol behind Table 3 |

Q JSON retains aggregate statistics and intervals unchanged. Dense PR curves and per-frame arrays are in the external experiment cache. Historical raw/native results are not current headline references.
