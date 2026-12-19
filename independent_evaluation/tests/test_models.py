import numpy as np
import pytest


def test_lock_contains_only_public_final_fits_and_all_development_donors():
    from independent_evaluation.models import LOCK, load_models
    from independent_evaluation.records import read
    from particle_filter.validation.development import development_inventory
    from telemetry_sufficiency.methods import LEVELS

    lock = read(LOCK)
    model = load_models(lock)
    assert set(model.direct) == set(LEVELS)
    assert model.direct["prior"]["fits"]["promote"]["intercept"] == pytest.approx(
        835 / 1200
    )
    assert model.likelihood.new_commits is not None
    assert sum(map(len, model.closure.cells.values())) == 14400
    roots = development_inventory()
    for z, condition in zip("ABC", ("reference", "contention", "publisher")):
        expected = [
            round(r.cut_work_s * 1e9) for r in roots if r.condition == condition
        ]
        assert model.work[z] == expected
    assert np.isfinite(model.likelihood.marks).all()
    lock["direct"]["prior"]["fits"]["hold"]["intercept"] = 0
    with pytest.raises(ValueError):
        load_models(lock)


def test_public_predictions_are_repeatable_and_match_existing_variants(monkeypatch):
    import builtins
    from pathlib import Path
    from types import SimpleNamespace

    from independent_evaluation.design import inventory
    from independent_evaluation.evaluator import public_history
    from independent_evaluation.models import LOCK, load_models
    from independent_evaluation.prediction import predict
    from independent_evaluation.records import read
    from particle_filter.config import REVIEWED, load_variant
    from particle_filter.experiment import predict_variants
    from telemetry_sufficiency import plant

    slot = inventory("development")[0]
    history = public_history("development", slot.key)
    model = load_models(read(LOCK))
    expected = predict_variants(
        history,
        SimpleNamespace(
            closure=model.closure, likelihood=model.likelihood, cut_work_ns=model.work
        ),
        [load_variant(k) for k in REVIEWED],
        particles=8,
        pairs=1,
        seed=slot.draws.filter,
        forecast_seed=slot.draws.forecast,
    )

    def denied(*args, **kwargs):
        raise AssertionError("Private access")

    with monkeypatch.context() as guard:
        guard.setattr(builtins, "open", denied)
        guard.setattr(Path, "open", denied)
        guard.setattr(plant, "start_prefix", denied)
        guard.setattr(plant, "raw_tape", denied)
        first, _ = predict(history, slot.draws, model, particles=8, pairs=1)
        second, _ = predict(history, slot.draws, model, particles=8, pairs=1)
    assert first == second
    for name, value in expected.items():
        assert (
            first["predictions"][
                "ablated" if name == "regime-conditional-work" else name
            ]
            == value
        )
    assert len(first["predictions"]) == 8
    with pytest.raises(ValueError):
        predict(history[:-1], slot.draws, model)
    with pytest.raises(ValueError):
        predict([{"condition": "A"}, *history], slot.draws, model)


def test_final_budget_and_delay_are_used_at_every_inference_step(monkeypatch):
    from independent_evaluation.design import (
        NAMESPACE,
        PAIRS,
        PARTICLES,
        SIZE,
        inventory,
    )
    from independent_evaluation.evaluator import public_history
    from independent_evaluation.models import LOCK, load_models
    from independent_evaluation.prediction import predict
    from independent_evaluation.records import read
    from publication_delay.models import Delay

    assert (PARTICLES, PAIRS, NAMESPACE) == (2048, 256, "aims5701-pf-27-d2-v1")
    assert 3 * SIZE["independent"] * 4 * PAIRS == 307200
    lock = read(LOCK)
    model = load_models(lock)
    delay = model.likelihood.delay
    assert isinstance(delay, Delay) and delay.name == "D2"
    assert model.likelihood.designs[-1] is delay
    assert len(delay.laws) == len(delay.transforms) == 3
    assert [sum(lock["support"][z]) for z in "ABC"] == [9600, 2400, 2400]
    for law in delay.laws:
        assert (law.beta[:3] == 0).all()
        assert (np.diff(law.cutpoints) > 0).all()
    called = []
    original = Delay.probabilities

    def observe(self, x, feasible, *args, **kwargs):
        assert self is delay
        probs = original(self, x, feasible, *args, **kwargs)
        assert (probs[~feasible] == 0).all()
        called.append(len(x))
        return probs

    monkeypatch.setattr(Delay, "probabilities", observe)
    slot = inventory("development")[0]
    predict(
        public_history("development", slot.key), slot.draws, model, particles=8, pairs=1
    )
    assert len(called) == 3 * 12
