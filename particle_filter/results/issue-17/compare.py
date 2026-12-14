"""Freeze development forecasts before the separate evaluator joins outcomes."""

from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from importlib.metadata import version
import os
from pathlib import Path
import platform
import sys
import time

from particle_filter.validation.development import (
    development_inventory,
    development_seeds,
)
from particle_filter.validation.panel_execution import (
    Panel,
    compute_posterior,
    peak_rss_mib,
)
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, save

# Reuse the hash-bound #16 drivers without moving them out of their evidence bundles.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "issue-16"))
import forecast_analysis
import forecast_budget as budget

STUDY = Path(budget.__file__).resolve().parent
BUDGET = STUDY / "forecast-budget/panel"
BUDGET_SHA = "5a5470549061423f015692ab1d86852c0608d03c6ee31abaa70bf88a2c882c52"
SEED = 570112
N = 1024
K = 256


def check_budget():
    if file_hash(BUDGET / "convergence.json") != BUDGET_SHA:
        raise ValueError("Changed #16 forecast receipt")
    if forecast_analysis.assess(BUDGET)["candidate_k"] != K:
        raise ValueError("Unexpected forecast budget")


def seeds():
    roots = development_inventory()
    all_seeds = development_seeds(roots, SEED)
    return [all_seeds[r.key] for r in roots if r.panel]


def _predict(panel):
    draws = seeds()
    panel.evidence("seeds.json", draws)
    jobs = [(slot, N, seed, 120) for slot, seed in enumerate(draws)]
    posteriors, _ = panel.run("filter", compute_posterior, jobs)
    panel.evidence("steps.json", [[asdict(s) for s in p.steps] for p in posteriors])
    for label, variant in budget.VARIANTS.items():
        ablated = budget.load_variant(variant).replace_cut_work
        jobs = [
            (slot, posteriors[slot], seed, K, ablated)
            for slot, seed in enumerate(draws)
        ]
        predictions, _ = panel.run(label, budget._draw, jobs)
        panel.evidence(f"{label}.json", [asdict(p) for p in predictions])


def predict(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    check_budget()
    report = dict(
        status="running",
        development_only=True,
        diagnostics_only=True,
        driver_sha256=file_hash(__file__),
        budget_sha256=BUDGET_SHA,
        validation_sha256=budget.run.VALIDATION,
        seed=budget.run.SEED,
        comparison_seed=SEED,
        particles=N,
        pairs=K,
        workers=budget.run.WORKERS,
        host=platform.platform(),
        python=platform.python_version(),
        packages={p: version(p) for p in ("numpy", "scipy", "simpy", "pyarrow")},
        threads={k: os.getenv(k) for k in budget.THREADS},
        stages={},
        evidence_digests={},
    )
    fits, cases = budget._prepare(report)
    report["setup_s"] = time.monotonic() - start
    with ProcessPoolExecutor(
        report["workers"], initializer=budget.run._initialise, initargs=(fits, cases)
    ) as pool:
        panel = Panel(pool, report, output, start + 3600, SEED)
        _predict(panel)
    report.update(
        status="diagnostics-only",
        elapsed_s=time.monotonic() - start,
        parent_peak_mib=peak_rss_mib(),
    )
    save(output / "convergence.json", report)


if __name__ == "__main__":
    predict(Path(sys.argv[1]))
