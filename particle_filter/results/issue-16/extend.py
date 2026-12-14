"""Run only the authorised 1,024-particle development extension."""

from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from importlib.metadata import version
import json
from pathlib import Path
import platform
import sys
import time

import analyse
import run
from particle_filter.validation import convergence
from particle_filter.validation.panel_execution import (
    Panel,
    initialise_worker,
    peak_rss_mib,
)
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, read, save

BASE = Path(__file__).resolve().parent / "panel"
BASE_SHA256 = "cfb7488a8411c6563b03f4394d0142dcd6c36243d772209f23a7279c75c91df7"
PARTICLES = 1024


def baseline():
    if file_hash(BASE / "convergence.json") != BASE_SHA256:
        raise ValueError("Changed issue #16 baseline")
    return analyse._check_panel(BASE)


def _check_inputs(reference, report, fits, cases):
    for key in (
        "slots",
        "training_inventory_digests",
        "model_digest",
        "source_digest",
        "physical_digest",
        "seed",
        "validation_sha256",
        "validation_status",
    ):
        if reference[key] != report[key]:
            raise ValueError(f"Changed input {key}")
    coefficients = json.loads(
        json.dumps(
            [asdict(fit.likelihood) for fit in fits], default=lambda x: x.tolist()
        )
    )
    if coefficients != read(BASE / "emissions.json"):
        raise ValueError("Changed emission fit")
    if [[asdict(r) for r in c.history] for c in cases] != read(BASE / "readings.json"):
        raise ValueError("Changed public history")


def _measure(panel, reference):
    if panel.seeds("filter", 4) != read(BASE / "seeds.json")["filter"]:
        raise ValueError("Changed filter seeds")
    estimate = 2 * reference["stages"]["particles-512"]["wall_s"]
    runs, states, _ = convergence._particle_panel(panel, PARTICLES, estimate=estimate)
    panel.evidence(
        "steps-1024.json", [[asdict(step) for step in p.steps] for p in runs]
    )
    previous = read(BASE / "particles-512.json")["states"]
    panel.report["particle_change"] = convergence.particle_change(previous, states)


def extend(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    report = dict(
        development_only=True,
        diagnostics_only=True,
        status="running",
        baseline_sha256=BASE_SHA256,
        driver_sha256=file_hash(__file__),
        validation_sha256=run.VALIDATION,
        seed=run.SEED,
        workers=run.WORKERS,
        particle_counts=[512, PARTICLES],
        host=platform.platform(),
        python=platform.python_version(),
        packages={p: version(p) for p in ("numpy", "scipy", "simpy", "pyarrow")},
        stages={},
        evidence_digests={},
    )
    try:
        reference = baseline()
        fits, cases = run._prepare(report)
        _check_inputs(reference, report, fits, cases)
        report["setup_s"] = time.monotonic() - start
        with ProcessPoolExecutor(
            run.WORKERS, initializer=initialise_worker, initargs=(fits, cases, None)
        ) as pool:
            panel = Panel(pool, report, output, start + 16 * 60, run.SEED)
            _measure(panel, reference)
        report["status"] = "diagnostics-only"
    except BaseException as error:
        report.update(status="failed", reason=str(error))
        raise
    finally:
        report.update(
            elapsed_s=time.monotonic() - start, parent_peak_mib=peak_rss_mib()
        )
        save(output / "convergence.json", report)


if __name__ == "__main__":
    extend(Path(sys.argv[1]))
