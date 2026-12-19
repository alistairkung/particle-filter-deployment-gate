# Final research verification

**19 December 2026 · Verification of completed research.** The first two command blocks check the independent and development archives without fitting, simulation or replay. The optional third block exercises software fixtures. None runs the independent experiment.

Use a full Git checkout with the original commits. Run the blocks independently from the repository root with CPython 3.14.0 in the [pilot environment](../feasibility_pilot/README.md), [numerical lock](../feasibility_pilot/requirements.lock) and [storage lock](../requirements-storage.lock). Matching platform, libraries and fonts matter for byte comparisons.

[Scientific conclusions](FINAL_RESEARCH_SUMMARY.md) · [Report sources](REPORT_EVIDENCE.md) · [Original execution receipts](../particle_filter/results/issue-27/independent/REVIEWS.md)

## Chain of custody

| Record | Verified identity |
|---|---|
| Simulator v1 | [Merge aa48b7a](https://github.com/alistairkung/particle-filter-deployment-gate/commit/aa48b7aabb2113be41eeba787b4c49af601f8c00) · simulator tree `b55c0faa35cd04b0a0f2e851a84b13ef34de0dd5` |
| D2 adoption | [PR #26](https://github.com/alistairkung/particle-filter-deployment-gate/pull/26) · `92029223dcdc8579fb79baac1e73bbce6c894456` |
| Prospective amendment | [137d508](https://github.com/alistairkung/particle-filter-deployment-gate/commit/137d508d3a776fc012bb520c2eb1c6f6fe1539b3) preceded final fitting, rehearsal, freeze and access. [Issue #24](https://github.com/alistairkung/particle-filter-deployment-gate/issues/24) was superseded. Its suspended proposal remains at local `2cb1761`. |
| Executable and full-development fits | [3c14527](https://github.com/alistairkung/particle-filter-deployment-gate/commit/3c14527f36879943cd12c6e7d0ddd0b5c414483c) · tree `6efef7dc7887f0c8e13091ebb71041083bb5a8da` |
| Fitted payload | SHA-256 `073dea99c912c1cf8e59e90049d6adf915fdd0a8e5770e2427cf04493a4f8b5a` · [component identities](../particle_filter/results/issue-27/METHOD_LOCK.md) |
| Approved freeze | [a7b09f2c1bba06afc1f43e32e509f3ca3ff808a5](https://github.com/alistairkung/particle-filter-deployment-gate/commit/a7b09f2c1bba06afc1f43e32e509f3ca3ff808a5) · [manifest](../particle_filter/results/issue-27/freeze.json) SHA-256 `898eb0f979a9d29886d598172c2059b3ada62527d4bd73c590eb017c796759db` |
| Raw archive | [bc9c057](https://github.com/alistairkung/particle-filter-deployment-gate/commit/bc9c057bdfd879fb31357cb5e3443f0df6505de8) · 610 JSON records · tree `8666d5f29f3f756cb3e2cb2d93fe28cfc67979e6` |
| Joined scientific records | SHA-256 `29306052011e363c818c7655f2b6063240459906c3778ded49861881a0d9ee56` |
| [PR #28](https://github.com/alistairkung/particle-filter-deployment-gate/pull/28) | [Merge 30695f40c19efc622c05d798aa0e91e0d83e003b](https://github.com/alistairkung/particle-filter-deployment-gate/commit/30695f40c19efc622c05d798aa0e91e0d83e003b) matched the approved freeze tree. |
| [PR #29](https://github.com/alistairkung/particle-filter-deployment-gate/pull/29) | [Merge 675cbb9f0250861dfd032030e4f651eee38fc6f0](https://github.com/alistairkung/particle-filter-deployment-gate/commit/675cbb9f0250861dfd032030e4f651eee38fc6f0) matched the [results head](https://github.com/alistairkung/particle-filter-deployment-gate/commit/e5158ba5207573a388b7a90f06608e3dfbd20d49). Its two commits added only the archive and analysis. |

[Issue #27](https://github.com/alistairkung/particle-filter-deployment-gate/issues/27) records the independent study. The [amendment](../particle_filter/results/issue-27/PROTOCOL_AMENDMENT.md), [pre-execution reviews](../particle_filter/results/issue-27/REVIEWS.md) and separately approved freeze preceded the sole recorded complete attempt. The owner gave approval separately in the project conversation. The recorded attempt began at 11:12:22 UTC after the 11:10:30 UTC freeze commit. The execution record reports no interim comparisons, replacements, restarts, failures or exclusions. The archive documents the recorded run and cannot independently prove the absence of unlogged human activity.

The [coordinator](../independent_evaluation/run.py) bound each prediction to the manifest and each outcome to the complete prediction seal. It verified both stages before scoring. [Prediction](../independent_evaluation/prediction.py) receives only public readings, the locked model and its own draws. Full and sampled-work forecasts share the primary posterior. Independent master draws, named substreams, intentional pairing, both resampling streams and recovery are described in the [method lock](../particle_filter/results/issue-27/METHOD_LOCK.md) and [rehearsal receipts](../particle_filter/results/issue-27/recovery.json).

## Independent archive

The [read-only checker](../particle_filter/results/issue-27/independent/recheck.py) validates source bytes, model identity, inventory, both seals, deadline counts and all 600 per-history bindings against the raw commit. It reconstructs probabilities from paired counts, checks direct predictors, derives the 32 score rows, checks 2,560 calibration cells and verifies 7,449,600 distinct physical keys. Two bootstrap streams derive from separate names. Only the primary stream supplies the reported intervals.

```sh
set -e
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P="$PWD/feasibility_pilot/.venv/bin/python"
D=particle_filter/results/issue-27
R="$D/independent"
O="$(mktemp -d)"
export MPLCONFIGDIR="$O/mpl" XDG_CACHE_HOME="$O/cache"
git merge-base --is-ancestor a7b09f2 HEAD
git diff --exit-code --quiet aa48b7a -- simulator
git diff --exit-code --quiet bc9c057 -- "$D/evaluation"
test "$(git rev-parse HEAD:$D/evaluation)" = 8666d5f29f3f756cb3e2cb2d93fe28cfc67979e6
"$P" -m pytest -q independent_evaluation/tests/test_final_freeze.py \
  independent_evaluation/tests/test_models.py::test_lock_contains_only_public_final_fits_and_all_development_donors "$R"
"$P" "$R/recheck.py" > "$O/archive.json"
"$P" - "$R/verification.json" "$O/archive.json" <<'PY'
import json, sys
from pathlib import Path
saved, checked = [json.loads(Path(p).read_text()) for p in sys.argv[1:]]
assert saved["matched_outcome_replay"] is True
assert checked == dict(saved, matched_outcome_replay=False)
print(checked["matched_histories"], checked["forecast_pairs"], checked["joined"])
PY
"$P" "$R/exhibits.py" "$O/exhibits"
diff -qr "$R/tables" "$O/exhibits/tables"
diff -qr "$R/figures" "$O/exhibits/figures"
```

Expected output starts with `300 307200` and the joined digest above. Both directory comparisons should be silent. The archived receipt records a prior evaluator replay. This check deliberately leaves replay off and compares every other field. The original [reproduction record](../particle_filter/results/issue-27/independent/REPRODUCE.md#optional-briefing-pdf) also covers a separate ReportLab 4.4.9 rendering environment for the four-page PDF.

The independent recheck converted sampled indices to multiplicities. Closeout also checked the paired losses by directly indexing whole histories from retained counts and windows, with the same stratified seeds. The [audit stream](../particle_filter/results/issue-27/evaluation/bootstrap-audit.json) yielded [−0.005528, +0.005037] for temporal minus full and [−0.002003, +0.000251] for sampled work minus full. These checks agree in interpretation with the [main intervals](../particle_filter/results/issue-27/independent/tables/contrasts.csv). The audit does not supply an alternative interval for selection.

## Development archive

These checks use the earlier saved state and forecast panels, the D0/D1/D2 reports, both D2 state decisions and the final extension. The small development comparison and independent results remain separate.

```sh
set -e
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P="$PWD/feasibility_pilot/.venv/bin/python"
V=particle_filter/results
O="$(mktemp -d)"
export MPLCONFIGDIR="$O/mpl" XDG_CACHE_HOME="$O/cache"
"$P" "$V/issue-16/bounded_analysis.py" "$V/issue-16/bounded/panel" > "$O/state.json"
cmp "$O/state.json" "$V/issue-16/bounded/summary.json"
"$P" "$V/issue-16/forecast_analysis.py" "$V/issue-16/forecast-budget/panel" > "$O/budget.json"
cmp "$O/budget.json" "$V/issue-16/forecast-budget/summary.json"
"$P" "$V/issue-17/evaluate.py" "$V/issue-17/panel" > "$O/comparison.json"
cmp "$O/comparison.json" "$V/issue-17/summary.json"
D="$V/issue-25"
"$P" -m publication_delay.audit "$D/panel" "$O/audit.json"
cmp "$D/audit.json" "$O/audit.json"
"$P" -m publication_delay.state_audit "$D/state" > "$O/original.json"
cmp "$D/state-audit.json" "$O/original.json"
"$P" -m publication_delay.reporting "$O/report" --include-panel
diff -qr "$D/report" "$O/report"
F="$D/extension"
"$P" -m publication_delay.extension.diagnostics "$F/state" > "$O/doubling.json"
cmp "$F/state-audit.json" "$O/doubling.json"
"$P" -m publication_delay.extension.figures "$O/figures"
diff -qr "$F/figures" "$O/figures"
"$P" -m publication_delay.extension.forecast_audit "$F/budget" > "$O/forecast.json"
cmp "$F/budget-audit.json" "$O/forecast.json"
"$P" -m publication_delay.extension.scoring "$F/forecast" "$O/analysis"
diff -qr "$F/analysis" "$O/analysis"
```

For the pilot and telemetry publications see the [storage audit](../evidence_migration/README.md), [simulator verification](simulator-v1-promotion.md) and [telemetry review](milestones/002-telemetry-sufficiency.md). Those historical studies were not repeated. The development-only [teacher interval digests](../particle_filter/results/issue-15/teacher/interval-payload-digests.json) bind decompressed payloads. The raw interval exports are absent. Use the retained fold summaries. Historical recipes sometimes contain machine-specific paths.

## Execution cost

The [36-history rehearsal](../particle_filter/results/issue-27/RUNTIME.md) took 1,330.61 s and projected 11,088.40 s. The [independent attempt](../particle_filter/results/issue-27/evaluation/attempts/) took 10,824.49 s, about three hours, with six spawned workers on a 10-core Apple M5, 32 GiB RAM and one requested numerical-library thread per process. Peak individual worker RSS was 308.20 MiB. Maximum sampled process-group RSS was 1,449.59 MiB. Sampling can miss peaks. [Detailed timing and memory](../particle_filter/results/issue-27/independent/APPENDIX.md#computing-costs)

| Assigned condition | Histories | Filtering worker seconds | Forecast worker seconds |
|---|---:|---:|---:|
| A | 100 | 12,742.17 | 9,780.15 |
| B | 100 | 12,932.69 | 10,150.64 |
| C | 100 | 11,882.08 | 6,678.13 |
| All | 300 | 37,556.93 | 26,608.93 |

Group the [prediction records](../particle_filter/results/issue-27/evaluation/predictions/) by first letter of the key. Sum `payload.data.seconds` fields beginning `filter-` or `forecast-` before rounding. Each history has three filters and four forecasts. Workers overlapped. Condition totals are accumulated task times and cannot be interpreted as elapsed wall time.

## Optional repository tests

These software tests include small simulations, replay of existing development cases and fixture forecasts. They do not simulate protected histories or refit models. Stop after the first two blocks for archive-only verification. For the tests, use separate Python processes for the main and pilot suites to avoid simulator import conflicts. The selection excludes 19 cases that call model fitting.

```sh
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P="$PWD/feasibility_pilot/.venv/bin/python"
R=particle_filter/results/issue-27/independent
set -e
"$P" -m doctest particle_filter/SCIENTIFIC_SPEC.md
"$P" -m pytest -q simulator/tests telemetry_sufficiency/tests evidence_migration/test_equivalence.py particle_filter/tests particle_filter/results/issue-16 particle_filter/results/issue-17 publication_delay/tests independent_evaluation/tests "$R" \
  -k 'not (commit_model_applies or fitted_likelihood or joint_predictive_diagnostics or completed_delay_obeys or fifo_timing_respects or mixture_update_uses or delay_median_respects or all_inherited_marks or empty_start_excludes or age_bands_respect or fitted_forecast_runs or separate_fits_are or delay_rows_follow or lock_preserves_fold or identical_information_breaks or constant_physical_target or complete_fixture_checks)'
(cd feasibility_pilot && PYTHONPATH=.:.. "$P" -m pytest -q tests)
ruff check publication_delay particle_filter simulator independent_evaluation
ruff format --check publication_delay particle_filter simulator independent_evaluation
git diff --check 675cbb9f0250861dfd032030e4f651eee38fc6f0
```

Closeout results were 265 main tests, 10 subtests and 70 pilot tests passed. The 19 excluded cases are outside the no-fitting scope. The [post-execution record](../particle_filter/results/issue-27/independent/REVIEWS.md) retains the previous full run. The specification doctest and scoped Ruff lint and formatting passed on the relevant sources. A separate inventory with `git ls-files -z '*.py' | xargs -0 ruff check` and the corresponding `ruff format --check` found three existing F401 imports in `feasibility_pilot/experiments/config.py` and `telemetry_sufficiency/plant.py` and 13 pre-existing formatting differences. They remain unchanged.

## Review boundaries

**Standards.** Fresh engineering review of the proposed combined tree matched the 93 source entries, 89 evidence hashes, 14 development inputs, five component identities, simulator tree, rehearsed recovery and independent stage seals. A future successor could validate membership again in the low-level outcome verifier. The frozen coordinator supplied only the authorised keys and the archive checker rejects foreign keys. No change was made to the executed implementation.

**Spec.** Fresh scientific review reconciled all 300 histories, paired probabilities, 2,400 deadline windows, state metrics, action means and intervals. No material integrity issue was found. The closeout adds condition-specific timing, the action and state interpretation of both sensitivities, and limits concerning phase, prior and initial state. The [original reviews](../particle_filter/results/issue-27/independent/REVIEWS.md) remain unchanged.

**Historical navigation.** The freeze guard compares the whole original particle-filter package outside issues 25 and 27. Its [package README](../particle_filter/README.md) is a historical D0 record. The [current entry point](../README.md) and [evaluation landing page](../particle_filter/results/issue-27/README.md) supersede its status. The older telemetry implementation specification points to the pre-extraction pilot model. See the [original file](https://github.com/alistairkung/particle-filter-deployment-gate/blob/8a0d83fc258f18bd8ee15b440603166b9fb9b9bb/feasibility_pilot/simulator/model.py) or [current simulator](../simulator/model.py). Quoted paths in archived AI transcripts belong to those conversations. They are excluded from live navigation checks.
