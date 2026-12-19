# Verification and recovery

Use the complete checkout including Git history at the freeze commit. The executable code and fitted artifacts are pinned to `3c14527f36879943cd12c6e7d0ddd0b5c414483c`. Later commits add verification tests and evidence. Follow the [pilot environment instructions](../../../feasibility_pilot/README.md) with CPython 3.14.0, the [numerical requirements](../../../feasibility_pilot/requirements.lock) and [storage requirements](../../../requirements-storage.lock). Use the same arm64 numerical libraries and fonts for byte-level reproduction. The commands in this section use only existing development evidence or fixtures.

## Environment and repository checks

From the repository root set the thread limits before starting Python. Use a fresh bytecode cache location and disable user site packages for the actual run.

```sh
set -e
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export MPLCONFIGDIR=/tmp/pf27-mpl
P="$PWD/feasibility_pilot/.venv/bin/python"
D=particle_filter/results/issue-27
"$P" -m doctest particle_filter/SCIENTIFIC_SPEC.md
"$P" -m pytest -q simulator/tests telemetry_sufficiency/tests evidence_migration/test_equivalence.py particle_filter/tests particle_filter/results/issue-16 particle_filter/results/issue-17 publication_delay/tests independent_evaluation/tests
(cd feasibility_pilot && PYTHONPATH=.:.. "$P" -m pytest -q tests)
ruff check independent_evaluation publication_delay particle_filter simulator
ruff format --check independent_evaluation publication_delay particle_filter simulator
git diff --check 9202922
```

[Historical verification](../../../docs/REPORT_EVIDENCE.md#verify-from-retained-evidence) and the [D2 audit](../issue-25/extension/REPRODUCE.md#verify-the-results-without-new-simulation) remain separate. Refit and compare the canonical model payload if desired. The exporter refuses a mismatch and never overwrites an existing lock.

```sh
"$P" -m independent_evaluation.models
```

## Development rehearsal

For a fresh timing pass, use a new directory outside this repository. This includes the full development fitting population's first twelve histories per condition, so the output cannot answer the research question. The separate [recovery check](../../../independent_evaluation/tests/rehearsal.py) compares the archived rehearsal against development readings, cut work, both action records and every deadline window. It copies the manifest and 35 prediction files into temporary storage, replays the remaining prediction, regenerates all matched labels and checks invariance of prior file identities, scientific records, scores, bootstrap, audit and rendered output. The original archive is read-only.

```sh
export PYTHONPYCACHEPREFIX="$(mktemp -d)"
RUN="$(mktemp -d)"
"$P" -B -s -P -m independent_evaluation development "$RUN"
"$P" -B -s -P -m independent_evaluation.tests.rehearsal > "$RUN/recovery-check.json"
cmp "$RUN/recovery-check.json" "$D/recovery.json"
```

The second command can run by itself with a new scratch output path. To compare full passes, compare the scientific prediction rows and outcome data inside the checkpoint envelopes. Wall times, memory, attempt identifiers and dependent seals can differ. The joined-row digest and the five payloads listed in the recovery receipt must be identical. Extract the two SVGs and Markdown tables from the report envelope's payload, fields `traces`, `scores` and `table`.

## Protected release and recovery

The owner must separately authorise the exact freeze after inspection. No approval is implied by the preparation PR or its merge. The independent subcommand requires the full SHA-256 of the committed freeze file supplied explicitly. The digest binds the owner decision to a specific record. It is public and provides an accidental-execution safeguard. It does not authenticate a human. The operator must have the owner's explicit decision. There is no default, sample-size override or alternate independent destination.

Run only the authorised command, with the pinned execution files, simulator, versions, one-thread settings and model lock. The coordinator verifies source and model digests, both recorded reviews, feasibility, source tree, worktree and index before enabling allocation. Workers are spawned without evaluator custody. Use the single reserved evaluation directory. Files are canonical JSON with a payload checksum. Publication flushes a read-only temporary sibling and links it into place without replacement. A process lock serialises writers. A complete predictions receipt precedes outcome generation. A complete outcomes receipt and independent horizon, window, admission, state and paired-cell reconstruction precede scoring. Monitor counts and resources only until verification finishes.

On an infrastructure interruption preserve the directory, failed attempt and diagnostics. After establishing the interruption was operational, repeat the exact command. It checks the manifest, bindings and completed files, continues only missing work with the original draws and compares any existing seals. A lost sealed root, invalid digest, changed inputs, unsupported observation, scientific error or failed reconstruction requires stopping for review. Never delete a checkpoint, substitute another history or choose a new seed. No outcome-based reruns.

## Evidence contract

* `manifest.json` and `streams.json` bind the frozen source, model, environment, allocation, bootstrap and tape-key audit.
* `predictions/` holds permitted histories, all eight predictions, posterior step diagnostics, four paired-cell tables and timings. `predictions.json` seals the inventory.
* `outcomes/` holds prefix and future fingerprints, cut work, matched branch fingerprints, deadline counts and labels. `outcomes.json` seals the inventory. The assigned condition follows from the key.
* `verified.json` commits to both seals and joined rows. `summary.json`, `bootstrap.json`, `bootstrap-audit.json` and `report.json` hold all scores, calibration, paired draws, the separate interval audit and vector graphics. `attempts/` records operational receipts. A hard process loss may leave a temporary sibling without an attempt receipt. Only published checkpoints count.
* After authorised completion, independently reconstruct the complete population, outcomes, all scores, state and calibration diagnostics and both intervals, and commission fresh reviews. Retain the final report, tables and figures with the verified evidence. Compare the historical out-of-fold results separately. Never pool rehearsal or development scores into the independent estimate.
