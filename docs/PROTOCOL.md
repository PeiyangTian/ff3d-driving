# Evaluation protocol

Objects are cars and pedestrians in the reference camera image. Coordinates use
metres, OpenCV camera axes, and the ego pose at the camera sample_data timestamp,
not the LiDAR timestamp. Intrinsics follow the actual image resize/crop. Depth is
optical-axis z depth. The interfaces specify every stored field and transform.

The fixed front-camera validation cohort has 2,887 clips across all 150 official
validation scenes and 7,910 scored objects. Missing estimates count as misses.
BEV center thresholds are strict; median error is conditional on finite outputs.
Detection AP includes unmatched/ignored predictions under the common protocol.
Oracle-mask localization and detector-mask AP answer different questions.

All fitting, cross-validation, threshold/radius choice and backbone selection use
official training scenes. Report validation only after choices are frozen. Heads
use scene-grouped folds; confidence learning uses training TP/FP labels. Report
intervals resample scenes (1,000 draws), including empty scenes where declared.
Three development mini scenes were examined during development; the corresponding
exclusion controls are retained in the result tables. Do not interpret synthetic
test outputs as dataset results. Camera/CAN and strict camera-only variants are
separate information tiers; surround-view references are a separate benchmark.

See interfaces.md, results/headline.json and its source table for exact definitions,
denominators, frozen choices and the full set of supporting comparisons.

Current front-camera detector AP uses nms_front: the standard nuScenes camera-formatter range filter and second class-wise rotated BEV suppression are applied to CAM_FRONT outputs. Historical raw/native detector results remain labelled as such. P_surround records the separate official six-camera protocol; Q_front_reference and NATIVE_POSTPROC document the correction.
