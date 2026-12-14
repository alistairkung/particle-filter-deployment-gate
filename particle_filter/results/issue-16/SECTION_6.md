## Numerical stability of the particle filter

**Particle-state convergence failed.** We paired 36 held-out development histories, 12 per operating condition, across particle counts using the same four filter seeds per history. The original investigation stopped at 512 particles. Reduced seed variation under slow publishing motivated one separately authorised doubling to 1,024, covering state estimates only.

Each entry gives the largest root-mean-square change in a cut regime probability, followed by the RMS change in mean unfinished DB work in milliseconds. The limits were 0.030 and 10 ms in **every** condition. Pooling uses all 144 paired changes per component.

| Likelihood and particles | Reference A | Elevated background B | Slow publisher C | Pooled | Result |
|---|---:|---:|---:|---:|---|
| Original 128 → 256 | .009 / 3.4 | .073 / 9.0 | .438 / 14.9 | .257 / 10.2 | Fail |
| Corrected 128 → 256 | .009 / 3.4 | .073 / 9.0 | .433 / 15.7 | .254 / 10.7 | Fail |
| Corrected 256 → 512 | .005 / 2.3 | .051 / 8.9 | .204 / 6.7 | .121 / 6.5 | Fail |
| Corrected 512 → 1,024 | .002 / 1.5 | **.042** / 8.8 | <.0001 / 1.9 | .024 / 5.3 | Fail |

![Probability changes across particle counts and variation across seeds in B and C](extension/convergence.png)

*The solid line compares each count with half as many particles. The dashed line summarises variation across seeds at a fixed count. The 0.030 limit applies to the solid line. Vertical scales differ.*

At the final doubling, both pooled measures fell within tolerance. Examining the conditions separately exposed the remaining instability. In B, the filter still disagreed over the relative probabilities of elevated and reference demand. The RMS within-history seed standard deviation fell from .0476 to .0358, but the paired change was .0416. Four histories accounted for about 81% of the squared probability change.

In C, two nearly complete switches from elevated demand to slow publishing accounted for almost all the 256-to-512 probability change. At 512 and 1,024 particles, all 48 runs favoured slow publishing from the first affected reading through the cut. Even at 1,024, median effective sample size at that reading was only 10.25. The [earlier traces](traces.png) illustrate why an estimate can be confident yet unstable. A sensor reading can only increase the weight of explanations that the particle population represents.

The earlier 256-to-512 comparison gave estimated RMS changes of .079, .056 and .020 in conditional hold, promote and signed incremental risk. Separately, at fixed 256-particle posteriors, 64 matched pairs produced RMS seed variation of .045, .058 and .054. All three exceeded the .030 forecast tolerance. No forecasts were made at 1,024.

**Method lock remains withheld.** The likelihood correction improved conditional backlog calibration, but sequential errors persisted. Results describe four filter seeds on a small synthetic panel with restricted regimes. They cannot establish forecast superiority or eliminate the possibility of support loss on other histories.

[Original investigation](README.md) · [Authorised extension and reproducibility evidence](extension/README.md)
