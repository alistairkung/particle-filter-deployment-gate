# Independent reviews · Final D2 extension

Two specialist agents separately checked the development evidence on 19 December 2026. Both supported the amended selection decision. The reviews were internal and used retained data. Neither reviewer ran extra simulations or accessed protected histories. The [earlier reviews and failure](../REVIEWS.md) remain part of the record.

## Scientific review · Pass

The reviewer checked the timing and scope of [the amendment](PLAN.md), the original .03519 failure, and each successive screen. Independent reconstruction covered the paired state differences, seed dispersions, history contributions, equal-count controls, sequential errors and flags, Monte Carlo checks and both forecast sensitivity batches. The new B probability RMS was .0225732 and the largest work RMS was 1.804 ms. The full Promote forecast check at .0299868124 passed narrowly. Neither dispersed individual histories nor condition-specific forecast variation was hidden by a change in criteria.

The reviewer recomputed all action losses, calibration bins and five paired intervals from the development records and four-cell counts. The primary estimate of +.00081422 was inconclusive. The fixed-forecast ablation interval favoured inferred work, with a sign reversal in one auxiliary batch. D2 met the selection rule independently of forecast rankings. The review supports the development choice with the residual calibration and limited-panel caveats.

## Engineering and standards review · Pass

The reviewer checked the original source, simulator, five training complements, archived coefficients and history order. The two-count review reconstructed 3,456 filter updates and 144 paired draws. It also verified the 432 sequential observations for each model and their complete fold diagnostics. The reviewer recommended verifying cached steps, counts, final readings and cut moments before forecasting. The implemented continuation performs those checks, including exact reproduction of the 2,048 traces and validation of both preceding decisions.

The final review re-derived 720 numerical draws and 1,200 development allocations, checked named streams and independently reconstructed 387,072 forecast pairs with zero fallbacks. Eight predictors, four populations including pooled scores, all calibration cells and all five bootstrap intervals agreed. The D0 timing receipts matched the paused development branch. There was no evidence of leakage or scope drift. The reviewer also ran the scientific specification doctest, selected tests, Ruff and whitespace checks. Temporary weighted populations are reproducible from the documented development replay. They are excluded from Git.

## Implementation verification

The main test run passed 250 tests and 10 subtests. A further 70 pilot tests passed. The scientific specification doctest and Ruff lint and formatting checks for the study, particle filter and simulator passed. Repository-wide scans still show three unused imports and 13 formatting differences in unchanged pilot and telemetry files. Tests include archived input mismatch, paired tolerances, cache and slot alignment, stopping rules, missing counts, fallbacks, degenerate intervals, outcome joins and figure reconstruction. The [verification recipe](REPRODUCE.md) regenerates the audit receipts, figures, joined predictions and scored summaries.

Both reviews passed without unresolved material findings. There were no exclusions, fit changes, new evaluation histories or outcome-dependent choices. A complete D2 rehearsal and a new approved lock are still required before independent data access.
