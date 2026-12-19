"""Sequential validation at the fixed #17 development histories and draws."""

import argparse
import json
import math
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from pathlib import Path
from time import perf_counter

import numpy as np

from particle_filter.filter import infer
from particle_filter.model.emission_families import OrdinalBands
from particle_filter.model.likelihood import _Design
from particle_filter.validation import development as dev
from particle_filter.validation.emission_diagnostics import (
    diagnostic_rows,
    fold_diagnostics,
    repeatable_discrepancies,
)
from particle_filter.validation.panel_execution import peak_rss_mib
from simulator.observations import INTERVAL
from telemetry_sufficiency.archive import protect_destination
from telemetry_sufficiency.custody import file_hash, read, save

from .known import ROOT, partition
from .models import Delay


def observed_log(rows):
    (mass,) = [
        p
        for key, (actual, p) in rows.items()
        if key.startswith("delay_band_") and actual
    ]
    if not 0 < mass <= 1 + 1e-12:
        raise ValueError("Invalid conditional delay mass")
    return math.log(mass)


def state_scores(rows):
    result = {}
    for group in ("all", "A", "B", "C"):
        members = [r for r in rows if group in ("all", r["condition"])]
        truth = np.array(["ABC".index(r["condition"]) for r in members])
        steps = [s for r in members for s in r["steps"]]
        cuts = [r["steps"][-1] for r in members]
        probabilities = np.array([s["regime_probabilities"] for s in cuts])
        work_errors = np.array(
            [r["steps"][-1]["mean_work_s"] - r["work"] for r in members]
        )
        if not np.isfinite(work_errors).all() or not np.allclose(
            probabilities.sum(axis=1), 1, atol=1e-12, rtol=0
        ):
            raise ValueError("Invalid cut state")
        nominal = truth < 2
        nominal_hits = probabilities[nominal, :2].argmax(axis=1) == truth[nominal]
        result[group] = dict(
            n=len(members),
            accuracy=float((probabilities.argmax(axis=1) == truth).mean()),
            nominal_hits=int(nominal_hits.sum()),
            nominal_count=len(nominal_hits),
            rmse_ms=float(np.sqrt(np.mean(work_errors**2)) * 1000),
            brier=float(
                np.mean(np.sum((probabilities - np.eye(3)[truth]) ** 2, axis=1))
            ),
            lost_at_cut=int(np.sum(probabilities[np.arange(len(members)), truth] == 0)),
            ess_median=float(np.median([s["ess"] for s in steps])),
            ess_min=min(s["ess"] for s in steps),
            max_weight=max(s["max_weight"] for s in steps),
            min_cut_ancestors=min(s["unique_ancestors"] for s in cuts),
            lost_after_onset=sum(
                int(s["regime_probabilities"]["ABC".index(r["condition"])] == 0)
                for r in members
                for s in r["steps"][-6:]
            ),
        )
    return result


def provisional(original, revised, interval):
    if interval[0] <= 0:
        return False
    for z in "ABC":
        before, after = original[z], revised[z]
        if (
            after["rmse_ms"] - before["rmse_ms"] > 10
            or after["brier"] - before["brier"] > 0.03
            or after["lost_at_cut"] >= 2
            and after["lost_at_cut"] > before["lost_at_cut"]
        ):
            return False
    return True


STUDY = ROOT / "particle_filter/results/issue-25"
KNOWN = STUDY / "known"
PREVIOUS = STUDY.parent / "issue-17/panel"


def fitted_delay(fold, name):
    entry = read(KNOWN / f"fold-{fold}.json")["models"][name]["parameters"]
    transforms = tuple(
        _Design(np.array(t["mean"]), np.array(t["scale"])) for t in entry["transforms"]
    )
    laws = tuple(
        OrdinalBands(**{k: np.array(v) for k, v in law.items()})
        for law in entry["laws"]
    )
    return Delay(name, transforms, laws)


def panel_inputs():
    receipt = read(PREVIOUS / "convergence.json")
    if receipt["model_digest"] != dev.model_digest():
        raise ValueError("Changed frozen model")
    for folder, files in (
        (PREVIOUS, receipt["evidence_digests"]),
        (KNOWN, read(KNOWN / "summary.json")["evidence"]),
    ):
        if any(file_hash(folder / name) != digest for name, digest in files.items()):
            raise ValueError("Changed prior evidence")
    roots = dev.development_inventory()
    allocated = dev.development_seeds(roots, 570112)
    panel = [r for r in roots if r.panel]
    seeds = [allocated[r.key] for r in panel]
    if seeds != read(PREVIOUS / "seeds.json") or [r.key for r in panel] != [
        r["root"] for r in receipt["slots"]
    ]:
        raise ValueError("Panel mismatch")
    return panel, seeds, read(PREVIOUS / "steps.json")


def paired_gain(before, after):
    groups = {z: [] for z in "ABC"}
    for a, b in zip(before, after, strict=True):
        if a["key"] != b["key"] or a["condition"] != b["condition"]:
            raise ValueError("Unpaired histories")
        groups[a["condition"]].append(np.mean(b["logs"]) - np.mean(a["logs"]))
    random = np.random.default_rng(57012503)
    samples = [
        random.choice(group, size=(10000, len(group))).mean(axis=1)
        for group in groups.values()
    ]
    return float(np.mean(list(groups.values()))), np.quantile(
        np.mean(samples, axis=0), [0.025, 0.975]
    ).tolist()


def development_fits():
    roots = dev.development_inventory()
    with ProcessPoolExecutor(6) as pool:
        replays = dict(
            zip(
                (r.key for r in roots),
                pool.map(dev.replay_root, roots, chunksize=4),
                strict=True,
            )
        )
        tasks = [
            pool.submit(dev.fit_fold, partition(roots, f)[0], replays) for f in range(5)
        ]
        fits = [task.result() for task in tasks]
    for f, fit in enumerate(fits):
        saved = fitted_delay(f, "D0")
        if json.dumps(
            asdict(fit.likelihood.delay), default=np.ndarray.tolist
        ) != json.dumps(asdict(saved.laws[0]), default=np.ndarray.tolist):
            raise ValueError("Changed training fit")
    return fits, replays


def initialise(fits):
    global _fits
    _fits = fits


def observe_root(task):
    root, seed, name, intervals = task
    start = perf_counter()
    fit = _fits[root.fold]
    likelihood = (
        fit.likelihood
        if name == "D0"
        else fitted_delay(root.fold, name).apply(fit.likelihood)
    )
    history = [i.reading for i in intervals]
    truth = {i.reading.interval_end_ns: i.regime for i in intervals}
    rng = np.random.default_rng([570112, seed, 1])
    records = []

    def observe(end, contexts, weights, marks, work):
        z = truth[end]
        metrics = diagnostic_rows(
            likelihood, contexts, history[len(records)], weights, fit.thresholds[z], rng
        )
        records.append((root.key, z, end - INTERVAL, metrics))

    posterior = infer(
        history,
        fit.closure,
        likelihood,
        particles=1024,
        half_life=120,
        seed=seed,
        on_prediction=observe,
    )
    steps = [asdict(step) for step in posterior.steps]
    return dict(
        key=root.key,
        fold=root.fold,
        condition=intervals[-1].regime,
        work=root.cut_work_s,
        steps=steps,
        logs=[observed_log(r[-1]) for r in records],
        records=records,
        seed=seed,
        worker_peak_mib=peak_rss_mib(),
        seconds=perf_counter() - start,
    )


def _summary(rows):
    diagnostics = [
        fold_diagnostics(
            [record for r in rows if r["fold"] == f for record in r["records"]],
            seed=570112 + f,
        )
        for f in range(5)
    ]
    return dict(
        scores=state_scores(rows),
        diagnostics=diagnostics,
        flags=repeatable_discrepancies(diagnostics),
        log=float(np.mean([r["logs"] for r in rows])),
        worker_seconds=sum(r["seconds"] for r in rows),
        peak_mib=max(r["worker_peak_mib"] for r in rows),
    )


def run(output):
    protect_destination(output)
    output.mkdir(parents=True, exist_ok=False)
    start = perf_counter()
    panel, seeds, original = panel_inputs()
    plan = read(KNOWN / "summary.json")
    fits, replays = development_fits()
    setup = perf_counter() - start
    results = {}
    with ProcessPoolExecutor(6, initializer=initialise, initargs=(fits,)) as pool:
        for name in ["D0", *plan["qualified"]]:
            jobs = [
                (root, seed, name, replays[root.key])
                for root, seed in zip(panel, seeds, strict=True)
            ]
            rows = []
            for slot, row in enumerate(pool.map(observe_root, jobs)):
                save(output / f"{name}-{slot:02}.json", row)
                if (
                    name == "D0"
                    and json.loads(json.dumps(row["steps"])) != original[slot]
                ):
                    raise ValueError(f"Cannot reproduce #17 slot {slot}")
                rows.append(row)
                print(name, len(rows), flush=True)
            results[name] = rows
    summaries = {name: _summary(rows) for name, rows in results.items()}
    for name in plan["qualified"]:
        gain, interval = paired_gain(results["D0"], results[name])
        summaries[name].update(
            gain=gain,
            interval=interval,
            provisional=name == plan["preferred"]
            and provisional(
                summaries["D0"]["scores"], summaries[name]["scores"], interval
            ),
        )
    save(
        output / "summary.json",
        dict(
            models=summaries,
            setup_s=setup,
            elapsed_s=perf_counter() - start,
            workers=6,
            driver=file_hash(__file__),
            evidence={p.name: file_hash(p) for p in output.iterdir()},
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
