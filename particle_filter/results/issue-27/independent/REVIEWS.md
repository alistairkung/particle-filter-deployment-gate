# Post-execution verification · 19 December 2026

**Scientific review passed. Engineering review passed. No unresolved material findings.** Two specialist agents independently inspected the completed archive and reviewed the resulting analysis and reporting. These were internal reproducibility checks. Both used the original sealed evidence. Neither ran additional experiments or participated in fitting, execution or development of the analysis code.

## Custody and release

The owner explicitly authorised freeze commit `a7b09f2c1bba06afc1f43e32e509f3ca3ff808a5` and freeze-file SHA-256 `898eb0f979a9d29886d598172c2059b3ada62527d4bd73c590eb017c796759db`. The command given at the approval checkpoint ran once with those exact inputs. Only operational progress was inspected during execution. The full coordinator completed with exit status zero. Both stage seals and 600 payload bindings were checked before the comparative summary was opened. The [raw archive](../evaluation/) was committed at `bc9c057` before reporting. No analyses, driver changes or revised fits were introduced into the running pipeline.

## Scientific review

The reviewer independently reconstructed the 300 joined rows, 2,400 deadline windows, 1,200 forecast count tables, all eight predictor scores across four populations, 2,560 calibration cells, both main contrast distributions and the independent audit intervals. Maximum discrepancy for reported numerical comparisons was below 4.45 × 10⁻¹⁶. Both pooled variances were positive. The reviewer confirmed that neither comparison established superiority and the positive development ablation finding did not replicate.

The reviewer also identified temporary loss of true-regime mass in C003 and C062. Both recovered before the decision. The report retains these cases and the small number of distinct ancestors in C. No total-weight failure or cut-level loss of true-regime support occurred. Tiny posterior rounding departures were within tolerance. No evidence was removed, rounded for scoring or replaced. On a second pass the reviewer checked the figures' inputs, 2,400 history-method rows, 256 action means, 32 independent score rows, development comparisons, interpretation and proposed academic changes.

## Engineering review

The reviewer checked all 610 files against their Git tree, freeze and source identities, model parameters, predictor boundaries, stream derivations, stage ordering, timestamps, checkpoint bindings and timings. The reviewer independently confirmed 600 distinct master draws and 7,449,600 distinct hypothetical tape keys, disjoint from the 893,952 rehearsal keys. The prediction streams intentionally couple variants. Both bootstrap purposes were separate from the allocator and from each other. Independent prefixes and futures were distinct from the development archive. All 3,600 readings, 10,800 filter updates, paired labels, reconstructed probabilities, hidden estimates, confusion matrices, bootstrap draws and reported action calibration reconciled. No leakage, horizon mismatch, unexpected variant difference or fallback was found.

The reviewer approved the final verification and reporting code, 5,260 CSV data rows, Markdown tables and trace SVG. A negative test with simulated tape generation disabled demonstrated the need to guard direct calls to the separate post-run replay helper. The guard now rejects any key outside the original 300 before constructing a tape. This change was confined to the verifier. No out-of-inventory history was simulated. The original driver and evidence were unchanged.

## Independent reconstruction and repository checks

[recheck.py](recheck.py) independently replays the original evaluator pairs through the frozen simulator. It recalculates admissions, cut-time work and the breach rule, reconstructs probabilities from paired counts and independently evaluates stored baseline coefficients using the frozen public features. It computes losses, calibration and state metrics without the production scorer. Bootstrap multiplicities reproduce the main draws and separate audit intervals. [verification.json](verification.json) retains the joined hash, bootstrap fingerprints and numerical diagnostics. No extra PF forecasts or new histories were generated.

The combined test run passed 284 tests and 10 subtests. The feasibility pilot passed a further 70 tests. The scientific specification doctest passed. Ruff lint and formatting passed on 110 files in the simulator, particle filter, development study and independent pipeline. Repository-wide scans still have three unused imports and 13 formatting differences in unchanged pilot and telemetry files. Git whitespace checks passed. Fresh exports of tables, figures and the four-page PDF matched byte for byte. All pages were rendered and visually checked. Inventories of 2,187 report and presentation files, excluding Finder metadata, matched the original checksums.
