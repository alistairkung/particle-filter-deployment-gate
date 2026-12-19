"""Conditional forecast budget study with fixed weighted posteriors."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from importlib import import_module
from pathlib import Path
from time import monotonic

import numpy as np

from particle_filter.forecast import forecast
from particle_filter.validation.budgets import rollout_variation
from particle_filter.validation.panel_execution import (
    Panel,
    compute_posterior,
    initialise_worker,
    peak_rss_mib,
)
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import canonical, file_hash, read, save

from ..numerics import seeds
from .doubling import cache, environment
from .inputs import EXTENSION, STUDY, restore
from .sequential import eligible, verify

VARIANTS = ("full", "ablated")
PAIRS = (256, 512)
SEQUENTIAL = EXTENSION / "sequential"


def allowed():
    roots = eligible()
    _, passed = verify(SEQUENTIAL)
    if not passed:
        raise ValueError("Sequential comparison failed")
    return roots


def forecast_seeds():
    panel = Panel(None, {}, None, 0, 5701012)
    return {
        key: seeds(panel, key)
        for key in (
            "filter",
            "fixed-K-256",
            "fixed-K-512",
            "coupled-loss",
            "coupled-repeat",
        )
    }


def selected(fixed):
    if set(fixed) != {"256", "512"} or any(
        set(v) != set(VARIANTS) for v in fixed.values()
    ):
        raise ValueError("Require all four fixed-posterior checks")
    return (
        256
        if all(v["passes"] for batch in fixed.values() for v in batch.values())
        else None
    )


def validate_cut(cut, expected, n, reading):
    if (
        cut.cutoff != 0
        or cut.cut_reading != reading
        or any(len(x) != n for x in (cut.regimes, cut.weights, cut.boundaries))
        or canonical([asdict(s) for s in cut.steps]) != canonical(expected)
    ):
        raise ValueError("Weighted cut differs from archived trace or reading")
    weights = np.asarray(cut.weights)
    labels = np.asarray(cut.regimes)
    mass = [weights[labels == z].sum() for z in "ABC"]
    work = weights @ np.array([b.work_ns / 1e9 for b in cut.boundaries])
    if (
        not np.all(weights >= 0)
        or not np.isclose(weights.sum(), 1, rtol=0, atol=1e-12)
        or not np.allclose(mass, cut.regime_probabilities, rtol=0, atol=1e-12)
        or not np.isclose(work, cut.mean_work_s, rtol=0, atol=1e-12)
    ):
        raise ValueError("Weighted cut does not reconstruct its state")


def _initialise(fits, cases):
    global _slot_fits
    initialise_worker(fits, cases, None)
    _slot_fits = [fits[c.fold] for c in cases]


def workers(fits, cases):
    return ProcessPoolExecutor(6, initializer=_initialise, initargs=(fits, cases))


def draw(job):
    slot, cut, k, seed, ablated = job
    fit = _slot_fits[slot]
    result = forecast(
        cut,
        fit.closure,
        pairs=k,
        seed=seed,
        work_by_regime=fit.cut_work_ns if ablated else None,
    )
    return asdict(result), peak_rss_mib()


def replay(panel, cases, repeats, name):
    draws = seeds(panel, "filter")
    expected = read(STUDY / "state/steps-2048.json")
    indices = [(i, r) for i in range(36) for r in repeats]
    jobs = [(i, 2048, draws[i][r], 120) for i, r in indices]
    cuts, _ = panel.run(name, compute_posterior, jobs)
    for cut, (i, r) in zip(cuts, indices, strict=True):
        validate_cut(cut, expected[4 * i + r], 2048, cases[i].history[-1])
    return cuts


def batch(panel, label, cuts, purpose, k, *, fixed=False, ablated=False):
    jobs = [
        (i, cuts[i if fixed else 4 * i + r], k, seed, ablated)
        for i, group in enumerate(seeds(panel, purpose))
        for r, seed in enumerate(group)
    ]
    cells, elapsed = panel.run(label, draw, jobs)
    panel.evidence(f"cells-{label}.json", cells)
    print(label, "pairs", len(cells) * k, "seconds", round(elapsed, 2), flush=True)
    return risks(panel.output, label, k)


def risks(folder, label, k):
    original = import_module("particle_filter.results.issue-16.analyse")
    return original.risks_from_cells(folder, label, k)


def start(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    report = dict(
        **environment(),
        sequential=file_hash(SEQUENTIAL / "summary.json"),
        n=2048,
        half_life_s=120,
        stages={},
        evidence_digests={},
    )
    fits, cases = restore(allowed())
    return report, fits, cases


def run(output, scratch):
    begin = monotonic()
    report, fits, cases = start(output)
    report.update(driver=file_hash(__file__), setup_s=monotonic() - begin)
    fixed = {}
    with workers(fits, cases) as pool:
        panel = Panel(pool, report, output, float("inf"), 5701012)
        panel.evidence("seeds.json", forecast_seeds())
        cuts = replay(panel, cases, [0], "repeat-0")
        report["cache"] = cache(scratch / "fixed.gz", cuts)
        print("36 weighted populations match the archived traces.", flush=True)
        for k in PAIRS:
            fixed[str(k)] = {}
            for method in VARIANTS:
                values = batch(
                    panel,
                    f"fixed-{method}-{k}",
                    cuts,
                    f"fixed-K-{k}",
                    k,
                    fixed=True,
                    ablated=method == "ablated",
                )
                fixed[str(k)][method] = rollout_variation(values)
    report.update(
        fixed=fixed,
        candidate=selected(fixed),
        elapsed_s=monotonic() - begin,
        parent_peak_mib=peak_rss_mib(),
    )
    save(output / "convergence.json", report)
    print("Candidate K", report["candidate"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("scratch", type=Path)
    args = parser.parse_args()
    run(args.output, args.scratch)
