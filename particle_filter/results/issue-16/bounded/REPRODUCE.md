# Reproduce the bounded state check

Use the [study environment](../../../README.md#run-the-development-experiment) from the repository root. Keep the earlier bundles in place. The [protocol](PLAN.md) was committed at `0b254cc` before filtering. The [manifest](panel/convergence.json) identifies the exact driver by SHA-256 and links to the [1,024 receipt](../extension/panel/convergence.json), which pins the [original corrected panel](../panel/convergence.json).

The original launch set `VECLIB_MAXIMUM_THREADS=1` for Accelerate. The manifest records the six worker processes and package versions. It does not independently record the thread setting or measure active library threads.

## Verify retained results without simulation

```sh
PYTHON=feasibility_pilot/.venv/bin/python
D=particle_filter/results/issue-16
RUN=$(mktemp -d)
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR="$RUN/mpl"
"$PYTHON" "$D/bounded_analysis.py" "$D/bounded/panel" > "$RUN/summary.json"
cmp "$RUN/summary.json" "$D/bounded/summary.json"
"$PYTHON" "$D/bounded_report.py" "$D/bounded/panel" "$RUN/report"
for file in APPENDIX.md convergence.png background.png
do
  cmp "$RUN/report/$file" "$D/bounded/$file"
done
"$PYTHON" -m pytest -q "$D/test_bounded.py"
```

[Analysis](../bounded_analysis.py) checks the receipt chain, file digests, pairing, counts, time limit and recorded decision. It reconstructs all adjacent changes and within-history sample variances from cut states. It also checks every final trace against the corresponding state. Compare plots visually if fonts or Matplotlib versions differ.

- The [summary](summary.json) orders components as P(A), P(B), P(C), mean work in seconds. Doublings are keyed by the larger count. In `root_mse`, select condition, zero-based history and component. Divide by the sum across the 12 histories for that condition and component to get the share of squared change.
- `b_probability_rms_by_history_and_step` has 12 rows for B0–B11 and 12 columns for observation ends from −55 s to the cut. Each entry summarises four paired changes in P(B). The last column squared equals the B history MSE for P(B) up to rounding.
- For condition index 0, 1 or 2 and history index 0–11, slot = 12 × condition index + history index. Match [readings](../panel/readings.json) and [filter seeds](../panel/seeds.json) by slot. In each `steps-N.json` use row 4 × slot + repeat, with repeats 0–3. Probabilities, weight and ESS describe the weighted update. Counts and surviving initial ancestors include any resampling at that update.

## Filtering recipe for a separately budgeted replication

The following commands repeat the added filtering. The retained results above suffice for verification. The [driver](../bounded_run.py) replays development inputs and refits the five training folds. It checks coefficients against [emissions.json](../panel/emissions.json), all public readings, training digests, source and validation fingerprints, numerical versions and seeds. Master 5701012 and the named development-convergence filter stream reproduce the original 36 × 4 seed matrix. The same seed within a pair need not yield identical ancestry or resampling times.

```sh
"$PYTHON" "$D/bounded_run.py" "$RUN/panel"
"$PYTHON" "$D/bounded_analysis.py" "$RUN/panel" > "$RUN/repeat.json"
```

The driver starts with the saved 1,024 states and stops on the first pass, the time limit or 4,096 particles. A resource stop can leave a partial receipt. The analysis accepts only completed checks. For a complete repeat compare the evidence digests and particle changes in both manifests. Timings and memory will vary. Any change in the numerical environment can affect resampling and must be investigated before combining runs.
