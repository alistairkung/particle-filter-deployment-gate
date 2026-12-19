"""Apply the original sequential screen at the nominated particle count."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
import math
from pathlib import Path
from time import monotonic

import numpy as np

from particle_filter.filter import infer
from particle_filter.validation.emission_diagnostics import (
    diagnostic_rows,
    fold_diagnostics,
    repeatable_discrepancies,
)
from particle_filter.validation.panel_execution import peak_rss_mib
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, read, save

from ..audit import _held_labels, _verify_rows, flag_seed
from ..panel import observed_log, paired_gain, panel_inputs, provisional, state_scores
from .diagnostics import audit
from .doubling import cache, environment
from .inputs import EXTENSION, STUDY, restore


def eligible():
    result = audit(EXTENSION / "state")
    if (
        result != read(EXTENSION / "state-audit.json")
        or result["final"]["candidate"] != 2048
    ):
        raise ValueError("Require a verified 2048 nomination")
    return panel_inputs()[0]


def screen(base, current, gain, interval):
    return bool(
        math.isfinite(gain)
        and gain > 0
        and interval[0] > 0
        and provisional(base, current, interval)
    )


def _initialise(fits, cases):
    global _fits, _cases
    _fits, _cases = fits, cases


def _observe(job):
    slot, seed, regimes = job
    case = _cases[slot]
    fit = _fits[case.fold]
    rng = np.random.default_rng([570112, seed, 1])
    metrics = []
    start = monotonic()

    def record(end, contexts, weights, marks, work):
        i = len(metrics)
        metrics.append(
            diagnostic_rows(
                fit.likelihood,
                contexts,
                case.history[i],
                weights,
                fit.thresholds[regimes[i]],
                rng,
            )
        )

    posterior = infer(
        case.history,
        fit.closure,
        fit.likelihood,
        particles=2048,
        half_life=120,
        seed=seed,
        on_prediction=record,
    )
    return posterior, metrics, monotonic() - start, peak_rss_mib()


def _summarise(rows):
    roots, draws, _ = panel_inputs()
    _verify_rows(rows, roots, draws, _held_labels())
    baseline = [read(STUDY / f"panel/D0-{i:02}.json") for i in range(36)]
    gain, interval = paired_gain(baseline, rows)
    scores = state_scores(rows)
    diagnostics = [
        fold_diagnostics(
            [t for r in rows if r["fold"] == f for t in r["records"]], seed=flag_seed(f)
        )
        for f in range(5)
    ]
    by_regime = {
        z: float(
            np.mean(
                [
                    observed_log(t[-1])
                    for r in rows
                    for t in r["records"]
                    if z in ("all", t[1])
                ]
            )
        )
        for z in ("all", "A", "B", "C")
    }
    return dict(
        scores=scores,
        gain=gain,
        interval=interval,
        by_regime=by_regime,
        log_by_condition={
            z: float(np.mean([r["logs"] for r in rows if r["condition"] == z]))
            for z in "ABC"
        },
        diagnostics=diagnostics,
        flags=repeatable_discrepancies(diagnostics),
        passes=screen(state_scores(baseline), scores, gain, interval),
    )


def verify(folder):
    report = read(folder / "summary.json")
    names = [f"D2-{i:02}.json" for i in range(36)]
    if (
        report["driver"] != file_hash(__file__)
        or report["state"] != file_hash(EXTENSION / "state-audit.json")
        or report["evidence"] != {k: file_hash(folder / k) for k in names}
    ):
        raise ValueError("Changed sequential evidence")
    rows = [read(folder / k) for k in names]
    if _summarise(rows) != report["comparison"]:
        raise ValueError("Sequential summary mismatch")
    return rows, report["comparison"]["passes"]


def run(output, scratch):
    start = monotonic()
    config = environment()
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    roots = eligible()
    _, seeds, _ = panel_inputs()
    fits, cases = restore(roots)
    labels = _held_labels()
    jobs = [
        (i, seeds[i], ["ABC"[z] for z in labels[root.key][:, 0]])
        for i, root in enumerate(roots)
    ]
    rows = []
    cuts = []
    ready = monotonic()
    with ProcessPoolExecutor(
        6, initializer=_initialise, initargs=(fits, cases)
    ) as pool:
        for i, (cut, metrics, elapsed, peak) in enumerate(pool.map(_observe, jobs)):
            root = roots[i]
            records = [
                (root.key, z, t.interval_start_ns, m)
                for z, t, m in zip(jobs[i][2], cases[i].history, metrics, strict=True)
            ]
            row = dict(
                key=root.key,
                fold=root.fold,
                condition=jobs[i][2][-1],
                work=root.cut_work_s,
                steps=[asdict(s) for s in cut.steps],
                logs=[observed_log(m) for m in metrics],
                records=records,
                seed=seeds[i],
                worker_peak_mib=peak,
                seconds=elapsed,
            )
            save(output / f"D2-{i:02}.json", row)
            cuts.append(cut)
            rows.append(row)
    filtering = monotonic() - ready
    summary = _summarise(rows)
    digest = cache(scratch / "comparison.gz", cuts) if summary["passes"] else None
    save(
        output / "summary.json",
        dict(
            **config,
            particles=2048,
            half_life_s=120,
            state=file_hash(EXTENSION / "state-audit.json"),
            driver=file_hash(__file__),
            evidence={p.name: file_hash(p) for p in output.iterdir()},
            cache=digest,
            comparison=summary,
            setup_s=ready - start,
            filtering_s=filtering,
            elapsed_s=monotonic() - start,
            peak_mib=max(r["worker_peak_mib"] for r in rows),
            parent_peak_mib=peak_rss_mib(),
        ),
    )
    print(
        "Sequential screen",
        verify(output)[1],
        summary["gain"],
        summary["interval"],
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("scratch", type=Path)
    args = parser.parse_args()
    run(args.output, args.scratch)
