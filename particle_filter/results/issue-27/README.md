# Independent prediction of incremental breach risk

**Completed on 19 December 2026.** The separately authorised evaluation covered all 300 independent histories. Superiority over temporal regression remained inconclusive. [Final findings](independent/README.md) · [Tables](independent/tables/results.md) · [Verification without replay](../../../docs/RESEARCH_VERIFICATION.md) · [Research summary](../../../docs/FINAL_RESEARCH_SUMMARY.md)

## Historical preparation record

The text below records the position at the [approved freeze](https://github.com/alistairkung/particle-filter-deployment-gate/tree/a7b09f2c1bba06afc1f43e32e509f3ca3ff808a5). Its approval and execution instructions applied before the completed run.

**Preparation only · Separate execution approval required.** No independent particle-filter history, evaluation outcome or seed inventory has been generated or accessed. No independent predictive verdict exists. The study asks whether the full D2 procedure improves signed incremental breach-risk prediction over temporal logistic regression given the same permitted outbox observations.

| Decision or evidence | Where to check |
|---|---|
| Why calibration remains unresolved and why independent measurement is appropriate | [Prospective amendment](PROTOCOL_AMENDMENT.md) |
| Final methods, full-development fitting, sparse categories, random streams and statistical validity | [Method lock](METHOD_LOCK.md) · [Fitted models](models.json) |
| Source, dependencies, model identities and closed-form inventory | [Freeze manifest](freeze.json) |
| Cost and verification | [Runtime](RUNTIME.md) · [Rehearsal](rehearsal/) · [Recovery](recovery.json) · [Reviews](REVIEWS.md) |
| Development reproduction and post-approval operating procedure | [Reproduce](REPRODUCE.md) |
| Original development findings and historical limitations | [Research closeout](../../../docs/FINAL_RESEARCH_SUMMARY.md) · [Report evidence](../../../docs/REPORT_EVIDENCE.md) |

## Which evidence answers which question?

[Issue 15](../issue-15/README.md) and PR 18 corrected slow-publisher pending counts. [Issue 16](../issue-16/README.md) and PRs 19–20 established the D0 numerical budgets. [Issue 17](../issue-17/README.md) and PR 21 reported the original inconclusive comparison. PR 22 closed [issue 12](https://github.com/alistairkung/particle-filter-deployment-gate/issues/12) with method lock withheld. The owner suspended the D0-only proposal in issue 24 before release. This branch reuses its custody and scoring code. Its D0 timing evidence stays on the original branch.

[Issue 25](../issue-25/README.md) retained the first D2 numerical failure. Its [final authorised extension](../issue-25/extension/README.md) selected D2 on likelihood, state and numerical checks. The owner adopted that selection and merged [PR 26](https://github.com/alistairkung/particle-filter-deployment-gate/pull/26). The new procedure uses 2,048 particles and 256 forecast pairs per variant. The 120 s half-life is primary. No forecast ranking selected the model.

| Out-of-fold development only | D0 at 1,024 | D2 at 2,048 |
|---|---:|---:|
| Histories on the same diagnostic panel | 36 | 36 |
| Temporal MSE | .19106 | .19106 |
| Full PF MSE | .19396 | .19024 |
| Temporal minus full | −.002901 | +.000814 |
| Historical paired 95% interval | [−.017461, +.011308] | [−.011899, +.014393] |

Both intervals include zero. These are the published intervals of separate development analyses, with the [earlier bootstrap overlap and audit](../issue-17/REPRODUCE.md) retained. Neither resolves superiority. Both studies reused the same histories. D2's development result also reflects the larger particle population.

The [rehearsal](rehearsal/manifest.json) uses those 36 histories **in sample** because final fitting includes all 1,200 development histories. Its forecasts and machine summaries test the pipeline only. Keep them out of scientific comparisons. The pending evaluation will use exactly 300 new histories. Compare it separately with the out-of-fold results above, never pooling populations.

## Execution boundary

[Issue 27](https://github.com/alistairkung/particle-filter-deployment-gate/issues/27) requires separate owner approval of the freeze. The immutable execution source and model are at `3c14527f36879943cd12c6e7d0ddd0b5c414483c`. Use the preparation branch with the committed review and manifest present. The main branch and the executable source revision alone do not contain the release record. The guarded command is supplied to the owner separately. Until approval keep the reserved output directory absent. The submission materials and historical findings remain unchanged.
