# Reproduce the final development extension

Start at the repository root on the updated PR #26 branch. Use the [same environment](../REPRODUCE.md#environment). The protocol was committed at `53ae0ae` before this experiment. The parent `122696e3b5230c28ead674296ecf0d7c4a1ff547` is the original issue #25 stopping point. Keep the historical evidence in place. This workflow has no command for protected data.

## Verify the results without new simulation

```sh
set -e
export PYTHONPATH=.
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P=feasibility_pilot/.venv/bin/python
E=particle_filter/results/issue-25/extension
M=publication_delay.extension
out=$(mktemp -d)
export MPLCONFIGDIR="$out/mpl" XDG_CACHE_HOME="$out/cache"

"$P" -m "$M.diagnostics" "$E/state" > "$out/state-audit.json"
cmp "$E/state-audit.json" "$out/state-audit.json"
"$P" -m "$M.figures" "$out/figures"
diff -qr "$E/figures" "$out/figures"
"$P" -m "$M.forecast_audit" "$E/budget" > "$out/budget-audit.json"
cmp "$E/budget-audit.json" "$out/budget-audit.json"
"$P" -m "$M.scoring" "$E/forecast" "$out/analysis"
diff -qr "$E/analysis" "$out/analysis"
"$P" -m pytest -q publication_delay/tests
```

The state audit reopens the earlier failure and checks the original and extended particle traces. The forecast audit reconstructs all fixed-posterior probabilities from paired counts. Scoring verifies the new sequential comparison against the retained observations and baseline, recomputes both screens, reopens the original development forecasts, reconstructs posterior means and risks, and joins the 36 paired outcomes by verified slot. The [joined rows](analysis/joined.json) and [scores](analysis/summary.json) include direct baselines, both full filters and both work ablations. The source digests deliberately make checks fail if a run driver changes.

## Optional full development replay

The original experiments already exist. To reproduce the extension from its inputs, run these **once each** in order using the shell settings above. These are expensive. Retain the scratch directory until completion. Each output directory must be new.

```sh
"$P" -m "$M.doubling" "$out/state" "$out/cuts"
"$P" -m "$M.diagnostics" "$out/state" > "$out/replay-state.json"
"$P" -m "$M.sequential" "$out/sequential" "$out/cuts"
"$P" -m "$M.budget" "$out/budget" "$out/cuts"
"$P" -m "$M.forecast_audit" "$out/budget" > "$out/replay-budget.json"
"$P" -m "$M.continuation" "$out/forecast" "$out/cuts"
"$P" -m "$M.scoring" "$out/forecast" "$out/repeat"
cmp "$E/analysis/joined.json" "$out/repeat/joined.json"
```

Each stage verifies the **committed** prior decisions. Replayed weighted populations must also match the original cache digests and saved traces. The caches are deterministic gzip streams of JSON lines, outside Git. Compare particle, step, seed and paired-cell files byte for byte. Compare summaries and per-slot sequential records excluding timing, peak memory and dependent receipt digests. Compare the replayed state and budget decisions with the committed audits before continuing. Do not substitute a new history, fit or draw on disagreement.

## Provenance and random streams

* [Input restoration](../../../../publication_delay/extension/inputs.py) checks the #16 study source, model and physical fingerprints, inventory, readings, emission parameters and the #25 evidence chain. Five D2 delay parameters and transformations come from the saved [known-state folds](../known/). The other three factors come from [the original emissions](../../issue-16/panel/emissions.json), with the #15 tail thresholds. The original D0 delay parameters match across archives. No pickle or optimiser is required. Replaying the existing development inventory in deterministic order restores the fold-specific donor pools and conditional cut-work distributions from the 960 complementary histories. It also checks all 36 public histories against [the original readings](../../issue-16/panel/readings.json).
* The [archived 2,048 traces](../state/) give all 144 comparisons without repeating the state experiment. They contain summaries rather than weighted particles. Only after the sequential pass, reconstruct repeat 0 at 2,048 for the fixed-K check. Only after its pass, reconstruct repeats 1–3 for sensitivity. Every replay must match every saved step. Keep the 4,096 and single-stream comparison posteriors from their original extension runs. Check cache hashes, order, particles, final reading, weights, means and steps before forecasting.
* The numerical [seed matrix](budget/seeds.json) uses #16 master 5701012 and the development-convergence namespace. Each row has four repeats, in original slot order. For fixed K, the full and ablated batches share the same `fixed-K-256` or `fixed-K-512` seeds within each budget. The two coupled batches share seeds across counts within each batch. Use the established posterior sampling, reconstruction and future primitive streams. Each count file is slot-major and repeat-minor, with all four action outcomes and fallback counts.
* The main comparison uses [the original #17 seeds](forecast/comparison-seeds.json) from master 570112. The 36 comparison slots have one filter seed and a distinct named forecast stream each. Predictors have no access to the evaluator's future or true physical state. Only the diagnostic observer uses the label to select a training threshold after public prediction. The matched action scores use previously saved development outcomes.
* Sequential flag streams use the separate digest-based seeds from [the #25 audit](../REPRODUCE.md#randomness). The sequential paired gain uses 57012503. The distinct 57012504 stream resamples sorted whole roots within condition 10,000 times. Starting each contrast with this same analysis seed shares indices across contrasts. D0 intervals were recomputed with this stream. The archived #17 original and audited intervals remain unchanged.
