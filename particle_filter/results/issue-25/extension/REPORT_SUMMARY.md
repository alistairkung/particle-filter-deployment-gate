# Report-ready summary · Final development study

## Suggested text

Elevated database demand increases waiting at the shared database. Slow acknowledgement delays publication outside the database. These mechanisms may give the same pending count and oldest pending age different implications for completed publication delay. We therefore tested whether the filter should relate its observations to the hidden state differently in each operating regime.

We compared three ordered logistic models on the same 1,200 development histories. The original model (D0) used regime offsets and shared slopes. D1 added regime interactions with current pending count and oldest-age band. D2 fitted a separate set of coefficients and ordered thresholds within each regime. All candidates retained the same timing bands, feasibility constraints and regularisation rule. Five-fold validation kept all 12 observations from each history together.

D1 improved mean held-out conditional log probability by 0.00417 nats per reading, below the prespecified 0.01 threshold. D2 improved it by 0.05730 nats (paired 95% interval 0.05205 to 0.06239) and reduced repeated delay discrepancies from 12 to four. Sparse long delays limited threshold estimation. The original investigation stopped when D2's regime probability change under elevated demand exceeded the 0.030 limit at 1,024 versus 2,048 particles (0.03519). A subsequent, prospectively authorised final doubling gave 0.02257 at 2,048 versus 4,096. Every condition then met the probability and work tolerances. Both forecast budgets passed, with a maximum pooled variability of 0.029987.

At 2,048 particles, D2 improved sequential delay log probability by 0.03560 nats overall on 36 development histories. Regime Brier fell from 0.19251 to 0.17325. The filter identified eight of twelve elevated-demand histories, compared with seven for D0 and twelve for temporal regression. Sequential delay prediction weakened within elevated-demand intervals. Overall unfinished-work RMSE rose from 52.41 to 52.97 ms. The improvements in inference were therefore partial.

We selected D2 at 2,048 particles and 256 matched pairs under the amended development criteria. This roughly doubled filtering cost. The signed incremental-risk MSE was 0.19024 for D2, 0.19396 for D0 and 0.19106 for temporal regression. The paired temporal-minus-D2 difference was +0.000814 (95% interval −0.011899 to +0.014393). The development evidence left comparative forecasting performance unresolved. Replacing inferred work with a random training draw increased MSE by 0.001313 in the main comparison, but the direction varied with simulation draws. These results concern a reused development panel. Calibration discrepancies remain, and performance on independent histories has yet to be measured.

## Suggested edits to the submission

| Location | Suggested amendment |
|---|---|
| Section 4, Particle-Filter Methodology | In Observation Likelihood, add the physical motivation and the three ordered regressions. Explain that the generating regime is used for training and the proposed particle regime for filtering. Keep the existing backlog correction, physical constraints, propagation and forecasting law. |
| Section 5, Evaluation Methodology | Separate known-state cross-validation, the 36-history sequential and numerical panel, and the future independent sample. State the paired score, original failure, dated final amendment, acceptance rules and corrected bootstrap streams. Explain why forecast rankings could not influence selection. |
| Section 6, Results and Discussion | Keep the initial D0 findings. Add the subsequent D2 results, the weaker B interval score, calibration limits, near-threshold forecast variability, mixed work estimates and inconclusive forecast contrasts. Compare filtering cost and distinguish estimated from measured evaluation time. |
| Appendix B | Add age-by-regime calibration, rare-band training support, coefficient variability, repeated discrepancies and residual dependence. |
| Appendix C | Preserve the failed D2 doubling. Add the next comparison, all component tolerances, ancestry, B1/B3/B10 and the two [state figures](DIAGNOSTICS.md). |
| Appendix D | Add both forecast budgets for both variants, the coupled comparisons, the [precision figure](figures/forecasts.png), timings and memory. |
| Appendix E | Add the [eight-row table](FORECASTS.md), strata, matched counts, both D0 and D2 contrasts, action calibration and Monte Carlo sensitivity. Label all of these as development evidence. |

Appendix A's simulator parameters remain unchanged. The existing submission files have not been edited.
