# Appendix · Development comparison

Each condition has 12 held-out histories. Scores use one paired outcome per history. Lower scores are better. [Findings](README.md) · [All calibration deciles and scores](summary.json)

## Predictive performance

| Condition | Method | Hold Brier | Promote Brier | Signed increment MSE |
|---|---|---:|---:|---:|
| all | Temporal history | 0.14272 | 0.17788 | 0.19106 |
| all | Full PF | 0.15856 | 0.18518 | 0.19396 |
| all | Regime-conditional work | 0.15871 | 0.18583 | 0.19492 |
| all | Action prior | 0.24324 | 0.20060 | 0.21145 |
| all | Oldest age | 0.19236 | 0.19197 | 0.19956 |
| all | Current snapshot | 0.18130 | 0.19274 | 0.19571 |
| A | Temporal history | 0.22268 | 0.25249 | 0.23329 |
| A | Full PF | 0.19983 | 0.24267 | 0.21454 |
| A | Regime-conditional work | 0.20002 | 0.24260 | 0.21546 |
| A | Action prior | 0.20937 | 0.25458 | 0.22284 |
| A | Oldest age | 0.24774 | 0.27304 | 0.22729 |
| A | Current snapshot | 0.25427 | 0.27662 | 0.22909 |
| B | Temporal history | 0.16703 | 0.03385 | 0.05080 |
| B | Full PF | 0.25045 | 0.06279 | 0.06641 |
| B | Regime-conditional work | 0.25061 | 0.06316 | 0.06605 |
| B | Action prior | 0.36503 | 0.09207 | 0.09050 |
| B | Oldest age | 0.27980 | 0.06241 | 0.07805 |
| B | Current snapshot | 0.24661 | 0.05535 | 0.06857 |
| C | Temporal history | 0.03844 | 0.24729 | 0.28909 |
| C | Full PF | 0.02539 | 0.25009 | 0.30093 |
| C | Regime-conditional work | 0.02549 | 0.25174 | 0.30326 |
| C | Action prior | 0.15533 | 0.25516 | 0.32102 |
| C | Oldest age | 0.04953 | 0.24046 | 0.29333 |
| C | Current snapshot | 0.04301 | 0.24626 | 0.28946 |

## Calibration by latest pending count

Each cell shows the number of histories, mean prediction and observed fraction. Low includes the training-fold median. High is above it. A dash means no histories. The linked JSON gives all ten fixed probability bins by action, method, condition and stratum.

| Method | Action | All | Low | High | Unavailable |
|---|---|---:|---:|---:|---:|
| Temporal history | hold | 36 · 0.379 / 0.417 | 19 · 0.444 / 0.526 | 17 · 0.306 / 0.294 | — |
| Temporal history | promote | 36 · 0.687 / 0.722 | 19 · 0.735 / 0.737 | 17 · 0.633 / 0.706 | — |
| Full PF | hold | 36 · 0.292 / 0.417 | 19 · 0.316 / 0.526 | 17 · 0.265 / 0.294 | — |
| Full PF | promote | 36 · 0.615 / 0.722 | 19 · 0.639 / 0.737 | 17 · 0.587 / 0.706 | — |
| Regime-conditional work | hold | 36 · 0.292 / 0.417 | 19 · 0.317 / 0.526 | 17 · 0.265 / 0.294 | — |
| Regime-conditional work | promote | 36 · 0.614 / 0.722 | 19 · 0.639 / 0.737 | 17 · 0.585 / 0.706 | — |
| Action prior | hold | 36 · 0.394 / 0.417 | 19 · 0.395 / 0.526 | 17 · 0.394 / 0.294 | — |
| Action prior | promote | 36 · 0.697 / 0.722 | 19 · 0.697 / 0.737 | 17 · 0.697 / 0.706 | — |
| Oldest age | hold | 36 · 0.397 / 0.417 | 19 · 0.497 / 0.526 | 17 · 0.285 / 0.294 | — |
| Oldest age | promote | 36 · 0.698 / 0.722 | 19 · 0.766 / 0.737 | 17 · 0.623 / 0.706 | — |
| Current snapshot | hold | 36 · 0.388 / 0.417 | 19 · 0.475 / 0.526 | 17 · 0.292 / 0.294 | — |
| Current snapshot | promote | 36 · 0.693 / 0.722 | 19 · 0.754 / 0.737 | 17 · 0.626 / 0.706 | — |

## Hidden-state estimates

Entries give multiclass Brier / unfinished-work RMSE (ms). The ablated estimate averages the three training-fold work means using the inferred regime probabilities.

| Method | All | A | B | C |
|---|---:|---:|---:|---:|
| Temporal history | 0.11569 / 55.8 | 0.13104 / 23.3 | 0.21592 / 67.9 | 0.00011 / 64.8 |
| Full PF | 0.19251 / 52.4 | 0.00035 / 17.8 | 0.57717 / 56.1 | <.00001 / 69.1 |
| Regime-conditional work | 0.19251 / 58.8 | 0.00035 / 32.3 | 0.57717 / 70.1 | <.00001 / 66.4 |
| Action prior | 0.66667 / 58.2 | 0.66667 / 34.6 | 0.66667 / 68.7 | 0.66667 / 65.2 |
| Oldest age | 0.31520 / 59.0 | 0.44588 / 36.7 | 0.49667 / 69.1 | 0.00306 / 65.7 |
| Current snapshot | 0.25214 / 55.8 | 0.32753 / 26.3 | 0.42832 / 65.9 | 0.00056 / 65.6 |

## Nominal publisher discrimination

Counts show which of A and B received greater probability, retaining ties.

| Method | True A · A / B / tie | True B · A / B / tie |
|---|---:|---:|
| Temporal history | 12 / 0 / 0 | 0 / 12 / 0 |
| Full PF | 12 / 0 / 0 | 5 / 7 / 0 |
| Regime-conditional work | 12 / 0 / 0 | 5 / 7 / 0 |
| Action prior | 0 / 0 / 12 | 0 / 0 / 12 |
| Oldest age | 12 / 0 / 0 | 7 / 5 / 0 |
| Current snapshot | 12 / 0 / 0 | 3 / 9 / 0 |
