# Authorised extension · 512 to 1,024 particles

> Historical decision at the 1,024 ceiling. See the [subsequent state check](../bounded/README.md) for the first passing comparison.

**Particle-state convergence — FAIL.** In elevated background demand (B), the largest RMS change in a cut regime probability fell from .0507 on the preceding doubling to .0416. The limit is .030 in every condition. Pooling hides this failure. Work passed in all three conditions. No particle budget is established.

[Protocol recorded before execution](PLAN.md) · [Reproduce](REPRODUCE.md) · [Run manifest](panel/convergence.json) · [Numerical summary](summary.json) · [Original failed investigation](../README.md) · [Section 6](../SECTION_6.md)

## Paired changes at the cut

Only the 144 runs at 1,024 particles are new. We paired them with the 144 retained 512-particle runs by development history and filter seed. The refitted PR #18 coefficients, public histories, five training inventories and four seeds for each of the 36 histories matched. The [methods plan](../../../METHODS_PLAN.md#numerical-budget-and-reproducibility) tests the RMS change of each probability and the mean unfinished DB work. Each condition has 12 histories × 4 repeats. Pooled results use all 144 differences per component.

| Condition | P(A) RMS | P(B) RMS | P(C) RMS | Work RMS (ms) | Result |
|---|---:|---:|---:|---:|---|
| A · Reference | .0023 | .0023 | 0 | 1.55 | Pass |
| B · Elevated background | **.0416** | **.0416** | 0 | 8.83 | Fail |
| C · Slow publisher | <.0001 | <.0001 | <.0001 | 1.91 | Pass |
| Pooled | .0240 | .0240 | <.0001 | 5.29 | Within limits |
| Limit | .030 | .030 | .030 | 10.00 | Each condition |

## Within-history variation

For each component, take the sample variance across the four seeds separately for each history, average across histories and take the square root. The probability columns show the maximum over the three components. The doubling criterion applies to the preceding table.

| Condition | Probability at 512 | At 1,024 | Work at 512 (ms) | At 1,024 (ms) |
|---|---:|---:|---:|---:|
| A | .0038 | .0027 | 2.21 | 1.63 |
| B | .0476 | .0358 | 5.92 | 6.25 |
| C | <.0001 | <.0001 | 2.66 | 2.27 |
| Pooled | .0276 | .0207 | 3.96 | 3.95 |

![Changes between particle counts and between seeds within each count for B and C](convergence.png)

## What persisted

**B remained sensitive to finite sampling.** B9, B5, B0 and B6 accounted for 23.3%, 22.7%, 19.2% and 15.8% of the squared change in P(B). B9, B6 and B5 were also the largest contributors on the previous doubling. Both A and B had positive mass at every B cut. The histories ruled out C by mark capacity, so shifts in P(B) were offset by opposite shifts in P(A).

For B9, repeat 1, P(B) was .021 versus .019 at −30 s. After 169 marks and 40 pending rows, both runs resampled at −25 s. At −20 s their estimates had separated to .331 versus .221. At the cut they were .329 versus .195. Both runs resampled at the same measurement times. Finite populations can therefore disagree even when resampling times agree. We cannot isolate the effects of propagation, weighting and ancestry from these traces. B5 accounted for 61.1% of B's squared work change. Its repeat 3 moved from 108 to 145 ms. The condition-level RMS test can pass despite a large individual change.

**C retained support after the change.** At both counts the first six readings excluded C. From −25 s through the cut, C had majority posterior mass in all 48 runs at every update. The earlier failures to represent C after onset did not recur. All 48 runs resampled at −25 s at each count. Median effective sample size then rose from 5.07 to 10.25 while median maximum weight fell from .241 to .138. Median surviving initial ancestors at the cut rose from 6 to 12. Single-ancestor cuts fell from three to zero. Both populations still concentrated on few lineages. This panel cannot establish that rare losses of support are eliminated or that high confidence is calibrated.

## Cost and stopping decision

Six workers completed 144 filter runs in 455.2 s including worker startup. Total elapsed time was 540.0 s including 84.4 s of setup. Peak RSS was 214.3 MiB for the largest worker and 186.5 MiB for the parent, measured separately. The prior six-worker 512 stages took 228.8 and 292.5 s with already-started workers.

We stopped at 1,024 as authorised. No forecasts were run in this extension. The original K = 64 failure and residual calibration discrepancies still block method lock. For #17, prespecify common development budgets for the full and ablated forecasts, pair their draws and report repeat-seed uncertainty alongside the comparison with temporal history. The state extension supplies no estimate of forecast stability at 1,024. No protected evaluation is authorised.
