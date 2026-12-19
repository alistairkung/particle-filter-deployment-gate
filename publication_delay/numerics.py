"""Repeat the paired #16 state test for the provisionally selected delay law."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, replace
from pathlib import Path
from time import monotonic

import numpy as np

from particle_filter.validation import development as dev
from particle_filter.validation.budgets import particle_change
from particle_filter.validation.convergence import _particle_panel
from particle_filter.validation.panel_execution import (
    Panel,
    PublicCase,
    initialise_worker,
    peak_rss_mib,
)
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, read, save

from .audit import audit
from .panel import STUDY, development_fits, fitted_delay, panel_inputs

REFERENCE = STUDY.parent / "issue-16/forecast-budget/panel"


def inputs():
    approval = read(STUDY / "audit.json")
    if not approval["eligible"] or approval != audit(STUDY / "panel"):
        raise ValueError("Require a verified sequential pass")
    roots, _, _ = panel_inputs()
    receipt = read(REFERENCE / "convergence.json")
    if (
        receipt["model_digest"] != dev.model_digest()
        or receipt["physical_digest"] != dev.physical_digest()
        or [s["root"] for s in receipt["slots"]] != [r.key for r in roots]
        or [s["fold"] for s in receipt["slots"]] != [r.fold for r in roots]
        or file_hash(REFERENCE / "seeds.json")
        != receipt["evidence_digests"]["seeds.json"]
    ):
        raise ValueError("Changed #16 reference")
    return roots, approval["eligible"]


def seeds(panel, purpose):
    actual = panel.seeds(purpose, 4)
    if actual != read(REFERENCE / "seeds.json")[purpose]:
        raise ValueError("Changed #16 numerical draws")
    return actual


def public_inputs(roots, name):
    fits, replays = development_fits()
    revised = [
        replace(fit, likelihood=fitted_delay(i, name).apply(fit.likelihood))
        for i, fit in enumerate(fits)
    ]
    cases = [
        PublicCase(tuple(t.reading for t in replays[r.key]), r.fold) for r in roots
    ]
    return revised, cases


def state_result(first, second):
    change = particle_change(first, second)
    squared = (first - second) ** 2
    return dict(
        change=change,
        pooled_rms=np.sqrt(squared.mean(axis=(0, 1, 2))).tolist(),
        per_root_mse=squared.mean(axis=2).tolist(),
        rms_seed_sd={
            str(n): np.sqrt(x.var(axis=2, ddof=1).mean(axis=1)).tolist()
            for n, x in ((1024, first), (2048, second))
        },
    )


def start_panel(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    roots, name = inputs()
    fits, cases = public_inputs(roots, name)
    report = dict(
        model=name,
        audit=file_hash(STUDY / "audit.json"),
        reference=file_hash(REFERENCE / "convergence.json"),
        slots=[r.key for r in roots],
        training=[f.training_digest for f in fits],
        workers=6,
        half_life_s=120,
        stages={},
        evidence_digests={},
    )
    return fits, cases, report


def run(output):
    start = monotonic()
    fits, cases, report = start_panel(output)
    report.update(driver=file_hash(__file__), setup_s=monotonic() - start)
    with ProcessPoolExecutor(
        6, initializer=initialise_worker, initargs=(fits, cases, None)
    ) as pool:
        panel = Panel(pool, report, output, float("inf"), 5701012)
        panel.evidence("seeds.json", seeds(panel, "filter"))
        states = []
        for n in (1024, 2048):
            print(f"Starting {n} particles", flush=True)
            posteriors, summary, elapsed = _particle_panel(panel, n, estimate=0)
            traces = [[asdict(s) for s in p.steps] for p in posteriors]
            panel.evidence(f"steps-{n}.json", traces)
            states.append(summary)
            del posteriors
            print(f"Finished {n} in {elapsed:.1f}s", flush=True)
    report.update(
        **state_result(*states),
        parent_peak_mib=peak_rss_mib(),
        elapsed_s=monotonic() - start,
    )
    save(output / "convergence.json", report)
    print(report["change"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
