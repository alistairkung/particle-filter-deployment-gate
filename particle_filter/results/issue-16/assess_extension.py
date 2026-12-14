"""Verify and summarise the authorised doubling against the saved 512 runs."""

import json
from pathlib import Path
import sys

import numpy as np

import analyse
import extend
from particle_filter.validation.budgets import particle_change
from telemetry_sufficiency.custody import file_hash, read


def _receipt(folder):
    baseline = extend.baseline()
    receipt = analyse._receipt(folder, {"particles-1024.json", "steps-1024.json"})
    expected = {
        key: baseline[key]
        for key in (
            "slots",
            "seed",
            "training_inventory_digests",
            "validation_sha256",
            "validation_status",
            "source_digest",
            "model_digest",
            "physical_digest",
            "workers",
            "python",
            "packages",
        )
    }
    expected.update(
        baseline_sha256=extend.BASE_SHA256,
        driver_sha256=file_hash(extend.__file__),
        particle_counts=[512, 1024],
    )
    for key, value in expected.items():
        if receipt.get(key) != value:
            raise ValueError(f"Extension mismatch for {key}")
    stages = receipt["stages"]
    if set(stages) != {"particles-1024"} or stages["particles-1024"]["jobs"] != 144:
        raise ValueError("Expected one complete filtering stage")
    stage = stages["particles-1024"]
    timings = [
        stage["wall_s"],
        stage["max_worker_rss_mib"],
        receipt["setup_s"],
        receipt["parent_peak_mib"],
        receipt["elapsed_s"],
    ]
    if not all(0 < value < np.inf for value in timings):
        raise ValueError("Missing measurement")
    return receipt


def assess(folder):
    receipt = _receipt(folder)
    sources = {512: extend.BASE, 1024: folder}
    states = {
        n: np.asarray(read(source / f"particles-{n}.json")["states"])
        for n, source in sources.items()
    }
    gate = particle_change(states[512], states[1024])
    if gate != receipt["particle_change"]:
        raise ValueError("State comparison disagrees with the receipt")
    difference = states[1024] - states[512]
    return dict(
        gate=gate,
        rms=analyse._rms(difference),
        root_mse=np.mean(difference**2, axis=2).tolist(),
        seed_rms={
            n: analyse._rms(panel.std(axis=2, ddof=1, keepdims=True))
            for n, panel in states.items()
        },
        traces={n: analyse._traces(source, n) for n, source in sources.items()},
    )


if __name__ == "__main__":
    print(json.dumps(assess(Path(sys.argv[1])), allow_nan=False, separators=(",", ":")))
