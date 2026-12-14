# S8 unattended continuation

Quota-mode job `20261211` finishes the active legacy phase, then replaces the old watcher. One nohup
bootstrap runs `eval/s8_unattended.py`; all waits occur on the server at intervals of at least 600 s.

1. Wait for completed S2 generations for VGGT, UniDepth V2 and Pi3 with full official-val reference
   coverage. Score `center_prior` and traincal-selected class keys with fixed KF/RTS and traincal noise.
2. Wait for completed S10 final-head applications with matching scene-grouped OOF artifacts: native
   UniDepth, and LiDAR/UniDepth-scaled Pi3 and VGGT. Fit fusion noise on OOF train predictions only;
   score full val and run the fixed residual/innovation audit.
3. Wait for the S3 video gate and all scene track files. Run the existing five detector-track
   measurement/scale baselines, transferring same-key noise from oracle traincal.

The driver holds the S8 worker lock, uses at most two CPU experiment processes and zero GPUs, saves
phase state, skips completed batches/audits, writes tables/figures/numbered hand-backs, and commits
only S8 results to the NAS branch. It does not file or promote merge requests. Existing pre-broadcast
requests remain valid. Success: `$P/gates/s8_done_20261211`; error:
`$P/runs/s8/FAILED_20261211`, with traceback and log tail. The integrator wakes S8 on either marker.

Interpretation of new results, source/protocol changes and any val-driven filter changes are judgement
boundaries. The driver stops before those decisions and records the boundary in its terminal hand-back.
No filter is tuned to make val win. Earlier partial-cohort results remain explicitly labelled.

Lifecycle smoke is one synthetic static-track case, plus success/failure marker and hand-back checks,
under `runs/s8/unattended/smoke_20261211/`. Its marker is isolated from the real done gate. The earlier
scientific checks are not rerun merely to launch the driver.
