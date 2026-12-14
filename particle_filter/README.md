# Outbox particle-filter study

At the 60-second decision cut, this study estimates the chance of a write-SLO breach if Java traffic stays at 25% or increases to 60%. The forecast reports both probabilities and their signed difference, promote minus hold. The development investigation is complete. Method lock was withheld. Protected evaluation remains blocked and was not conducted.

**[Final research summary](../docs/FINAL_RESEARCH_SUMMARY.md)** · **[Report evidence and verification](../docs/REPORT_EVIDENCE.md)**

**Final development configuration.** The study used the PR #18 likelihood and a 120-second pre-decision half-life. The first passing state comparison was 1,024 → 2,048 particles. The smaller count, 1,024, was used for the final comparison. Elevated background demand had the largest changes at .0276 RMS probability and 5.33 ms RMS unfinished work. The pooled forecast checks passed at 256 and 512 matched pairs, giving a common development budget of 256. The earlier 64-pair check failed. Delay and serial-residual discrepancies remain and method lock is withheld.

[Forecast budget](results/issue-16/forecast-budget/README.md) · [Issue #16 state findings](results/issue-16/bounded/README.md) · [Appendix tables](results/issue-16/bounded/APPENDIX.md) · [Initial stability results](results/issue-16/README.md) · [Section 6 summary](results/issue-16/SECTION_6.md) · [Issue #15 calibration evidence](results/issue-15/README.md) · [Original results, uncertainty intervals and a worked forecast](results/development/README.md)

**Development forecast comparison.** With 1,024 particles and 256 matched pairs, the primary temporal-minus-full signed MSE difference was −.00290 (95% paired interval −.01746 to +.01131). The small advantage over regime-conditional work in the main comparison changed sign across separate forecast batches. [Issue #17 results](results/issue-17/README.md) · [Scores and calibration](results/issue-17/APPENDIX.md)

## Follow one observation

1. **Read the outbox.** A five-second reading carries a measurement interval and a delivery time. The controller can use it from delivery onwards. An empty outbox has oldest age zero. When no publication marks completed, median completed delay is undefined. [Frozen public reading contract](../simulator/observations.py)
2. **Propose the next hidden state.** Each particle has an operating regime and an amount of unfinished DB work. The approximate model reconstructs anonymous obligations, then uses the frozen FIFO event rules to advance a hypothetical queue. The actual simulator queue stays with the evaluator. [Regime transitions](model/regimes.py) · [Approximate physical model](model/physical.py) · [Frozen simulator](../simulator/README.md)
3. **Score the reading.** The likelihood first scores completed marks, then pending count given marks, then age and completed delay given the counts. Inference uses the particle’s proposed boundary states. [Joint observation likelihood](model/likelihood.py) · [FIFO count and timing constraints](model/outbox_support.py) · [Fitted distributions](model/emission_families.py)
4. **Update the posterior.** The bootstrap filter adjusts the particle weights in log space, checks effective sample size and resamples when necessary. Late readings are scored against the transitions that originally produced their measurement intervals. [Particle filter](filter.py)
5. **Forecast both actions.** Each weighted draw supplies one regime and queue workload. One reconstructed starting state and one set of fresh arrival and demand draws feed both action branches. The regime persists for 120 seconds while the queue and publisher keep moving. The four paired breach counts yield hold risk, promote risk and incremental promotion risk. [Matched forecasts](forecast.py)
6. **Compare with temporal history.** The primary paired score subtracts full-PF squared error from the locked temporal-history predictor’s squared error on the signed outcome. A positive gain favours the complete PF pipeline. The queue-state ablation measures the contribution of the history-specific work estimate. [Experiment](experiment.py) · [Paired scoring](evaluation.py)

## Historical development commands

The commands below document earlier experimental settings. The 128-particle and 64-pair examples predate budget selection. For the final results use [saved-evidence verification](../docs/REPORT_EVIDENCE.md#verify-from-retained-evidence). The [final comparison guide](results/issue-17/REPRODUCE.md) identifies the exact driver, folds and seeds.

### Run the development experiment

Run from the **repository root** with the existing Python 3.14 study environment. On a fresh checkout, follow the [pilot environment setup](../feasibility_pilot/README.md) with the [numerical](../feasibility_pilot/requirements.lock) and [Parquet](../requirements-storage.lock) dependency locks. Choose a fresh output directory for each run. Particle and forecast-pair counts below are development settings. Numerical checks alone do not authorise method lock.

```sh
PYTHON=feasibility_pilot/.venv/bin/python
"$PYTHON" -m particle_filter --help
"$PYTHON" -m particle_filter /tmp/pf-all --particles 128 --pairs 64
"$PYTHON" -m particle_filter /tmp/pf-work-ablation --variant regime-conditional-work --particles 128 --pairs 64
```

The default run fits on four development folds and forecasts the preselected panel roots in the fifth, repeating for all five folds. Each fold output contains the paired outcomes counted by the forecaster and the predicted risks. The combined run also scores the full and ablated forecasts against the four existing direct predictors. Each independent development root supplies one matched pair of evaluator outcomes regardless of the number of forecast continuations.

| Configuration | Pre-cut regime half-life | Decision-time work used by the shared forecaster |
|---|---:|---|
| [full](configs/full.toml) | 120 s | Joint posterior draw |
| [regime-conditional-work](configs/regime-conditional-work.toml) | 120 s | Development cut-work draw given the same inferred regime |
| [half-life-60](configs/half-life-60.toml) | 60 s | Joint posterior draw |
| [half-life-240](configs/half-life-240.toml) | 240 s | Joint posterior draw |

Use one or more `--variant` arguments to run a subset. To produce a separate directory per variant:

```sh
for variant in full regime-conditional-work half-life-60 half-life-240; do
  "$PYTHON" -m particle_filter "/tmp/pf-single-$variant" --variant "$variant" --particles 128 --pairs 64
done
```

Each file is checked against the reviewed configuration before the experiment begins. [Configuration checks](config.py)

## Reproduce the development checks

The validation package owns interval-aligned development labels, fold assignments, empirical fit diagnostics and numerical convergence. Public filtering and forecasting consume only permitted observations, calibrated models and independent randomness.

```sh
"$PYTHON" -m pytest -q particle_filter/tests
"$PYTHON" -m doctest particle_filter/SCIENTIFIC_SPEC.md
mkdir -p /tmp/pf-validation
"$PYTHON" -m particle_filter.validation.teacher_validation /tmp/pf-validation/teacher --workers 4
"$PYTHON" -m particle_filter.validation.sequential_validation /tmp/pf-validation/sequential --workers 4
"$PYTHON" -m particle_filter.validation.phase_challenge > /tmp/pf-validation/phase.json
"$PYTHON" -m particle_filter.validation.validation_report /tmp/pf-validation/teacher /tmp/pf-validation/sequential /tmp/pf-validation/phase.json /tmp/pf-validation/report
"$PYTHON" -m particle_filter.validation.convergence --help
```

The report binds the source model used at the start of each run and the hashes of its input files. Keep the report, teacher and sequential directories and the phase JSON together when moving the evidence bundle.

Teacher-forced validation supplies the **true development boundary state** to the observation likelihood. Sequential validation tests the same likelihood with **inferred states**. Comparing their errors helps distinguish emission misspecification from particle approximation error. The phase challenge asks whether revealing publisher phase and the residual acknowledgement improves held-out physical predictions. These private development inputs end at the diagnostic boundary.

The tests mirror the scientific components. Start with the [forecast boundary tests](tests/test_forecast.py) and the [posterior update tests](tests/test_inference.py). The remaining fixtures cover physical propagation, emissions, variant configuration, budgets and scoring. Generated evidence and plots live separately from the implementation. [Tests](tests/) · [Development evidence](results/development/) · [Structural refactor verification](results/structure-refactor/README.md) · [Reviewed specification](SCIENTIFIC_SPEC.md) · [Methods and acceptance checks](METHODS_PLAN.md) · [Protected protocol](EVALUATION_PLAN.md)
