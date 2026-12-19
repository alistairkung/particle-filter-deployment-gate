"""Fit from the complete development population once. Execution only reloads data."""

import json
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path
from time import perf_counter

import numpy as np

from particle_filter.model.emission_families import OrdinalBands
from particle_filter.model.likelihood import Emission, _Design
from particle_filter.model.physical import Boundary, Closure, Visit
from particle_filter.validation import development as dev
from publication_delay.models import Delay, delay_data, fit_delay
from telemetry_sufficiency.custody import file_hash
from telemetry_sufficiency.parquet_evidence import read_fit

from .records import digest, publish, read

RESULTS = Path(__file__).resolve().parents[1] / "particle_filter/results/issue-27"
LOCK = RESULTS / "models.json"
WORKERS = 6


@dataclass(frozen=True)
class Models:
    direct: dict
    likelihood: Emission
    closure: Closure
    work: dict
    median: float


def fit_development():
    roots = dev.development_inventory()
    with ProcessPoolExecutor(WORKERS) as pool:
        intervals = dict(
            zip((r.key for r in roots), pool.map(dev.replay_root, roots), strict=True)
        )
    fit = dev.fit_fold(roots, intervals)
    if len(roots) != 1200 or fit.likelihood.new_commits is None:
        raise ValueError("Expected full PR #18 development fit")
    data = delay_data(dev.training_samples(intervals.values()))
    delay = fit_delay("D2", data.reg, data.features, data.observed, data.feasible)
    support = _verify_delay(delay, data)
    donors = [[i.regime, asdict(i.end)] for r in roots for i in intervals[r.key]]
    # The shared development fitter also returns a historical delay fit. Drop
    # both its design and its law. Only the three D2 laws enter the lock.
    params = asdict(fit.likelihood)
    params["designs"] = params["designs"][:3]
    params["delay"] = asdict(delay)
    likelihood = json.loads(json.dumps(params, default=np.ndarray.tolist))
    components = dict(
        direct=read_fit(dev.DEVELOPMENT)["models"],
        likelihood=likelihood,
        donors=donors,
        work=fit.cut_work_ns,
        median=fit.backlog_median,
    )
    lock = dict(
        support=support,
        training=[r.key for r in roots],
        training_digest=fit.training_digest,
        source=dev.model_digest(),
        inputs={
            p.name: file_hash(p)
            for p in sorted(dev.DEVELOPMENT.iterdir())
            if p.suffix in (".json", ".parquet")
        },
        identities={k: digest(v) for k, v in components.items()},
        **components,
    )

    restored = load_models(lock)
    if _verify_delay(restored.likelihood.delay, data) != support:
        raise ValueError("Restored D2 training support differs")
    return lock


def _verify_delay(delay, data):
    x = delay.matrix(data.reg, data.features)
    probs = delay.probabilities(x, data.feasible)
    if (
        len(probs) != 14400
        or not np.isfinite(probs).all()
        or not (probs[~data.feasible] == 0).all()
        or not (probs[data.feasible] > 0).all()
        or not np.allclose(probs.sum(axis=1), 1, atol=1e-12, rtol=0)
    ):
        raise ValueError("Invalid delay probabilities")
    support = {}
    for i, z in enumerate("ABC"):
        observed = data.observed[data.reg == i]
        law = delay.laws[i]
        if (
            not np.array_equal(law.categories, np.unique(observed))
            or not (np.diff(law.cutpoints) > 0).all()
        ):
            raise ValueError("Unexpected delay categories or thresholds")
        support[z] = np.bincount(observed, minlength=probs.shape[1]).tolist()
    return support


def _design(d):
    return _Design(np.array(d["mean"]), np.array(d["scale"]))


def _bands(params):
    return OrdinalBands(**{name: np.array(value) for name, value in params.items()})


def load_models(lock):
    """Decode data only. Preserve donor order, parameter precision and ordinal indices."""
    for key in ("direct", "likelihood", "donors", "work", "median"):
        if digest(lock[key]) != lock["identities"][key]:
            raise ValueError(f"Changed fitted component {key}")
    params = lock["likelihood"]
    saved = params["delay"]
    if saved["name"] != "D2" or any(
        len(items) != 3
        for items in (params["designs"], saved["transforms"], saved["laws"])
    ):
        raise ValueError("Expected separate D2 transformations and ordinal laws")
    delay = Delay(
        "D2",
        tuple(map(_design, saved["transforms"])),
        tuple(map(_bands, saved["laws"])),
    )
    designs = (*map(_design, params["designs"]), delay)
    vectors = {
        key: np.array(params[key]) for key in ("marks", "hurdle", "nb", "new_commits")
    }
    likelihood = Emission(designs, age=_bands(params["age"]), delay=delay, **vectors)
    donors = (
        (
            z,
            Boundary(
                b["pending"],
                tuple(Visit(**v) for v in b["visits"]),
                b["phase"],
                b["ack_residual_ns"],
            ),
        )
        for z, b in lock["donors"]
    )
    return Models(
        lock["direct"], likelihood, Closure(donors), lock["work"], lock["median"]
    )


if __name__ == "__main__":
    start = perf_counter()
    fitted = fit_development()
    if LOCK.exists():
        if digest(fitted) != digest(read(LOCK)):
            raise ValueError("Development refit differs")
    else:
        publish(LOCK, fitted)
    print(digest(fitted), perf_counter() - start, flush=True)
