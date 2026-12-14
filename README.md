# AIMS5701 · Particle-filter deployment gate research

**Final result · Inconclusive.** Can a particle filter use outbox readings to forecast the extra write-breach risk of moving Java traffic from 25% to 60% more accurately than temporal history? On 36 held-out development histories, the paired difference in signed incremental-risk MSE was −.002901 (temporal minus filter), with a 95% interval of [−.017461, +.011308]. Neither superiority nor equivalence was established.

**[Final research summary for Sections 6 and 7](docs/FINAL_RESEARCH_SUMMARY.md)** · **[Report tables, figures and verification guide](docs/REPORT_EVIDENCE.md)**

The bounded investigation is complete. The tested numerical budgets passed for development. Observation-likelihood discrepancies remain. Method lock was withheld and the protected particle-filter evaluation was not conducted. No production deployment decision follows from this synthetic study.

## Research path

| Milestone | Finding and evidence |
|---|---|
| 1 · Feasibility | **GO.** The routing intervention can change write-latency breach risk. [Pilot report](feasibility_pilot/FEASIBILITY_REPORT.md) · [Protocol](feasibility_pilot/SPEC.md) · [Reproduction](feasibility_pilot/README.md) · [Independent audit](feasibility_pilot/results/frozen/summary/independent-audit.json) |
| 2 · Telemetry sufficiency | **READY** under the tested conditions. [Milestone closeout](docs/milestones/002-telemetry-sufficiency.md) · [Scientific specification](telemetry_sufficiency/SCIENTIFIC_SPEC.md) · [Experimental Readiness Report](telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md) · [Run guide](telemetry_sufficiency/README.md) · [Independent verification](telemetry_sufficiency/results/v1/verification-review.json) |
| 3 · Particle filtering | **Development complete.** The corrected observation model used 1,024 particles, 256 matched forecast pairs and a 120-second regime half-life. [Implementation walkthrough](particle_filter/README.md) · [Calibration](particle_filter/results/issue-15/README.md) · [Numerical stability](particle_filter/results/issue-16/SECTION_6.md) · [Final development comparison](particle_filter/results/issue-17/README.md) |

The earlier telemetry study used its own protected evaluation. Its published findings are historical evidence. That holdout was not reused for the particle-filter investigation.

## Shared simulator

The root-level `simulator/` package owns the FIFO plant, named stochastic inputs, matched replay and five-second outbox readings. All three studies use the same physical rules. The studies own their scientific settings, endpoints, fits and Parquet evidence. [Simulator v1 API and worked example](simulator/README.md) · [Release-candidate verification](docs/simulator-v1-promotion.md)

## Verify the final findings

[Rebuild the summaries from saved evidence](docs/REPORT_EVIDENCE.md#verify-from-retained-evidence) without training or simulation. The [research limitations and future work](docs/FINAL_RESEARCH_SUMMARY.md#section-7-interpretation-and-limits) distinguish completed findings from unperformed objectives. The [scientific specification](particle_filter/SCIENTIFIC_SPEC.md), [methods](particle_filter/METHODS_PLAN.md), [evaluation plan](particle_filter/EVALUATION_PLAN.md) and [independent design review](particle_filter/SPEC_REVIEW.md) preserve the original commitments.

## Historical reproduction records

The [storage verification summary](evidence_migration/README.md) links the file inventories, typed schemas and independent equivalence receipts. The [pilot](feasibility_pilot/README.md) and [telemetry](telemetry_sufficiency/README.md) guides preserve the original procedures. Some historical manifests contain machine-specific paths. Historical source and evidence commits remain in Git. The final development checks above require no protected data.
