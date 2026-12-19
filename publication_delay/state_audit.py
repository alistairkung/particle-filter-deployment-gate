"""Reconstruct paired cut changes, seed dispersion and B trajectories."""

import argparse
from importlib import import_module
import json
from pathlib import Path

import numpy as np

from simulator.observations import INTERVAL, START
from telemetry_sufficiency.custody import file_hash, read

from . import numerics
from .panel import STUDY

COUNTS = (1024, 2048)


def check_files(folder, hashes):
    names = {f"{kind}-{n}.json" for n in COUNTS for kind in ("steps", "particles")} | {
        "seeds.json"
    }
    if set(hashes) != names or any(
        file_hash(folder / name) != value for name, value in hashes.items()
    ):
        raise ValueError("Incomplete or changed state comparison")


def aligned_mass(rows):
    ticks = list(range(START + INTERVAL, 1, INTERVAL))
    if len(rows) != 144 or any([s["end_ns"] for s in row] != ticks for row in rows):
        raise ValueError("Expected 144 complete filter traces")
    return np.array(
        [[step["regime_probabilities"] for step in row] for row in rows]
    ).reshape(3, 12, 4, 12, 3)


def _check_design(folder, report):
    roots, name = numerics.inputs()
    check_files(folder, report["evidence_digests"])
    training = read(STUDY / "known/summary.json")["original"]["folds"]
    if (
        report["model"] != name
        or report["audit"] != file_hash(STUDY / "audit.json")
        or report["driver"] != file_hash(numerics.__file__)
        or report["reference"] != file_hash(numerics.REFERENCE / "convergence.json")
        or report["slots"] != [r.key for r in roots]
        or report["training"] != [training[str(f)]["training"] for f in range(5)]
        or report["half_life_s"] != 120
        or read(folder / "seeds.json")
        != read(numerics.REFERENCE / "seeds.json")["filter"]
    ):
        raise ValueError("Changed numerical design")


def assess(folder):
    report = read(folder / "convergence.json")
    _check_design(folder, report)
    # The archived #16 driver checks each cut against its trace and validates
    # resampling, support, ESS, ancestry and counts in groups of 48 runs.
    original = import_module("particle_filter.results.issue-16.analyse")
    histories = {}
    states = []
    b = []
    for n in COUNTS:
        mass = aligned_mass(read(folder / f"steps-{n}.json"))
        histories[str(n)] = original._traces(folder, n)
        b.append(mass[1, ..., 1])
        states.append(np.array(read(folder / f"particles-{n}.json")["states"]))
    result = numerics.state_result(*states)
    if any(report[key] != value for key, value in result.items()):
        raise ValueError("State comparison differs from retained cuts")
    return dict(
        receipt=file_hash(folder / "convergence.json"),
        traces=histories,
        b_rms_by_root_step=np.sqrt(np.mean((b[0] - b[1]) ** 2, axis=1)).tolist(),
        **result,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    print(json.dumps(assess(args.folder), indent=2, allow_nan=False))
