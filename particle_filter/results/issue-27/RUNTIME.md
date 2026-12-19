# End-to-end development rehearsal · 19 December 2026

**Measured 1,330.61 seconds for 36 histories. Projected 3 h 05 min for 300.** Reserve four hours for one complete run including automated checks and rendering. Allow separate time for the independent human-readable audit and reporting. This replaces the earlier extrapolation. At the preparation date the run fits within the revised allowance before the 24 December submission. No change to sample size or budgets is required.

[Run manifest](rehearsal/manifest.json) · [Attempt receipt](rehearsal/attempts/) · [Resource samples](resources.tsv) · [Stream audit](rehearsal/streams.json) · [Verification](rehearsal/verified.json) · [Recovery](recovery.json)

## Scope

Use the first twelve development indices per condition, already included in the full-development lock. This is an in-sample engineering exercise. Its scores are ineligible for performance claims or model selection. The timed path at `3c14527` includes source checks, model loading, stream auditing, startup, all eight predictors, evidence retention, generating the actual matched pair, independent replay, scoring, both bootstrap streams and Markdown and SVG rendering. The clock measures the coordinator invocation from entry into execute through reporting, excluding Python imports, final receipt writing, fitting, manual checks and the separate recovery exercise.

The host was a 10-core Apple M5 (four performance and six efficiency cores), 32 GiB RAM, macOS 26.2 arm64, with about 598 GiB of free disk. Use six spawned predictor processes as in final development, leaving capacity for the coordinator and other work. Python 3.14.0, Accelerate, NumPy 2.5.5, SciPy 1.18.1, SimPy 4.1.2, PyArrow 26.0.1 and Matplotlib 3.11.2. The coordinator and workers checked VECLIB_MAXIMUM_THREADS, OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS, BLIS_NUM_THREADS and NUMEXPR_NUM_THREADS at one. These are requested limits. Kernel thread counts were not measured.

| Stage | Wall seconds |
|---|---:|
| Stream audit | 0.54 |
| Prediction including startup, prefixes, validation and persistence | 1,320.46 |
| Evaluator continuations | 4.44 |
| Reconstruct and verify | 4.23 |
| Scoring and bootstrap | 0.03 |
| Report generation | 0.69 |
| Total including other setup and bookkeeping | **1,330.61** |

| Predictor work | Jobs | Summed worker seconds |
|---|---:|---:|
| D2 filtering at 120 s | 36 | 1,476.50 |
| D2 filtering at 60 s | 36 | 1,424.55 |
| D2 filtering at 240 s | 36 | 1,481.44 |
| Full forecasts | 9,216 pairs | 763.70 |
| Work ablation | 9,216 pairs | 770.68 |
| 60 s forecasts | 9,216 pairs | 785.90 |
| 240 s forecasts | 9,216 pairs | 1,150.80 |

Three filters per history supply four forecast variants. The work ablation reuses the primary posterior. Filtering totalled 4,382.48 worker seconds for 108 passes (0.0246 passes per worker second). Reconstruction and matched forecasting totalled 3,471.07 worker seconds for 36,864 pairs (10.62 pairs per worker second). The driver counted 73,728 simulated forecast continuations, separately from 36 evaluator pairs. Verification replays those same pairs. No failures or exclusions occurred.

The whole pipeline delivered 97.40 histories per hour, 36.96 seconds per completed history, or 27.70 forecast pairs per wall second including filtering and all overhead. Mean sums of timed filter and forecast durations per history were 199.41, 218.68 and 236.37 seconds in A, B and C. Worker elapsed times overlap. The 6,911.23 measured worker CPU seconds divided by six times prediction wall time give 87.2% CPU utilisation of those slots. This excludes startup and the coordinator.

## Resource planning

The parent peak was 167.88 MiB and largest worker peak 272.80 MiB. Across 131 samples about ten seconds apart, aggregated RSS of the coordinator and its children peaked at 1,501.08 MiB. Samples can miss peaks and include shared pages. Adding the parent peak to six times the largest worker peak gives 1,804.66 MiB as a planning proxy. Reserve 3 GiB to allow for the larger key audit, joined records and bootstrap arrays. The samples use Unix time, process count, summed RSS in KiB and summed CPU percent, with 100% representing one core.

Archived evidence occupies 1,386,013 bytes including the attempt receipt. Linear scaling gives 11.55 MB for 300 histories, conservative for the fixed-size report and bootstrap arrays. The fitted file is another 2.51 MB. Reserve 25 MB for the run and model, plus room for working copies and subsequent publication outputs. The projection multiplies the complete elapsed time by 300/36, yielding 11,088.40 seconds. A four-hour window provides about 30% headroom for workload variation, contention and thermal effects. This is a planning estimate, with no time-based truncation. The separate post-run review has no measured duration.

## Recovery trial

The separate replay took 126.4 seconds including one new worker job. All 35 copied predictions retained their file identities. The final slot C011 was recomputed with the original allocation. All 36 scientific prediction rows, all outcome data, the joined digest, stream audit, bootstrap replicates, audit intervals, summary, Markdown and SVGs matched the uninterrupted rehearsal. All 432 delivered observations, 36 cut workloads, 72 branch records and 288 deadline windows matched the earlier development archive. The [receipt](recovery.json) preserves comparison digests. The extra replay is excluded from the single-run projection.
