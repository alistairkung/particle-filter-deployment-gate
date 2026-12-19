# Can a regime-specific model improve publication-delay inference?

**Retain D0.** Separate ordinal regressions improved the held-out publication-delay score in all three regimes. They also improved the average sequential score, but the revised filter exceeded the prespecified particle-count tolerance under elevated demand. The improvement in observation modelling did not establish a reliable replacement for the current filter.

This is a subsequent development-only investigation. The prior closeout and validation verdicts stand. The 300 independent histories remain ungenerated and unaccessed. No methods have been released for evaluation.

[Prospective amendment](PLAN.md) · [Known-state estimates](known/summary.json) · [Calibration and coefficients](report/APPENDIX.md) · [Sequential panel](panel/summary.json) · [Audit](audit.json) · [Reproduction](REPRODUCE.md) · [Independent reviews](REVIEWS.md)

## Known-state comparison

Every candidate scored the same 14,400 defined delay observations from 1,200 development histories. Each of the five original folds held out 240 whole histories and trained on the other 960. Since all histories start in A, the generating regimes account for 9,600 A, 2,400 B and 2,400 C intervals. Higher mean conditional log probability is better.

| Metric | D0 shared slopes | D1 count and age interactions | D2 separate fits |
|---|---:|---:|---:|
| Mean log probability, nats | −.822394 | −.818229 | −.765092 |
| A, reference | −.879231 | −.878329 | −.832331 |
| B, elevated demand | −1.059338 | −1.046127 | −.952279 |
| C, slow publishing | −.358102 | −.349927 | −.308950 |
| Repeated delay discrepancies | 12 | 12 | 4 |
| By A / B / C | 4 / 7 / 1 | 4 / 7 / 1 | 2 / 2 / 0 |
| Delay fit time summed over five folds, s | 34.96 | 49.16 | 11.87 |

D0 reproduced [the earlier calibration investigation](../issue-15/README.md) across all five training inventories, fold summaries excluding runtime and full interval payloads. The rerun took 107.4 s. The comparison took 73.8 s with two workers. Fit durations exclude replay and diagnostics, can overlap and reflect concurrent development work on this machine.

| Paired gain, nats per reading | Mean | 95% interval | Family-adjusted interval |
|---|---:|---:|---:|
| D1 − D0 | +.004166 | [.003386, .004978] | [.003211, .005140] |
| D2 − D0 | +.057302 | [.052048, .062393] | [.051066, .063646] |
| D2 − D1 | +.053136 | [.048159, .058009] | [.047235, .059036] |

Every contrast was positive in all five folds and all three regimes. D1's small gain fell below the prespecified .01 nat threshold. D2 alone advanced. The intervals use 10,000 paired whole-history resamples within fold and assigned condition, with Bonferroni adjustment across the three pooled contrasts in the final column. They condition on the fitted models. Overlapping training folds and reuse of the development evidence that motivated this question limit inference.

![Mean gains by interval regime with paired 95% intervals for the pooled comparison](report/scores.png)

## What changed in calibration

D2 reduced the seven B delay discrepancies to two. The largest gain in mean log score was in B (+.107059). For B age band 4, total variation between empirical and mean predicted delay probabilities fell from 11.82 to 5.14 percentage points. At age band 0 it rose from 2.06 to 4.52. D2 still underpredicted delay band 4 at A age 4 and band 5 at B age 5. It overpredicted band 4 at A age 5 and band 3 at B age 4. The three previously flagged discrepancies in the other factors remain. **Known-state calibration remains unresolved.**

The original diagnostic requires a frequency difference above five percentage points in magnitude and an interval excluding zero in the same direction in at least two folds. A separate serial check found positive lag-one products of centred randomised delay residuals in C for D0 and D1 in folds 0 and 4. D2 had no repeated lag signal. This does not establish independence.

![Observed minus mean predicted delay probabilities within regime and oldest-age bands](report/calibration.png)

The figure labels differences of at least five percentage points. Colours saturate at ±25 points. The [cell table](report/APPENDIX.md) gives denominators and the [signed errors](report/calibration.json) include every band. Frequency flags use fold-level checks, so pooled colours need not correspond to flags.

## Support and identification

All 25 ordinal fits converged with ordered cutpoints. Each D2 training split had 7,680 A observations and 1,920 each for B and C. Common bands had substantial support. Rare tails did not. A delay band 5 occurred in just 2–8 training histories per fold. B band 6 had zero or one. Its sole held-out event in fold 1 received only the feasible smoothing mass (.001/3). The A cut after band 4 ranged from 7.93 to 9.51 and the last B cut existed in four folds. Physical constraints left just one possible band on 840 of 2,400 C readings. Those readings carry no information for estimating relative band probabilities.

The eight centred predictors had rank seven in A and six in B and C. Immediate readings have constant staleness and the unavailable-context indicator is constant in B and C. Ridge stabilises the fit but cannot identify these effects. The B standardised pending slope ranged from 1.52 to 1.64 and the B age slope from .090 to .141. D2 changes slopes, cutpoints and within-regime scaling together. The common ridge on those scales changes effective shrinkage in the original units. This comparison cannot isolate which change accounts for the gain.

## Sequential validation

All 36 held-out development histories used identical readings, assigned fold, filter seed, 1,024 particles and a 120 s transition half-life across models. All 432 D0 update records agreed exactly with [#17](../issue-17/README.md). The delay score averages the pre-update predictive mixture conditional on the actual marks, pending count and age. Only the diagnostic grouping uses the true regime.

| Sequential delay score | D0 | D2 | D2 − D0 |
|---|---:|---:|---:|
| All 432 intervals | −.79431 | −.75973 | +.03458 |
| A, 288 intervals | −.80464 | −.75897 | +.04567 |
| B, 72 intervals | −1.19637 | −1.21384 | −.01747 |
| C, 72 intervals | −.35090 | −.30865 | +.04224 |

The pooled gain met the screen with a paired 95% interval of **[+.01056, +.06152]**. It came from A and C. Despite the known-state B gain, the sequential B delay score worsened. Delay flags fell from 11 to 8 and all repeated sequential discrepancies from 18 to 15. The additional [separate-stream check](REPRODUCE.md#randomness) reproduced every flag and implicated fold. The negative B mark-residual lag signal persisted. A small panel split across five folds offers limited resolution for these diagnostics.

| Cut estimate | D0 | D2 | Temporal regression |
|---|---:|---:|---:|
| Correct overall | 31/36 | 32/36 | 36/36 |
| Correct A / B / C, each out of 12 | 12 / 7 / 12 | 12 / 8 / 12 | 12 / 12 / 12 |
| A versus B, conditional on nominal operation | 19/24 | 20/24 | 24/24 |
| Multiclass Brier, sum over classes | .19251 | .17433 | .11569 |
| Brier A / B / C | .00035 / .57717 / <.00001 | .00077 / .52221 / <.00001 | .13104 / .21592 / .00011 |
| Work RMSE, ms | 52.41 | 53.51 | 55.84 |
| Work RMSE A / B / C, ms | 17.78 / 56.10 / 69.11 | 17.52 / 59.37 / 68.99 | 23.31 / 67.94 / 64.77 |

D2 corrected B1 and B6 while losing B3. Mean P(B) on B histories rose from .579 to .600. Four elevated-demand histories still looked more like A to D2. A's Brier score rose slightly and B work RMSE worsened by 3.27 ms. No condition crossed either predeclared harm threshold. These classifications describe 12 histories per condition with one common filter draw each. They do not establish a general improvement in discrimination.

![Paired probabilities of elevated demand at each of the twelve B cuts](report/cuts.png)

| Particle diagnostics, D0 → D2 | A | B | C |
|---|---:|---:|---:|
| Median effective sample size | 614 → 663 | 576 → 589 | 768 → 776 |
| Minimum effective sample size | 221.89 → 160.18 | 8.07 → 11.81 | 1.00 → 2.95 |
| Maximum particle weight | .025 → .027 | .278 → .179 | .998 → .422 |
| Fewest surviving initial ancestors at cut | 225 → 222 | 32 → 39 | 2 → 3 |
| Resampling events | 33 → 35 | 50 → 50 | 36 → 35 |

No true-regime support was lost after onset. Both filters completed without a reconstruction fallback. Low C ancestry and occasional highly concentrated weights remain a concern. The panel took 309.5 s including 26.4 s setup with six workers. Summed worker times were 841.4 s and 813.4 s, with peak worker RSS of 252.4 and 265.8 MiB, respectively. D2 advanced provisionally to numerical validation.

## Why the investigation stopped

The [#16 procedure](../issue-16/bounded/PLAN.md) paired four filter seeds on each of the same 36 histories. At 120 s half-life, increasing the count from 1,024 to 2,048 must change **each** regime probability by at most .030 RMS and mean work by at most 10 ms RMS within **each** condition. All 288 runs completed.

| Condition | RMS P(A) | RMS P(B) | RMS P(C) | RMS work, ms | Decision |
|---|---:|---:|---:|---:|---|
| A | .00267 | .00267 | .00000 | 1.15 | Pass |
| B | **.03519** | **.03519** | .00000 | 4.17 | Fail |
| C | <.00001 | <.00001 | <.00001 | 1.74 | Pass |
| Pooled | .02038 | .02038 | <.00001 | 2.69 | Descriptive |

The B failure is one A/B trade-off. C had zero cut mass on all 48 B runs at each count. P(B) RMS disagreement was .00655 at −30 s and .03519 at the cut. Histories B1, B3 and B10 contributed 30.0%, 16.3% and 14.4% of squared cut disagreement. No history was excluded. RMS within-history SD of P(B) fell from .03641 to .01883. The paired change determines the decision, even with lower seed dispersion at 2,048. Every true condition retained cut support and no reconstruction fell back.

The [state run](state/convergence.json) took 1,488.4 s with six workers, including 24.0 s of setup. Filtering took 468.7 s at 1,024 and 995.1 s at 2,048. Peak worker RSS was 264.0 and 333.0 MiB respectively. The parent peaked at 247.7 MiB. The [trace audit](state-audit.json) reconstructs the changes from the saved cuts and checks ancestry, resampling and support.

The original D0 [state comparison](../issue-16/bounded/README.md) passed at .0276 in B. Its earlier failures and [forecast-budget result](../issue-16/forecast-budget/README.md) stand. D2 failed the first required numerical check, so the 256 versus 512 pair test, coupled forecast sensitivity and repeat of [#17](../issue-17/README.md) were not run. **D2's effect on incremental-risk forecasting is unknown.** No count, half-life, regularisation or model adjustment followed the failure.

## Suggested academic report amendment

Add a short subsequent development study after the existing validation findings. Explain the regime-specific slope and threshold hypothesis, the matched five-fold gains and the residual sparse tails. Report the B classification change alongside the weaker sequential B delay score, slightly higher overall work RMSE and failed B stability test. Keep the original D0 forecasting table and its inconclusive verdict. State explicitly that the new likelihood produced no forecasting result and the independent population remains untouched. The report, presentation and recordings have been left unchanged.
