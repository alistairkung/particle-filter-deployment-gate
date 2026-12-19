"""Couple forecasts across counts, then predict on the separate #17 streams."""

import argparse
from pathlib import Path
from time import monotonic

from particle_filter.validation.panel_execution import Panel, peak_rss_mib
from telemetry_sufficiency.custody import file_hash, read, save

from ..panel import panel_inputs
from . import budget
from .doubling import recover
from .forecast_audit import audit
from .inputs import EXTENSION, STUDY

BATCHES = ("coupled-loss", "coupled-repeat")
BUDGET = EXTENSION / "budget"


def candidate():
    checked = audit(BUDGET)
    if checked != read(EXTENSION / "budget-audit.json") or checked["candidate"] != 256:
        raise ValueError("No passing forecast budget")
    return checked["candidate"]


def assemble(first, other):
    if len(first) != 36 or len(other) != 108:
        raise ValueError("Require all four filter repeats")
    return [
        cut for i, cut0 in enumerate(first) for cut in (cut0, *other[3 * i : 3 * i + 3])
    ]


def _restore(scratch, cases):
    small = read(BUDGET / "convergence.json")
    large = read(EXTENSION / "state/convergence.json")
    primary = read(budget.SEQUENTIAL / "summary.json")
    cuts = recover(scratch / "comparison.gz", primary["cache"])
    first = recover(scratch / "fixed.gz", small["cache"])
    doubled = recover(scratch / "4096.gz", large["cache"])
    traces = read(STUDY / "state/steps-2048.json")
    larger_traces = read(EXTENSION / "state/steps-4096.json")
    if len(doubled) != 144:
        raise ValueError("Incomplete 4096 cache")
    for i, (case, cut, fixed) in enumerate(zip(cases, cuts, first, strict=True)):
        reading = case.history[-1]
        expected = read(budget.SEQUENTIAL / f"D2-{i:02}.json")["steps"]
        budget.validate_cut(cut, expected, 2048, reading)
        budget.validate_cut(fixed, traces[4 * i], 2048, reading)
        for j in range(4 * i, 4 * i + 4):
            budget.validate_cut(doubled[j], larger_traces[j], 4096, reading)
    return cuts, first, doubled


def _sensitivity(panel, cases, first, doubled, k):
    other = budget.replay(panel, cases, (1, 2, 3), "repeat-1-3")
    small = assemble(first, other)
    print("All 144 paired populations verified.", flush=True)
    for name in BATCHES:
        for n, posteriors in ((2048, small), (4096, doubled)):
            budget.batch(panel, f"{name}-{n}", posteriors, name, k)


def _predict(panel, cuts, k):
    _, draws, _ = panel_inputs()
    panel.evidence("comparison-seeds.json", draws)
    for method in budget.VARIANTS:
        jobs = [
            (i, cut, k, draws[i], method == "ablated") for i, cut in enumerate(cuts)
        ]
        cells, elapsed = panel.run(method, budget.draw, jobs)
        panel.evidence(f"{method}.json", cells)
        print(
            method, len(cells) * k, "pairs in", round(elapsed, 2), "seconds", flush=True
        )


def run(output, scratch):
    begin = monotonic()
    k = candidate()
    report, fits, cases = budget.start(output)
    cuts, first, doubled = _restore(scratch, cases)
    report.update(
        driver=file_hash(__file__),
        k=k,
        setup_s=monotonic() - begin,
        budget=file_hash(EXTENSION / "budget-audit.json"),
        larger_n=4096,
    )
    with budget.workers(fits, cases) as pool:
        panel = Panel(pool, report, output, float("inf"), 5701012)
        panel.evidence("seeds.json", budget.forecast_seeds())
        _sensitivity(panel, cases, first, doubled, k)
        _predict(panel, cuts, k)
    report.update(elapsed_s=monotonic() - begin, parent_peak_mib=peak_rss_mib())
    save(output / "convergence.json", report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("scratch", type=Path)
    args = parser.parse_args()
    run(args.output, args.scratch)
