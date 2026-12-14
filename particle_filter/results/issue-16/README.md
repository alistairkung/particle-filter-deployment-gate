# Issue #16 · Particle-filter numerical stability

> **Original investigation through 512 particles.** The separately authorised [extension to 1,024](extension/README.md) also failed the particle-state check in B. See the [subsequent 1,024 → 2,048 pass](bounded/README.md) for the current particle-state decision and the [forecast budget study](forecast-budget/README.md) for the subsequent K = 256 decision. The original results and stopping decision follow.

**FAIL for method lock.** Neither prespecified doubling passed. At 256 → 512 the mean unfinished DB work met the tolerance everywhere, but regime probabilities still failed in B and C. No particle count or forecast budget is locked. Calibration also remains open. Protected evaluation stays closed.

[Section 6 summary](SECTION_6.md) · [Pre-run protocol](PLAN.md) · [Reproduction](REPRODUCE.md) · [Computed results](summary.json) · [Run manifest](panel/convergence.json)

## State at the decision cut

The same 12 held-out development histories per operating condition and four filter seeds per history give 48 paired changes per condition. Each cell is the **largest of three component RMS changes / RMS change in mean work (ms)**. Pooling uses 144 changes per component before taking the maximum. The [methods plan](../../METHODS_PLAN.md#numerical-budget-and-reproducibility) requires every probability to change by at most 0.030 RMS and work by at most 10 ms RMS in each condition. Bold values exceed a tolerance.

| Likelihood and N | Reference A | Elevated background B | Slow publisher C | Pooled | Decision |
|---|---:|---:|---:|---:|---|
| Original 128 → 256 | .0086 / 3.36 | **.0735** / 9.04 | **.4382** / **14.87** | **.2566** / **10.23** | Fail |
| Corrected 128 → 256 | .0086 / 3.36 | **.0735** / 9.04 | **.4330** / **15.73** | **.2536** / **10.65** | Fail |
| Corrected 256 → 512 | .0049 / 2.33 | **.0507** / 8.86 | **.2041** / 6.69 | **.1215** / 6.55 | Fail |

The initial run and its same-seed refactor rerun have identical particle files at both counts. We verified their hashes and recomputed the changes from the cut states. The archived study hashes match the revisions in the [protocol](PLAN.md). PR #18 was merged as 239d269. Its validation receipt and all referenced files verified against the current model and protocol before the new run.

### Variation across filter seeds

Same units, now using the square root of the average within-history sample variance across four repeats for each component. This describes dispersion at fixed N. The decision above uses paired doublings.

| Corrected N | A | B | C | Pooled |
|---|---:|---:|---:|---:|
| 128 | .0109 / 4.08 | .0837 / 9.93 | .3994 / 15.05 | .2357 / 10.67 |
| 256 | .0055 / 3.32 | .0520 / 7.83 | .2041 / 7.22 | .1217 / 6.44 |
| 512 | .0038 / 2.21 | .0476 / 5.92 | <.0001 / 2.66 | .0276 / 3.96 |

## Where the runs diverged

**Slow publisher.** In all C histories the first six readings had at least 156 marks each. The [capacity bound](../../model/outbox_support.py) permits at most 97 in C. Those readings therefore excluded C. With C excluded, only A can propose C in one step, with probability about 1.42% per A particle. A particle in B must first visit A. A high likelihood for a regime has no effect if no particle carrying positive prior weight proposes it.

At the first affected reading (−30 to −25 s), C had zero posterior mass in 10, 3 and 0 of the 48 runs at N = 128, 256 and 512 respectively. Of those misses, only one at each smaller N recovered to over 50% by the cut. All runs that favoured C immediately also favoured it at the cut. In C3 repeat 3 at N = 256, C returned to 12.3% at −15 s and nearly 100% at −10 s. One initial ancestor remained.

Nine of 48 comparisons switched the majority between B and C on the first corrected doubling. On the second, C2 repeat 2 and C3 repeat 1 each went from nearly certain B to nearly certain C. These two changes alone give approximately √(2/48) = 0.204. C3 contributed 49.8% then 64.4% of C's squared work changes. It also contributed 58.5% before correction. Indices refer to the [slot inventory](panel/convergence.json).

**Elevated background.** All readings in A and B exceeded C capacity. The uncertainty was between A and B. B6, B1 and B3 contributed 39.4%, 21.4% and 17.0% of the first doubling's squared B probability change. B9, B6 and B5 contributed 27.9%, 23.6% and 20.0% on the second. B5 alone contributed 49.4% of the second doubling's B work change.

![Regime probability, effective sample size and mean unfinished work for B6 and C3](traces.png)

The top row shows P(B) on the left and P(C) on the right. The dotted line is the pre-cut resampling threshold. The labelled repeats are independent within each history. These illustrative cases were selected by contribution.

- In B6, marks fell from 213 to 142 and pending rows rose from 0 to 92. Repeats 1 and 2 both moved above 90% B, with effective sample size (ESS) 6.21 and 1.89. Their mean work differed by 156 ms. Both resampled again at −20 s. Their cut B probabilities were .380 and .783.
- In C3, marks fell from 156 to 45 and pending rows rose from 71 to 237. Repeat 1 assigned .9997 to C. Resampling left 128 C slots from one ancestor. Repeat 2 had no C slot and ESS 72.8, above the threshold. It ended with one C slot of negligible mass. The cut estimates were 27 and 94 ms of work. A large ESS measures weight spread over represented particles and can coexist with missing support.

### Weight and ancestry checks

Each row summarises 48 runs. Min ESS, peak normalised weight and surviving initial ancestors at the cut are medians across runs. Resampling counts cover 528 eligible updates per row. The cut retains weighted particles. Full timing, regime counts and posterior trajectories are in the [panel](panel/).

| Condition | N | Min ESS | Peak weight | Resamples | Cut ancestors | Single ancestor at cut |
|---|---:|---:|---:|---:|---:|---:|
| A | 128 | 46.3 | .056 | 132 | 37 | 0 |
| A | 256 | 95.3 | .031 | 133 | 72 | 0 |
| A | 512 | 190.4 | .016 | 136 | 140.5 | 0 |
| B | 128 | 25.4 | .123 | 197 | 20 | 0 |
| B | 256 | 42.8 | .081 | 202 | 39 | 0 |
| B | 512 | 98.5 | .040 | 199 | 83.5 | 0 |
| C | 128 | 1.96 | .582 | 137 | 2 | 11 |
| C | 256 | 2.85 | .425 | 140 | 3 | 8 |
| C | 512 | 5.07 | .241 | 143 | 6 | 3 |

In C, 45, 46 and 48 runs resampled at −25 s. Zero-weight slots can persist until resampling. No resampled update retained a regime with zero mass. The traces cannot exclude an individual zero-weight parent inside a positive-mass regime. Lineage counts never increased. [Deterministic fixtures](../../tests/test_inference.py) exercise zero-weight selection, normalisation, delayed ancestry and enumerable posteriors. We found no implementation defect. The observations demonstrate sensitivity to finite support and concentration. They cannot isolate the causal effects of resampling, prior persistence, queue approximation and remaining likelihood error.

## Effect of the likelihood correction

[PR #18 validation](../issue-15/README.md) brought the teacher-forced C backlog-tail estimate from 15.93% to 9.86% against 10.08% observed. In sequential validation on these histories it moved from 14.62% to 8.86% against 13.89% observed. Those runs used a separate seed scheme. Conditional delay and serial discrepancies remain. With the convergence seeds, A/B cut components agreed to within 2 × 10⁻¹⁵ between versions. For the first doubling, the C probability RMS fell by .0052 and work RMS rose by .87 ms. There is no comparable original 512 run. Increasing N cannot repair biased conditional laws.

## Forecast implications

**K = 64 fails independently.** We held the N = 256 posterior from filter repeat 0 fixed for each root. Four independent batches of 64 matched futures varied the posterior draw, reconstruction and future workload. Full and regime-conditional work shared forecast seeds. Each cell gives RMS within-root sample SD for hold / promote / signed increment. All three pooled values must be ≤ .030 at both K and 2K for each variant.

| Work source | A | B | C | Pooled |
|---|---:|---:|---:|---:|
| Full | .051 / .055 / .053 | .042 / .043 / .051 | .041 / .073 / .059 | .045 / .058 / .054 |
| Regime-conditional | .051 / .053 / .053 | .043 / .042 / .052 | .041 / .072 / .059 | .045 / .057 / .055 |

The estimated additive contribution of finite K to expected signed squared loss is .00294 for full and .00298 for ablated forecasts. These are conditional variance estimates on this panel. They do not correct scores or quantify uncertainty in a difference between variants.

### Changing the particle population

For each full posterior, we ran two independent 64-pair batches, each coupled across N. Entries are pooled RMS risk changes in hold / promote / increment order. Raw differences include residual simulation noise. For the last column we multiply the two batches' paired changes within each history and filter repeat, average, then take the square root. Independence between batches makes the product unbiased for the squared change in conditional forecast means. The square root is descriptive.

| N | Batch 1 | Batch 2 | Estimated conditional change |
|---|---:|---:|---:|
| 128 → 256 | .174 / .115 / .067 | .166 / .126 / .049 | .167 / .118 / .050 |
| 256 → 512 | .081 / .056 / .039 | .089 / .072 / .034 | .079 / .056 / .020 |

On the second doubling, C2 repeat 2 and C3 repeat 1 together accounted for about 81% and 77% of squared hold changes across the two batches. For the increment their shares were 53% and 20%. In the first batch, C2 repeat 2 went from .906 hold and 1.000 promote to .250 and .656. Both fell, yet the signed increment rose from .094 to .406.

As an exploratory estimate at each N, we calculated the within-history sample covariance of the two independent batches across four filter seeds. The square roots of the pooled estimates were .158 / .110 / .049 at 128 and .080 / .057 / .021 at 256. At 512 they were .027 / .020 for hold and promote. The signed covariance was −.000020, so the corresponding SD is unresolved. A negative estimate reflects sampling uncertainty. Two batches and four seeds give limited precision.

For the same signed development outcomes, larger-minus-smaller mean incremental-risk loss changed by −.00232 (SD .00643 over four repeats) then −.00310 (SD .00867) in batch 1. Batch 2 gave −.00268 (SD .00304) then −.00263 (SD .00496). The SD includes both filter and forecast variation. The [summary](summary.json) gives both batches by condition. No setting was selected by score.

## Cost and decision

The [first six-worker macOS arm64 run](first-pass.json) took 1,669.9 s (27.8 min) including 86.5 s setup. The single prefix and single pair took 2.06 and .060 s. The 144 filtering runs per N (36 histories × 4 repeats) took 62.5, 116.1 and 228.8 s. Peak worker RSS at those stages was 174.9, 174.9 and 178.9 MiB. The eight forecast stages took 1,173.4 s for 73,728 matched pairs (62.8 pairs/s). The largest worker peak was 178.9 MiB and the parent peaked at 179.3 MiB. These are process high-water marks. They do not measure simultaneous total memory.

After independent review we repeated the same draws to retain all four paired outcome counts. The [verification replay](panel/convergence.json) took 1,546.2 s, with peak worker and parent RSS of 180.3 and 180.6 MiB. All 17 original data files matched byte for byte. The four cells reproduced every risk triplet. The replay contributes no additional independent seeds or histories.

At the first-pass rates, 1,024 particles would cost roughly 458 s for filtering alone. Both variants at K = 128, 256 and 512 on fixed posteriors would add about 68 minutes (258,048 pairs). These are linear extrapolations. We stopped at the prespecified limits. The B dispersion at 512 and two remaining cross-count switches in C give no basis for declaring a stable budget. We have not tested 512 against 1,024.

**Issue #17 can proceed as a development-only comparison.** Prespecify identical settings for full and ablated forecasts, retain repeat-seed uncertainty and interpret small contrasts cautiously. Even perfect numerical agreement would leave the physical calibration questions open. No protected roots were generated or accessed.
