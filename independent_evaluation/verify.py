"""Reconstruct prediction values and independently check the actual paired labels."""

from dataclasses import asdict
from math import isclose, isfinite
from statistics import fmean

from simulator.config import SECOND

from .design import PAIRS, PARTICLES
from .prediction import direct_predictions, public_readings

HALVES = {"full": "120", "ablated": "120", "half-life-60": "60", "half-life-240": "240"}


def _check_state(probabilities, work):
    if (
        len(probabilities) != 3
        or not all(p >= 0 for p in probabilities)
        or not isclose(sum(probabilities), 1, abs_tol=1e-12, rel_tol=0)
        or not isfinite(work)
        or work < 0
    ):
        raise ValueError("Invalid state estimate")


def _check_cells(prediction, pairs):
    cells = prediction["cells"]
    if (
        set(cells) != {"both", "hold_only", "promote_only", "neither", "fallbacks"}
        or any(type(x) is not int or x < 0 or x > pairs for x in cells.values())
        or sum(cells.values()) - cells["fallbacks"] != pairs
    ):
        raise ValueError("Invalid paired forecast counts")
    hold = (cells["hold_only"] + cells["both"]) / pairs
    promote = (cells["promote_only"] + cells["both"]) / pairs
    if (hold, promote, promote - hold) != (
        prediction["hold"],
        prediction["promote"],
        prediction["increment"],
    ):
        raise ValueError("Forecast reconstruction failed")


def check_prediction(row, slot, model, *, particles=PARTICLES, pairs=PAIRS):
    history = public_readings(row["history"])
    direct = direct_predictions(history, model)
    predictions = row["predictions"]
    if (
        row["slot"] != asdict(slot)
        or predictions.keys() != direct.keys() | HALVES.keys()
    ):
        raise ValueError("Prediction inventory mismatch")
    if any(predictions[k] != v for k, v in direct.items()):
        raise ValueError("Direct prediction mismatch")
    for p in predictions.values():
        _check_state(p["regime_probabilities"], p["mean_work_s"])
        if not (
            0 <= p["hold"] <= 1
            and 0 <= p["promote"] <= 1
            and p["increment"] == p["promote"] - p["hold"]
        ):
            raise ValueError("Invalid risk")
    if set(row["traces"]) != set(HALVES.values()):
        raise ValueError("Missing trajectory")
    for steps in row["traces"].values():
        for step, reading in zip(steps, history, strict=True):
            _check_update(step, reading, particles)
    for name, h in HALVES.items():
        p = predictions[name]
        _check_cells(p, pairs)
        cut = row["traces"][h][-1]
        probs = cut["regime_probabilities"]
        work = cut["mean_work_s"]
        if name == "ablated":
            work = sum(
                prob * fmean(model.work[z]) / SECOND
                for z, prob in zip("ABC", probs, strict=True)
            )
        if p["mean_work_s"] != work or p["regime_probabilities"] != probs:
            raise ValueError("Posterior summary mismatch")
    return history


def _check_update(step, reading, particles):
    _check_state(step["regime_probabilities"], step["mean_work_s"])
    counts = step["regime_counts"]
    end = reading.interval_end_ns
    if (
        len(counts) != 3
        or any(type(n) is not int or n < 0 for n in counts)
        or sum(counts) != particles
        or step["end_ns"] != end
        or list(step["evidence_intervals"]) != [end]
        or not 0 < step["ess"] <= particles + 1e-8
        or not 0 < step["max_weight"] <= 1 + 1e-12
        or step["resampled"] is not (end < 0 and step["ess"] < particles / 2)
        or type(step["unique_ancestors"]) is not int
        or not 1 <= step["unique_ancestors"] <= particles
        or type(step["fallbacks"]) is not int
        or not 0 <= step["fallbacks"] <= particles
    ):
        raise ValueError("Filter trajectory mismatch")


def _windows(model):
    if model.env.now != 120 * SECOND:
        raise ValueError("Unexpected horizon")
    windows = [dict(eligible=0, misses=0) for _ in range(4)]
    for write in model.writes.values():
        deadline = write.arrival + SECOND // 4
        if write.eligible and write.arrival > 0 and deadline <= 120 * SECOND:
            window = windows[(deadline - 1) // (30 * SECOND)]
            window["eligible"] += 1
            if write.commit is None or write.commit > deadline:
                window["misses"] += 1
    return windows, int(any(w["misses"] * 20 > w["eligible"] for w in windows))


def verify_outcome(panel, key, history, row):
    from simulator.replay import replay_prefix, run_future
    from simulator.workload import primitive_tape
    from telemetry_sufficiency import plant

    from .design import NAMESPACE, require_release
    from .records import digest

    require_release(panel)
    condition = {"A": "reference", "B": "contention", "C": "publisher"}[key[0]]
    index = int(key[1:])
    root = (
        (plant.NAMESPACE, condition, "development", index)
        if panel == "development"
        else (NAMESPACE, condition, index)
    )
    config = plant.CONFIG

    def tape(phase):
        return primitive_tape(
            config,
            root,
            phase,
            reference_rate=3.5,
            extra_rate=2 if key[0] == "B" else 0,
            extra_after_ns=-30 * SECOND if phase == "prefix" else None,
        )

    prefix, future = tape("prefix"), tape("future")
    if row["prefix_digest"] != digest(prefix) or set(row["branches"]) != {
        "hold",
        "promote",
    }:
        raise ValueError("Invalid matched family")
    _, cut = plant.start_prefix(condition, prefix)
    for action, share in (("promote", 0.6), ("hold", 0.25)):
        model, observations = replay_prefix(
            config,
            prefix,
            0.25,
            ack_change=(-30 * SECOND, 50) if key[0] == "C" else None,
        )
        if (
            observations != history
            or max(0, model.db.available) / SECOND != row["work_s"]
        ):
            raise ValueError("Cut mismatch")
        run_future(model, future, share)
        windows, breach = _windows(model)
        expected = dict(
            windows=windows,
            breach=breach,
            cut_digest=cut["state_digest"],
            future_digest=digest(future),
            admissions_digest=plant.verify_admissions(model, prefix, future, share),
        )
        if row["branches"][action] != expected:
            raise ValueError("Matched outcome reconstruction failed")
