# Issue #16 · First passing particle-state comparison

**PASS for particle states on the development panel.** At 1,024 → 2,048, all three conditions met both limits. The [prespecified rule](PLAN.md) selects the smaller count, **1,024 particles**, as the numerical candidate. We stopped before 4,096. This decision covers cut states only. Method lock remains withheld and protected evaluation remains closed.

[Section 6](../SECTION_6.md) · [Appendix tables](APPENDIX.md) · [Reproduction](REPRODUCE.md) · [Run manifest](panel/convergence.json) · [Computed results](summary.json)

## Which comparison passed?

Each cell shows the largest of the three regime-probability RMS changes and the RMS change in mean unfinished DB work (ms). For each component we compare 48 paired cut estimates per condition and 144 pooled. Every condition must meet .030 and 10 ms. Bold entries exceed a limit.

| PR #18 likelihood | Reference A | Elevated background B | Slow publisher C | Pooled | State test |
|---|---:|---:|---:|---:|---|
| 128 → 256 | .0086 / 3.36 | **.0735** / 9.04 | **.4330** / **15.73** | **.2536** / **10.65** | Fail |
| 256 → 512 | .0049 / 2.33 | **.0507** / 8.86 | **.2041** / 6.69 | **.1215** / 6.55 | Fail |
| 512 → 1,024 | .0023 / 1.55 | **.0416** / 8.83 | <.0001 / 1.91 | .0240 / 5.29 | Fail |
| 1,024 → 2,048 | .0026 / 1.28 | .0276 / 5.33 | <.0001 / 1.65 | .0160 / 3.31 | Pass |

The [original study](../README.md) and [first extension](../extension/README.md) each failed within their authorised ranges. The last row adds only 144 runs at 2,048. The driver verified the PR #18 model, five training inventories, fitted coefficients, readings, Python and numerical package versions and four filter seeds for each of the same 36 held-out histories. It paired each new cut state with the saved 1,024 state for the same history and repeat.

![Changes between counts and dispersion across four independent seeds in B and C](convergence.png)

The B probability change cleared the limit by .0024. Its RMS within-history seed SD fell from .0358 to .0226 and the corresponding work dispersion fell from 6.25 to 2.55 ms. At the candidate count, .0358 still exceeds .030 numerically. This describes variation across independent seeds at fixed N. The paired change determines the verdict. Improvement was uneven. A's probability change rose slightly on the last doubling. All results are empirical on 12 histories per condition with four repeats each.

## Where B still disagreed

![RMS difference in the posterior probability of elevated background by history and observation time](background.png)

Each cell compares four paired estimates of P(B) on one history at one reading. Across B, RMS disagreement rose from .0058 at −30 s to .0202 at −25 s, reached .0289 at −10 s and ended at .0276. B6, B0, B5 and B3 contributed 23.4%, 17.0%, 13.4% and 12.9% of the squared cut change in P(B). Both A and B retained positive posterior mass at every B cut for both counts. The observed mark counts exclude C in these histories.

**B6, repeat 0** had the largest absolute cut probability difference. As marks fell from 213 to 142 and pending rows rose from 0 to 92, a few particles carried much of the weight. The runs resampled at identical times. Their B probabilities briefly came back together at −20 s and then separated again. Each pair below gives 1,024 / 2,048.

| Reading end | P(B) | ESS before resampling | Max weight | Surviving initial ancestors | Mean work (ms) |
|---|---:|---:|---:|---:|---:|
| −30 s | .006 / .005 | 632 / 1,229 | .002 / .001 | 354 / 692 | 15.6 / 15.6 |
| −25 s | .904 / .858 | 5.1 / 9.4 | .422 / .305 | 113 / 273 | 277.6 / 225.6 |
| −20 s | .999 / .999 | 376 / 601 | .010 / .006 | 30 / 77 | 131.1 / 147.5 |
| Cut | .615 / .538 | 674 / 1,288 | .006 / .003 | 28 / 66 | 19.6 / 18.4 |

**B5** accounted for 62.5% of the squared work change in B. Repeat 3 alone shifted from 145.3 to 119.5 ms at the cut. The condition RMS criterion allows substantial changes on individual histories.

Across the 48 B runs, resampling occurred at 201 and 202 of 528 eligible updates. Nine pairs had different schedules. Median minimum ESS rose from 191 to 391 and median surviving initial ancestors at the cut from 163 to 326.5. The traces show concentrated weights and sensitivity to finite samples. They cannot separate the effects of propagation, weighting and resampling. We found no new evidence of an implementation defect.

## What happened to C?

At 128 and 256 particles, some runs had no positive C mass at the first affected reading. At 512, 1,024 and 2,048 all 48 runs per count favoured C from that reading through the cut. At −25 s all 48 resampled at each of the two largest counts. Median ESS rose from 10.25 to 19.95 and median maximum weight fell from .138 to .068. Median initial ancestors surviving at the cut rose from 12 to 22.5. Concentration remains pronounced. Four repeats cannot rule out rare support loss, and agreement about the hidden state cannot establish calibration.

## Resources and next decisions

On six workers, the 2,048 stage took 986.0 s. Filtering including worker shutdown used 986.3 of the authorised 3,600 s. Development setup took 86.7 s, for 1,073.0 s in total. Peak RSS was 305.0 MiB for the largest worker and 249.7 MiB for the parent. These are separate process peaks. See the [appendix](APPENDIX.md) for all populations.

The earlier [K = 64 check](../README.md#forecast-implications) failed at fixed 256-particle posteriors. No additional forecasts were run. Next, prespecify the forecast budget study at the candidate N. Compare independent batches on fixed posteriors for full and regime-conditional work. Require ≤ .030 pooled RMS seed error for hold, promote and signed incremental risk at both K and 2K. At the chosen K, the [methods plan](../../../METHODS_PLAN.md#numerical-budget-and-reproducibility) also requires a coupled 1,024-to-2,048 incremental-risk loss check against repeat-seed variation. Use common development settings for #17 and report numerical uncertainty. Likelihood discrepancies, forecast stability and end-to-end runtime remain open. No comparative score informed N.
