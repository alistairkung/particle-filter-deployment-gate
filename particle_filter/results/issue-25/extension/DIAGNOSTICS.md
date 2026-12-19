# What changed with particle count?

[Original failure](../README.md) · [Prospective rule](PLAN.md) · [New run](state/convergence.json) · [Audit and trajectories](state-audit.json)

## Paired changes at the decision point

The [original comparison](../state-audit.json) failed in B. The owner subsequently authorised one more doubling. The new check passed for every component in every condition, which nominates **2,048 particles**. Each condition has 12 histories × four matched filter draws. The RMS of the 48 differences is compared with .030 for each regime probability and 10 ms for mean work. The pooled row uses all 144 pairs. Those pairs still represent only 36 independent histories.

| D2 doubling | Condition | P(A) | P(B) | P(C) | Work, ms |
|---|---|---:|---:|---:|---:|
| 1,024 → 2,048 | A | .00267 | .00267 | 0 | 1.149 |
| | B | **.03519** | **.03519** | 0 | 4.167 |
| | C | <.00001 | <.00001 | <.00001 | 1.735 |
| | Pooled | .02038 | .02038 | <.00001 | 2.689 |
| 2,048 → 4,096 | A | .00152 | .00152 | 0 | .678 |
| | B | .02257 | .02257 | 0 | 1.804 |
| | C | <.00001 | <.00001 | <.00001 | 1.116 |
| | Pooled | .01306 | .01306 | <.00001 | 1.286 |

![Earlier and final paired changes against the fixed limits](figures/stability.png)

## Seed variation and concentration

For each history take sample SD over four draws, then the root mean square across histories. The probability column gives the largest component. The [audit](state-audit.json) records all three. ESS and maximum normalised weight are measured before resampling, across the 576 updates per row. Concentration averages N/ESS, or N times the sum of squared weights. A value of one means uniform weights. Resampling frequency uses the 11 eligible updates per run. Ancestors are unique initial particles represented at the cut.

| D2 | Condition | Seed SD probability | Seed SD work, ms | ESS median / minimum | Largest weight | Mean N/ESS | Resampled | Cut ancestors median / minimum |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1,024 | A | .00239 | 1.53 | 648 / 155.4 | .041 | 1.75 | 26.5% | 272.5 / 224 |
| | B | .03641 | 3.85 | 603 / 7.9 | .303 | 2.97 | 37.5% | 168.5 / 38 |
| | C | <.00001 | 2.44 | 788 / 2.0 | .561 | 12.51 | 26.7% | 12 / 3 |
| 2,048 | A | .00214 | .92 | 1,264 / 322.8 | .017 | 1.77 | 25.8% | 567 / 425 |
| | B | .01883 | 3.09 | 1,194 / 15.0 | .204 | 3.06 | 37.5% | 336 / 73 |
| | C | <.00001 | 1.68 | 1,579 / 7.0 | .157 | 10.47 | 26.5% | 26 / 7 |
| 4,096 | A | .00153 | .76 | 2,535 / 673.1 | .015 | 1.77 | 25.9% | 1,116 / 836 |
| | B | .01166 | 2.19 | 2,359 / 20.0 | .154 | 3.41 | 37.3% | 680.5 / 139 |
| | C | <.00001 | 1.16 | 3,156 / 10.9 | .100 | 10.86 | 26.7% | 52.5 / 12 |

No true condition lost cut support. A and B retained both nominal regimes and ruled out C at every cut. In C, one of 48 D2 cuts at 1,024 lacked B support. All three had some mass and particle support in every C cut at the higher counts, even when a probability was tiny. No reconstruction fallback occurred. The limited ancestry and high concentration in C merit caution despite nearly deterministic C classifications.

At equal N of 2,048, D0 and D2 mean N/ESS were 1.75 and 1.77 in A, 3.36 and 3.06 in B, 11.86 and 10.47 in C. D2's largest B weight fell across counts while mean B concentration rose. There is no consistent indication of greater weight concentration from changing likelihood. Lower paired changes and falling seed dispersion are consistent with finite-particle approximation error. Three populations and four draws cannot establish convergence to an unbiased physical model.

## Elevated demand

![Changes in P(B) by reading and history](figures/histories.png)

The RMS difference in P(B) over B histories at the last pre-onset boundary was .00655 in the first doubling and .00471 in the second. At −10 s it was .03012 and .0249. The cut changes above reflect larger disagreement after elevated demand began. No single-history threshold was applied.

| History | Previous cut RMS | New cut RMS | Previous share of squared change | New share |
|---|---:|---:|---:|---:|
| B1 | .06674 | .03801 | 29.97% | 23.63% |
| B3 | .04915 | .01691 | 16.26% | 4.68% |
| B10 | .04626 | .02361 | 14.40% | 9.12% |
| B5 | .0432 | .0408 | 12.54% | 27.18% |
| B6 | .0406 | .0338 | 11.09% | 18.68% |

B1, B3 and B10 together contributed 60.63% from unrounded values (60.7% when adding the rounded percentages in the earlier report), then 37.42%. Their absolute disagreements all fell. B5 now contributes the most despite a small reduction in its absolute change. B7, B8 and B9 increased from smaller values.

## Equal-budget inference

These descriptive metrics use all four numerical draws per history, distinct from the single #17 comparison stream. Average the losses across repeats rather than pooling posterior probabilities before scoring. Correct counts describe 144 filter runs. The statistical sample remains 36 histories.

| Model | Correct overall | Correct B | Brier overall | Brier B | Work RMSE overall, ms | Work B, ms |
|---|---:|---:|---:|---:|---:|---:|
| D0 at 1,024 | 126 | 30/48 | .19451 | .58303 | 52.34 | 56.03 |
| D2 at 1,024 | 126 | 30/48 | .17479 | .52365 | 53.01 | 58.15 |
| D0 at 2,048 | 125 | 29/48 | .19510 | .58491 | 52.55 | 56.76 |
| D2 at 2,048 | 127 | 31/48 | .17338 | .51940 | 52.88 | 57.89 |
| D2 at 4,096 | 128 | 32/48 | .17772 | .53248 | 52.81 | 57.84 |

D2's Brier advantage appears at both matched particle counts. Increasing N alone did little for D0's Brier score. The B work estimate worsened under D2 in both equal-count comparisons. The archived numerical traces support these state comparisons but contain no full sequential predictive mixtures for D0 at 2,048.
