"""Prediction boundary. A fitted model, twelve readings and independent draws only."""

from dataclasses import asdict
from statistics import fmean
from time import perf_counter

from particle_filter.config import REVIEWED, load_variant
from particle_filter.filter import infer
from particle_filter.forecast import forecast
from simulator.config import SECOND
from simulator.observations import parse_history
from telemetry_sufficiency import methods

from .design import PAIRS, PARTICLES

VARIANTS = tuple(load_variant(name) for name in REVIEWED)


def public_readings(history):
    available = parse_history(history)
    if (
        len(history) != 12
        or len(available) != 12
        or any(r.available_at_ns != r.interval_end_ns for r in available)
    ):
        raise ValueError("Expected twelve immediate readings")
    return available


def direct_predictions(history, model):
    return {
        name: dict(
            hold=p["hold"],
            promote=p["promote"],
            increment=p["increment"],
            regime_probabilities=p["condition"],
            mean_work_s=p["unfinished"],
        )
        for name, p in methods.predict(model.direct, history).items()
    }


def predict(history, draws, model, *, particles=PARTICLES, pairs=PAIRS):
    history = public_readings(history)
    predictions = direct_predictions(history, model)
    posteriors = {}
    seconds = {}
    for variant in VARIANTS:
        half = variant.half_life
        if half not in posteriors:
            start = perf_counter()
            posteriors[half] = infer(
                history,
                model.closure,
                model.likelihood,
                particles=particles,
                half_life=half,
                seed=draws.filter,
            )
            seconds[f"filter-{half}"] = perf_counter() - start
        posterior = posteriors[half]
        name = "ablated" if variant.replace_cut_work else variant.name
        start = perf_counter()
        risk = forecast(
            posterior,
            model.closure,
            pairs=pairs,
            seed=draws.forecast,
            work_by_regime=model.work if variant.replace_cut_work else None,
        )
        seconds[f"forecast-{name}"] = perf_counter() - start
        probabilities = posterior.regime_probabilities
        work = posterior.mean_work_s
        if variant.replace_cut_work:
            work = sum(
                p * fmean(model.work[z]) / SECOND
                for z, p in zip("ABC", probabilities, strict=True)
            )
        predictions[name] = dict(
            cells=asdict(risk),
            hold=risk.hold,
            promote=risk.promote,
            increment=risk.delta,
            mean_work_s=work,
            regime_probabilities=probabilities,
        )
    traces = {str(h): [asdict(s) for s in p.steps] for h, p in posteriors.items()}
    return dict(predictions=predictions, traces=traces), seconds
