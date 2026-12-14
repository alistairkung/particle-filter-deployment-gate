"""Reconstruct the complete corrected-likelihood series from retained states."""

import json
from pathlib import Path
import sys

import numpy as np

import analyse
import bounded_run
import extend
from particle_filter.validation.budgets import particle_change
from telemetry_sufficiency.custody import file_hash, read


def _verify_extension(folder, prior):
    receipt = analyse._receipt(folder, {"particles-2048.json", "steps-2048.json"})
    counts = tuple(int(key) for key in receipt["particle_change"])
    if counts not in ((2048,), (2048, 4096)):
        raise ValueError("Unexpected doubling sequence")
    expected = {
        key: prior[key]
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
        diagnostics_only=True,
        previous_sha256=bounded_run.PREVIOUS_SHA256,
        driver_sha256=file_hash(bounded_run.__file__),
        filter_limit_s=3600,
        shutdown_margin_s=30,
    )
    for key, value in expected.items():
        if receipt.get(key) != value:
            raise ValueError(f"New panel mismatch for {key}")
    if set(receipt["evidence_digests"]) != {
        f"{kind}-{n}.json" for n in counts for kind in ("particles", "steps")
    } or set(receipt["stages"]) != {f"particles-{n}" for n in counts}:
        raise ValueError("Incomplete or extra stages")
    wall = 0
    for stage in receipt["stages"].values():
        if (
            stage["jobs"] != 144
            or not 0 < stage["max_worker_rss_mib"] < np.inf
            or not 0 < stage["wall_s"] < np.inf
        ):
            raise ValueError("Missing filtering measurement")
        wall += stage["wall_s"]
    if not wall <= receipt["filter_elapsed_s"] <= 3600:
        raise ValueError("Invalid filtering time")
    if not (
        0 < receipt["parent_peak_mib"] < np.inf
        and 0 < receipt["setup_s"]
        and receipt["setup_s"] + receipt["filter_elapsed_s"]
        <= receipt["elapsed_s"]
        < np.inf
    ):
        raise ValueError("Missing run measurement")
    return receipt, counts


def _b_diagnostics(folder, n):
    # Slots 12–23 are the elevated-background histories, in groups of four repeats.
    rows = read(folder / f"steps-{n}.json")[48:96]
    times = list(range(-55_000_000_000, 1, 5_000_000_000))
    if any([s["end_ns"] for s in row] != times for row in rows):
        raise ValueError("Misaligned observation times")
    return np.array(
        [[step["regime_probabilities"][1] for step in row] for row in rows]
    ).reshape(12, 4, 12)


def assess(folder):
    prior = bounded_run.reference()
    receipt, counts = _verify_extension(folder, prior)
    folders = {n: extend.BASE for n in analyse.COUNTS}
    folders[1024] = bounded_run.PREVIOUS
    folders.update({n: folder for n in counts})
    stages = extend.baseline()["stages"] | prior["stages"] | receipt["stages"]
    populations, doublings = {}, {}
    previous = previous_b = None
    candidate = None
    for n, source in folders.items():
        if candidate is not None:
            raise ValueError("A stage followed the first passing comparison")
        states = np.array(read(source / f"particles-{n}.json")["states"])
        b = _b_diagnostics(source, n)
        populations[n] = dict(
            seed_rms=analyse._rms(states.std(axis=2, ddof=1, keepdims=True)),
            traces=analyse._traces(source, n),
            stage=stages[f"particles-{n}"],
        )
        if previous is not None:
            gate = particle_change(previous, states)
            if n in counts and gate != receipt["particle_change"][str(n)]:
                raise ValueError("Paired change disagrees with run receipt")
            difference = states - previous
            doublings[n] = dict(
                gate=gate,
                rms=analyse._rms(difference),
                root_mse=np.mean(difference**2, axis=2).tolist(),
                b_probability_rms_by_history_and_step=np.sqrt(
                    np.mean((b - previous_b) ** 2, axis=1)
                ).tolist(),
            )
            if gate["passes"]:
                candidate = n // 2
        previous, previous_b = states, b
    if candidate != receipt["state_candidate"] or (
        not candidate and counts[-1] != 4096
    ):
        raise ValueError("Invalid candidate or early stop")
    return dict(populations=populations, doublings=doublings, state_candidate=candidate)


if __name__ == "__main__":
    print(json.dumps(assess(Path(sys.argv[1])), allow_nan=False, separators=(",", ":")))
