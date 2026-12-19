# Reproducing the publication-delay investigation

Use a checkout of this branch with the development evidence intact. The base is `ef16b3e750960ed8effdfc78ba6853493a55ff93`. The [decision rule](PLAN.md) was committed at `22bfedb` before fitting. The new study lives outside the frozen particle filter package. It uses the original [development inventory](../../../telemetry_sufficiency/results/v1/development), fold assignments, public simulator, model and diagnostics. No independent data or evaluation launcher is required.

## Environment

Apple M5, 10 CPU cores and 32 GiB RAM, macOS 26.2 arm64. Python 3.14.0, NumPy 2.5.5, SciPy 1.18.1, SimPy 4.1.2, PyArrow 26.0.1, Matplotlib 3.11.2, pytest 9.2.0 and Ruff 0.12.0. Use the Python environment from [the original comparison](../issue-17/REPRODUCE.md) with those versions. Binary equality checks on optimised fits and particle traces are intentionally strict. Different library builds can change floating-point results.

## Development replay

Run from the repository root, using the environment's Python. Each new destination must be absent. The temporary directory keeps earlier evidence intact.

```sh
export PYTHONPATH=.
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
out=$(mktemp -d)
export MPLCONFIGDIR="$out/mpl" XDG_CACHE_HOME="$out/cache"
python -m particle_filter.validation.teacher_validation "$out/teacher" --workers 2 --cache-fits
python -m publication_delay.known "$out/teacher" "$out/known"
python -m publication_delay.reporting "$out/report" --include-panel
python -m publication_delay.panel "$out/panel"
python -m publication_delay.audit "$out/panel" "$out/audit.json"
```

The teacher step recomputes D0. Its temporary fit cache is never loaded by this study. The known-state run verifies all five original decompressed interval hashes and fold summaries excluding timing, then independently fits the delay laws. Compare the five new `held-*.npz` arrays with [known](known) by key and the five fold JSONs excluding per-model seconds. Each archive is in validation key order with 12 successive readings per key. It stores generating regime indices, age and delay labels, support masks and all three nine-band distributions. The source hashes in the run summary cover modules present at that stage. Further reporting modules were added later.

The figures and panel deliberately read the **committed** [known-state distributions and fit parameters](known/summary.json). The panel checks those files and #17 evidence, regenerates all five D0 training fits, then checks the saved baseline coefficients and every baseline trace. Only the proposed particle regime selects a delay law in filtering. Truth is available to the diagnostic callback for grouping and tail thresholds. The callback leaves particle weights and random draws untouched. Panel JSON files contain public prediction diagnostics, cut truth, filter traces, seeds and costs. The audit verifies identity and traces, repeats the paired score and checks the temporal benchmark against out-of-fold predictions. Ignore elapsed times, peak memory and digests of files containing those fields when comparing repeats.

## Randomness

* Paired known-state contrasts share 10,000 whole-history draws within each fold and assigned condition using NumPy PCG64 seed 57012501. The reference flag procedure uses 2,000 replicates and 570120261 + fold. Randomised delay residuals use the same uniforms for all candidates, seeded with the two-integer sequence `[57012502, fold]`.
* Sequential filters use the saved #17 slot draws from 570112. Mark and pending PIT checks use `[570112, slot_seed, 1]`. The paired delay interval uses the separate seed 57012503 and 10,000 resamples of 12 complete histories in each condition.
* For comparability the original sequential flag calculation uses 570112 + fold. Fold zero starts with the same PCG64 sequence as the slot allocator seeded with `[570112, 0]`. The additional descriptive audit uses a separate PCG64 seed per fold, the SHA-256 digest of UTF-8 `570125/sequential-audit/{fold}` read as an unsigned big-endian integer. Both flag results are retained. Neither flag stream determines the paired gain interval.

## Paired particle-count comparison

The sequential audit passed for D2. The following commands verify the committed audit, refit the unchanged components and run only the two specified counts. The numerical stage uses the four original #16 draws per history (`Panel.seeds("filter", 4)` with master 5701012), checked against the saved seed matrix. The first dimension of the state arrays is assigned condition A/B/C, followed by 12 histories, four repeats and the three probabilities plus work in seconds. For each count, arrays of 144 traces follow that same order.

```sh
python -m publication_delay.numerics "$out/state"
python -m publication_delay.state_audit "$out/state" > "$out/state-audit.json"
```

The original [trace checks](../issue-16/analyse.py) verify the saved states, resampling, ancestry, particle counts and mass. Compare the state and step JSON files byte for byte. The receipt hash in the audit depends on runtime. The B probability change exceeded .030, which terminates the investigation before any forecast runs.

## Verify without refitting

```sh
export PYTHONPATH=.
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
out=$(mktemp -d)
export MPLCONFIGDIR="$out/mpl" XDG_CACHE_HOME="$out/cache"
study=particle_filter/results/issue-25
python -m publication_delay.audit "$study/panel" "$out/review.json"
cmp "$study/audit.json" "$out/review.json"
python -m publication_delay.state_audit "$study/state" > "$out/check.json"
cmp "$study/state-audit.json" "$out/check.json"
python -m publication_delay.reporting "$out/figures" --include-panel
diff -qr "$study/report" "$out/figures"
python -m pytest -q publication_delay/tests
```
