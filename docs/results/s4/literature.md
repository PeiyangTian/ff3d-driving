# Published reference values, verified from the original logs

These are published six-camera nuScenes validation results, not S4 rerun results.
AP and NDS are expressed in percent, without rounding the log values.

Set: published full official val, six cameras. Under the project's strict
pose-use rule, the official six-camera serialization/merging protocol is an
**odometry upper bound** because it uses dataset ego poses. The camera network
itself uses RGB/intrinsics and has train LiDAR-derived box supervision. These
quoted source values are not an S4 six-camera reproduction.

| checkpoint | mAP (%) | NDS (%) | car ATE (m) | pedestrian ATE (m) |
|---|---|---|---|---|
| PGD R101-DCN 2x fine-tuned | 35.842 | 42.492 | 0.5144 | 0.6514 |
| FCOS3D R101-DCN fine-tuned | 32.127 | 39.484 | 0.5908 | 0.6843 |

Sources: final validation entry in the original
[PGD log](https://download.openmmlab.com/mmdetection3d/v1.0.0_models/pgd/pgd_r101_caffe_fpn_gn-head_2x16_2x_nus-mono3d_finetune/pgd_r101_caffe_fpn_gn-head_2x16_2x_nus-mono3d_finetune_20211114_162135.log.json)
and
[FCOS3D log](https://download.openmmlab.com/mmdetection3d/v0.1.0_models/fcos3d/fcos3d_r101_caffe_fpn_gn-head_dcn_2x8_1x_nus-mono3d_finetune/fcos3d_r101_caffe_fpn_gn-head_dcn_2x8_1x_nus-mono3d_finetune_20210717_095645.log.json).
The v1.4.0 model-zoo pages round these to 35.8/42.5 and 32.1/39.5.

Verified checkpoint SHA256:

```text
PGD     5ec7c1cd12d34bb5cd9d3fd950204b561c78d0a6424a88bd8a11af324b559ff8
FCOS3D  8d806dc2ecae85bc8eaba1f16dccdf03459317ca6aed7984cfda33c2a2bc33a8
```

`setup/s4-literature.py` retains all per-class log metrics and their source URLs
in `$P/runs/s4/literature.json`. The full original logs remain under `sources/`.
The source tag `v1.4.0` resolves to `fe25f7a51d36e3702f961e198894580d83c4387b`.

The S4 scorer reports both the arithmetic mean BEV error of matched true positives
and nuScenes' recall-averaged ATE calculation. The latter was checked against the
official devkit on synthetic boxes. A CAM_FRONT comparison still differs from the
published protocol in camera coverage, eligible GT centres, compatible-class
ignore handling and cross-camera NMS. It is a diagnostic, rather than an official
mAP/NDS reproduction.

Full-cohort CAM_FRONT diagnostic (2,887 reference images, 150 scenes). Distances
are metres, with 95% intervals from 1,000 scene resamples, seed 0:

Set: **val**, full S1 cohort, **2,887 clips / 150 scenes**. Scale tier for the
measured CAM_FRONT columns: **LiDAR-free at inference**, native learned metric
scale with train LiDAR supervision. The published comparison column uses the
six-camera protocol/tier stated above. No numerical equivalence is claimed.

| detector / class | N GT | arithmetic mean TP error @2 m | recall-averaged ATE @2 m | published six-camera ATE |
|---|---|---|---|---|
| PGD / car | 5767 | 0.7320 [0.7028, 0.7624] | 0.5438 [0.5137, 0.5760] | 0.5144 |
| PGD / pedestrian | 2143 | 0.9418 [0.8990, 0.9786] | 0.7391 [0.6898, 0.7875] | 0.6514 |
| FCOS3D / car | 5767 | 0.7952 [0.7673, 0.8247] | 0.6477 [0.6179, 0.6795] | 0.5908 |
| FCOS3D / pedestrian | 2143 | 0.9370 [0.9001, 0.9716] | 0.7389 [0.6963, 0.7790] | 0.6843 |

These values support a protocol diagnostic. The camera coverage,
eligible GT, matching/ignore rules, cross-camera NMS, and timestamp conventions
differ from the published evaluation. Exact statistics and all counts are
retained in [val_metrics.json](val_metrics.json). No parameters were chosen from
these numbers. The superseded availability-subset diagnostic remains in
[partial_20261211_metrics.json](partial_20261211_metrics.json).
The preferred full six-camera check started at 20:06:11 UTC+8 on Dec 11 and
stopped at 21:26:11 after its 4,800-second execution cap. Measured wall time was
4800.205847501755 s including timeout cleanup. FRONT_RIGHT completed all 6,019
images; FRONT_LEFT retained 4,905. The other three additional views and official
SDK evaluation were not reached. There is no rerun mAP/NDS value and no numerical
reproduction claim. This is verification limit D2, with the exact command and
failure in [literature_budget.json](literature_budget.json); partial auxiliary
predictions remain outside the main comparison outputs.

The unmodified formatter's metadata convention was independently checked on
50 spread val samples (300 camera observations, 6,690 GT boxes), with maximum
global-centre error 0.000002523609035339782 m. The final CPU control and its
provenance are in [official_coordinate_control.json](official_coordinate_control.json).
