from dataclasses import asdict

import pytest


def test_allocation_is_opaque_distinct_and_reproducible():
    from independent_evaluation.design import bootstrap_seed, inventory

    slots = inventory("development")
    assert slots == inventory("development")
    assert [s.key for s in slots] == [f"{z}{i:03}" for z in "ABC" for i in range(12)]
    seeds = {s.draws.filter for s in slots} | {s.draws.forecast for s in slots}
    assert len(seeds) == 72
    assert bootstrap_seed("development") not in seeds
    assert bootstrap_seed("development") != bootstrap_seed("development", audit=True)
    assert set(asdict(slots[0].draws)) == {"filter", "forecast"}
    with pytest.raises(ValueError):
        inventory("protected")


@pytest.mark.parametrize(
    "key,condition",
    [("A000", "reference"), ("B001", "contention"), ("C002", "publisher")],
)
def test_evaluator_reproduces_known_matched_history_and_windows(key, condition):
    from independent_evaluation.evaluator import outcome, public_history
    from telemetry_sufficiency.plant import simulate_root

    expected = simulate_root(condition, "development", int(key[1:]))
    history = public_history("development", key)
    assert [asdict(r) for r in history] == expected["history"]
    result = outcome("development", key, history)
    assert result["branches"] == expected["branches"]
    assert result["work_s"] == expected["truth"]["unfinished"]
    with pytest.raises(ValueError):
        outcome("development", key, history[:-1])


def test_timed_panel_exercises_the_same_primitive_tape_adapter(monkeypatch):
    from independent_evaluation.evaluator import outcome, public_history
    from telemetry_sufficiency import plant

    expected = plant.simulate_root("contention", "development", 1)

    def no_shortcut(*args, **kwargs):
        raise AssertionError("use the actual tape adapter for timing")

    monkeypatch.setattr(plant, "raw_tape", no_shortcut)
    history = public_history("development", "B001")
    assert outcome("development", "B001", history)["branches"] == expected["branches"]


def test_matched_forecasts_route_the_same_physical_draws(monkeypatch):
    from particle_filter.model import physical
    from simulator.workload import rng

    captured = []
    route = physical.admissions

    def observe(tape, share, config):
        captured.append((share, tuple(tape)))
        return route(tape, share, config)

    monkeypatch.setattr(physical, "admissions", observe)
    physical.matched_pair(physical.Boundary(), "B", rng(24, "fixture"))
    (hold, left), (promote, right) = captured
    assert (hold, promote) == (0.25, 0.6)
    assert left == right
    assert {row[1] for row in left} == {"write", "reference", "extra"}


def test_stream_audit_covers_all_unique_tapes_and_rejects_reused_slots():
    from independent_evaluation.design import inventory, Slot
    from independent_evaluation.streams import audit

    slots = inventory("development")
    result = audit("development", slots)
    assert result["unique_physical_keys"] == 36 * (12 * 2048 + 256)
    assert result["distinct_master_draws"] == 72
    assert result["bootstrap_streams"] == 2
    slots[-1] = Slot(slots[-1].key, slots[0].draws)
    with pytest.raises(ValueError):
        audit("development", slots)
