# Reproducing the development measurements

Use the [pinned environment](../../README.md#run-the-development-experiment) at the repository root. [PLAN.md](PLAN.md) records the design committed before the new run. All slot, index and repeat numbers are zero-based. The implementation and model files match merge 239d269. The [first pass](first-pass.json) used `run.py` at d577c69e85ffdb99378b6ca8411c2b037c134342. The convergence helper returned risk triplets without preserving the four paired cells. After independent review we replayed exactly the same draws using [the retained driver](run.py) to save the cells. The driver also initialises the previous state explicitly before differencing. The replay adds no independent observations.

## Check the retained results without simulation

```sh
PYTHON=feasibility_pilot/.venv/bin/python
D=particle_filter/results/issue-16
RUN=$(mktemp -d)
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR="$RUN/mpl"
"$PYTHON" "$D/analyse.py" "$D/panel" > "$RUN/summary.json"
cmp "$D/summary.json" "$RUN/summary.json"
"$PYTHON" "$D/plot.py" "$D/panel" "$RUN/traces.png"
"$PYTHON" -m pytest -q particle_filter
"$PYTHON" -m doctest particle_filter/SCIENTIFIC_SPEC.md
ruff check particle_filter
```

The analysis verifies the driver, PR #18 validation bundle, stage sizes, seed arrays, data file hashes, the equality of both historical particle files, slot and training identities, cut states against the final updates, resampling decisions and paired risk arithmetic. Development targets enter only the signed-loss diagnostic. The [figure](traces.png) uses existing updates from slots 18 and 27, repeats 1 and 2. Both examples were selected after examining contributions.

## Rerun the bounded experiment

```sh
"$PYTHON" "$D/run.py" "$RUN/panel"
"$PYTHON" "$D/analyse.py" "$RUN/panel" > "$RUN/repeated.json"
```

The six-worker driver checks the PR #18 validation receipt, its bound files and the current source, model and physical fingerprints. It replays only development prefixes and fits each complement of 960 roots. The workers receive public histories and their corresponding training fits. The existing panel runner checks projected cost before starting each stage against a one-hour allowance. It does not interrupt a running stage. The timings include scheduling and transfer of posteriors. An interrupted or incomplete run cannot be analysed as complete.

Compare scientific arrays separately from timestamps, runtimes, peaks and driver hashes. Small floating-point differences can change discrete resampling. To verify the exact original driver from a checkout with branch history, use the following command.

```sh
git show d577c69e85ffdb99378b6ca8411c2b037c134342:particle_filter/results/issue-16/run.py | shasum -a 256
```

## Reading the evidence

- [Manifest](panel/convergence.json) contains hardware platform, dependency versions, slot-to-root map, five training digests, hashes and stage costs. [Emissions](panel/emissions.json) stores designs, coefficients, fitted timing categories and the slow-publisher commit parameters in fold order. [Seed arrays](panel/seeds.json) use slot × repeat, and [readings](panel/readings.json) use slot × interval.
- Each `particles-N.json` uses condition × history × repeat × (A, B, C, work in seconds) for cut states. Each `steps-N.json` uses row 4 × slot + repeat, then chronological update. Probabilities, work, maximum weight and ESS precede any resampling. Regime counts follow it. Unique ancestors count surviving initial lineages, excluding zero-weight descendants if there was no resampling.
- `fixed-*-64.json` holds four forecast batches on the first N = 256 posterior of each history. `coupled-loss-N.json` and `coupled-repeat-N.json` hold two independent forecast batches on each of the four posteriors. The last axis gives hold, promote and promote minus hold. Each batch shares seeds across N. Different particle populations can map a common random draw to different regimes and work. The corresponding `cells-*.json` records hold-only, promote-only, both, neither and reconstruction fallback counts in the same flattened slot × repeat order as the traces. The analysis recomputes every risk from the counts. The evidence test compares every first-pass file digest with the corresponding file under `panel/`.
- [Summary](summary.json) retains the original and corrected component checks, root contributions as mean squared differences over repeats, seed dispersion, support counts, both forecast batches, condition-specific estimates and loss changes by repeat. To recover a history's share of squared change, divide its component of `root_mse` by the sum of that component over the 12 histories. In `absent_by_step` a regime has no slots or no positive mass. `recoveries` counts transitions from absent to present. These counts include physically impossible regimes.
