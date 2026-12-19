"""Held-out conditional publication-delay scores at known development states."""

import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
from time import perf_counter

import numpy as np

from particle_filter.validation.development import (
    development_inventory,
    model_digest,
    replay_root,
    training_samples,
)
from particle_filter.validation.emission_diagnostics import (
    fold_diagnostics,
    repeatable_discrepancies,
)
from simulator.observations import INTERVAL
from telemetry_sufficiency import CONDITIONS
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, read, save

from .comparison import paired, selection
from .models import delay_data, fit_delay


def diagnostics(keys, labels, age, observed, probs, uniforms, fold):
    width = len(labels) // len(keys)
    records = []
    cdf = probs.cumsum(axis=1)
    mass = probs[np.arange(len(labels)), observed]
    residual = cdf[np.arange(len(labels)), observed] - (1 - uniforms) * mass - 0.5
    for i, z in enumerate(labels):
        root, step = divmod(i, width)
        metrics = {
            f"delay_band_{j}_given_age_{age[i]}": (float(observed[i] == j), float(p))
            for j, p in enumerate(probs[i])
        }
        if step and labels[i - 1] == z:
            metrics["delay_lag1"] = (float(residual[i] * residual[i - 1]), 0.0)
        records.append((keys[root], "ABC"[z], step * INTERVAL, metrics))
    return fold_diagnostics(records, seed=570120261 + fold)


ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "particle_filter/results/issue-15/teacher"
NAMES = ("D0", "D1", "D2")


def verify_original(directory):
    expected = read(ORIGINAL / "interval-payload-digests.json")
    summary = read(directory / "summary.json")
    reference = read(ORIGINAL / "summary.json")
    for key in (
        "model_digest",
        "protocol_digest",
        "repeatable_discrepancies",
        "roots",
        "intervals",
    ):
        if summary[key] != reference[key]:
            raise ValueError("D0 historical evidence mismatch")
    results = {}
    for fold in range(5):
        name = f"fold-{fold}.json"
        actual = read(directory / name)
        retained = read(ORIGINAL / name)
        seconds = actual.pop("seconds")
        retained.pop("seconds")
        payload = f"intervals-{fold}.jsonl.gz"
        with gzip.open(directory / payload, "rb") as stream:
            digest = sha256(stream.read()).hexdigest()
        if (
            actual != retained
            or file_hash(ORIGINAL / name) != reference["fold_evidence"][str(fold)]
            or digest != expected[payload]
        ):
            raise ValueError("D0 interval or fold mismatch")
        results[str(fold)] = dict(
            seconds=seconds, interval_digest=digest, training=actual["training_digest"]
        )
    return dict(
        folds=results, elapsed_s=summary["seconds"], model=summary["model_digest"]
    )


def partition(roots, fold):
    train = [r for r in roots if r.fold != fold]
    held = [r for r in roots if r.fold == fold]
    expected = read(ORIGINAL / f"fold-{fold}.json")["training_digest"]
    actual = sha256("\n".join(sorted(r.key for r in train)).encode()).hexdigest()
    if (
        actual != expected
        or len({r.key for r in roots}) != 1200
        or len(train) != 960
        or len(held) != 240
        or any(sum(r.condition == z for r in held) != 80 for z in CONDITIONS)
    ):
        raise ValueError("Unrecognised development inventory")
    return train, held


def _support(data):
    report = {}
    for z, letter in enumerate("ABC"):
        selected = data.reg == z
        counts = np.bincount(data.observed[selected], minlength=9)
        roots = [
            int((selected & (data.observed == j)).reshape(-1, 12).any(axis=1).sum())
            for j in range(9)
        ]
        x = data.features[selected]
        report[letter] = dict(
            counts=counts.tolist(),
            roots=roots,
            constant=np.flatnonzero(np.ptp(x, axis=0) == 0).tolist(),
            centered_rank=int(np.linalg.matrix_rank(x - x.mean(axis=0))),
        )
    return report


def _fit_fold(fold, roots, replays, output):
    train, held = partition(roots, fold)
    training = delay_data(list(training_samples(replays[r.key] for r in train)))
    data = delay_data(list(training_samples(replays[r.key] for r in held)))
    keys = [r.key for r in held]
    age = data.features[:, -1].astype(int)
    uniforms = np.random.default_rng([57012502, fold]).random(len(age))
    report = dict(keys=keys, train=_support(training), held=_support(data), models={})
    evidence = dict(
        reg=data.reg, age=age, observed=data.observed, feasible=data.feasible
    )
    for name in NAMES:
        start = perf_counter()
        fitted = fit_delay(
            name, training.reg, training.features, training.observed, training.feasible
        )
        elapsed = perf_counter() - start
        probs = fitted.probabilities(
            fitted.matrix(data.reg, data.features), data.feasible
        )
        if (
            not np.isfinite(probs).all()
            or np.any(probs[~data.feasible])
            or not np.allclose(probs.sum(axis=1), 1, rtol=0, atol=1e-12)
            or np.any(probs[data.feasible] <= 0)
        ):
            raise ValueError(f"Invalid probability mass for {name}")
        evidence[name] = probs
        checks = diagnostics(keys, data.reg, age, data.observed, probs, uniforms, fold)
        if name == "D0":
            _check_original(fold, checks)
        parameters = json.loads(
            json.dumps(asdict(fitted), default=np.ndarray.tolist, allow_nan=False)
        )
        report["models"][name] = dict(
            seconds=elapsed, parameters=parameters, diagnostics=checks
        )
    np.savez_compressed(output / f"held-{fold}.npz", **evidence)
    save(output / f"fold-{fold}.json", report)


def _check_original(fold, checks):
    retained = read(ORIGINAL / f"fold-{fold}.json")["diagnostics"]
    for z, metrics in retained.items():
        for label, summary in metrics.items():
            if not label.startswith("delay_band"):
                continue
            for field, value in summary.items():
                actual = checks[z][label][field]
                if actual != value and (
                    value is None
                    or actual is None
                    or not np.allclose(actual, value, atol=1e-12, rtol=0)
                ):
                    raise ValueError(
                        f"Changed D0 calibration in {fold}/{z}/{label}/{field}"
                    )


def _summarise(output):
    reports = [read(output / f"fold-{f}.json") for f in range(5)]
    folds = []
    score = []
    regimes = []
    for f in range(5):
        with np.load(output / f"held-{f}.npz") as data:
            labels = data["reg"].reshape(240, 12)
            values = np.stack(
                [
                    np.log(data[name][np.arange(2880), data["observed"]])
                    for name in NAMES
                ],
                axis=-1,
            )
            score.append(values)
            regimes.append(data["reg"])
            differences = values[:, [1, 2, 2]] - values[:, [0, 0, 1]]
            folds.append((labels, differences.reshape(240, 12, 3)))
    estimates = paired(folds)
    qualified, preferred = selection(*estimates)
    summary = {}
    for i, name in enumerate(NAMES):
        metrics = [r["models"][name] for r in reports]
        flags = repeatable_discrepancies([m["diagnostics"] for m in metrics])
        values = np.concatenate(score)[:, i]
        labels = np.concatenate(regimes)
        summary[name] = dict(
            mean=float(values.mean()),
            regime={z: float(values[labels == j].mean()) for j, z in enumerate("ABC")},
            seconds=sum(m["seconds"] for m in metrics),
            delay_flags=[x for x in flags if x["quantity"].startswith("delay_band")],
            serial=[x for x in flags if x["quantity"] == "delay_lag1"],
        )
    original = read(ORIGINAL / "summary.json")["repeatable_discrepancies"]
    if summary["D0"]["delay_flags"] != [
        r for r in original if r["quantity"].startswith("delay_band")
    ]:
        raise ValueError("D0 repeated delay flags did not reproduce")
    return dict(
        candidates=summary,
        qualified=qualified,
        preferred=preferred,
        contrasts=dict(zip(("D1-D0", "D2-D0", "D2-D1"), estimates, strict=True)),
    )


def run(directory, output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    start = perf_counter()
    original = verify_original(directory)
    if model_digest() != original["model"]:
        raise ValueError("Frozen component drift")
    roots = development_inventory()
    with ProcessPoolExecutor(2) as pool:
        replays = dict(
            zip(
                (r.key for r in roots),
                pool.map(replay_root, roots, chunksize=5),
                strict=True,
            )
        )
        jobs = [pool.submit(_fit_fold, f, roots, replays, output) for f in range(5)]
        for job in jobs:
            job.result()
    result = _summarise(output)
    save(
        output / "summary.json",
        dict(
            **result,
            original=original,
            seconds=perf_counter() - start,
            evidence={p.name: file_hash(p) for p in output.iterdir()},
            source={p.name: file_hash(p) for p in Path(__file__).parent.glob("*.py")},
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("teacher", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.teacher, args.output)
