# Native CAM_FRONT post-processing (S4 item 6)

**Only model/head suppression was applied. The native front-camera tables did
not receive the nuScenes camera formatter's additional NMS.** These are the
`val.md` car@2 rows: PGD AP .6875 (68.8%) and FCOS3D .6423 (64.2%).

The path is `perception/mono3d.py:144` → upstream
`mmdet3d/apis/inference.py:299` (`inference_mono_3d_detector`) → `model.test_step`
at line 361 → head `_predict_by_feat_single`. The head calls
`box3d_multiclass_nms` in `models/dense_heads/pgd_head.py:1095` or
`models/dense_heads/fcos_mono3d_head.py:695`.

| Released head test_cfg | PGD | FCOS3D |
|---|---:|---:|
| use_rotate_nms | True | True |
| nms_across_levels | False | False |
| nms_pre | 1000 | 1000 |
| nms_thr | 0.8 | 0.8 |
| score_thr | 0.01 | 0.05 |
| min_bbox_size | 0 | 0 |
| max_per_img | 200 | 200 |

`mono3d.py:147–163` saves the returned `pred_instances_3d` directly to
`$P/root/outputs/s4_raw/{pgd,fcos3d}/<CAM_FRONT sample_data token>.json`.
`geometry/det3d.py:60–65` converts every box to camera-time ego gravity centre,
preserving labels/scores, without further thresholding or NMS.
`eval/det3d_score.py:89–96` reads those native objects for class/range filtering
and shared localization matching/AP; this scoring path adds no NMS.

The **separate official six-camera path** invokes upstream
`mmdet3d/evaluation/metrics/nuscenes_metric.py:362`,
`NuScenesMetric._format_camera_bbox`. It aggregates the cameras of a sample and
calls `box3d_multiclass_nms` again at lines 440–447, with
`use_rotate_nms=True, nms_across_levels=False, nms_pre=4096, nms_thr=0.05,
score_thr=0.01, min_bbox_size=0, max_per_frame=500` (lines 427–434).
That second pass was used for item R's official PGD/FCOS3D JSONs, and was **not**
used for the native CAM_FRONT report rows. The shared function name therefore
refers to two distinct suppression stages.

Evidence: `$P/root/outputs/s4_raw/{pgd,fcos3d}/provenance.json` records the above
resolved head parameters; raw generation revision
`885320b2ce6f0fabd32875eada49a1443ee69e3a`. Upstream paths above are relative
to `$P/root/repos/mmdetection3d-s4-hopper` (with `mmdet3d/` for head paths),
revision `fe25f7a51d36e3702f961e198894580d83c4387b`.

Read-only code/provenance audit; no inference or scoring rerun. PETR repair is
stopped; no S4 GPU job remains.
