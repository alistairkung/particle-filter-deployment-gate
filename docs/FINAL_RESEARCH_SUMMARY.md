# AIMS5701 · Final research findings

**Independent evaluation complete · 19 December 2026 · Further experimentation concluded**

Does inferring the hidden state of a shared database improve forecasts of the extra breach risk of promoting Java traffic from 25% to 60%? **The independent evidence leaves superiority unresolved.** On 300 unseen histories, temporal logistic regression had slightly lower incremental-risk mean squared error (MSE) than the full D2 filter. The paired 95% interval admits advantages in either direction. The filter met its numerical criteria, yet its action and hidden-state scores were worse on average.

[Evidence by report section](REPORT_EVIDENCE.md) · [Complete independent results](../particle_filter/results/issue-27/independent/README.md) · [Archive checks](RESEARCH_VERIFICATION.md) · [Original development closeout](https://github.com/alistairkung/particle-filter-deployment-gate/blob/74f91bd7820a4bc3147d26da6df0a81dd6c04756/docs/FINAL_RESEARCH_SUMMARY.md)

## Final disposition

| Investigation | Disposition |
|---|---|
| Simulator v1, feasibility and telemetry sufficiency | Complete. The pilot supported the intervention. The separate telemetry study supported a forecasting investigation. |
| Particle-filter implementation and development | Complete. D2 selected on development evidence. |
| Observation-likelihood refinement | Complete with residual calibration and support limitations. |
| Particle-state convergence | Passed the per-condition 2,048 → 4,096 check. Selected 2,048. |
| Forecast stability | Passed the pooled rule at K = 256 and 512. Selected 256. Individual conditions exceeded the pooled limit. |
| Method lock and runtime | Lock complete under the prospective amendment. Full development rehearsal passed. |
| Independent prediction | Complete, 100 histories per condition, no exclusions. Primary superiority inconclusive. |
| Forecast benefit of history-specific work | Unestablished. |
| Practical deployment readiness | Unestablished. The research programme has concluded. |

## Why measure the increment?

A staged Ruby-to-Java migration can change how much time a write occupies a shared database. In the [simulator](../simulator/README.md), mean synchronous service including the transactional outbox insert was 12 ms on Ruby and 16 ms on Java. Background queries, writes and publisher visits shared one non-preemptive FIFO queue. The controller could observe committed outbox rows and publication marks. It could not inspect background demand, the queue, the publisher's private state or future workloads.

The [feasibility pilot](../feasibility_pilot/FEASIBILITY_REPORT.md) found a 39.00 percentage point increase in breach risk under reference demand and a 17.25 point increase under higher demand, each over 400 matched pairs. Hold already breached in 82.25% of the higher-demand histories. A separate slow-publisher control produced an older backlog without breaches in either branch. A large backlog alone is ambiguous.

The [telemetry study](../telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md) then asked what information the readings carried. History improved on the best constant by 0.000834 MSE for realised background demand (800 histories) and 0.003591 for signed incremental risk (1,200). The simultaneous one-sided lower bounds were 0.000725 and 0.000326. Much of the information distinguished conditions. The gain over the latest complete snapshot for incremental risk was uncertain. This earlier protected population contributed no histories to the independent PF test.

## From hidden state to action probabilities

Every evaluation history began empty at reference demand. For the last 30 of 60 observation seconds and throughout both futures, the assigned condition was A (3.5 background queries/s, 2 ms acknowledgement), B (5.5/s, 2 ms) or C (3.5/s, 50 ms). The simulator supplied twelve immediate five-second readings at 25% Java. Each gave pending count, oldest pending age, publication throughput and median completed publication delay. The assignment, onset and true unfinished work stayed private.

The [bootstrap filter](../particle_filter/filter.py) tracked regime and unfinished DB service jointly. It started with equal regime probabilities, propagated hypothetical FIFO work and scored each reading once. Before the decision it resampled systematically below half the particle population in effective sample size. The primary transition half-life was 120 seconds. The weighted cut posterior supplied joint draws for [matched forecasts](../particle_filter/forecast.py). Each pair shared reconstructed publisher obligations, a fixed sampled regime and future primitive draws. Only the routing threshold for new writes changed. The ablation retained the sampled regime and substituted a training draw of cut work conditional on it.

The locked public comparators were the prior, latest oldest pending age, current snapshot and temporal regression. The latter summarises the latest six intervals. The filter assimilates twelve. The [comparison](adr/0013-baselines-and-protected-evaluation.md) concerns these complete procedures under the same observation contract. It cannot isolate the effect of particle filtering alone.

## Development and model selection

The 1,200 ordinary development histories supplied 14,400 intervals. Five folds kept entire histories together, with 960 training and 240 validation histories in each fold. The 36-history diagnostic panel drew 12 per condition. Out-of-fold predictions excluded the scored histories from their respective fits. Reuse for diagnostics and budget decisions limits claims from this panel.

1. **Counts and timing.** The [initial conditional model](../particle_filter/results/development/TEACHER_VALIDATION.md) scored marks, pending count, age and delay in order. [PR #18](../particle_filter/results/issue-15/README.md) modelled new commits separately from inherited pending rows for a slow publisher with a fresh starting reading. Under known boundary states, predicted high backlog frequency moved from 15.93% to 9.86% against 10.08% observed. The smaller 128-particle sequential check worsened from 14.62% to 8.86% against 13.89%. Twelve of 15 remaining repeated known-state discrepancies involved delay.
2. **First closeout.** [D0 numerical checks](../particle_filter/results/issue-16/SECTION_6.md) retained the failed smaller doublings and 64-pair check before selecting 1,024 particles and 256 pairs. The [36-history comparison](../particle_filter/results/issue-17/README.md) was inconclusive. The [14 December record](https://github.com/alistairkung/particle-filter-deployment-gate/blob/74f91bd7820a4bc3147d26da6df0a81dd6c04756/docs/FINAL_RESEARCH_SUMMARY.md) correctly withheld method lock because of unresolved calibration and incomplete runtime verification. The [D0-only extension](https://github.com/alistairkung/particle-filter-deployment-gate/issues/24) stopped before protected access.
3. **Delay refinement.** [D0, D1 and D2](../particle_filter/results/issue-25/README.md) used the same allowed timing bands and physical masks. D0 shared slopes with regime offsets. D1 added interactions with pending count and age band. Its gain of 0.00417 nats per reading fell below 0.01. D2 estimated separate slopes and thresholds within each regime. Its held-out conditional log probability improved by 0.05730 nats [0.05205, 0.06239]. Known-state delay flags fell from 12 to 4. Counts of flags alone did not decide selection.
4. **Numerical extension.** D2 initially failed at 1,024 → 2,048 particles in B (0.03519 against 0.030). After a [separately authorised doubling](../particle_filter/results/issue-25/extension/PLAN.md), the maxima at 2,048 → 4,096 were 0.02257 for regime probability and 1.804 ms for work, below 0.030 and 10 ms. [Forecast checks](../particle_filter/results/issue-25/extension/FORECASTS.md) passed at 256 and 512 pairs. At 256, pooled full Promote variability was 0.0299868124 against 0.030. Four batches give limited precision. Promote reached 0.03057 in A and 0.03199 in C.
5. **Selection.** At 2,048 particles [sequential delay](../particle_filter/results/issue-25/extension/SEQUENTIAL.md) improved by 0.03560 nats overall but deteriorated by 0.01218 within B intervals. Delay flags fell from 11 to 8, with 15 sequential flags overall. Regime Brier improved from 0.19251 to 0.17325. Work error rose slightly. The owner adopted D2 on development likelihood, state and stability evidence before independent access. Forecast rankings played no role.

## Independent design and method lock

The [prospective amendment](../particle_filter/results/issue-27/PROTOCOL_AMENDMENT.md) replaced the suspended D0 proposal, superseded the internal 15 December target and recorded the 24 December 2026 submission deadline. It accepted residual miscalibration for testing predictive usefulness. All earlier failures stand. The original sample size, population, comparator and paired scoring remained fixed.

The [final fit](../particle_filter/results/issue-27/METHOD_LOCK.md) used all 1,200 development histories, the corrected count law and three D2 ordinal delay laws. It retained the locked direct regressions, empirical reconstruction donors and regime-specific work distributions. The same 36 development histories served in a separate **in-sample runtime rehearsal**. Its scores contribute nothing to either scientific comparison. Following review and a committed [freeze](../particle_filter/results/issue-27/freeze.json), the owner separately authorised execution.

Each of the 300 new histories yielded **one** matched evaluator pair over 120 seconds. Hold stayed at 25% Java and Promote moved to 60%. Eligible post-cut writes were assigned by their 250 ms deadline to four successive 30-second windows, open on the left and closed on the right. Commit at the deadline was timely. More than 5% late in any nonempty window constituted a breach. Predictions were sealed before outcome generation.

For each history, square the error between predicted Promote minus Hold probability and observed Promote minus Hold indicator. Hold-only breaches would contribute −1 to the signed target. None occurred here. Average the paired loss differences equally over A, B and C. Each of 10,000 percentile bootstrap resamples drew 100 whole histories within each condition with replacement, retaining all actions and methods together. Both contrasts had positive estimated sampling variance. Fits and finite forecasts were held fixed. No forecast-noise correction was applied.

## Development versus independent evidence

| Metric | D0 development | D2 development | D2 independent |
|---|---:|---:|---:|
| Histories | 36 | Same 36 | 300 unseen |
| Particles | 1,024 | 2,048 | 2,048 |
| Matched pairs per forecast | 256 | 256 | 256 |
| Temporal incremental MSE | 0.19106 | 0.19106 | 0.21225 |
| Full filter incremental MSE | 0.19396 | 0.19024 | 0.21256 |
| Temporal − full | −0.002901 | +0.000814 | −0.000304 |
| Paired 95% interval | [−0.017461, +0.011308] | [−0.011899, +0.014393] | [−0.005406, +0.005030] |
| Sampled work − full | +0.000962 | +0.001313 | −0.000641 |
| Filter work RMSE (ms) | 52.41 | 52.97 | 68.93 |
| Temporal work RMSE (ms) | 55.84 | 55.84 | 61.79 |
| Filter regime accuracy | 86.1% | 88.9% | 83.0% |

Sources are the [original D0 comparison](../particle_filter/results/issue-17/README.md), [out-of-fold scores](../particle_filter/results/issue-27/independent/tables/development.csv), [independent scores](../particle_filter/results/issue-27/independent/tables/scores.csv) and [contrasts](../particle_filter/results/issue-27/independent/tables/contrasts.csv). The D0 interval is the original one. Its allocation and bootstrap streams shared a starting sequence. A [separate-stream check](../particle_filter/results/issue-17/REPRODUCE.md) preserved the interpretation. The samples are never pooled. D0 was absent from independent evaluation.

**Primary comparison.** Positive differences favour full D2. Its small developmental point advantage did not recur. The independent interval narrowed to a half-width of 0.005218 from 0.013146 for development D2. Both include zero. The results establish neither superiority nor equivalence.

**History-specific work.** The development ablation interval [+0.000519, +0.002093] favoured full D2, although a repeat batch changed sign. The independent difference was −0.000641 [−0.002028, +0.000241]. The positive finding did not replicate. The reverse benefit also remains unestablished.

## Independent diagnosis

| Condition | Correct temporal / D2 | Work RMSE ms, temporal / D2 | Increment MSE, temporal / D2 |
|---|---:|---:|---:|
| A · Reference | 81 / 91 | 49.02 / 50.04 | 0.254212 / 0.247115 |
| B · Elevated demand | 72 / 58 | 65.47 / 83.72 | 0.153060 / 0.157267 |
| C · Slow publishing | 100 / 100 | 69.03 / 68.87 | 0.229487 / 0.233288 |
| Balanced population | 253 / 249 | 61.79 / 68.93 | 0.212253 / 0.212557 |

Temporal achieved 84.3% accuracy and 0.20420 multiclass Brier against 83.0% and 0.25951 for D2. All 42 missed B histories were labelled A by D2. The earlier work advantage reversed. The largest contribution to the pooled squared-work error gap came from B. A showed a small gap in the same direction and C a small reversal. These associations do not establish why work estimation differed. Two slow-publisher histories, C003 and C062, temporarily lost true-regime support in the primary filter. Both recovered before the decision and remained in the analysis.

[Action means](../particle_filter/results/issue-27/independent/tables/action_means.csv) show 116 Hold and 209 Promote breaches. D2 predicted 32.70% and 64.16% against observed 38.67% and 69.67%. Shared underprediction partly cancelled in the mean increment, 31.45 percentage points predicted against 31.00 observed. Agreement of two means says little about individual histories. Temporal had lower observed Brier scores on both actions (0.19097 and 0.18282 versus 0.20242 and 0.19721). In B, both underestimated Hold risk substantially. The [calibration table](../particle_filter/results/issue-27/independent/APPENDIX.md#action-calibration) also separates latest backlog at the development median of 15.

### Half-life sensitivity

| Pre-decision half-life | Mean Hold / Promote | B recognised | Work RMSE (ms) | Increment MSE | Temporal − filter |
|---|---:|---:|---:|---:|---:|
| 60 s | 33.54% / 64.79% | 62/100 | 67.89 | 0.210845 | +0.001407 |
| **120 s primary** | **32.70% / 64.16%** | **58/100** | **68.93** | **0.212557** | **−0.000304** |
| 240 s | 32.03% / 63.81% | 55/100 | 67.79 | 0.212355 | −0.000103 |

Shorter persistence recognised more B and fewer A histories. Mean action risks remained too low throughout. Work RMSE varied by about 1.15 ms. The signed contrast changed direction and 60 seconds had the smallest observed MSE. These are descriptive sensitivities. The 120-second model remains primary.

## What the findings support

For this balanced synthetic workload, there is no demonstrated incremental forecasting advantage to justify the additional computation of the filter. The [runtime and verification record](RESEARCH_VERIFICATION.md) covers the three-hour execution, review and archive checks. The result concerns a specific forecasting task. It gives no evidence of universal regression superiority, a safe traffic change or operational readiness.

- The three regimes exclude simultaneous high demand and slow publishing. Such workloads could cause misattribution and poor calibration. Their performance is unmeasured, as are unexpected regime changes during the forecast and different population mixtures.
- A known empty physical start, immediate telemetry and uniform regime prior simplify inference. Short or ambiguous histories can retain prior dependence. Attaching to an already-running service with an unknown queue and publisher state remains untested.
- Queue order and publisher progress are approximate. In a [development phase diagnostic](../particle_filter/results/development/phase_challenge.md), revealing phase and residual acknowledgement gave little change on supported cases. The comparison lacked support for 433 intervals and one decision cut. Sparse long delays, including a single B training observation in (5, 10] seconds, constrain inference.
- Numerical repeatability does not guarantee calibration or predictive accuracy. Bootstrap coverage is approximate and excludes refitting and fresh Monte Carlo variation. Individual condition and sensitivity comparisons are descriptive. One matched outcome pair per history leaves irreducible outcome variation.

Future work could examine unknown initial states, overlapping disturbances, delayed observations and changes after the decision under separately specified studies. None forms part of this completed evaluation.
