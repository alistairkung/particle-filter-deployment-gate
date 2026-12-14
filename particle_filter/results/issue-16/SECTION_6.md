## Numerical stability of the particle filter

We replayed 36 held-out development histories, 12 per operating condition, with four filter seeds. We doubled the particle count while holding the observations and seed assignments fixed. Each entry gives the largest root-mean-square change in a cut regime probability, followed by the RMS change in mean unfinished DB work in milliseconds. The limits were 0.030 and 10 ms in **every** condition.

| Likelihood and particles | Reference | Elevated background | Slow publisher | Result |
|---|---:|---:|---:|---|
| Original 128 → 256 | .009 / 3.4 | .073 / 9.0 | .438 / 14.9 | Fail |
| Corrected 128 → 256 | .009 / 3.4 | .073 / 9.0 | .433 / 15.7 | Fail |
| Corrected 256 → 512 | .005 / 2.3 | .051 / 8.9 | .204 / 6.7 | Fail |

At the second doubling, work estimates met the tolerance, but the inferred operating regime remained sensitive to particle count. Just two of the 48 slow-publisher comparisons switched from almost certain elevated demand to almost certain slow publishing. Those two switches account for essentially the entire probability change in that condition.

![Two seeds on the same readings within each of two development histories](traces.png)

*Two illustrative histories at 128 particles with the corrected likelihood. The top row shows the probability of elevated background demand (left) and slow publishing (right). The dotted line marks the pre-cut resampling threshold for effective sample size (ESS). The final row shows estimated unfinished DB work.*

In the right-hand example, earlier observations had ruled out slow publishing. When the backlog surged, one run concentrated almost all its weight on one slow-publisher particle. The other had no such particle at that update. Its weights were spread across many particles, yet it missed the change. ESS alone could not tell us whether the population represented the explanation the new observations supported.

The instability carried through to forecasts. With matched futures and independent repeat batches, the estimated RMS changes in conditional hold, promote and signed incremental risks from 256 to 512 particles were .079, .056 and .020. Separately, even with each posterior held fixed at 256 particles, 64 matched pairs produced RMS seed variation of .045, .058 and .054. All exceeded the .030 forecast tolerance.

**Method lock failed.** The correction improved backlog calibration given known states, but sequential errors persisted. More particles reduced some numerical errors without establishing a stable budget. These results cover a small synthetic development panel, four filter seeds and a restricted regime model. The examples were selected to explain large changes. Neither superiority over temporal history nor the value of history-specific work follows from this check.

[Detailed results and reproducibility evidence](README.md)
