# Did the particle filter improve incremental breach-risk prediction?

**The independent evaluation did not establish an improvement.** Across 300 unseen simulation histories, temporal logistic regression had a slightly lower mean squared error than the full D2 particle filter. The paired 95% interval includes effects in either direction. It does not establish equivalence. Replacing inferred unfinished work with a regime-specific training draw also produced an inconclusive result.

[Four-page research brief](D2-independent-results.pdf) · [Complete tables](tables/results.md) · [Technical appendix](APPENDIX.md) · [Verification and reviews](REVIEWS.md) · [Reproduction](REPRODUCE.md) · [Suggested submission changes](SUBMISSION_NOTES.md)

## Primary and explanatory comparisons

For each history, subtract predicted Hold risk from predicted Promote risk and compare this signed increment with the difference between the two observed breach indicators. The loss is their squared difference. Both contrasts subtract the full D2 loss. Positive values favour full D2. The primary comparator is temporal logistic regression. For the explanatory contrast we keep the inferred regime and replace only decision-time unfinished work with an empirical draw conditional on that regime.

| Difference in mean squared loss | Estimate | Paired 95% interval | Half-width |
|---|---:|---:|---:|
| **Temporal − full D2** | **−0.000304** | **[−0.005406, +0.005030]** | **0.005218** |
| Sampled work − full D2 | −0.000641 | [−0.002028, +0.000241] | 0.001135 |

![The paired intervals for both independent contrasts cross zero](figures/intervals.png)

Each of 10,000 bootstrap replicates resampled 100 complete histories with replacement within each operating condition. Methods and actions stayed paired. Both estimated sampling variances were positive. The percentile intervals condition on the fitted models and realised finite forecasts. The [independent stream audit](../evaluation/bootstrap-audit.json) preserved both interpretations.

## All predictors

The eight procedures used the same complete population. Lower Brier scores, incremental MSE and work RMSE are better. Accuracy is the fraction of histories whose most probable regime at the decision was correct. The regime Brier score sums squared errors across the three categories.

| Predictor | Hold Brier | Promote Brier | Increment MSE | Accuracy | Regime Brier | Work RMSE (ms) |
|---|---:|---:|---:|---:|---:|---:|
| Prior | .237212 | .211323 | .213969 | 33.3% | .666667 | 63.47 |
| Oldest pending age | .212905 | .195101 | .213609 | 76.3% | .320605 | 63.71 |
| Snapshot | .205821 | .192345 | .212192 | 79.0% | .288918 | 61.30 |
| **Temporal** | **.190966** | **.182818** | **.212253** | **84.3%** | **.204203** | **61.79** |
| D2 sampled work | .201647 | .197486 | .211916 | 83.0% | .259511 | 63.96 |
| **Full D2, 120 s** | **.202424** | **.197206** | **.212557** | **83.0%** | **.259511** | **68.93** |
| D2, 60 s | .195734 | .194497 | .210845 | 83.7% | .242308 | 67.89 |
| D2, 240 s | .205723 | .199019 | .212355 | 83.0% | .273320 | 67.79 |

The 60 s sensitivity had the lowest observed incremental loss. It also recognised more elevated-demand histories and fewer reference histories than the primary model. These comparisons are descriptive. The 120 s configuration remains the primary model. No additional comparison was selected for inference.

## Why similar incremental losses can coexist with different action forecasts

Hold breached in 116 of 300 histories and Promote in 209. Full D2 underpredicted both action risks by about six percentage points. Subtraction cancelled much of this shared error in the **mean** increment. D2 predicted 31.45 percentage points, temporal predicted 30.03 and the matched observations gave 31.00. Neither mean alone measures history-level predictive accuracy. Temporal regression had lower pooled Brier loss on each action.

![Mean predicted and observed action risks under the three operating conditions](figures/risk.png)

| Condition | Observed Hold / Promote | Temporal MSE | D2 MSE | Temporal − D2 | Sampled work − D2 |
|---|---:|---:|---:|---:|---:|
| A · Reference | 20% / 60% | .254212 | .247115 | +.007097 | +.000020 |
| B · Elevated demand | 83% / 100% | .153060 | .157267 | −.004207 | −.001826 |
| C · Slow publishing | 13% / 49% | .229487 | .233288 | −.003801 | −.000118 |

The advantage for D2 in A was offset by higher loss in B and C. The strongest action underprediction occurred under elevated demand, where D2 assigned mean Hold risk of 56.5% against 83% observed. Temporal also underpredicted this risk at 57.6%. The equal mixture matters. Different operating frequencies could give a different pooled result.

## Hidden-state estimation

D2 identified 91 reference, 58 elevated-demand and 100 slow-publisher histories correctly. Temporal identified 81, 72 and 100. Among nominal publishers, A/B discrimination was 74.5% for D2 and 76.5% for temporal. D2 classified all 42 missed elevated-demand histories as reference. Its work error was largest in B, with RMSE of 83.72 ms versus 65.47 ms for temporal. The sampled-work estimate also had lower pooled RMSE than the full filter.

![Regime classification accuracy and work RMSE by operating condition](figures/state.png)

Two slow-publisher histories temporarily lost all posterior mass on their true regime. Both recovered before the decision. The [state diagnostic](APPENDIX.md#posterior-support) and [first prespecified trajectories](figures/traces.svg) illustrate why final accuracy alone cannot establish reliable sequential inference.

## What generalised from development?

| Result | Original D0 | Selected D2 | Independent D2 |
|---|---:|---:|---:|
| Histories | 36 out of fold | Same 36 out of fold | 300 unseen |
| Particles | 1,024 | 2,048 | 2,048 |
| Temporal MSE | .191058 | .191058 | .212253 |
| Full PF MSE | .193959 | .190244 | .212557 |
| Temporal − full | −.002901 | +.000814 | −.000304 |
| Paired 95% interval | [−.017461, +.011308] | [−.011899, +.014393] | [−.005406, +.005030] |
| Sampled work − full | +.000962 | +.001313 | −.000641 |
| Work RMSE, temporal / full (ms) | 55.84 / 52.41 | 55.84 / 52.97 | 61.79 / 68.93 |
| Full PF regime accuracy | 86.1% | 88.9% | 83.0% |
| Full PF elevated-demand accuracy | 7/12 | 8/12 | 58/100 |

The original conclusion of unresolved forecast superiority persisted. The development advantage in unfinished-work estimation reversed. D2's development ablation interval of [+.000519, +.002093] favoured history-specific work, with one auxiliary batch reversing direction. That positive finding did not replicate. The independent evidence does not establish that replacing work is beneficial either.

The [original D0 study](../../issue-17/README.md) and [selected D2 comparison](../../issue-25/extension/FORECASTS.md) reused a diagnostic panel for model development. The original D0 interval is retained with its historical bootstrap-stream caveat. The [development scores](tables/development.csv) use out-of-fold fits. The independent comparison uses final full-development fits and a fresh population. The in-sample rehearsal contributes no scientific observation. D0 was never evaluated on the independent histories. Differences between these columns cannot isolate a causal effect of changing the likelihood.

## Design, scope and conclusion

The [amendment](../PROTOCOL_AMENDMENT.md) accepted residual observation-likelihood discrepancies for independent prediction after the historical study had withheld method lock. The owner separately approved [the exact freeze](../freeze.json). All models were fixed before allocation. The final D2 filter uses separate ordinal delay laws, the corrected pending-count component, 2,048 particles and 256 matched pairs per variant. Its numerical pass was narrow. The model still has sparse delay support, approximate queue and publisher reconstruction and difficulty separating A and B.

All 300 histories completed in one run lasting **3 h 00 min 24 s**, with 307,200 matched forecast pairs and 300 separate evaluator pairs. There were no exclusions, replacements, restarts, tuning or interim comparisons. Both independent reviews passed.

For this balanced synthetic workload, the results give no demonstrated predictive reason to prefer the more computationally demanding filter over temporal logistic regression for incremental breach risk. The latter also had better observed pooled action and state scores. The comparison concerns the entire procedures, including their different uses of the available history. It cannot establish production deployment readiness, safety, a preferred action or performance outside this simulator.
