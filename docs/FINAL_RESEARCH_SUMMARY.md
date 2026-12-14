# AIMS5701 · Final research findings

**Development investigation complete · Primary comparison inconclusive · Method lock withheld**

This is the evidence reference for Sections 6 and 7. The [report evidence index](REPORT_EVIDENCE.md) maps each finding to its tables, figures and verification records. The scientific investigation ended on 14 December 2026. The figures below describe a synthetic system.

## Research question

A controller can see an outbox backlog but cannot see the queries competing for its shared database. Would inferring the hidden state help predict how much write risk changes if the controller increases Java traffic from 25% to 60%?

The filter estimated unfinished work somewhat better on average than the temporal-history predictor. **We could not establish that it forecast the change in breach risk better.** This distinction matters when choosing a model for a decision. Two action forecasts can move together, leaving their difference nearly unchanged.

## What the earlier studies established

**Feasibility · GO.** The [frozen FIFO simulator](../simulator/README.md) gives both routes one database and a common publisher. In the [paired pilot](../feasibility_pilot/FEASIBILITY_REPORT.md), promotion raised breach risk by 39.00 percentage points at reference demand and 17.25 points at higher demand. At higher demand, hold risk was already 82.25%, limiting the possible increase. In a separate publisher-only control, slowing acknowledgement made the oldest pending row at least five seconds older in all 400 pairs. Neither branch breached in any pair. Backlog could therefore worsen even with healthy writes.

**Telemetry sufficiency · READY for a forecasting study.** In the [earlier telemetry study](../telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md), history reduced mean squared error relative to the best constant by .000834 for realised background demand and .003591 for signed incremental risk. The simultaneous one-sided lower bounds were .000725 and .000326. Between-condition differences drove the gains. For signed risk, the gain over the complete latest reading was .00146 with a descriptive 95% interval of [−.00076, +.00362]. These are published findings from a separate evaluation. Its previously inspected holdout was excluded from the particle-filter study.

## How the filter and forecasts worked

Each history supplied twelve five-second outbox readings before the decision. The [bootstrap filter](../particle_filter/filter.py) tracked a joint distribution over operating regime and unfinished DB service. Regimes were reference demand (A), elevated demand (B) and slow publishing (C). The filter started empty with equal regime probabilities, propagated hypothetical FIFO work and weighted the particles by the observation likelihood. It used systematic resampling below half the population in effective sample size before the cut. The decision used the weighted cut population.

For each [forecast pair](../particle_filter/forecast.py), a sampled state and reconstructed publisher obligations supplied the same starting point to hold and promote. Both branches shared future primitive draws and kept the sampled regime for 120 seconds. We assigned eligible writes to four fixed 30-second windows by their 250 ms deadlines. A branch breached if more than 5% were late in any nonempty window. The signed target was the promote breach indicator minus the hold indicator. Each history supplied **one** matched outcome regardless of the number of simulated futures.

The likelihood and reconstruction used five root-disjoint development folds over 1,200 histories. The comparison used 36 held-out histories, 12 per condition, also used for numerical checks. Neither the filter nor the direct predictors trained on their own held-out histories. Reuse for diagnostics and budget selection limits generalisation.

## Section 6 · Development results

### Observation likelihood

The original model mispredicted high pending counts even when given the true development states. With a fresh starting count the slow-publisher update in [PR #18](https://github.com/alistairkung/particle-filter-deployment-gate/pull/18) models new commits using the identity *ending pending = starting pending + commits − completed marks*. This distinguishes inherited backlog from new work.

| Slow-publisher backlog tail | Original prediction | Corrected prediction | Observed |
|---|---:|---:|---:|
| Given true boundary states | 15.93% | 9.86% | 10.08% |
| Sequentially inferred states | 14.62% | 8.86% | 13.89% |

The correction improved conditional calibration but increased the absolute sequential discrepancy on the smaller panel. These checks used different amounts of data. The [sequential diagnostic](../particle_filter/results/issue-15/README.md) used 128 particles. Its results cannot establish calibration at the final budget. Remaining discrepancies include conditional delay, count tails, empty-outbox frequency and serial dependence in residuals. **Calibration remains unresolved.**

### Numerical budgets

**Development configuration** · 1,024 particles, 256 matched pairs per forecast, 120-second pre-decision regime half-life and the corrected PR #18 observation likelihood.

- **Particle states passed per condition.** With four paired seeds per history, the corrected 128 → 256, 256 → 512 and 512 → 1,024 comparisons failed. Two separately authorised extensions preserved those failures. At 1,024 → 2,048 the largest regime-probability and mean-work RMS changes were .0276 and 5.33 ms, both in B, against limits of .030 and 10 ms. We chose the smaller population and stopped before 4,096. B's fixed-count seed dispersion was still .0358 at 1,024. [State results and traces](../particle_filter/results/issue-16/bounded/README.md)
- **Forecast pairs passed the pooled rule.** The earlier 64-pair test failed at 256 particles. At 1,024 particles, four forecast batches per fixed posterior met the pooled .030 RMS seed-error limit at both 256 and 512 pairs for every output and both variants. The largest estimate was .02877. The revised schedule skipped 128 pairs. Some A and C estimates exceeded .030 at 256. Doubling the particle count at 256 pairs changed signed incremental-risk MSE by −.000016 and −.000781 in independent batches, smaller than their repeat SDs of .001419 and .001278. [Forecast budget and costs](../particle_filter/results/issue-16/forecast-budget/README.md)

These checks measure numerical repeatability under the model. More particles can reduce sampling error while the model continues to assign inaccurate likelihoods.

### Hidden state and decision value

On the [final development panel](../particle_filter/results/issue-17/APPENDIX.md), pooled unfinished-work RMSE was 52.4 ms for the filter and 55.8 ms for temporal history. Regime Brier scores were .19251 and .11569 respectively, where lower is better. The filter classified all 12 A histories but only 7 of 12 B histories correctly against the other nominal-publisher regime. Temporal history distinguished all 24. In C, near-certain classification coexisted with work RMSE of 69.1 ms, worse than the 66.4 ms from the evaluator's true-regime training mean.

| Signed incremental-risk MSE contrast | Difference | Paired 95% interval |
|---|---:|---:|
| Temporal history (.19106) minus full filter (.19396) | −.002901 | [−.017461, +.011308] |
| Regime-conditional work (.19492) minus full filter (.19396) | +.000962 | [+.000198, +.001736] |

Positive differences favour the full filter. Differences use unrounded scores. The intervals resampled whole histories 10,000 times within conditions, keeping all methods paired and forecasts fixed. The [six-method tables](../particle_filter/results/issue-17/APPENDIX.md) also show that promotion Brier was .18518 for the filter versus .17788 for temporal history. The filter's mean promotion forecast was .615 against .722 observed.

**Primary result · INCONCLUSIVE.** The interval permits gains and losses. Neither superiority nor equivalence is established.

**Work ablation · Practical benefit unresolved.** Replacing history-specific work with a training draw conditional on the sampled regime slightly increased loss in the prespecified comparison. Its interval excludes zero conditional on the simulated forecasts. Three of four additional matched batches on a separate set of fixed posteriors gave the opposite sign. The batches varied futures on the same histories. They add no independent histories. The [original seed allocation and bootstrap shared an underlying sequence](../particle_filter/results/issue-17/README.md). A bootstrap audit using a separate stream preserved both interval interpretations.

## Section 7 interpretation and limits

An informative sensor can support several competing explanations. In C, small particle populations sometimes had no positive weight on the newly plausible regime. In B, appreciable disagreement persisted even when both explanations survived. More particles helped stabilise the estimates. The remaining problem is whether the estimated state contains accurate, decision-relevant information under the chosen horizon.

- **Initial conditions.** The simulator started empty and delivered readings immediately. Performance when monitoring begins with an unknown queue and ongoing publisher work is unmeasured. Short or ambiguous histories can leave the posterior sensitive to the initial regime weights, which were uniform here.
- **Regime assumptions.** The three regimes exclude simultaneous high demand and slow publishing. Under that untested combination the filter could attribute backlog to the wrong cause and miscalibrate both action forecasts. The forecast assumed no regime switches after the decision. Sensitivity to alternative persistence settings was not established.
- **State representation.** The filter omitted exact queue order and publisher phase. Forecasts reconstructed outstanding obligations. [Revealing publisher phase and residual acknowledgement time](../particle_filter/results/development/phase_challenge.md) changed five-second prediction errors little where both reconstructions had support. The effect elsewhere remains unknown.
- **Decision scope.** The small, reused synthetic panel and sparse calibration bins limit precision. A deployment policy, decision costs and production reliability remain outside the evidence.

**Final disposition.** Core implementation and the bounded development investigation are complete. The numerical checks passed under their specified rules. Residual calibration problems and incomplete validation, including runtime verification for all planned variants, preclude method lock. Protected readiness is **BLOCKED**. The particle-filter protected evaluation was **NOT CONDUCTED**. The original plan remains a record of intended work.

### Proposed future work

1. Test whether the readings can better distinguish reference and elevated demand. Recheck conditional and sequential calibration of counts, timing and serial residuals.
2. Examine alternative transition assumptions and richer representations of queue order, publisher progress and residual acknowledgement time.
3. In an evaluator-only experiment, supply the true regime and true unfinished work separately and together. A gain could implicate inference error. Little gain even with true state would motivate examining the forecast model, endpoint and the predictive value of the state itself. Keep those inputs outside controller forecasts.
4. Investigate whether initial work matters more over shorter horizons. A transient effect may be obscured when a breach in any later window determines the outcome.
5. Consider a fresh independent protected evaluation only after successful method validation, separate random streams, method lock, runtime verification and owner approval.

These are proposals. No additional experiments were conducted for closeout.
