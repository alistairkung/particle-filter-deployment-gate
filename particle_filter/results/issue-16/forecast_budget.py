"""Run the prespecified development-only forecast checks using the #16 inputs."""

from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from importlib.metadata import version
import os
from pathlib import Path
import platform
import signal
import sys
import time

import numpy as np

import bounded_analysis
import bounded_run
import extend
import run
from particle_filter.config import load_variant
from particle_filter.forecast import forecast
from particle_filter.validation import convergence
from particle_filter.validation.panel_execution import (
    Panel,
    ResourceLimit,
    peak_rss_mib,
)
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import canonical, digest, file_hash, read, save

STATE = Path(__file__).parent / "bounded/panel"
STATE_SHA = "340a7cad49aaa53162a6080f4250d3cb097c225b2ae3201fda82109173e49021"
POPULATIONS = {1024: bounded_run.PREVIOUS, 2048: STATE}
COUNTS = (256, 512, 1024)
VARIANTS = {"full": "full", "ablated": "regime-conditional-work"}
LIMIT_S = 6 * 3600
THREADS = ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS")


def reference():
    if file_hash(STATE / "convergence.json") != STATE_SHA:
        raise ValueError("Changed PR #19 state evidence")
    if bounded_analysis.assess(STATE)["state_candidate"] != 1024:
        raise ValueError("Expected the 1,024-particle candidate")
    return read(STATE / "convergence.json")


def _prepare(report):
    prior = reference()
    fits, cases = run._prepare(report)
    extend._check_inputs(prior, report, fits, cases)
    for key in ("workers", "python", "packages"):
        if report[key] != prior[key]:
            raise ValueError(f"Changed numerical environment for {key}")
    if set(report["threads"].values()) != {"1"}:
        raise ValueError("Set each numerical thread limit to one")
    return fits, cases


def _population(panel, n):
    source = POPULATIONS[n]
    name = f"particles-{n}"
    estimate = read(source / "convergence.json")["stages"][name]["wall_s"]
    posteriors, _, _ = convergence._particle_panel(panel, n, estimate=estimate)
    if panel.report["evidence_digests"][name + ".json"] != file_hash(
        source / (name + ".json")
    ):
        raise ValueError(f"Changed cut states at {n}")
    traces = [[asdict(step) for step in p.steps] for p in posteriors]
    trace_hash = digest(canonical(traces) + b"\n")
    if trace_hash != file_hash(source / f"steps-{n}.json"):
        raise ValueError(f"Changed filter traces at {n}")
    panel.report["trace_digests"][str(n)] = trace_hash
    return posteriors


def _draw(job):
    slot, posterior, seed, k, ablated = job
    fit = run._forecast_fits[slot]
    result = forecast(
        posterior,
        fit.closure,
        pairs=k,
        seed=seed,
        work_by_regime=fit.cut_work_ns if ablated else None,
    )
    return result, peak_rss_mib()


def _batch(panel, posteriors, name, purpose, k, rate, *, fixed=False, ablated=False):
    jobs = [
        (slot, posteriors[4 * slot + (0 if fixed else repeat)], seed, k, ablated)
        for slot, seeds in enumerate(panel.seeds(purpose, 4))
        for repeat, seed in enumerate(seeds)
    ]
    pairs = len(jobs) * k
    draws, elapsed = panel.run(name, _draw, jobs, estimate=pairs / rate)
    panel.evidence(f"cells-{name}.json", [asdict(d) for d in draws])
    risks = np.array([(d.hold, d.promote, d.delta) for d in draws]).reshape(3, 12, 4, 3)
    return risks, pairs / elapsed


def _select(panel, posteriors):
    rate = 62.8
    previous_pass = False
    for k in COUNTS:
        checks = {}
        for label, variant in VARIANTS.items():
            risks, rate = _batch(
                panel,
                posteriors,
                f"fixed-{label}-{k}",
                f"fixed-K-{k}",
                k,
                rate,
                fixed=True,
                ablated=load_variant(variant).replace_cut_work,
            )
            checks[label] = convergence.rollout_variation(risks)
        panel.report["seed_variation"][str(k)] = checks
        passes = all(check["passes"] for check in checks.values())
        if passes and previous_pass:
            return k // 2, rate
        if k == 512 and not passes:
            break
        previous_pass = passes
    return None, rate


def _measure(panel):
    purposes = ("filter", *(f"fixed-K-{k}" for k in COUNTS), *run.BATCHES)
    seeds = {key: panel.seeds(key, 4) for key in purposes}
    if seeds["filter"] != read(extend.BASE / "seeds.json")["filter"]:
        raise ValueError("Changed filter seeds")
    panel.evidence("seeds.json", seeds)
    small = _population(panel, 1024)
    k, rate = _select(panel, small)
    panel.report.update(candidate_k=k, decision="PASS" if k else "FAIL")
    if k is None:
        return
    large = _population(panel, 2048)
    for purpose in run.BATCHES:
        for n, posteriors in ((1024, small), (2048, large)):
            _, rate = _batch(panel, posteriors, f"{purpose}-{n}", purpose, k, rate)
    panel.report["sensitivity_complete"] = True


def _timeout(signum, frame):
    raise ResourceLimit("Measurement allowance exhausted")


def _execute(output, report, start):
    fits, cases = _prepare(report)
    report["setup_s"] = time.monotonic() - start
    with ProcessPoolExecutor(
        run.WORKERS, initializer=run._initialise, initargs=(fits, cases)
    ) as pool:
        try:
            _measure(Panel(pool, report, output, start + LIMIT_S - 60, run.SEED))
        except ResourceLimit:
            pool.kill_workers()
            raise


def investigate(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    report = dict(
        development_only=True,
        diagnostics_only=True,
        status="running",
        state_sha256=STATE_SHA,
        driver_sha256=file_hash(__file__),
        validation_sha256=run.VALIDATION,
        seed=run.SEED,
        workers=run.WORKERS,
        limit_s=LIMIT_S,
        host=platform.platform(),
        python=platform.python_version(),
        threads={key: os.getenv(key) for key in THREADS},
        packages={p: version(p) for p in ("numpy", "scipy", "simpy", "pyarrow")},
        stages={},
        evidence_digests={},
        trace_digests={},
        seed_variation={},
        candidate_k=None,
        decision="INCONCLUSIVE",
        sensitivity_complete=False,
    )
    previous = signal.signal(signal.SIGALRM, _timeout)
    try:
        signal.setitimer(signal.ITIMER_REAL, LIMIT_S - 60)
        _execute(output, report, start)
        report["status"] = "diagnostics-only"
    except ResourceLimit as error:
        report.update(status="resource-limit", reason=str(error))
    except BaseException as error:
        report.update(status="failed", reason=str(error))
        raise
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)
        report.update(
            elapsed_s=time.monotonic() - start, parent_peak_mib=peak_rss_mib()
        )
        save(output / "convergence.json", report)


if __name__ == "__main__":
    investigate(Path(sys.argv[1]))
