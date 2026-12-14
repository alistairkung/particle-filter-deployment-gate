# Report evidence index

Start with the [final research summary](FINAL_RESEARCH_SUMMARY.md). These are the canonical tables and figures for the report and presentation. Earlier results remain available to explain changes in methods and evidence. Use the final development comparison for the particle-filter claims.

| Report area | Tables and numerical evidence | Figures and checks |
|---|---|---|
| Simulator and feasibility | [Pilot report and paired bounds](../feasibility_pilot/FEASIBILITY_REPORT.md) · [CSV exports and verdict](../feasibility_pilot/results/frozen/summary/) | [Breach risks](../feasibility_pilot/plots/breach-risks.png) · [Slow-publisher trace](../feasibility_pilot/plots/trace-C5.png) · [Frozen simulator receipt](simulator-v1-verification.json) |
| Telemetry sufficiency | [Published comparisons and intervals](../telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md) · [Aggregate scores](../telemetry_sufficiency/results/v1/scores.json) | [Information claims](../telemetry_sufficiency/results/v1/plots/information-claims.png) · [Calibration](../telemetry_sufficiency/results/v1/plots/action-calibration.png) · [Historical review](milestones/002-telemetry-sufficiency.md) |
| Likelihood calibration | [Original checks](../particle_filter/results/development/TEACHER_VALIDATION.md) · [Before and after PR #18](../particle_filter/results/issue-15/README.md) · [Remaining flags](../particle_filter/results/issue-15/report/validation.json) | [Known states](../particle_filter/results/issue-15/report/teacher.png) · [Inferred states](../particle_filter/results/issue-15/report/sequential.png) |
| Particle stability | [Complete component changes and seed dispersion](../particle_filter/results/issue-16/bounded/APPENDIX.md) · [Earlier failures](../particle_filter/results/issue-16/README.md) · [First extension](../particle_filter/results/issue-16/extension/README.md) | [Convergence](../particle_filter/results/issue-16/bounded/convergence.png) · [Support loss](../particle_filter/results/issue-16/traces.png) · [B by history](../particle_filter/results/issue-16/bounded/background.png) |
| Forecast-pair stability | [Pooled and condition checks, added MSE and particle sensitivity](../particle_filter/results/issue-16/forecast-budget/APPENDIX.md) · [Numerical narrative](../particle_filter/results/issue-16/SECTION_6.md) | [Forecast convergence](../particle_filter/results/issue-16/forecast-budget/convergence.png) · [Four-cell records](../particle_filter/results/issue-16/forecast-budget/panel/) |
| Runtime and memory | [Particle stages](../particle_filter/results/issue-16/bounded/APPENDIX.md#filter-cost) · [Forecast stages](../particle_filter/results/issue-16/forecast-budget/APPENDIX.md#computational-cost) · [Final comparison](../particle_filter/results/issue-17/README.md#limits-and-cost) | [State receipt](../particle_filter/results/issue-16/bounded/panel/convergence.json) · [Budget receipt](../particle_filter/results/issue-16/forecast-budget/panel/convergence.json) · [Comparison receipt](../particle_filter/results/issue-17/panel/convergence.json) |
| Forecast comparison | [Six methods and action calibration](../particle_filter/results/issue-17/APPENDIX.md) · [Paired intervals](../particle_filter/results/issue-17/README.md) | [All deciles, contrasts and bootstrap audit](../particle_filter/results/issue-17/summary.json) · [Paired counts](../particle_filter/results/issue-17/panel/) |
| Hidden state | [Regime Brier, work RMSE and nominal discrimination](../particle_filter/results/issue-17/APPENDIX.md#hidden-state-estimates) · [True-regime diagnostic](../particle_filter/results/issue-17/README.md#hidden-state-estimates) | [First histories in A, B and C](../particle_filter/results/issue-17/traces.png) |
| Work ablation | [Prespecified and four repeat contrasts](../particle_filter/results/issue-17/README.md#distinguishing-numerical-and-sampling-uncertainty) | [Matched design](adr/0013-baselines-and-protected-evaluation.md) · [Fixed-posterior evidence](../particle_filter/results/issue-16/forecast-budget/summary.json) |
| Limitations | [Interpretation and proposed work](FINAL_RESEARCH_SUMMARY.md#section-7-interpretation-and-limits) · [Publisher phase diagnostic](../particle_filter/results/development/phase_challenge.md) | [Original methods](../particle_filter/METHODS_PLAN.md) · [Unexecuted protected protocol](../particle_filter/EVALUATION_PLAN.md) |

## Verify from retained evidence

Use the [pinned environment](../feasibility_pilot/README.md) and run from the repository root. The checks below rebuild numerical summaries from existing files. They do not fit models, generate histories or simulate forecasts.

```sh
set -e
PYTHON=feasibility_pilot/.venv/bin/python
D=particle_filter/results/issue-16
E=particle_filter/results/issue-17
RUN=$(mktemp -d)
export PYTHONPATH=.
"$PYTHON" -m doctest particle_filter/SCIENTIFIC_SPEC.md
"$PYTHON" "$D/bounded_analysis.py" "$D/bounded/panel" > "$RUN/state.json"
cmp "$RUN/state.json" "$D/bounded/summary.json"
"$PYTHON" "$D/forecast_analysis.py" "$D/forecast-budget/panel" > "$RUN/budget.json"
cmp "$RUN/budget.json" "$D/forecast-budget/summary.json"
"$PYTHON" "$E/evaluate.py" "$E/panel" > "$RUN/comparison.json"
cmp "$RUN/comparison.json" "$E/summary.json"
```

For figure and table verification, use the retained-evidence sections of the [state](../particle_filter/results/issue-16/bounded/REPRODUCE.md), [forecast budget](../particle_filter/results/issue-16/forecast-budget/REPRODUCE.md) and [comparison](../particle_filter/results/issue-17/REPRODUCE.md) guides. Their full simulation recipes are historical instructions outside the closeout scope.

## Evidence boundaries

- The [simulator merge](https://github.com/alistairkung/particle-filter-deployment-gate/commit/aa48b7aabb2113be41eeba787b4c49af601f8c00) identifies the frozen tree. The [storage audit](../evidence_migration/README.md) explains historical file migration and provenance. The pilot report uses paths relative to its output location.
- The telemetry figures and aggregate report belong to the completed earlier study. No protected rows are required for these checks. The particle-filter study used development data only.
- [Teacher interval digests](../particle_filter/results/issue-15/teacher/interval-payload-digests.json) identify decompressed payloads. The raw interval exports are absent from the checkout. Fold summaries support the published aggregate checks. Exact reconstruction of the missing exports would require a new run.
- [Earlier state receipts](../particle_filter/results/issue-16/bounded/REPRODUCE.md) do not independently establish active numerical-library thread counts. Peak memory is per process. Stage costs exclude different setup work and should not be added across studies. The original comparison bootstrap and allocation shared a starting sequence. [Separate-stream verification](../particle_filter/results/issue-17/REPRODUCE.md) preserved both interval interpretations.
