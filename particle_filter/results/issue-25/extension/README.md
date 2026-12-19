# Final development decision · Publication-delay likelihood

**Select D2 with 2,048 particles, 256 matched forecast pairs and the existing 120 s regime half-life.** D2 improved the probability assigned to observed publication delays and reduced regime Brier loss. It met the original inference safeguards and both numerical checks under the final amendment. Its forecasting advantage over temporal regression remains inconclusive.

[Protocol](PLAN.md) · [State checks](DIAGNOSTICS.md) · [Sequential results](SEQUENTIAL.md) · [Forecasts](FORECASTS.md) · [Runtime](RUNTIME.md) · [Reproduce](REPRODUCE.md) · [Reviews](REVIEWS.md) · [Report-ready text](REPORT_SUMMARY.md)

## Why the decision changed

The [original #25 investigation](../README.md) **failed** the 1,024 → 2,048 D2 stability requirement in elevated demand at .03519 against .030. It stopped and retained D0. That verdict stands. The owner then authorised exactly one more doubling in a [separate experiment](PLAN.md), committed at `53ae0ae`. The new 2,048 → 4,096 comparison passed, with worst probability change .02257 and worst work change 1.80 ms. This permits the smaller count of this pair. The earlier D0 and D2 evidence, including the [original reviews](../REVIEWS.md), is unchanged.

| Criterion | D0 shared slopes | D1 count and age interactions | D2 separate fits |
|---|---:|---:|---:|
| Known-state mean conditional log probability | −.82239 | −.81823 | −.76509 |
| Known-state gain over D0, nats | Reference | +.00417, below .01 | +.05730, passed |
| Remaining known-state delay flags | 12 | 12 | 4 |
| Sequential mean conditional log probability | −.79431 | Untested | −.75871 |
| Sequential delay flags / all flags | 11 / 18 | Untested | 8 / 15 |
| Correct regime at cut | 31/36 | Untested | 32/36 |
| Elevated demand detected | 7/12 | Untested | 8/12 |
| Multiclass Brier | .19251 | Untested | .17325 |
| Work RMSE | 52.41 ms | Untested | 52.97 ms |
| Maximum regime RMS at qualifying doubling | .0276 | Untested | .02257 |
| Particle budget | 1,024 | Unselected | 2,048 |
| Maximum pooled forecast RMS | .028766 | Untested | .029987 |
| Matched pairs | 256 | Unselected | 256 |
| Delay fitting, five folds summed | 34.96 s | 49.16 s | 11.87 s |
| Filter wall time per history draw, six workers | 3.16 s | Untested | 6.91 s |
| Full incremental-risk MSE | .19396 | Untested | .19024 |

The known-state study covered 14,400 readings. D1's gain was precise but smaller than the threshold set before fitting. Only D2 qualified. Its paired known-state 95% interval was [+.05205, +.06239] and family-adjusted interval [+.05107, +.06365]. The separate regressions change scaling, effective shrinkage, slopes and thresholds together. One B delay band appeared in just one history. [Training support and calibration](../report/APPENDIX.md) constrain interpretation.

On the same 36 development histories, sequential delay log probability rose by .03560 nats [+.01136, +.06287]. The gain came from A and C. B's score fell by .01218. No condition crossed the harm thresholds and no true-regime cut support was lost. D2's Brier advantage was also present on matched 2,048-particle numerical draws. Overall work RMSE increased slightly. D2 still missed four elevated-demand histories.

![Paired changes for the historical and new particle checks](figures/stability.png)

Both full and ablated forecasts met the pooled .030 rule at 256 and 512. Full Promote was close to the limit at .0299868124. Some descriptive condition-specific values exceeded it. These checks concern simulation noise. The model still underpredicted both action risks on this panel.

## What the forecasts establish

With fixed fitted models and forecasts, temporal regression minus D2 signed incremental-risk MSE was **+.000814** [−.011899, +.014393]. D0 minus D2 was **+.003715** [−.002349, +.009602]. Both intervals include zero. Neither superiority nor equivalence is established. The main workload-ablation contrast favoured history-specific work by **+.001313** [+.000519, +.002093], with a sign reversal in one of four additional batches. The forecast ranking played no part in selection.

## Independent evaluation remains paused

Model development is complete. **No independent evaluation history has been generated or accessed.** Development selection leaves calibration, independent predictive performance and deployment readiness as distinct questions. No new experiment or tuning is proposed.

Before any independent access, supersede the suspended D0-only proposal prospectively. Record the D2 law and count, residual discrepancies, original failures, accepted limitations, submission schedule and unchanged primary hypothesis. Fit and lock D2 on the full permitted development population, reuse the locked direct predictors, and verify the actual 36-history timing pipeline for all variants. Freeze exact source, dependency and model identities, seed separation, custody, reporting, recovery, fixed design and scoring after independent review. Obtain separate explicit owner approval before generating the 300 histories.

The [projection](RUNTIME.md) is about 3.0 h for D2 versus 2.0–2.1 h for D0. D2 still needs that complete rehearsal. This PR contains development evidence only. It changes neither the active simulator and historical filter implementation nor the academic submission.
