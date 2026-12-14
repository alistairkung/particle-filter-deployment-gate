"""Owner-authorised particle-state doublings with a one-hour filter limit."""

from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from importlib.metadata import version
from pathlib import Path
import platform
import signal
import sys
import time

import assess_extension
import extend
import run
from particle_filter.validation import convergence
from particle_filter.validation.panel_execution import (
    Panel,
    ResourceLimit,
    initialise_worker,
    peak_rss_mib,
)
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, read, save

PREVIOUS = Path(__file__).resolve().parent / "extension/panel"
PREVIOUS_SHA256 = "b331b4f684275550d299dd3df9caffa334cf1711e6b0fd74e848dbfcdc553098"
COUNTS = (2048, 4096)
FILTER_SECONDS = 3600
SHUTDOWN_SECONDS = 30


def reference():
    if file_hash(PREVIOUS / "convergence.json") != PREVIOUS_SHA256:
        raise ValueError("Changed 1,024 receipt")
    return assess_extension._receipt(PREVIOUS)


def _measure(panel, n, estimate):
    runs, states, elapsed = convergence._particle_panel(panel, n, estimate=estimate)
    panel.evidence(
        f"steps-{n}.json", [[asdict(step) for step in p.steps] for p in runs]
    )
    return states, elapsed


def compare(panel, prior):
    if panel.seeds("filter", 4) != read(extend.BASE / "seeds.json")["filter"]:
        raise ValueError("Changed filter seeds")
    previous = read(PREVIOUS / "particles-1024.json")["states"]
    elapsed = prior["stages"]["particles-1024"]["wall_s"]
    for n in COUNTS:
        states, elapsed = _measure(panel, n, 2 * elapsed)
        change = convergence.particle_change(previous, states)
        panel.report["particle_change"][str(n)] = change
        if change["passes"]:
            panel.report.update(state_candidate=n // 2, reason="first passing doubling")
            return
        previous = states
    panel.report["reason"] = "no passing doubling through 4096"


def _timeout(signum, frame):
    raise ResourceLimit("Filtering stopped at the shutdown margin")


def _filter(output, report, prior, fits, cases):
    start = time.monotonic()
    deadline = start + FILTER_SECONDS - SHUTDOWN_SECONDS
    previous_handler = signal.signal(signal.SIGALRM, _timeout)
    try:
        with ProcessPoolExecutor(
            run.WORKERS, initializer=initialise_worker, initargs=(fits, cases, None)
        ) as pool:
            panel = Panel(pool, report, output, deadline, run.SEED)
            signal.setitimer(signal.ITIMER_REAL, deadline - time.monotonic())
            try:
                compare(panel, prior)
            except ResourceLimit:
                pool.kill_workers()
                raise
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
    finally:
        signal.signal(signal.SIGALRM, previous_handler)
        report["filter_elapsed_s"] = time.monotonic() - start


def investigate(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    report = dict(
        development_only=True,
        diagnostics_only=True,
        status="running",
        previous_sha256=PREVIOUS_SHA256,
        driver_sha256=file_hash(__file__),
        validation_sha256=run.VALIDATION,
        seed=run.SEED,
        workers=run.WORKERS,
        filter_limit_s=FILTER_SECONDS,
        shutdown_margin_s=SHUTDOWN_SECONDS,
        host=platform.platform(),
        python=platform.python_version(),
        packages={p: version(p) for p in ("numpy", "scipy", "simpy", "pyarrow")},
        stages={},
        evidence_digests={},
        particle_change={},
        state_candidate=None,
    )
    try:
        prior = reference()
        fits, cases = run._prepare(report)
        extend._check_inputs(prior, report, fits, cases)
        for key in ("workers", "python", "packages"):
            if report[key] != prior[key]:
                raise ValueError(f"Changed environment for {key}")
        report["setup_s"] = time.monotonic() - start
        _filter(output, report, prior, fits, cases)
        report["status"] = "diagnostics-only"
    except ResourceLimit as error:
        report.update(status="resource-limit", reason=str(error))
    except BaseException as error:
        report.update(status="failed", reason=str(error))
        raise
    finally:
        report.update(
            elapsed_s=time.monotonic() - start, parent_peak_mib=peak_rss_mib()
        )
        save(output / "convergence.json", report)


if __name__ == "__main__":
    investigate(Path(sys.argv[1]))
