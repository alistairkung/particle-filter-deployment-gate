# Reproduce the authorised state extension

Run from the repository root with the [study environment](../../../README.md#run-the-development-experiment). The original run and replay remain in [the issue #16 bundle](../REPRODUCE.md). Leave those files in place.

## Verify without running the filter

```sh
PYTHON=feasibility_pilot/.venv/bin/python
D=particle_filter/results/issue-16
RUN=$(mktemp -d)
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR="$RUN/mpl"
"$PYTHON" "$D/assess_extension.py" "$D/extension/panel" > "$RUN/summary.json"
cmp "$RUN/summary.json" "$D/extension/summary.json"
"$PYTHON" "$D/plot_extension.py" "$D/extension/panel" "$RUN/convergence.png"
"$PYTHON" -m pytest -q "$D/test_extension.py"
```

The analysis checks the original receipt digest, matching development slots, model and training fingerprints, driver digest, panel size and the retained summary against all cut states. It recomputes the 512-to-1,024 gate and cross-checks the final trace update of every run. The plotting script separately recomputes both earlier corrected doublings. [Summary](summary.json) arrays use A, B, C, work in seconds. The root MSE array is ordered by condition, then zero-based history index and component. Divide a component by its sum across 12 histories to obtain that history's share of the condition's squared change.

## Repeat only the added measurement

```sh
"$PYTHON" "$D/extend.py" "$RUN/panel"
"$PYTHON" "$D/assess_extension.py" "$RUN/panel" > "$RUN/repeated.json"
cmp "$RUN/summary.json" "$RUN/repeated.json"
```

[The driver](../extend.py) pins the [original manifest](../panel/convergence.json) and reuses its fit preparation and particle panel. It checks the five refitted models, public histories and filter seeds for exact equality with the retained inputs. As in the original run, each root contributes all four repeats. The 144 rows in [the trace file](panel/steps-1024.json) use row 4 × slot + repeat. Each row has 12 updates. Each [cut state](panel/particles-1024.json) comes from the weighted population before any further transition. The extension reuses the 512-particle results and runs no forecasts. A mismatch in the numerical environment can change a fitted coefficient or a discrete resampling choice. Check any disagreement before interpreting a new result.
