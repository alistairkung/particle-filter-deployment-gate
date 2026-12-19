# Proposed academic revisions

These recommendations are for a subsequent edition. Keep the current submission, development evidence, animations and 9:30 recording intact. Preserve the original closeout and identify the additional work as a later, prospectively amended experiment.

## Section 4 · Particle-filter methodology

Retain the state, public outbox contract, FIFO propagation, reconstruction and matched actions. Update the observation and numerical descriptions. Suggested text follows.

> We retained the corrected pending-count law and replaced the shared-slope publication-delay model with three regime-specific ordinal logistic regressions. Each estimates its own scaling, slopes and ordered thresholds, preserving the original timing bands, feasible support and .001 smoothing. At inference each particle uses its proposed regime. We used 2,048 particles, systematic resampling below 1,024 effective particles before the decision, a primary half-life of 120 seconds and 256 matched forecast pairs per history and variant.

Distinguish the initial 1,024 to 2,048 failure in elevated demand (.03519 RMS against .030) from the authorised final extension. The 2,048 to 4,096 check passed at .02257. Pooled Promote variation narrowly passed at .0299868124. Some per-condition values exceeded .030. Keep the single B observation in the 5–10 s delay band and the remaining four known-state and eight sequential delay flags visible.

## Section 5 · Evaluation methodology

> We selected the method on development evidence before protected access. The historical study withheld evaluation because empirical calibration remained unresolved and the full runtime had not been verified. A prospective amendment accepted the residual calibration limitations for the predictive question. After timing all methods and locking the full-development fits, we evaluated exactly 300 unseen histories, 100 per condition. Each contributed one matched Hold and Promote outcome. The sole primary contrast was temporal logistic regression MSE minus full D2 MSE on the signed change in breach risk.

Include the prior, age, snapshot, temporal, sampled-work and full predictors and both fixed sensitivities. State the six-reading temporal feature window and twelve-reading filter history. Distinguish the 1,200 training histories, the 36 out-of-fold diagnostic histories and the in-sample rehearsal. Give the paired 10,000-resample stratified percentile rule, positive-variance requirement, fixed-forecast qualification and achieved half-width. Keep the finite-budget losses as delivered.

## Section 6 · Results and discussion

Retain development calibration and numerical validation as a separate subsection. Lead the predictive results with the [independent table](tables/results.md) and [interval figure](figures/intervals.svg). Suggested conclusion follows.

> On 300 independent histories, the full particle filter achieved incremental-risk MSE .212557 versus .212253 for temporal logistic regression. The paired difference was −.000304, with a 95% interval from −.005406 to +.005030. This leaves superiority unresolved. Temporal regression also had lower observed Hold and Promote Brier scores. The full filter's development advantage in estimating unfinished work reversed, with independent RMSE 68.93 ms versus 61.79 ms for temporal regression. Replacing the inferred work with a regime-specific training draw produced a difference of −.000641 [−.002028, +.000241]. The independent evidence provides no clear benefit from history-specific work in this forecasting procedure.

Discuss both demand regimes. D2 identified 91/100 reference and 58/100 elevated histories. Temporal identified 81 and 72. Both identified every slow publisher. Explain why average errors in the two action forecasts can cancel in the signed increment. Mention the 60 s and 240 s results as descriptive. Do not claim equivalence, infer a causal explanation from the ablation, switch the primary model or recommend production rollout. Update the abstract and introduction to match.

## Appendix plan

| Existing location | Proposed addition |
|---|---|
| A · Simulator | Keep parameters. Cross-reference the unchanged tree and deadline rule. |
| B · Calibration | Add [D2 development evidence](../../issue-25/extension/README.md), sparse-category counts, original discrepancies and residual flags. |
| C · Particle convergence | Show the original failure before the final authorised doubling. Add the [support diagnostic](APPENDIX.md#posterior-support). |
| D · Forecast stability | Give 256 and 512 results, individual exceedances and conditional Monte Carlo variability. Separate these runs from final evaluation costs. |
| E · Additional results | Retain 36-history development tables with explicit labels. Add the [independent scores](tables/scores.csv), [action calibration](tables/calibration.csv), [paired contrasts](tables/contrasts.csv) and sensitivity results. |
| New reproducibility section | Link the amendment, freeze, model hashes, raw seals, reconstruction receipt, independent reviews and runtime. State zero exclusions. |

## Presentation and narration

The current animation shows a real historical D0 population of 1,024 particles. If retained in a later edition, identify it explicitly as a development illustration and preserve the historical trace and counts. Avoid relabelling that animation as a D2 run. Keep the paired-action illustration as an explanation of matching. The following script suggestions fit the existing slide topics. Retiming and rehearsal would be required before a new recording.

**Slide 9 · Numerical validation, 41 s.** Show the failed and successful D2 doublings and the narrow pooled pass.

> The animation used our earlier development filter. For the final model, we fitted a separate delay relationship for each regime. Our first particle-count check failed under elevated demand. One further doubling supported 2,048 particles. We kept 256 paired forecasts. The variability check passed narrowly, and some calibration discrepancies remained. We froze that model before looking at any independent history.

**Slide 10 · State estimation, 34 s.** Use [the state comparison](figures/state.svg).

> We tested 300 new histories, a hundred in each condition. Both methods recognised every slow publisher. The filter identified 58 elevated-demand histories, compared with 72 for temporal regression. It also estimated unfinished work less accurately. Its error was about 69 milliseconds, against 62 for regression. That reverses the small advantage we saw during development.

**Slide 11 · Forecasts, 39 s.** Use [both intervals](figures/intervals.svg) with a zero line. Mark temporal minus full as primary.

> Our main question was how much risk would change if we promoted. Temporal regression had slightly lower error, but the interval crosses zero. We also replaced the estimated work with a random training example from the same inferred regime. That interval crosses zero too. We couldn't establish a forecasting advantage for the filter or for estimating the current workload.

**Slide 12 · Conclusion, 50 s.** Replace the current claim about improved work estimation. End on the scope of inference.

> In this simulated system, we couldn't show that the particle filter improved incremental-risk prediction. Similar incremental errors can hide different action forecasts. The filter underestimated both risks on average, particularly under elevated demand. When we subtracted one risk from the other, some of those errors cancelled. This result leaves the comparison open. It doesn't establish that the methods are equivalent or that either is ready to guide a real deployment.
