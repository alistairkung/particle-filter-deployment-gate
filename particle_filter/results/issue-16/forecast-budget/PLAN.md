# Issue #16 · Forecast-pair budget protocol

Recorded before simulation on 14 December 2026. PR #19 merged at `1f2d4f618ca74727d1c7a5b5ddecdccdcf494fd9`. The [state check](../bounded/README.md) nominated 1,024 particles. This study is development only. No new model, likelihood, simulator, score, threshold or protected access. Background [methods plan](../../../METHODS_PLAN.md#numerical-budget-and-reproducibility).

## Inputs and schedule adjustment

Use the same 36 development slots (first 12 per A/B/C), five complementary training folds, corrected PR #18 fit, immediate readings and 120 s regime half-life. Recheck the manifest chain, source, physical, configuration, validation, development and fit fingerprints and the saved seeds. Reconstruct the weighted populations because the earlier evidence retained summaries and traces. Match the saved states exactly before forecasting. Reuse the 1,024 populations within the study.

At N = 256, K = 64 failed separately for both variants. The largest observed pooled RMS seed SD was about .058. Scaling by the inverse square root of K gives roughly .041 at 128 and .029 at 256. This is a planning estimate across different posteriors. As authorised, skip 64 and 128 at the candidate N and test 256 and 512 first. Only if 256 fails and 512 passes, test 1,024 if feasible. If 512 fails, neither adjacent pair through 1,024 can pass. Stop at the first passing pair or when no pair remains possible.

## Decision

- Use filter repeat 0 per history at N = 1,024. For each K and history run four independent batches. Use the existing master 5701012 with Panel.seeds, purpose `fixed-K-{K}`, shared between full and regime-conditional work. Use separate streams across K. Hold the weighted posterior fixed, drawing afresh inside each batch. Retain hold-only, promote-only, both, neither and reconstruction fallback counts.
- Compute sample variance over four batch means per history for hold, promote and promote minus hold. Report square roots of equally weighted averages by condition and pooled. The mean signed-increment variance estimates the additive finite-K contribution to squared error. No score correction.
- PASS requires every pooled value ≤ .030 for both variants at K and 2K. Select the smaller passing K among tested pairs. The per-condition values are descriptive. FAIL if neither candidate can qualify within this schedule. INCONCLUSIVE if a necessary check is incomplete. No scores enter selection. A pass is a development candidate only.

## Particle-count sensitivity after selection

Use four filter repeats per history at 1,024 and 2,048. Run full forecasts at the chosen K, coupled across N within each of two independent batches (`coupled-loss` and `coupled-repeat`). Apply the original paired signed loss calculation to the same development outcomes. Report larger minus smaller MSE, SD across the four repeat means and both batches separately. Their average cross-product of paired risk differences estimates the mean squared conditional risk change. The cross-product of the two errors at each N removes conditional forecast variance in expectation. Report its signed loss difference as a diagnostic alongside ordinary finite-K losses. Preserve negative estimates. No calibration or superiority claims.

## Preflight and limits

The earlier six-worker study delivered 73,728 pairs in 1,173.4 s (62.8 pairs/s). Both variants across 256 and 512 require 221,184 pairs, about 59 min. K = 1,024 adds 294,912 pairs or about 78 min. The two sensitivity batches across N require 147,456 pairs at 256 or 294,912 at 512, about 39 or 78 min. Allow another 26 min for fitting and both filter stages based on the earlier 86.7, 455.2 and 986.0 s. Combined estimates are about 2.1 or 4.0 hours.

Start in the afternoon Hong Kong time. Reserve six hours from launch for these measurements, leaving time today for verification, review and the separate #17 comparison. Use six workers, one numerical library thread requested per worker. Re-estimate costs from completed stages and skip work projected beyond the remaining time. Keep completed evidence on interruption. Defer 2,048 filtering until K is selected. If the study cannot establish a budget, use the largest completed common setting only for exploratory development, with explicit unresolved variability. No method lock.
