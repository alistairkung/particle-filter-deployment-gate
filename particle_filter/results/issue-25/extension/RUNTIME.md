# Runtime and feasibility

## Measured development work

Apple M5 with four performance and six efficiency cores, 32 GiB RAM, macOS 26.2 arm64, Accelerate. Six worker processes. Python 3.14.0, NumPy 2.5.5, SciPy 1.18.1, SimPy 4.1.2 and PyArrow 26.0.1. Each stage requested one thread via VECLIB_MAXIMUM_THREADS, OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS, BLIS_NUM_THREADS and NUMEXPR_NUM_THREADS. Kernel thread counts were not measured.

| Extension stage | Wall seconds | Peak worker MiB | Parent peak MiB |
|---|---:|---:|---:|
| [One additional doubling](state/convergence.json) | 1,933.12 | 369.56 | 379.59 |
| [Sequential validation](sequential/summary.json) | 298.51 | 260.20 | 166.56 |
| [Fixed-posterior budget](budget/convergence.json) | 3,239.06 | 261.45 | 182.67 |
| [Sensitivity and comparison](forecast/convergence.json) | 2,720.07 | 279.83 | 553.53 |
| Total for four runs | **8,190.77** | | |

These runs took 2 h 16 min 31 s in total. They include setup, cut restoration and evidence writing inside each driver. They exclude the original research, implementation, separate scoring, plotting, testing and review. Peak RSS varies by process. Peaks may occur at different times and include shared memory. The largest sum of a parent peak and six maximum worker peaks is about 2.54 GiB, a planning proxy.

| Measured operation | Jobs | Wall seconds | Wall seconds per job |
|---|---:|---:|---:|
| D0 filter, 1,024, [#16](../../issue-16/extension/panel/convergence.json) | 144 | 455.24 | 3.16 |
| D2 filter, 1,024, [#25](../state/convergence.json) | 144 | 468.70 | 3.25 |
| D2 filter, 2,048, [#25](../state/convergence.json) | 144 | 995.10 | 6.91 |
| D2 filter, 4,096 | 144 | 1,924.58 | 13.37 |
| D2 filter with sequential diagnostics, 2,048 | 36 | 292.26 | 8.12 |
| Recover 2,048 repeat 0 for fixed K | 36 | 235.42 | 6.54 |
| Recover 2,048 repeats 1–3 for sensitivity | 108 | 627.14 | 5.81 |
| D2 full, fixed K = 256 | 144 | 506.41 | 3.52 |
| D2 ablation, fixed K = 256 | 144 | 543.77 | 3.78 |
| D2 full, fixed K = 512 | 144 | 983.19 | 6.83 |
| D2 ablation, fixed K = 512 | 144 | 963.67 | 6.69 |
| Coupled batches at both counts, K = 256 | 576 | 1,868.37 | 3.24 |
| Main D2 full, K = 256 | 36 | 109.26 | 3.04 |
| Main D2 ablation, K = 256 | 36 | 108.32 | 3.01 |

Costs per job divide stage elapsed time by completed history draws on six workers. They describe throughput. Repeated draws of a history remain one statistical unit. The main D2 calls reused the sequential posterior. D2 filtering at the proposed budget cost about 2.19 times D0 at its budget on the 144-run checks. Full and ablated 256-pair forecast jobs averaged 3.65 s for D2 against 3.70 s in [D0's fixed batches](../../issue-16/forecast-budget/panel/convergence.json). Timing variation across sessions limits precise comparisons. The extension generated 221,184 budget pairs, 147,456 coupled pairs and 18,432 main pairs, or 387,072 matched pairs and 774,144 simulated continuations. The 36 evaluator outcomes were already available.

## Projected independent evaluation

**No protected execution.** The earlier suspended #24 branch at `2cb1761428497d08b3d4e47ee76925d36ad1646f` measured D0 on the same 36 development histories using its full development fit. Its [first](timing/benchmark.json) and [repeat](timing/rehearsal.json) timing receipts are copied unchanged here. Both are in-sample operational timings, with no claim about accuracy. Other development work overlapped part of the second timing run.

The hypothetical workload is 300 roots, four direct predictors and three filters per root at half-lives 60, 120 and 240 s. The full and workload-ablation variants share the 120 s posterior. Four sets of 256 pairs per root give 307,200 forecast pairs, or 614,400 continuations, plus 300 separate actual matched pairs. Include evidence writing, verification, scoring and automated reporting. Exclude future training, human review, queueing and recovery.

| Configuration | Measured input | Projection for 300 |
|---|---|---:|
| D0 at 1,024 and 256 | 865.84 and 901.90 s end to end for 36 | 2.00–2.09 h |
| D2 at 2,048 and 256 | 6.91 s per filter, 3.65 s per variant plus D0 overhead | about 2.98 h |

Scale each D0 receipt by 300/36. For D2, the repeat D0 receipt contains 2,178.98 summed worker seconds filtering and 3,132.26 forecasting. Subtract both divided by six from 901.90 wall seconds, leaving 16.69 s for 36 histories including direct methods, scheduling, outcomes, verification and reporting. Substitute 995.10/144 per filter and (506.41 + 543.77)/288 per forecast. Then 300 × (3 × 6.9104 + 4 × 3.6465 + 16.69/36) gives about 10,734 s, roughly 43% longer than the slower D0 projection. This assumes comparable costs across half-lives, linear scaling, similar process utilisation and unchanged overhead. The estimate is not a confidence interval.

The projection fits the 24-hour aim. D2 still requires actual development-only timing of the complete implementation with the full development fit, sensitivity settings, evidence, verification and reporting before any independent freeze. Verify memory and storage on that implementation. D0's repeat stored 1.31 MB before its receipt for 36 histories, about 11 MB by linear extrapolation, excluding model files, optional posterior caches and later figures.
