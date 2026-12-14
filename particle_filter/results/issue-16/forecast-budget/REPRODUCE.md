# Verify or reproduce the forecast budget

Run in the [study environment](../../../README.md#run-the-development-experiment) from the repository root. PR #19 merged at `1f2d4f618ca74727d1c7a5b5ddecdccdcf494fd9`. The [protocol](PLAN.md) was committed as `a5ade75` before simulation. The [manifest](panel/convergence.json) fingerprints the [driver](../forecast_budget.py) and links to the [state receipt](../bounded/panel/convergence.json). That chain binds the PR #18 likelihood, folds, public inputs, configurations, physical model, simulator and development data.

## Rebuild from saved counts

```sh
PYTHON=feasibility_pilot/.venv/bin/python
D=particle_filter/results/issue-16
B=$D/forecast-budget
RUN=$(mktemp -d)
export PYTHONPATH=. MPLCONFIGDIR="$RUN/mpl"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
"$PYTHON" "$D/forecast_analysis.py" "$B/panel" > "$RUN/summary.json"
cmp "$RUN/summary.json" "$B/summary.json"
"$PYTHON" "$D/forecast_report.py" "$B/panel" "$RUN/report"
cmp "$RUN/report/APPENDIX.md" "$B/APPENDIX.md"
cmp "$RUN/report/convergence.png" "$B/convergence.png"
"$PYTHON" -m pytest -q "$D/test_forecast_budget.py"
```

The analysis verifies the full receipts, development slots, state and trace hashes, seed matrices, stage sizes and stopping decision. It reconstructs every risk from the four [paired cells](panel/). Each file has 144 rows ordered by 4 × slot + repeat, both zero-based. Slots 0–11, 12–23 and 24–35 correspond to A, B and C. Within a row, hold includes hold-only and both. Promote includes promote-only and both. The increment is (promote-only − hold-only) / K.

The [seed matrices](panel/seeds.json) use master 5701012 and the development-convergence stream. The fixed stages take filter column zero and vary the forecast column. The two coupled stages use the corresponding filter and forecast columns across N. Reserved seeds for unexecuted stages are not observations. Only after prediction does analysis join signed development outcomes.

## Repeat the full simulation separately

```sh
"$PYTHON" "$D/forecast_budget.py" "$RUN/panel"
"$PYTHON" "$D/forecast_analysis.py" "$RUN/panel" > "$RUN/repeat.json"
cmp "$RUN/repeat.json" "$B/summary.json"
```

Allow about two hours at the measured rates. Use a fresh destination. Compare evidence digests as well as summaries. Wall time and peak RSS will vary and plot bytes can depend on fonts. The driver records requested thread limits and package versions. It leaves partial evidence after a resource stop. A partial receipt cannot be used by the complete-results analysis.

The receipt field `decision` covers only the fixed-posterior test. A later time limit can leave that field at PASS while the particle-count comparison is incomplete. Treat the overall investigation as inconclusive unless the run completed and, for a selected K, `sensitivity_complete` is true. This run completed both parts.
