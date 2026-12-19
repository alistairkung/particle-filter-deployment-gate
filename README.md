# AIMS5701 · Predicting deployment risk from outbox telemetry

**Research complete · 300 independent histories · Superiority inconclusive**

During a Ruby-to-Java migration, can a particle filter predict the change in write-latency breach risk from raising Java traffic from 25% to 60% more accurately than temporal logistic regression? Both methods had access to the same transactional outbox readings. The filter used them to infer shared database contention.

On 100 unseen simulated histories per operating condition, incremental-risk mean squared error was **0.212253 for temporal regression** and **0.212557 for the full D2 filter**. The paired difference, temporal minus D2, was **−0.000304** with a 95% interval of **[−0.005406, +0.005030]**. The study established neither superiority nor equivalence. History-specific unfinished work had no established forecasting benefit. Production readiness remains unestablished.

[Final scientific summary](docs/FINAL_RESEARCH_SUMMARY.md) · [Report evidence by section](docs/REPORT_EVIDENCE.md) · [Archive verification](docs/RESEARCH_VERIFICATION.md)

## Independent results

[Four-page brief](particle_filter/results/issue-27/independent/D2-independent-results.pdf) · [Full analysis](particle_filter/results/issue-27/independent/README.md) · [All eight predictors by condition](particle_filter/results/issue-27/independent/tables/results.md) · [Figures](particle_filter/results/issue-27/independent/figures/) · [Reviews](particle_filter/results/issue-27/independent/REVIEWS.md)

![Paired differences in incremental-risk loss for temporal regression and sampled work relative to full D2. Both independent intervals include zero.](particle_filter/results/issue-27/independent/figures/intervals.png)

The final model used separate regime-specific publication-delay regressions, 2,048 particles, 256 matched forecast pairs and a 120-second pre-decision half-life. An [amended protocol](particle_filter/results/issue-27/PROTOCOL_AMENDMENT.md) accepted residual calibration discrepancies for independent predictive assessment. The [frozen method](particle_filter/results/issue-27/METHOD_LOCK.md) and [sealed evaluation](particle_filter/results/issue-27/evaluation/) are preserved. Experimentation has concluded.

## Research path

| Stage | Evidence and scope |
|---|---|
| Simulator and feasibility | [FIFO simulator v1](simulator/README.md) · [Verification](docs/simulator-v1-promotion.md) · [Paired pilot](feasibility_pilot/FEASIBILITY_REPORT.md). Routing can affect breach risk. Publisher delay can also create backlog while writes remain healthy. |
| Telemetry sufficiency | [Milestone](docs/milestones/002-telemetry-sufficiency.md) · [Earlier holdout](telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md). History contained predictive information. This population was never reused for independent filter scoring. |
| Original development | [Implementation walkthrough](particle_filter/README.md) · [Pending-count correction](particle_filter/results/issue-15/README.md) · [D0 budgets](particle_filter/results/issue-16/SECTION_6.md) · [36-history comparison](particle_filter/results/issue-17/README.md). These records describe the original stop on 14 December. |
| Final development | [D0, D1 and D2](particle_filter/results/issue-25/README.md) · [Authorised doubling and D2 selection](particle_filter/results/issue-25/extension/README.md). The first D2 convergence failure remains part of the record. |
| Independent evaluation | [Design and results](particle_filter/results/issue-27/README.md) · [Execution costs and limitations](particle_filter/results/issue-27/independent/APPENDIX.md). Final fits used 1,200 development histories. The unseen 300 alone supply the independent verdict. |

## Reading the archive

Start with the [verification guide](docs/RESEARCH_VERIFICATION.md) to check saved evidence without fitting, replaying histories or running forecasts. The [glossary](GLOSSARY.md), [decisions](docs/adr/), [scientific specification](particle_filter/SCIENTIFIC_SPEC.md), [methods](particle_filter/METHODS_PLAN.md), [evaluation plan](particle_filter/EVALUATION_PLAN.md) and [storage history](evidence_migration/README.md) document the design.

The original [development closeout](https://github.com/alistairkung/particle-filter-deployment-gate/blob/74f91bd7820a4bc3147d26da6df0a81dd6c04756/docs/FINAL_RESEARCH_SUMMARY.md) and [evidence index](https://github.com/alistairkung/particle-filter-deployment-gate/blob/74f91bd7820a4bc3147d26da6df0a81dd6c04756/docs/REPORT_EVIDENCE.md) remain available at their original revision. The particle-filter package README is part of that frozen development tree. Its statements about withheld method lock and blocked evaluation belong to that earlier stage.
