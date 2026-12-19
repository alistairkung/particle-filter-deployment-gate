# Reproduce the independent findings

The owner explicitly authorised the [committed freeze](../freeze.json) on 19 December 2026. That single evaluation has finished. The earlier preparation documents describe the state before approval. They remain unchanged. The checks below never call the evaluation driver, generate fresh histories, rerun PF forecasts or refit models.

| Record | Identity |
|---|---|
| Executable and fitted-model commit | `3c14527f36879943cd12c6e7d0ddd0b5c414483c` |
| Approved freeze commit | `a7b09f2c1bba06afc1f43e32e509f3ca3ff808a5` |
| Approved freeze file SHA-256 | `898eb0f979a9d29886d598172c2059b3ada62527d4bd73c590eb017c796759db` |
| Fitted payload SHA-256 | `073dea99c912c1cf8e59e90049d6adf915fdd0a8e5770e2427cf04493a4f8b5a` |
| Original 610-file archive commit | `bc9c057bdfd879fb31357cb5e3443f0df6505de8` |
| Evaluation directory tree | `8666d5f29f3f756cb3e2cb2d93fe28cfc67979e6` |
| Joined scientific rows SHA-256 | `29306052011e363c818c7655f2b6063240459906c3778ded49861881a0d9ee56` |

## Check the archive

Use a full checkout containing the above commits and the [specified environment](../REPRODUCE.md#environment-and-repository-checks). Start at the repository root with the pinned study environment, including CPython 3.14.0 and the numerical and storage locks. Use a fresh scratch directory. No network access is needed for the checks.

```sh
set -e
export PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P="$PWD/feasibility_pilot/.venv/bin/python"
D=particle_filter/results/issue-27
R="$D/independent"
OUT="$(mktemp -d)"
export MPLCONFIGDIR="$OUT/mpl" XDG_CACHE_HOME="$OUT/cache"
git diff --exit-code bc9c057 -- "$D/evaluation"
"$P" "$R/recheck.py" > "$OUT/archive.json"
"$P" -m pytest -q "$R"
```

This verifies the archive membership against its Git commit, source bytes, approved model and manifest, 300 slots, 600 checkpoint envelopes and both seals. It re-derives every predictor allocation, hypothetical tape key and paired loss. It evaluates the stored regression coefficients with the original feature functions, reconstructs all PF probabilities from the four-cell counts and checks state estimates against the trajectories. It uses saved deadline counts to reclassify breaches. It checks the joined digest, calibration cells, hidden-state scores and all 10,000 main paired draws. A distinct implementation converts bootstrap indices to multiplicities and checks both interval streams. Numerical tolerance is 1e−12. Archive-only mode records `matched_outcome_replay=false`.

## Verify outcome primitives and regenerate figures

The following optional verification replays the **same** 300 sealed evaluator pairs from the original namespace in reverse action order. It reconstructs the 3,600 observations, cut states, routed admissions, 2,400 deadline windows and all labels from the public simulator. It verifies the 250 ms deadlines directly from writes. No new root keys, alternative assignments or extra forecast batches are used. The published [receipt](verification.json) comes from this check.

```sh
"$P" "$R/recheck.py" --replay > "$OUT/replay.json"
cmp "$OUT/replay.json" "$R/verification.json"
"$P" "$R/exhibits.py" "$OUT/exhibits"
diff -qr "$R/tables" "$OUT/exhibits/tables"
diff -qr "$R/figures" "$OUT/exhibits/figures"
```

[exhibits.py](exhibits.py) reads the fixed summary and independently checked rows. It exports all 2,400 method-history combinations, 32 independent score rows, 256 action means, 2,560 decile cells, the contrasts and the original out-of-fold comparison. For calibration, empty bins have empty numeric fields. `history` is temporal, `current` is snapshot and `age` uses only the oldest pending age. Times in the long file are seconds. Summary tables use milliseconds for work. The trajectory SVG is extracted directly from the frozen report. The other four plots have both SVG and 300 dpi PNG versions.

## Optional briefing PDF

The four-page companion uses only the retained exhibits and text. Keep ReportLab in a separate publishing environment. The original renderer used ReportLab 4.4.9, Python 3.12, and the DejaVu fonts distributed with the pinned Matplotlib. Set DOC_PYTHON to that renderer. The fixed timestamp records the end of the run to the nearest second. Rendering and comparing byte for byte depend on matching software, compression and fonts.

```sh
FONTS=$("$P" -c 'import matplotlib; print(matplotlib.get_data_path())')/fonts/ttf
SOURCE_DATE_EPOCH=1797689567 "$DOC_PYTHON" "$R/brief.py" "$FONTS" "$OUT/brief.pdf"
cmp "$OUT/brief.pdf" "$R/D2-independent-results.pdf"
```

## Evidence map

* [Approved protocol](../PROTOCOL_AMENDMENT.md), [method lock](../METHOD_LOCK.md) and [pre-execution reviews](../REVIEWS.md).
* [Original run manifest](../evaluation/manifest.json), [stream receipt](../evaluation/streams.json), [prediction records](../evaluation/predictions/), [outcome records](../evaluation/outcomes/) and [joined receipt](../evaluation/verified.json).
* [All numerical summaries](../evaluation/summary.json), [original bootstrap draws](../evaluation/bootstrap.json), [separate audit](../evaluation/bootstrap-audit.json), [rendered report payload](../evaluation/report.json) and [timing receipt](../evaluation/attempts/).
* [Final review](REVIEWS.md), [independent reconstruction](recheck.py) and [technical interpretation](APPENDIX.md).
