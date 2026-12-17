# E5 regression diagnosis, specified before computing diagnostic values

Freeze the planner's 1299-reference / 68-scene val cohort and its 1182-reference / 62-scene
official-train calibration cohort. Use the existing LiDAR, DAV2, VGGT and CUT3R measurements and
unchanged traincal filter parameters. Report the newly completed full-val LiDAR comparison separately.
No parameter, gate, scale, key or model is selected using val. Broad variant execution is paused.

1. For each source/key/class, decompose signed radial, relative radial and lateral residuals on tracks
   with at least three scored finite observations. Report the exact observation-weighted split of
   total variance into between-track means and within-track residuals, the mean bias, and the
   unequal-size random-intercept ANOVA estimate (including its assumptions). The between-track
   component is descriptive: finite track means contain noise, and within-track drift need not be
   independent noise. Report raw and track-demeaned lag-one Pearson correlation for adjacent available
   references separated by at most 1.5 s. Publish actual time gaps; the standard lists have approximately
   one-second reference spacing, not every 0.5-second annotated keyframe.
2. Fit only on traincal the diagnostic regression `radial_error = a + b * GT_range`, for both visible
   surface `center` and `center_prior`. Apply those fixed coefficients to val for a residual-only
   detrending diagnostic. This describes offset/range compression; it cannot identify their physical
   causes by itself and does not define an additional scored estimator.
3. Replay the exact existing causal KF and RTS and verify them against saved per-object scores.
   Report static/moving results, signed lag along GT velocity (metres and seconds), and change in lag
   against the same single-frame observations. Also pass exact GT centres through the unchanged filter
   to isolate motion-model lag. GT input is a LiDAR oracle diagnostic, never a deployable result.
4. On tracks whose known GT speeds are all <=0.5 m/s and whose GT positions stay within 0.5 m of their
   first position, evaluate a fixed-position Gaussian information filter, causal and offline. This is
   a GT-conditioned stationary-prior diagnostic with no new parameter fit, not a guaranteed numerical
   performance bound. Compare all methods on exactly that subset.
5. Compute pre-gate NIS from the existing KF generator before any covariance inflation/restart, plus
   signed normalised radial innovations, their serial correlation, fitted-sigma coverage and gate/reset
   rates. The chi-square(2) reference (mean 2, 95th percentile 5.991...) assumes unbiased Gaussian noise
   and a correct dynamic model; departures do not alone identify which assumption failed.

All intervals resample the declared scenes (1000 draws, seed 0), retaining empty scenes. Publish counts
of observations, tracks, pairs and scenes. Keep synthetic validation separate. Use CPU only, at most
two experiment processes, this checkout's NAS venv, and no external tracking. After the diagnosis is
delivered, prioritize VGGT, UniDepth V2 and Pi3 with S2 fitted keys and S10 heads as their per-model
traincal/val artifacts become available. Fit fusion noise only on official traincal; use OOF heads.
