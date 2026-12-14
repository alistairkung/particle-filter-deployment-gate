"""Reproduce the fixed diagnostic panels in PLAN.md without selecting N or K."""

from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from importlib.metadata import version
import json
from pathlib import Path
import platform
import sys
import time

import numpy as np

from particle_filter.forecast import forecast
from particle_filter.validation import convergence, development
from particle_filter.validation.panel_execution import (
    Panel,
    PublicCase,
    ResourceLimit,
    compute_posterior,
    compute_risk,
    initialise_worker,
    peak_rss_mib,
)
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, read, save

RESULTS = Path(__file__).resolve().parents[1]
VALIDATION = "f21303572608f3dd3bb15ed0a7475e6691ef736580d65884185f76e4c34932f7"
WORKERS = 6
SEED = 5701012
COUNTS = (128, 256, 512)
BATCHES = ("coupled-loss", "coupled-repeat")
PAIRS = 64


def _prepare(report):
    validation = convergence.validate_evidence(
        RESULTS / "issue-15/report/validation.json", VALIDATION, diagnostics_only=True
    )
    for key, fingerprint in (
        ("source_digest", development.study_source_digest),
        ("model_digest", development.model_digest),
        ("physical_digest", development.physical_digest),
    ):
        if fingerprint() != validation[key]:
            raise ValueError(f"PR #18 mismatch for {key}")
        report[key] = validation[key]
    report["validation_status"] = validation["status"]
    original = read(RESULTS / "development/convergence/convergence.json")
    training = development.development_inventory()
    roots = [r for r in training if r.panel]
    slots = [
        dict(root=r.key, condition=r.condition, index=r.index, fold=r.fold)
        for r in roots
    ]
    if slots != original["slots"] or SEED != original["seed"]:
        raise ValueError("Changed convergence inventory or seed")
    report["slots"] = slots
    replays = {r.key: development.replay_root(r) for r in training}
    fits = [
        development.fit_fold([r for r in training if r.fold != f], replays)
        for f in range(5)
    ]
    digests = [fit.training_digest for fit in fits]
    if digests != original["training_inventory_digests"] or any(
        fit.likelihood.new_commits is None for fit in fits
    ):
        raise ValueError("Changed training folds or missing correction")
    report["training_inventory_digests"] = digests
    cases = [
        PublicCase(tuple(i.reading for i in replays[r.key]), r.fold) for r in roots
    ]
    return fits, cases


def _filter(panel):
    posteriors = {}
    previous = None
    estimate = 106.2
    for n in COUNTS:
        runs, states, elapsed = convergence._particle_panel(panel, n, estimate=estimate)
        panel.evidence(f"steps-{n}.json", [[asdict(s) for s in p.steps] for p in runs])
        posteriors[n] = runs
        if previous is not None:
            panel.report["particle_change"][str(n)] = convergence.particle_change(
                previous, states
            )
        previous = states
        estimate = 2 * elapsed
    return posteriors


def _initialise(fits, cases):
    initialise_worker(fits, cases, None)
    global _forecast_fits
    _forecast_fits = [fits[case.fold] for case in cases]


def _paired_cells(job):
    slot, posterior, seed, ablated = job
    fit = _forecast_fits[slot]
    result = forecast(
        posterior,
        fit.closure,
        pairs=PAIRS,
        seed=seed,
        work_by_regime=fit.cut_work_ns if ablated else None,
    )
    return result, peak_rss_mib()


def _risk_panel(
    panel, posteriors, name, purpose, estimate, *, fixed=False, ablated=False
):
    # Match convergence._risk_panel's seed pairing but retain each Forecast.
    jobs = [
        (slot, posteriors[4 * slot + (0 if fixed else repeat)], seed, ablated)
        for slot, batch in enumerate(panel.seeds(purpose, 4))
        for repeat, seed in enumerate(batch)
    ]
    draws, elapsed = panel.run(name, _paired_cells, jobs, estimate=estimate)
    panel.evidence(f"cells-{name}.json", [asdict(draw) for draw in draws])
    risks = np.array([(p.hold, p.promote, p.delta) for p in draws]).reshape(3, 12, 4, 3)
    panel.evidence(
        f"{name}.json",
        dict(action_order=["hold", "promote", "increment"], risks=risks.tolist()),
    )
    return risks, elapsed


def _forecast(panel, posteriors, pair_seconds):
    estimate = pair_seconds * 144 * PAIRS / WORKERS
    for label in ("full", "ablated"):
        risks, estimate = _risk_panel(
            panel,
            posteriors[256],
            ablated=label == "ablated",
            fixed=True,
            name=f"fixed-{label}-64",
            purpose="fixed-K-64",
            estimate=estimate,
        )
        panel.report["seed_variation"][label] = convergence.rollout_variation(risks)
    for purpose in BATCHES:
        for n in COUNTS:
            _, estimate = _risk_panel(
                panel,
                posteriors[n],
                name=f"{purpose}-{n}",
                purpose=purpose,
                estimate=estimate,
            )


def _measure(panel, fits, cases):
    panel.evidence(
        "seeds.json",
        {p: panel.seeds(p, 4) for p in ("filter", "fixed-K-64", *BATCHES)},
    )
    coefficients = [asdict(fit.likelihood) for fit in fits]
    panel.evidence(
        "emissions.json",
        json.loads(json.dumps(coefficients, default=lambda x: x.tolist())),
    )
    panel.evidence("readings.json", [[asdict(r) for r in c.history] for c in cases])
    first, _ = panel.run(
        "benchmark-one-prefix", compute_posterior, [(0, 128, SEED, 120)]
    )
    _, pair_s = panel.run(
        "benchmark-one-pair", compute_risk, [(0, first[0], 1, SEED, False)]
    )
    posteriors = _filter(panel)
    _forecast(panel, posteriors, pair_s)


def run(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    report = dict(
        status="running",
        development_only=True,
        diagnostics_only=True,
        validation_sha256=VALIDATION,
        driver_sha256=file_hash(__file__),
        seed=SEED,
        pairs=PAIRS,
        particle_counts=COUNTS,
        workers=WORKERS,
        host=platform.platform(),
        python=platform.python_version(),
        packages={p: version(p) for p in ("numpy", "scipy", "simpy", "pyarrow")},
        stages={},
        particle_change={},
        seed_variation={},
        evidence_digests={},
    )
    try:
        fits, cases = _prepare(report)
        report["setup_s"] = time.monotonic() - start
        with ProcessPoolExecutor(
            WORKERS, initializer=_initialise, initargs=(fits, cases)
        ) as pool:
            panel = Panel(pool, report, output, start + 3600, SEED)
            _measure(panel, fits, cases)
        report["status"] = "diagnostics-only"
    except ResourceLimit as error:
        report.update(status="incomplete", reason=str(error))
        raise
    except BaseException as error:
        report.update(status="failed", reason=str(error))
        raise
    finally:
        report.update(
            elapsed_s=time.monotonic() - start, parent_peak_mib=peak_rss_mib()
        )
        save(output / "convergence.json", report)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
