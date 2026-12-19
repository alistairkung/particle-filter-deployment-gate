# D2 independent evaluation method lock

The [prospective amendment](PROTOCOL_AMENDMENT.md) at `137d508` fixes the scientific decision. The executable revision is `3c14527f36879943cd12c6e7d0ddd0b5c414483c`, tree `6efef7dc7887f0c8e13091ebb71041083bb5a8da`. This includes the model file. Simulator v1 remains tree `b55c0faa35cd04b0a0f2e851a84b13ef34de0dd5` at `aa48b7aabb2113be41eeba787b4c49af601f8c00`. See its [verification receipt](../../../docs/simulator-v1-verification.json). The merge of PR 26 at `9202922` matches the reviewed tree `0225a3686d38f33e0ab6fb991036d2498b4f01a2`. The common PF model fingerprint is `2709a0a42ff13f9f6db5238a1855c6c8608fd1cb04868d54b0bf4366781a268c`. The freeze additionally binds the separate D2 module, driver and fitted laws.

## Development fitting and physical support

The only fitting population is [ordinary telemetry development](../../../telemetry_sufficiency/results/v1/development/), indices 0–399 within reference, contention and publisher. [models.json](models.json) contains the 1,200 ordered keys and input hashes. The sorted keys, joined with newlines, hash to `540e6bab63be542d88964b839ec7e0c4e1b1bbfc36efcd25d7660344330c978c`. Replay the prefixes for the true interval regime and work boundaries and check cut work. Every history starts in A. The final 30 seconds use the assigned condition. All twelve readings per history enter the final fit. No earlier protected telemetry, demonstration or evaluator-only regression enters prediction.

[Export](../../../independent_evaluation/models.py) reuses the common development fitter. It discards the returned shared-slope delay design and law. It fits [three independent D2 ordinal laws](../../../publication_delay/models.py) using the same aligned samples and masks. Reload places the D2 object in both the fourth design and the delay probability call. Each particle uses its proposed regime and work. Locked PR 18 marks, pending hurdle and positive law including C new commits, age law and their three designs match the suspended D0 fit exactly.

D2 standardises within regime. Inputs are the two log-transformed boundary workloads, log prior pending count, staleness, unavailable indicator, completed marks, current pending count and age band. Regime columns select the transform and law and are then zeroed to identify threshold location. The frozen L-BFGS-B solver requires success and finite parameters and objective (350 iterations maximum, relative tolerance 1e−10, mean-loss slope penalty .01). Cutpoints increase strictly. Fit represented classes, truncate to FIFO-feasible categories, renormalise and mix .001 uniform mass over that support. With no represented feasible class, use uniform feasible mass. Zero marks retain the undefined-delay rule.

| True interval regime | 0 | (0,.025] | (.025,.1] | (.1,.5] | (.5,2] | (2,5] | (5,10] | (10,20] | >20 s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 810 | 5,827 | 2,663 | 292 | 8 | 0 | 0 | 0 |
| B | 0 | 38 | 747 | 1,096 | 447 | 71 | 1 | 0 | 0 |
| C | 0 | 0 | 0 | 0 | 243 | 244 | 681 | 1,124 | 108 |

All 14,400 probability vectors passed finiteness, support and normalisation checks before and after serialisation. The single B observation in (5,10] gives very weak tail information. Empty categories and intervals without a publication mark have no direct frequency support. Convergence alone cannot resolve either problem. Two complete fits took 25.60 and 25.48 seconds and returned the same payload digest.

| Component | Canonical SHA-256 |
|---|---|
| Full payload | `073dea99c912c1cf8e59e90049d6adf915fdd0a8e5770e2427cf04493a4f8b5a` |
| All observation laws and transformations | `d6322cd55c0311988815f1545a2a7837e695250060d088787bd0a639b881bfe6` |
| D2 transforms and ordinal parameters | `d7c5889850dfaabe550a926b3d44ce4fdf10e1b243d148b9c1d87decf71bc811` |
| Anonymous closure donors | `79325117013391c94d76c32a485b9a20ccf8845e52a2cc9d3322d35db52e8d42` |
| Cut-work distributions | `2c314d0e5e0085d5e1547e9c0ddd3b0773dc1691aa35e724172660424366332a` |
| Prior | `98bb44794a0ec377e9ede3069d0d96f7124f7ee4ff85abfade570b8670445971` |
| Latest oldest age | `fe835fffe1f62c88c305d2b6da0b6fea012abfca1e0a70e4f37d4158bb6b82ca` |
| Current snapshot | `e741a00b1e444f1a47282abf822c284c32186eafeea23e36ad2662fd4895d709` |
| Temporal history | `b9cd948637f698da8123866c3eef1556fbab5d23d337c9b5adb04d1690ed1347` |

The [locked public predictors](../../../telemetry_sufficiency/methods.py) use final fold −1 of models.parquet. All 20 saved target fits report convergence. Keep their training medians, standardisation, missingness flags, .01 ridge and feature order. The prior is constant. Age uses the latest oldest pending age. Snapshot uses all four current measurements. Temporal adds the existing six-interval means, slopes and counts. All may see the same outbox history. The filter can use all twelve intervals. The primary contrast measures the complete procedures.

## Filtering, reconstruction and forecasting

Use 2,048 initially equal weights, empty queue and publisher, uniform A/B/C regime prior. For half-life h seconds set q = 1 − 2^(−5/h). After the first interval, stay with probability 1 − q, split departures from A equally between B and C and return departures from B or C to A. Propagate with the frozen physical model. Score each delivered reading once in log space. Systematically resample below 1,024 effective particles except at the decision cut. Keep the weighted posterior at zero.

The 14,400 ordered anonymous development donors preserve regime, pending status, unfinished visits, publisher phase and residual acknowledgement. The [existing closure](../../model/physical.py) selects compatible donors by regime, pending status and work band with its established pooling and fallback rules, then allocates the required work. Record fallback use separately from a failed reconstruction, which invalidates the comparison.

Draw 256 joint posterior samples with replacement. For the ablation, use the same 120 s posterior and sampled regime, changing only cut work to an equal-weight draw among 400 training cuts in that regime. Preserve the delivered pending count and use the same reconstruction rule. The ablated point estimate averages the training means (38.20294, 53.26344, 32.47194 ms) under inferred regime probabilities. Reconstruct once per pair. Hold and Promote share the state, regime and a common 120 s future including arrivals, routing uniforms, service and business draws. Retain all four paired cells. Use the 60 and 240 s sensitivities with their own posteriors, identical observations, coupled draws and unchanged rollout rule.

## Inventory specification and random streams

The inventory is completely specified by the Cartesian product of ordered letters A/B/C with integers 0 through 99 in ascending order, letter first. Append each zero-padded three-digit index. Preselect index zero in each stratum for traces. Materialise neither the assignment nor any evaluator tape until explicit release. The development rehearsal instead takes indices 0–11 of each existing development group.

Use PCG64 with big-endian SHA-256 entropy of UTF-8 slash-joined components. Set N to `aims5701-pf-27-d2-v1` and P to `independent` (or `development` for rehearsal).

| Purpose | Fixed construction |
|---|---|
| Independent evaluator | 57012026 / N / condition name / index / prefix or future / source |
| Development evaluator | 57012026 / outbox-sufficiency-v1 / condition name / development / index / phase / source |
| Predictor allocation | N / P / allocation, pairs of consecutive raw 64-bit words in inventory order, first filter then forecast |
| Filter | First word / pf / initial, regime or resample by update end, propagate or reconstruct by particle |
| Forecast | Second word / pf-forecast / joint-draw, then separate ablate, reconstruct and future streams by pair index |
| Hypothetical tapes | 57012026 / particle-filter / next propagation or forecast future word / future / source |
| Main and audit bootstrap | N / P / bootstrap and N / P / bootstrap-audit respectively |

Condition names are reference, contention and publisher. Source names are application, routing, business, reference-arrivals, reference-work, extra-arrivals and extra-work. Hypothetical streams are intentionally shared across variants at corresponding draw positions. The [audit](../../../independent_evaluation/streams.py) independently reconstructs allocation words and checks uniqueness of the underlying hypothetical tape keys before simulation. Allocation consumes no condition label or evaluator draw. The two bootstrap purposes cannot reuse the slot allocator's initial sequence as in [issue 17](../issue-17/REPRODUCE.md). Use the main stream across contrasts. The audit is a check only.

The fresh namespace is separate from pilot families, earlier telemetry partitions, `forecast-study` examples, hypothetical tapes and the suspended `aims5701-pf-24-v1` proposal. Earlier development, convergence and demonstration histories used the telemetry namespace or its saved evidence. Distinct deterministic streams provide pseudorandom separation. No historical holdout needs to be reopened.

## Scores and limits

Apply the [fixed analysis](PROTOCOL_AMENDMENT.md#fixed-analysis-and-custody). Use 100 histories per group, one outcome pair per history. Within each stratum sort by key. Sum unbiased within-stratum variances of paired loss differences divided by stratum size, each with weight 1/9. Use linear percentile interpolation. Report the primary temporal-minus-full and explanatory ablated-minus-full intervals with half-widths. Preserve negative increments. Do not subtract the [development noise estimates](../issue-25/extension/FORECASTS.md) of .00082747 full and .00081543 ablated from signed MSE. One auxiliary development batch reversed the ablation sign.

Promote Brier is the main absolute-risk diagnostic. Retain both action Briers, fixed deciles [0,.1), …, [.9,1] with counts, mean forecasts and event fractions for each action and all backlog strata. Low includes the development median of 15, high is above 15, unavailable is separate. Report summed multiclass Brier, first-maximum accuracy, confusion, A/B discrimination within nominal publishers, work RMSE and error relative to the true regime's training mean. Report all settings pooled and by condition. Separate these descriptions from the sole primary test. The known empty start, immediate deliveries, restricted regimes, approximate memory, uniform prior and assumed persistence limit generalisation.
