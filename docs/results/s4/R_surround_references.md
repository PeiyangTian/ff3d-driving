# Surround-view checkpoint references (S4 item R)

Full official nuScenes val: 6019 samples, 150 scenes, all ten detection classes. No val tuning or training.
Only a passed control creates a public output and ready gate. AP values below are measured devkit fractions; — means no accepted result.
Scale tier: LiDAR-free learned metric camera detector; dataset ego poses for global serialization are an odometry upper bound.

| Detector | Year | Cameras | Frames | Backbone | Input W×H | Training data | Car AP .5/1/2/4 m; mean | Pedestrian AP .5/1/2/4 m; mean | mAP / NDS | Control |
|---|---:|---:|---|---|---|---|---|---|---|---|
| pgd | 2021 | 6 | 1 | R101-DCN | 1600×900 | official train only | 0.17230/0.44952/0.70269/0.82773; 0.53806 | 0.10627/0.33003/0.56853/0.72113; 0.43149 | 0.35844 / 0.42895 | PASS; Δ +0.00002/+0.00403 |
| fcos3d | 2021 | 6 | 1 | R101-DCN | 1600×900 | official train only | 0.11932/0.36967/0.65135/0.80696; 0.48683 | 0.09157/0.30085/0.54449/0.70764; 0.41114 | 0.32130 / 0.39476 | PASS; Δ +0.00003/-0.00008 |
| petr | 2022 | 6 | 1 | VoVNet-99 | 800×320 | official train only | 0.19165/0.49467/0.74979/0.85901; 0.57378 | 0.09244/0.34122/0.61300/0.76254; 0.45230 | 0.38298 / 0.39121 | FAIL; row stopped; Δ -0.00002/-0.04379 |
| sparse4dv3 | 2023 | 6 | causal recurrent keyframes | ResNet-50 | 704×256 | official train only | 0.38715/0.64437/0.79010/0.85063; 0.66806 | 0.22245/0.50742/0.71049/0.80029; 0.56016 | 0.46463 / 0.56266 | PASS; Δ +0.00003/-0.00104 |
| BEVFormer v2 supplied R50-t8 | 2023 | 6 | 8 keyframes | R50 | 1600×640 | official train only | — | — | — | BLOCKED: epoch-24 checkpoint has no epoch-24 validation in supplied log; last val is epoch 20 (.4062/.5088). |

Controls require both |ΔmAP| and |ΔNDS| ≤ 0.005. References were declared before running val:

- PGD .35842/.42492 and FCOS3D .32127/.39484: exact released checkpoint logs, linked in each output meta.json and runs/s4/literature.json.
- [PETR .383/.435](https://github.com/open-mmlab/mmdetection3d/blob/v1.4.0/projects/PETR/README.md), exact e2191752 checkpoint.
- [Sparse4D v3 R50 .4646/.5637](https://github.com/HorizonRobotics/Sparse4D/tree/v3.0), exact released sparse4dv3_r50.pth. The config header .4647/.5636 is also retained; no reference selected after evaluation.

BEVFormer v2 code prepares indices -7…0 from keyframe data_infos, not camera sweeps. Additional extraction: 0 files, 0 seconds. Asset hashes and log audit: runs/s4/R/bev_asset_audit.json.
Compatibility: native MMDet3D test_step and stock NuScenesMetric; prior same-API mono predictions reused only after a fresh equivalence gate. Sparse4D uses its released PyTorch sampling fallback, FP16 test wrapper, and a private old-API environment. Complete commands, hashes, versions, operator substitutions and temporal state are retained with each run.

Updated 2026-12-14T16:30:08.674628+08:00. Driver states: {'pgd': 'delivered', 'fcos3d': 'delivered', 'petr': 'failed; see FAILED_5* and own logs', 'sparse4dv3': 'delivered'}. Driver finished.
