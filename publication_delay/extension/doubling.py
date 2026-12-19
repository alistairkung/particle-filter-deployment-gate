"""One additional state comparison, retaining weighted cuts locally for sensitivity."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
import gzip
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
from time import monotonic

import numpy as np

from particle_filter.filter import Posterior, Update
from particle_filter.model.physical import Boundary, Visit
from particle_filter.validation.budgets import particle_change
from particle_filter.validation.convergence import _particle_panel
from particle_filter.validation.panel_execution import (
    Panel,
    initialise_worker,
    peak_rss_mib,
)
from simulator.observations import Reading
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import canonical, file_hash, read, save

from . import inputs
from .inputs import PINS, STUDY, restore, verify_prior

THREADS = (
    "VECLIB_MAXIMUM_THREADS",
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
)


def comparison(previous, current):
    check = particle_change(previous, current)
    squared = (previous - current) ** 2
    return dict(
        change=check,
        candidate=2048 if check["passes"] else None,
        pooled=np.sqrt(squared.mean(axis=(0, 1, 2))).tolist(),
        per_root_mse=squared.mean(axis=2).tolist(),
    )


def cache(path, posteriors):
    with (
        path.open("xb") as output,
        gzip.GzipFile(
            fileobj=output, mode="wb", filename="", mtime=0, compresslevel=1
        ) as stream,
    ):
        for item in posteriors:
            stream.write(canonical(asdict(item)) + b"\n")
    return file_hash(path)


def _restore_cut(row):
    boundaries = tuple(
        Boundary(
            b["pending"],
            tuple(Visit(**v) for v in b["visits"]),
            b["phase"],
            b["ack_residual_ns"],
        )
        for b in row["boundaries"]
    )
    for step in row["steps"]:
        for field in ("evidence_intervals", "regime_counts", "regime_probabilities"):
            step[field] = tuple(step[field])
    return Posterior(
        row["cutoff"],
        tuple(row["regimes"]),
        boundaries,
        tuple(row["weights"]),
        Reading(**row["cut_reading"]),
        tuple(Update(**s) for s in row["steps"]),
    )


def recover(path, expected):
    if file_hash(path) != expected:
        raise ValueError("Changed weighted population cache")
    with gzip.open(path, "rb") as stream:
        return [_restore_cut(json.loads(line)) for line in stream]


def environment():
    threads = {name: os.getenv(name) for name in THREADS}
    if set(threads.values()) != {"1"}:
        raise ValueError("Set all numerical thread limits to one")
    return dict(
        workers=6,
        threads=threads,
        host=platform.platform(),
        python=platform.python_version(),
        packages={p: version(p) for p in ("numpy", "simpy", "scipy", "pyarrow")},
    )


def prepare(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    roots, draws = verify_prior()
    report = dict(
        **environment(),
        master=5701012,
        half_life_s=120,
        model="D2",
        inputs=file_hash(inputs.__file__),
        prior=PINS,
        slots=[r.key for r in roots],
        folds=[r.fold for r in roots],
        stages={},
        evidence_digests={},
    )
    fits, cases = restore(roots)
    return report, fits, cases, draws


def run(output, scratch):
    start = monotonic()
    scratch.mkdir(parents=True, exist_ok=False)
    report, fits, cases, draws = prepare(output)
    report.update(driver=file_hash(__file__), setup_s=monotonic() - start)
    with ProcessPoolExecutor(
        6, initializer=initialise_worker, initargs=(fits, cases, None)
    ) as pool:
        panel = Panel(pool, report, output, float("inf"), 5701012)
        panel.evidence("seeds.json", draws)
        print("Prior verified. Starting 144 runs at 4096.", flush=True)
        cuts, states, elapsed = _particle_panel(panel, 4096, estimate=0)
        panel.evidence("steps-4096.json", [[asdict(s) for s in p.steps] for p in cuts])
    previous = np.array(read(STUDY / "state/particles-2048.json")["states"])
    report.update(**comparison(previous, states))
    if report["candidate"]:
        report["cache"] = cache(scratch / "4096.gz", cuts)
    report.update(parent_peak_mib=peak_rss_mib(), elapsed_s=monotonic() - start)
    save(output / "convergence.json", report)
    print(report["change"], elapsed, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("scratch", type=Path)
    args = parser.parse_args()
    run(args.output, args.scratch)
