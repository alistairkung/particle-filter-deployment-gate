# Issue #16 · Development protocol set before the corrected run

Start 05:56 UTC, 14 December 2026. Stop by 07:26 UTC including review. Reserve at least 20 minutes for analysis and review. No method selection or protected access.

## Reconstruct the earlier check

Use the hashes and all 288 cut states from [the initial run](../development/convergence/convergence.json) and [the refactor replay](../structure-refactor/convergence/convergence.json). Both yield maximum B and C probability RMS changes of 0.07346 and 0.43823, and C mean-work RMS change of 14.866 ms. The first receipt's study hash matches the code at evidence commit 5e525494bb6a9d0db440f72df6c8f5d905a254bb and its parent 5dcbda46da145b4eac3f8e67641993b47b8ffaab. The replay matches 3baeb5276a68fd0f9d7d6bb8139dc0764a69d5b5. The original receipt identifies content, not a unique checkout or coefficient dump.

Both used fit_fold on each complement of the five development folds, including the original hurdle and truncated negative binomial on positive pending excess. Only the merged PR #18 model (239d26907ee31cebca210e89315fa52625a99e2a) will be run here. Verify its [validation bundle](../issue-15/report/validation.json) and require the same slots and training digests. Retain fitted coefficients. Keep immediate delivery, uniform cold prior, 120 s half-life, smoothing 0.001 and systematic resampling below N/2 before the cut. Use the weighted cut.

## Fixed design

- The original 36 slots in order, indices 0–11 each in reference, contention and publisher. Use Panel.seeds with master 5701012, stream development-convergence, purpose filter and four repeats. SHA-256 of the slash-joined key seeds PCG64, drawing a 36 × 4 array of integers in [0, 2^63−1). Reuse by slot and repeat across N. The filter keys initial, regime, propagate, reconstruct and resample under pf couple draws where possible. Lineages can diverge.
- Run N = 128, 256, 512. Compare adjacent changes by RMS over roots and repeats per component and condition. Every probability must meet 0.03 and mean work 0.010 s in every condition. Report pooled component RMS and RMS within-root sample SD too. Keep all twelve existing updates. Inspect loss and recovery of support, concentration, ancestry and observations on the most influential histories. Trace choices are descriptive.
- Fix K = 64 as the first methods-plan diagnostic. At N = 256 (the shared doubling endpoint), fix filter repeat zero per root. Run four independent forecast batches per root, matched between full and ablated work (purpose fixed-K-64). Report RMS within-root SD against 0.03 pooled for each output and mean signed-increment variance for each variant.
- For full forecasts vary the four filter repeats at each N. Use coupled-loss seeds across N, then an independent coupled-repeat batch on those same posteriors. Report raw paired risk changes and signed-outcome MSE changes with repeat dispersion. For each output estimate the mean squared conditional risk change by averaging the product of the two independent batch differences. Conditional on the posteriors this cancels mean-zero rollout noise in expectation. Preserve negative estimates as unresolved. Join development outcomes only for the loss calculation. No ranking against other methods.
- Stop at 512 and these eight forecast panels. Even a passing K requires a separate K and 2K study before lock. Do not spend the time reserve on 1,024 or K selection. Stop earlier for invalid evidence, a failed run or insufficient projected time. Retain completed stages.

## Cost

Four-worker historical wall times were 106 and 147 s for the first two N and 422 s total including fitting and benchmarks. Allow 294 s for 512 and 0.1003 s per pair from the single-pair measurement. At four workers 8 × 144 × 64 pairs project to 1,849 s, about 43 minutes including filtering and setup. Use six workers with one numerical library thread each and recheck actual stage costs. A further doubling could cost another 588 s plus paired forecasts. The priority is separating the two sources of noise on the prespecified panel.
