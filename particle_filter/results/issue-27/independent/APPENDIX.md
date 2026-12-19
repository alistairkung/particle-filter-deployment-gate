# Technical appendix

## Population and paired endpoint

The [execution manifest](../evaluation/manifest.json) binds the source, model and all 300 independently allocated slots. No history was excluded. Each started empty in reference conditions at −60 s. After events at −30 s the assigned operating regime applied through both 120 s continuations. The filter began with equal regime probabilities. Twelve immediate five-second outbox readings at 25% Java were the permitted observations. All predictors had access to the same public input. Temporal features summarise the final six readings. The PF assimilates all twelve.

Each pair began from the same evaluator cut. Hold and Promote routed new writes to Java with probabilities .25 and .60 using the same routing uniforms and primitive workload. Eligible writes had to arrive after the decision and reach their 250 ms deadline by the horizon. Each deadline determined its left-open, right-closed 30 s window. Committing at the deadline was timely. More than 5% late writes in any nonempty window constituted a breach.

| Condition | Neither | Promote only | Hold only | Both | Mean signed outcome |
|---|---:|---:|---:|---:|---:|
| A | 40 | 40 | 0 | 20 | .40 |
| B | 0 | 17 | 0 | 83 | .17 |
| C | 51 | 36 | 0 | 13 | .36 |
| All | 91 | 93 | 0 | 116 | .31 |

Across 1,200 windows per action, 1,436,400 eligible writes yielded 37,085 Hold and 72,824 Promote misses. The analysis unit is one history. A Hold-only breach would contribute −1. None occurred in this sample. The estimator and scorer retain the signed convention.

## Action calibration

![Pooled fixed deciles for Hold and Promote risks](figures/calibration.png)

Points show occupied deciles. Their areas scale with counts. The dashed line marks perfect agreement. Sparse bins warrant caution. [All 2,560 bins](tables/calibration.csv) include both actions, eight predictors, four populations and four backlog groups. Of these, 752 are occupied. A probability exactly on a decile threshold enters the higher bin. The final bin includes one. Empty bins carry zero counts and undefined rates.

| Latest pending count | n | Observed Hold / Promote | Temporal mean | Full D2 mean |
|---|---:|---:|---:|---:|
| All | 300 | .3867 / .6967 | .3972 / .6975 | .3270 / .6416 |
| At most 15 | 147 | .4490 / .7551 | .4593 / .7446 | .3358 / .6508 |
| Above 15 | 153 | .3268 / .6405 | .3375 / .6522 | .3186 / .6327 |
| Unavailable | 0 | — | — | — |

The cut point of 15 is the training median. Low backlog contains 87 A and 60 B histories. High backlog contains 13 A, 40 B and all 100 C histories. A large backlog can reflect slow publishing with nominal database demand. The difference in marginal breach frequencies is descriptive and confounded by this mixture. [Action means by condition and backlog](tables/action_means.csv) and [all 32 predictor and population combinations](tables/scores.csv) retain the full breakdown.

## Posterior support

| True regime | Temporal predicted A / B / C | Full D2 predicted A / B / C | Temporal work RMSE | D2 work RMSE | Training regime mean RMSE |
|---|---|---|---:|---:|---:|
| A | 81 / 19 / 0 | 91 / 9 / 0 | 49.02 ms | 50.04 ms | 51.85 ms |
| B | 28 / 72 / 0 | 42 / 58 / 0 | 65.47 ms | 83.72 ms | 68.60 ms |
| C | 0 / 0 / 100 | 0 / 0 / 100 | 69.03 ms | 68.87 ms | 69.38 ms |
| All | 109 / 91 / 100 | 133 / 67 / 100 | 61.79 ms | 68.93 ms | 63.79 ms |

The final column gives the evaluator-only error of using the training mean for the **true** regime. That label was unavailable to predictors. The ablation samples work in each matched forecast conditional on the posterior regime draw. Its scored point estimate averages the three development means using the regime posterior. Its classification and regime Brier score therefore match full D2 exactly.

The full filter's minimum effective sample sizes across all updates were 15.20, 1.13 and 1.28 in A, B and C respectively. Median numbers of surviving initial ancestors at the decision were 541.5, 372.5 and 24. C had as few as two. C003 and C062 assigned zero aggregate weight to C at −25 s and −20 s under the primary half-life. The 60 s sensitivity lost support on C062 at −25 s and the 240 s sensitivity on C062 at both times. All had positive true-regime support by the decision. No total-weight failure, nonfinite score or reconstruction fallback occurred. Tiny floating-point departures in posterior sums remained within 1e−12. The original values are retained.

![First history of each condition as specified before evaluation](figures/traces.svg)

These are the preselected A000, B000 and C000 trajectories. See [all diagnostic counts](verification.json) and [all predictions](../evaluation/predictions/) for the complete evidence.

## Statistical audit

Let g be a history's squared incremental error under the comparator minus that under full D2. Average the A, B and C means equally. For 100 histories per group, estimate the sampling variance by summing the three within-group sample variances of g divided by 900. Each is a whole-history variation estimate. A forecast pair contributes to a prediction and supplies no additional independent observation.

| Comparison | Pooled variance estimate | Main percentile 95% interval | Separate audit stream |
|---|---:|---:|---:|
| Temporal − full | 7.309941 × 10⁻⁶ | [−.005406, +.005030] | [−.005528, +.005037] |
| Sampled work − full | 3.578708 × 10⁻⁷ | [−.002028, +.000241] | [−.002003, +.000251] |

Both comparisons have adequate stratum sizes and positive variance. Only the main interval determines the primary finding. The audit changes the resampling stream alone. The [stored draws](../evaluation/bootstrap.json) and [index fingerprints](verification.json) support reconstruction. Fixed-forecast intervals omit repeated fitting, model selection and additional simulation noise. The numerical development estimates of added signed MSE were .00082747 for full D2 and .00081543 for the sampled-work procedure. These quantities describe development forecasts and were never subtracted from independent losses or used to adjust the intervals.

## Computing costs

One complete attempt on the 10-core Apple M5 with 32 GiB RAM used six spawned workers and one requested numerical-library thread per process. Throughput was 99.77 histories per hour, or 28.38 matched forecast pairs per wall second across the full run. Worker CPU time of 58,512.85 s represents 90.8% of the six available prediction slots. The run took 10,824.49 seconds against a projection of 11,088.40 seconds. Audit, review and writing after execution are separate.

| Stage | Wall seconds |
|---|---:|
| Stream audit | 4.45 |
| Prediction, including setup, collection and persistence | 10,742.18 |
| Actual matched outcomes | 38.89 |
| Evidence verification | 37.77 |
| Scoring and bootstrap | .12 |
| Report rendering | .76 |
| End to end including other overhead | 10,824.49 |

The 900 filter runs used 37,556.93 summed worker seconds. The 1,200 forecast jobs used 26,608.93 summed worker seconds. Parallel worker times overlap. The 120 s ablation reused the primary posterior. Each of the four forecast variants generated 76,800 matched pairs. Together these comprise 614,400 hypothetical continuations. The 600 actual evaluator continuations were separate. Reconstructing the same outcomes for verification never increases sample size.

The [attempt receipt](../evaluation/attempts/) reports peak worker and parent RSS of 308.20 and 268.30 MiB. Their separate-peak planning proxy was 2,117.52 MiB. The maximum process-group RSS across [360 samples](resources.tsv) at about 30 s intervals was 1,449.59 MiB. Sampling may miss peaks, while separate peaks need not coincide and can include shared pages. The 610 JSON records occupy 6,043,257 bytes including the attempt receipt. The model lock and later reporting products are separate.
