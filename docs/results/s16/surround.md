# Frozen Metric3D surround caches

val: 36114 images/6019 samples/150 scenes; 33227 new, 2887 reused; 2.3649 new images/s, 4.1225 h wall, 3.9137 GPU0 device-hours. 20 exact overlaps and per-image/CAM_BACK calibrated intrinsics passed.

traincal: 36192 images/6032 samples/150 scenes; 33294 new, 2898 reused; 2.3656 new images/s, 4.1456 h wall, 3.9197 GPU0 device-hours. 20 exact overlaps and per-image/CAM_BACK calibrated intrinsics passed.

Manifests: `$ROOT/cs543/root/outputs/s16_surround/manifest_{val,traincal}.jsonl`; record `$ROOT/cs543/runs/s16/surround_5`.

Both parts exceeded the 3-hour wall-time target. GPU0 was released after traincal completed.
