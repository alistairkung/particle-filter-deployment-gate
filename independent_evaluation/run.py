"""Checkpoint stages bound to their run manifest and predecessor seal."""

import fcntl
import os
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from multiprocessing import get_context
from pathlib import Path
from statistics import fmean
from time import perf_counter, process_time
from uuid import uuid4

from particle_filter.validation.panel_execution import peak_rss_mib
from simulator.config import SECOND

from .analysis import analyse, audit_intervals
from .design import PAIRS, bootstrap_seed, inventory
from .evaluator import outcome, public_history
from .models import LOCK, RESULTS, WORKERS, load_models
from .prediction import predict, public_readings
from .records import digest, publish, read
from .release import preflight, released_run, thread_settings
from .streams import audit
from .verify import check_prediction, verify_outcome


def ensure(path, value):
    if path.exists():
        if digest(read(path)) != digest(value):
            raise ValueError(f"Changed evidence {path.name}")
    else:
        publish(path, value)


@dataclass(frozen=True)
class Stage:
    directory: Path
    name: str
    keys: list
    binding: str

    @property
    def folder(self):
        return self.directory / self.name

    @property
    def receipt(self):
        return self.directory / f"{self.name}.json"

    def save(self, key, data):
        if key not in self.keys or self.receipt.exists():
            raise ValueError("Unauthorised checkpoint")
        publish(
            self.folder / f"{key}.json", dict(key=key, binding=self.binding, data=data)
        )

    def load(self, key):
        envelope = read(self.folder / f"{key}.json")
        if envelope["key"] != key or envelope["binding"] != self.binding:
            raise ValueError("Misbound checkpoint")
        return envelope["data"]

    def pending(self):
        existing = {p.stem for p in self.folder.glob("*.json")}
        if existing.difference(self.keys):
            raise ValueError("Unexpected root")
        for key in existing:
            self.load(key)
        missing = [key for key in self.keys if key not in existing]
        if self.receipt.exists():
            self.seal()
        return missing

    def seal(self):
        if {p.stem for p in self.folder.glob("*.json")} != set(self.keys):
            raise ValueError("Incomplete inventory")
        hashes = {key: digest(self.load(key)) for key in self.keys}
        seal = dict(binding=self.binding, roots=hashes)
        ensure(self.receipt, seal)
        return digest(seal)


def _initialise(model):
    global _MODEL
    thread_settings(os.environ)
    _MODEL = model


def _forecast(history, draws):
    start = process_time()
    result, seconds = predict(history, draws, _MODEL)
    seconds["cpu"] = process_time() - start
    return result, seconds, peak_rss_mib()


def _failed(failures, stage, key, error):
    failures.append(dict(stage=stage, key=key, error=type(error).__name__))


def collect_jobs(keys, submit, save, failures):
    """Bound outstanding roots. Drain running jobs after a failure without replenishing."""
    outstanding = {}
    pending = iter(keys)
    failure = None
    while True:
        while failure is None and len(outstanding) < WORKERS:
            key = next(pending, None)
            if key is None:
                break
            try:
                outstanding[submit(key)] = key
            except Exception as error:
                _failed(failures, "prefix", key, error)
                failure = error
        if not outstanding:
            break
        if failure is not None:
            for job in list(outstanding):
                if job.cancel():
                    del outstanding[job]
            if not outstanding:
                break
        completed, _ = wait(outstanding, return_when=FIRST_COMPLETED)
        for job in completed:
            key = outstanding.pop(job)
            try:
                save(key, job.result())
            except Exception as error:
                _failed(failures, "prediction", key, error)
                if failure is None:
                    failure = error
    if failure is not None:
        raise failure


def _collect_predictions(stage, panel, slots, model, failures):
    missing = stage.pending()
    by_key = {slot.key: slot for slot in slots}
    histories = {}
    completed = len(slots) - len(missing)
    with ProcessPoolExecutor(
        WORKERS,
        mp_context=get_context("spawn"),
        initializer=_initialise,
        initargs=(model,),
    ) as pool:

        def submit(key):
            histories[key] = public_history(panel, key)
            return pool.submit(_forecast, histories[key], by_key[key].draws)

        def save(key, result):
            nonlocal completed
            results, seconds, rss = result
            slot = by_key[key]
            row = dict(
                slot=asdict(slot),
                history=[asdict(r) for r in histories.pop(key)],
                **results,
            )
            check_prediction(row, slot, model)
            stage.save(key, dict(row=row, seconds=seconds, worker_peak_mib=rss))
            completed += 1
            print("Predictions", completed, "of", len(slots), flush=True)

        collect_jobs(missing, submit, save, failures)
    for slot in slots:
        check_prediction(stage.load(slot.key)["row"], slot, model)
    return stage.seal()


def _collect_outcomes(stage, panel, predictions, failures):
    missing = stage.pending()
    for key in missing:
        history = public_readings(predictions.load(key)["row"]["history"])
        try:
            stage.save(key, outcome(panel, key, history))
        except Exception as error:
            _failed(failures, "outcome", key, error)
            raise
    return stage.seal()


def _reconstruct(panel, slots, model, predictions, outcomes, failures):
    rows = []
    prefixes, futures = set(), set()
    for slot in slots:
        prediction = predictions.load(slot.key)["row"]
        history = check_prediction(prediction, slot, model)
        truth = outcomes.load(slot.key)
        try:
            verify_outcome(panel, slot.key, history, truth)
        except Exception as error:
            _failed(failures, "verification", slot.key, error)
            raise
        branches = truth["branches"]
        prefixes.add(truth["prefix_digest"])
        futures.add(branches["hold"]["future_digest"])
        rows.append(
            dict(
                key=slot.key,
                regime=slot.key[0],
                work_s=truth["work_s"],
                pending=history[-1].pending_count,
                hold=branches["hold"]["breach"],
                promote=branches["promote"]["breach"],
                predictions=prediction["predictions"],
            )
        )
    if len(prefixes | futures) != 2 * len(slots):
        raise ValueError("Duplicated tape")
    return rows


def _resources(predictions):
    records = [predictions.load(key) for key in predictions.keys]
    seconds = {
        name: sum(r["seconds"][name] for r in records) for name in records[0]["seconds"]
    }
    pairs = sum(
        sum(c["cells"][k] for k in ("neither", "both", "hold_only", "promote_only"))
        for r in records
        for c in r["row"]["predictions"].values()
        if "cells" in c
    )
    if pairs != 4 * len(records) * PAIRS:
        raise ValueError("Unexpected forecast volume")
    return dict(
        worker_seconds=seconds,
        max_worker_peak_mib=max(r["worker_peak_mib"] for r in records),
        forecast_pairs=pairs,
        continuations=2 * pairs,
        actual_pairs=len(records),
    )


def _run(panel, directory, manifest, times, failures):
    model = load_models(read(LOCK))
    slots = inventory(panel)
    start = perf_counter()
    ensure(directory / "streams.json", audit(panel, slots))
    times["stream_audit_s"] = perf_counter() - start
    keys = [s.key for s in slots]
    predictions = Stage(directory, "predictions", keys, digest(manifest))
    start = perf_counter()
    prediction_seal = _collect_predictions(predictions, panel, slots, model, failures)
    times["prediction_s"] = perf_counter() - start
    start = perf_counter()
    outcomes = Stage(directory, "outcomes", keys, prediction_seal)
    outcome_seal = _collect_outcomes(outcomes, panel, predictions, failures)
    times["outcomes_s"] = perf_counter() - start
    start = perf_counter()
    rows = _reconstruct(panel, slots, model, predictions, outcomes, failures)
    if preflight(panel, manifest["freeze"]) != manifest["snapshot"]:
        raise ValueError("Run inputs changed before scoring")
    if predictions.seal() != prediction_seal or outcomes.seal() != outcome_seal:
        raise ValueError("Evidence changed during reconstruction")
    ensure(
        directory / "verified.json",
        dict(
            predictions=prediction_seal,
            outcomes=outcome_seal,
            rows=digest(rows),
            roots=len(rows),
        ),
    )
    times["verification_s"] = perf_counter() - start
    _score_and_report(panel, directory, rows, model, keys, predictions, times)
    return _resources(predictions)


def _score_and_report(panel, directory, rows, model, keys, predictions, times):
    start = perf_counter()
    means = {z: fmean(values) / SECOND for z, values in model.work.items()}
    summary, draws = analyse(rows, model.median, means, panel)
    ensure(directory / "bootstrap.json", dict(seed=bootstrap_seed(panel), draws=draws))
    ensure(directory / "summary.json", dict(panel=panel, **summary))
    ensure(directory / "bootstrap-audit.json", audit_intervals(rows, panel))
    times["scoring_s"] = perf_counter() - start
    start = perf_counter()
    from .report import report

    traces = {
        k: predictions.load(k)["row"]["traces"]["120"]
        for k in keys
        if k.endswith("000")
    }
    ensure(directory / "report.json", report(summary, traces, panel))
    times["report_s"] = perf_counter() - start


def check_destination(panel, directory):
    from telemetry_sufficiency.archive import protect_destination

    from .release import ROOT

    path = directory.resolve()
    protect_destination(path)
    if panel == "independent":
        if path != RESULTS / "evaluation":
            raise ValueError("Reserved output path required")
    elif path.is_relative_to(ROOT) and path not in (
        RESULTS / "benchmark",
        RESULTS / "rehearsal",
    ):
        raise ValueError("Choose a benchmark path outside retained evidence")
    if (
        path.exists()
        and not (path / "manifest.json").exists()
        and any(not f.name.startswith(".") for f in path.iterdir())
    ):
        raise ValueError("Expected manifest for resume")


def execute(panel, directory, authorisation):
    start = perf_counter()
    with released_run(panel, authorisation) as snapshot:
        check_destination(panel, directory)
        _execute_locked(panel, directory, authorisation, snapshot, start)


def _execute_locked(panel, directory, authorisation, snapshot, start):
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "manifest.json"
    if path.exists():
        prior = read(path)
        if (
            prior["snapshot"] != snapshot
            or prior["panel"] != panel
            or prior["freeze"] != authorisation
        ):
            raise ValueError("Changed manifest")
    with (directory / ".run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if not path.exists() and any(
            not p.name.startswith(".") for p in directory.iterdir()
        ):
            raise ValueError("Missing run manifest")
        manifest = dict(
            panel=panel,
            snapshot=snapshot,
            freeze=authorisation,
            inventory=[asdict(s) for s in inventory(panel)],
            bootstrap=bootstrap_seed(panel),
        )
        ensure(path, manifest)
        times = {}
        receipt = directory / "attempts" / f"{uuid4().hex}.json"
        status = dict(
            started=datetime.now(timezone.utc).isoformat(), seconds=times, failures=[]
        )
        try:
            status.update(_run(panel, directory, manifest, times, status["failures"]))
            status["complete"] = True
        except BaseException as error:
            status.update(complete=False, error=type(error).__name__)
            raise
        finally:
            status.update(
                elapsed_s=perf_counter() - start,
                parent_peak_mib=peak_rss_mib(),
                bytes=sum(
                    p.stat().st_size for p in directory.rglob("*") if p.is_file()
                ),
            )
            publish(receipt, status)
        print(
            "Verified",
            len(manifest["inventory"]),
            "roots in",
            round(status["elapsed_s"], 1),
            "s",
        )
