# Issue #17 · Does inferred work improve deployment forecasts?

**Primary comparison inconclusive. Protected readiness BLOCKED.** On 36 held-out development histories the full particle filter had slightly higher signed incremental-risk error than temporal history. The paired interval includes gains and losses. A small advantage over regime-conditional work in the prespecified comparison was sensitive to forecast randomness in a separate check.

[Protocol](PLAN.md) · [Appendix tables](APPENDIX.md) · [All scores and calibration bins](summary.json) · [Reproduce](REPRODUCE.md) · [Numerical budgets](../issue-16/forecast-budget/README.md)

## Section 6 · Forecast comparison

The full filter and its ablation each used 1,024 particles and 256 matched pairs per history. Both inferred regime from the same readings and shared future draws. The ablation replaced history-specific unfinished DB work with a training draw given the sampled regime. We retained the four direct predictors and scored one paired outcome per root. These are the same development histories used for numerical checks, held out from their respective training folds.

| Predictor | Hold Brier | Promote Brier | Signed increment MSE |
|---|---:|---:|---:|
| Temporal history | .14272 | .17788 | .19106 |
| Full particle filter | .15856 | .18518 | .19396 |
| Regime-conditional work | .15871 | .18583 | .19492 |
| Current snapshot | .18130 | .19274 | .19571 |
| Oldest pending age | .19236 | .19197 | .19956 |
| Action prior | .24324 | .20060 | .21145 |

Positive differences below favour the full pipeline. The 95% percentile intervals resample whole histories within each condition 10,000 times with fixed forecasts and fits. Half-widths were .01438 and .00077. They describe sampling uncertainty on this panel conditional on the simulated forecasts.

| Signed MSE contrast | Difference | Paired 95% interval |
|---|---:|---:|
| Temporal history minus full | −.002901 | [−.017461, +.011308] |
| Regime-conditional work minus full | +.000962 | [+.000198, +.001736] |

Review found that the prespecified bootstrap seed and the original development seed allocator start from the same underlying random sequence. The filter and forecast draws themselves use distinct named streams. A separate bootstrap stream, added as an audit after review, gave [−.017682, +.011895] and [+.000193, +.001748] on the same frozen forecasts. Both interpretations were unchanged. Future locked runs should separate allocation and resampling streams explicitly.

The primary contrast favoured the filter in reference demand (A) and temporal history under elevated demand (B) and slow publishing (C). The most striking action discrepancy was in B, where hold Brier was .25045 for the filter and .16703 for temporal history. Pooled promotion Brier, the primary absolute-risk metric, was .18518 and .17788 respectively. Neither superiority nor equivalence follows from the primary interval.

Across the panel the filter predicted .292 hold risk against .417 observed, and .615 promote risk against .722 observed. For the 19 histories at or below their training-fold pending median, the mean hold forecast was .316 against .526 observed. Above the median it was .265 against .294 on 17 histories. These are descriptive differences with sparse bins. The [appendix](APPENDIX.md) covers both actions for all six predictors and links to the complete fixed-decile counts.

## Distinguishing numerical and sampling uncertainty

The prespecified ablation interval excludes zero in favour of history-specific work. The paired bootstrap holds each finite simulation fixed. To check how sensitive small differences are to the forecast draws, we also scored four independent matched batches from #16 at K = 256. Those batches use the same histories but a separate fixed 1,024-particle posterior per history. Each row below is a new draw of forecasts on those posteriors. The effective sample remains 36 roots.

| Batch | Temporal minus full | Ablated minus full |
|---:|---:|---:|
| 0 | −.000825 | −.000064 |
| 1 | −.004282 | −.000203 |
| 2 | +.000719 | +.000199 |
| 3 | −.009209 | −.001230 |
| SD | .004402 | .000626 |

Three of these four ablation estimates had the opposite sign to the main estimate. The separate posterior draw also differs from the primary run. We cannot attribute the difference between runs entirely to forecast noise. Variation **within** the four batches arises with the posteriors fixed. The .030 tolerance on individual forecast outputs gives no precision guarantee for a contrast this small. A robust operational advantage from history-specific work remains unresolved.

## Hidden-state estimates

| Condition | Regime Brier | PF work RMSE (ms) | True-regime training mean RMSE (ms) |
|---|---:|---:|---:|
| A | .00035 | 17.8 | 32.3 |
| B | .57717 | 56.1 | 69.7 |
| C | <.00001 | 69.1 | 66.4 |
| Pooled | .19251 | 52.4 | 58.6 |

The training mean uses the evaluator's true regime only for this diagnostic. The controller never receives it. Among nominal publishers, the larger of P(A) and P(B) identified 12/12 A and 7/12 B histories. Temporal history identified all 24 nominal histories on this panel. Its work RMSE was 55.8 ms overall, compared with 52.4 ms for the full filter and 58.8 ms for the ablated estimate. In C the regime was easy to distinguish, yet the work estimate was less accurate than the regime mean. A lower pooled work error can coexist with little measurable improvement in the final deployment forecast. Imperfect inference, weak sensitivity of the endpoint to initial work and limited precision remain plausible explanations.

![Posterior regime probabilities and estimated work for the first held-out history per condition](traces.png)

The first history in each condition was chosen by inventory order. In B0, the posterior moves towards elevated demand late in the observation window. In C0, the inferred regime switches sharply at −25 s.

## Limits and cost

The successful six-worker prediction run took 429.8 s on macOS arm64, including 81.7 s of setup, 103.2 s of filtering, 108.6 s of full forecasts and 136.0 s for the ablation. Peak RSS was 187.3 MiB for the parent and 213.8 MiB for the largest worker, measured separately. Times exclude separate scoring, reporting and an interrupted setup before any forecasts.

No oracle or window-level diagnostic was run. An evaluator-only true-work comparison could help separate inference error from weak decision value. Window errors could show whether sensitivity to inherited work fades over the horizon. Both need separate scope approval. The [original comparison](../development/README.md) used different budgets and likelihood. Changes since that run cannot identify the effect of any one modification.

**Readiness remains blocked.** Numerical checks passed for development. Residual likelihood discrepancies, full runtime verification, method lock and separate owner approval remain outstanding. No protected roots were generated or accessed.
