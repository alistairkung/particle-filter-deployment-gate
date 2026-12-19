"""Rebuild the forecast-only decision from paired outcome counts."""

import argparse
import json
from pathlib import Path
import math

from particle_filter.validation.budgets import rollout_variation
from telemetry_sufficiency.custody import file_hash, read

from . import budget
from .budget import PAIRS, SEQUENTIAL, VARIANTS, forecast_seeds, risks, selected


def fixed_checks(folder):
    return {
        str(k): {
            name: rollout_variation(risks(folder, f"fixed-{name}-{k}", k))
            for name in VARIANTS
        }
        for k in PAIRS
    }


def verify_stages(folder, report, files, jobs):
    if report["evidence_digests"] != {name: file_hash(folder / name) for name in files}:
        raise ValueError("Incomplete or altered forecast evidence")
    if set(jobs) != set(report["stages"]):
        raise ValueError("Unexpected forecast stages")
    for name, size in jobs.items():
        stage = report["stages"][name]
        if stage["jobs"] != size or any(
            not 0 < stage[field] < math.inf
            for field in ("wall_s", "max_worker_rss_mib")
        ):
            raise ValueError("Invalid stage measurements")
    if (
        report["n"] != 2048
        or report["half_life_s"] != 120
        or report["sequential"] != file_hash(SEQUENTIAL / "summary.json")
        or report["workers"] != 6
        or set(report["threads"].values()) != {"1"}
    ):
        raise ValueError("Changed forecast configuration")


def audit(folder):
    report = read(folder / "convergence.json")
    jobs = {f"fixed-{v}-{k}": 144 for k in PAIRS for v in VARIANTS}
    files = {f"cells-{name}.json" for name in jobs} | {"seeds.json"}
    verify_stages(folder, report, files, dict(jobs, **{"repeat-0": 36}))
    fixed = fixed_checks(folder)
    if (
        report["driver"] != file_hash(budget.__file__)
        or read(folder / "seeds.json") != forecast_seeds()
        or report["fixed"] != fixed
        or report["candidate"] != selected(fixed)
    ):
        raise ValueError("Forecast budget does not follow from the retained batches")
    fallbacks = {
        name: sum(r["fallbacks"] for r in read(folder / f"cells-{name}.json"))
        for name in jobs
    }
    return dict(
        receipt=file_hash(folder / "convergence.json"),
        fixed=fixed,
        candidate=selected(fixed),
        fallbacks=fallbacks,
        pairs=144 * 2 * sum(PAIRS),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    print(json.dumps(audit(parser.parse_args().folder), indent=2, allow_nan=False))
