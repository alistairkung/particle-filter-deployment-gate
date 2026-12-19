# Sequential validation at the provisional count

The [sequential receipt](sequential/summary.json) covers one weighted cut per original #17 stream. D0 uses its saved 1,024-particle results. D2 uses 2,048 particles. Each step conditions on earlier readings. The delay score additionally conditions on the current observed marks, pending count and oldest-age band, using predicted transitions before the observation update.

| Generating interval regime | Readings | D0 log probability | D2 log probability | Gain |
|---|---:|---:|---:|---:|
| A | 288 | −.80464 | −.75880 | +.04585 |
| B | 72 | −1.19637 | −1.20854 | −.01218 |
| C | 72 | −.35090 | −.30850 | +.04240 |
| Overall | 432 | −.79431 | −.75871 | +.03560 |

The pooled paired 95% interval was **[+.01136, +.06287]**. The 10,000 resamples keep complete histories within each assigned condition. The interval conditions on the fitted models and random realisations. All histories start in A, so two thirds of the observations come from A. The direction in B differs from the known-state improvement of +.10706. Conditioning on known states and averaging over uncertain particle states answer different questions.

| Assigned condition, 12 whole histories each | D0 mean log | D2 mean log | D0 → D2 correct | D0 → D2 multiclass Brier | D0 → D2 work RMSE, ms |
|---|---:|---:|---:|---:|---:|
| A | −.75994 | −.71696 | 12 → 12 | .00035 → .00076 | 17.78 → 17.82 |
| B | −1.02601 | −1.01420 | 7 → 8 | .57717 → .51898 | 56.10 → 57.91 |
| C | −.59698 | −.54496 | 12 → 12 | <.00001 → <.00001 | 69.11 → 68.89 |
| Overall | −.79431 | −.75871 | 31 → 32 | .19251 → .17325 | 52.41 → 52.97 |

The whole-history B score includes six earlier A readings. Restricting to actual B intervals gives the decline in the first table. At the cut D2 corrected B1 and B6 but missed B3. It still confused four B histories with A. Temporal regression correctly identified 12/12 in B and 36/36 overall. No new repeated true-regime support loss occurred. There were zero true-regime support losses after onset, zero reconstruction fallbacks and finite results for every history. No condition exceeded the prespecified .03 Brier or 10 ms work deterioration limits. **The original sequential screen passed at 2,048.**

## Remaining discrepancies

The [baseline independent-stream audit](../audit.json) and new analysis use the same separate flag streams and fold rules. Delay flags fell from 11 to 8 (A 5 → 3, B 1 → 1, C 5 → 4), and all sequential flags fell from 18 to 15. The remaining delay discrepancies are as follows. The full fold reports give observations, support, errors and bootstrap intervals.

| Regime | Oldest-age band | Delay band | Predicted probability |
|---|---:|---:|---|
| A | 1 | 1 | Too high |
| A | 2 | 1 | Too high |
| A | 4 | 4 | Too high |
| B | 3 | 4 | Too high |
| C | 5 | 4 | Too low |
| C | 5 | 5 | Too high |
| C | 8 | 7 | Too low |
| C | 8 | 8 | Too high |

The other seven involve backlog and mark tails in A, age band 1 and negative mark residual lag in B, and age band 7, empty probability and mark tail in C. Small fold cells and multiple descriptive checks limit interpretation. D2's [known-state results](../README.md) retain four repeated delay flags plus three in the other factors. The smaller sequential panel and the known-state population have different support. Neither diagnostic has established complete calibration.
