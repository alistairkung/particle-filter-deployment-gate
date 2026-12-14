## Numerical stability of the particle filter

**The first passing doubling was 1,024 to 2,048 particles.** Following the methods plan, we retained the smaller count, 1,024, as the candidate for further development. We stopped at this first pass without running 4,096. The original investigation through 512 particles and the first extension through 1,024 both failed.

We paired 36 held-out development histories, 12 per operating condition, using the same four filter seeds per history across counts. Each entry gives the largest root-mean-square change in a cut regime probability and the RMS change in mean unfinished DB work in milliseconds. Each condition had to meet both limits of 0.030 and 10 ms. The pooled column uses all 144 paired changes per component.

| Likelihood and particles | Reference A | Elevated background B | Slow publisher C | Pooled | Result |
|---|---:|---:|---:|---:|---|
| Original 128 → 256 | .0086 / 3.36 | .0735 / 9.04 | .4382 / 14.87 | .2566 / 10.23 | Fail |
| Corrected 128 → 256 | .0086 / 3.36 | .0735 / 9.04 | .4330 / 15.73 | .2536 / 10.65 | Fail |
| Corrected 256 → 512 | .0049 / 2.33 | .0507 / 8.86 | .2041 / 6.69 | .1215 / 6.55 | Fail |
| Corrected 512 → 1,024 | .0023 / 1.55 | **.0416** / 8.83 | <.0001 / 1.91 | .0240 / 5.29 | Fail |
| Corrected 1,024 → 2,048 | .0026 / 1.28 | **.0276** / 5.33 | <.0001 / 1.65 | .0160 / 3.31 | Pass |

![Changes between counts and seed variation within each count for B and C](bounded/convergence.png)

*The solid line compares each population with half as many particles. The dashed line shows the RMS within-history standard deviation across seeds. The 0.030 limit applies to the solid line. Vertical scales differ.*

The two difficult conditions illustrate different problems. In C, small populations sometimes missed slow publishing when the first informative reading arrived. Two of 48 paired estimates switched almost entirely from elevated demand to slow publishing between 256 and 512 particles. Those two switches explain nearly all the .2041 RMS change. Every run at 512 particles or more favoured slow publishing from that reading through the cut. Yet at 2,048 particles the median effective sample size at that reading was only 20. A reading can give high weight only to explanations the filter has sampled.

In B, both reference and elevated demand retained positive probability at the cut in the final comparison. Estimates still differed in how much weight to give each. Pooled results would have hidden B's failure at 512 → 1,024. On the last doubling, the B probability change fell just inside tolerance and the RMS seed standard deviation fell from .0358 to .0226. One paired estimate still moved from .615 to .538. The condition average gives no guarantee for a particular history.

### Forecast-pair stability

The earlier 64-pair check failed with 256 particles. At the candidate 1,024 particles, we held one posterior fixed per history and drew four independent forecast batches per setting. Full and regime-conditional work forecasts shared seeds. The revised schedule began at 256 pairs because inverse-square-root scaling from the earlier results suggested 128 would be insufficient.

| Matched pairs | Work source | Hold | Promote | Signed increment |
|---:|---|---:|---:|---:|
| 256 | Full | .02235 | .02838 | .02871 |
| 256 | Regime-conditional | .02271 | .02835 | .02877 |
| 512 | Full | .01751 | .01982 | .01909 |
| 512 | Regime-conditional | .01749 | .02015 | .01945 |

**Both forecasts passed at 256 and 512 pairs.** Each pooled RMS within-history seed SD was below .030. We therefore selected 256 pairs for development. Some condition estimates still exceeded .030, including promote risk in A and C. Four batches provide limited precision. At 256 pairs, simulation noise added an estimated .000824 and .000827 to expected signed MSE for full and ablated forecasts respectively.

At 256 pairs we also doubled the particle count from 1,024 to 2,048 with coupled forecast draws. Mean signed-risk loss changed by −.000016 and −.000781 across two independent batches, against repeat SDs of .001419 and .001278. These small changes provide little evidence of a consistent improvement. A numerically repeatable estimate can still be biased by the observation model.

**Method lock remains withheld.** The likelihood correction improved conditional backlog calibration while sequential discrepancies persisted. Agreement on this small synthetic panel cannot establish physical accuracy or an advantage over temporal history.

[State appendix](bounded/APPENDIX.md) · [Forecast appendix](forecast-budget/APPENDIX.md) · [Forecast findings and plot](forecast-budget/README.md) · [State findings and traces](bounded/README.md) · [Original investigation](README.md) · [First extension](extension/README.md)
