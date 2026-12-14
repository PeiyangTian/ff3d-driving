# Cached experiment reproduction

Set FF3D_PROJECT_ROOT to an external experiment-asset directory and FF3D_CODE_ROOT
to this checkout. FF3D_ROOT holds weights/repos/outputs; FF3D_DATAROOT points at the
registered nuScenes data. FF3D_SCORER_ROOT can point at the frozen scorer checkout.
The exact headline replay requires trusted local pickles; do not load untrusted models.

The preserved asset layout contains runs/s10/budget_10/CHOICE_BEFORE_VAL.json,
H_THRESHOLD_FROZEN.json, model_150_015.pkl and model_700_015.pkl (joint center and
confidence models), the training/validation feature sets under root/outputs/, the
frozen 0.15 detector masks, reference Metric3D v2 depth, runs/s1/lists/{traincal,val}.json,
and the detector-association/ground-truth/scoring inputs used by the recipe.
The stored choice records and cache layout must be copied together: renaming only
individual output sets changes dependencies. Review training/lift_head_metric3d_fast.py,
lift_head_metric3d.py, lift_head_scaled.py and lift_head_fair.py for the complete
legacy cache names. These drivers preserve the experiment layout rather than silently
substituting a different dataset or model. Cached predictions/heads are not publicly
downloadable in this repository; obtain them from the authors or regenerate them
with the training recipes and the external assets listed in EXTERNAL_ASSETS.md.

scripts/reproduce_cached.py features reads cached masks/depth and produces validation
lifting/features; heads applies the two frozen jointly fitted models; tables renders
the stored, checked headline aggregate records. These commands were not run as new
scientific experiments during release preparation. The numeric README table is
copied from the already-scored aggregate record, not inferred from test outputs.

For the simpler oracle-mask pipeline, export FF3D_CLIPS to a declared clip list and
run perception/export_masks.py oracle_gt, geometry/recon_unidepth_v2.py, geometry/lift.py
unidepth_v2 native oracle_gt, training/lift_head_features.py unidepth_v2/native,
training/lift_head_train.py unidepth_v2/native --split train --folds 5, then
training/lift_head_apply.py with --src and --heads output sets, and eval/localization.py
oracle_gt unidepth_v2/native+head --keys center_head --unit scene --boot 1000.
That basic example has different inputs/backbone and is not the headline AP table.

The original environment.yml is retained. It has not been recreated during release
preparation; the tested Python/dependency versions are recorded with the release
checks. External model packages may require separate compatible environments.

The tables subcommand now renders the checked v6.7b aggregate records, with nms_front detector references and a separate official six-camera panel; it does not rerun scoring or bootstrap calculations. To evaluate a provided official submission, run `python analysis/surround_eval.py --dataroot "$FF3D_DATAROOT" --results pipeline="$SURROUND_RESULTS" --out "$FF3D_PROJECT_ROOT/scored" --boot 1000`. The earlier M-only reporting path uses historical native-front references and is not the current headline. Q_front_reference documents the formatter range filter and second NMS.
