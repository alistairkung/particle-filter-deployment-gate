# Reproduce the development comparison

From the repository root use the [study environment](../../README.md#run-the-development-experiment). The [plan](PLAN.md) was committed at `59b88ac` before the comparison. Keep the issue #15 and #16 bundles in place.

## Score existing predictions

```sh
PYTHON=feasibility_pilot/.venv/bin/python
E=particle_filter/results/issue-17
RUN=$(mktemp -d)
export PYTHONPATH=. MPLCONFIGDIR="$RUN/mpl"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
"$PYTHON" "$E/evaluate.py" "$E/panel" > "$RUN/summary.json"
cmp "$RUN/summary.json" "$E/summary.json"
"$PYTHON" "$E/report.py" "$E/panel" "$RUN/report"
cmp "$RUN/report/APPENDIX.md" "$E/APPENDIX.md"
cmp "$RUN/report/traces.png" "$E/traces.png"
"$PYTHON" -m pytest -q "$E"
```

The [prediction receipt](panel/convergence.json) binds the [driver](compare.py), fold digests, model, physical inputs, numerical settings and #16 budget receipt. The inherited `seed` identifies the #16 provenance checks. The comparison uses `comparison_seed` 570112 and the original development assignment over 1,200 inventory slots, retaining the 36 panel seeds in order. One shared per-slot seed drives distinct filter and forecast streams. The [full](panel/full.json) and [ablated](panel/ablated.json) files retain all four breach counts in slot order. Predictions precede the evaluation join.

[Scoring](evaluate.py) verifies the development inventory and compares outcome labels, cut work and training fingerprints with the five [PR #18 sequential folds](../issue-15/sequential/). The four direct action predictions are checked against the hash-bound development out-of-fold Parquet predictions. Their state estimates come from that file. The ablated state estimate averages fold-specific training work means under the inferred regime probabilities. The evaluator checks the true-regime training mean against the saved fold diagnostic. The new PF predictions come from the saved paired counts. Retained traces are unmodified. Five near-certain C cut probabilities exceeded one by at most 9 × 10⁻¹⁶ from summation. The evaluator requires nonnegative components and total mass within 10⁻¹² of one. No clipping was applied.

The primary and ablation intervals follow the [evaluation plan](../../EVALUATION_PLAN.md#scoring-and-interpretation). The evaluator sorts root keys within each condition and uses the same seed and draws for both contrasts. The post-review audit uses the first raw word of the named 570112/issue-17/bootstrap-verification stream as a separate bootstrap seed (14005348987598760167). The originally specified intervals are retained. The additional four-batch score check reuses only the saved K = 256 counts from #16.

## Regenerate the forecasts separately

```sh
"$PYTHON" "$E/compare.py" "$RUN/panel"
"$PYTHON" "$E/evaluate.py" "$RUN/panel" > "$RUN/repeat.json"
cmp "$RUN/repeat.json" "$E/summary.json"
```

Compare all evidence hashes with the retained receipt. Timing and memory can differ. Figure bytes may depend on local fonts.
