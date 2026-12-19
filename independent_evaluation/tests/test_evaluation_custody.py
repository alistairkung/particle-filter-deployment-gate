from copy import deepcopy
from dataclasses import asdict

import pytest

from independent_evaluation.design import inventory
from independent_evaluation.evaluator import public_history
from independent_evaluation.models import LOCK, load_models
from independent_evaluation.prediction import predict
from independent_evaluation.records import read


@pytest.fixture(scope="module")
def example():
    slot = inventory("development")[0]
    model = load_models(read(LOCK))
    history = public_history("development", slot.key)
    result, _ = predict(history, slot.draws, model, particles=8, pairs=1)
    return (
        slot,
        model,
        dict(slot=asdict(slot), history=[asdict(r) for r in history], **result),
    )


def test_integrity_requires_every_variant_and_exact_counts(example):
    from independent_evaluation.verify import check_prediction

    slot, model, row = example
    check_prediction(row, slot, model, particles=8, pairs=1)
    with pytest.raises(ValueError):
        check_prediction(row, slot, model)
    for mutate in [
        lambda r: r["predictions"].pop("half-life-60"),
        lambda r: r["predictions"]["full"]["cells"].update(both=2),
        lambda r: r["predictions"]["history"].update(promote=0.5),
        lambda r: r["predictions"]["ablated"].update(mean_work_s=float("nan")),
        lambda r: r["traces"]["240"].pop(),
        lambda r: r["traces"]["120"][0].update(regime_counts=[-1, 5, 4]),
        lambda r: r["traces"]["120"][0].update(unique_ancestors=0),
        lambda r: r["traces"]["120"][0].update(fallbacks=1.5),
        lambda r: r["traces"]["120"][-1].update(resampled=True),
        lambda r: r["traces"]["120"][-1].update(max_weight=1.2),
        lambda r: r["slot"].update(key="B099"),
        lambda r: r["history"][0].update(truth=0),
    ]:
        changed = deepcopy(row)
        mutate(changed)
        with pytest.raises(ValueError):
            check_prediction(changed, slot, model, particles=8, pairs=1)


def test_independent_deadline_reconstruction_rejects_altered_outcomes():
    from independent_evaluation.evaluator import outcome
    from independent_evaluation.verify import verify_outcome

    history = public_history("development", "C001")
    row = outcome("development", "C001", history)
    verify_outcome("development", "C001", history, row)
    row["branches"]["promote"]["windows"][0]["misses"] += 1
    with pytest.raises(ValueError):
        verify_outcome("development", "C001", history, row)


def test_resume_preserves_completed_slots_and_rejects_lost_or_extra_records(tmp_path):
    from independent_evaluation.run import Stage

    stage = Stage(tmp_path, "predictions", ["A000", "B000"], "fixture")
    assert stage.pending() == ["A000", "B000"]
    stage.save("B000", {"v": 1})
    resumed = Stage(tmp_path, "predictions", ["A000", "B000"], "fixture")
    assert resumed.pending() == ["A000"]
    with pytest.raises(ValueError):
        resumed.seal()
    with pytest.raises(FileExistsError):
        resumed.save("B000", {"v": 2})
    resumed.save("A000", {"v": 0})
    resumed.seal()
    assert resumed.pending() == []
    with pytest.raises(ValueError):
        Stage(tmp_path, "predictions", ["A000", "B000"], "changed").pending()
    (tmp_path / "predictions/B000.json").unlink()
    with pytest.raises(ValueError):
        resumed.pending()


def test_no_implicit_access_or_unreviewed_execution(tmp_path):
    from independent_evaluation.models import WORKERS
    from independent_evaluation.release import preflight, thread_settings

    assert WORKERS == 6
    with pytest.raises(ValueError):
        preflight("independent", None)
    with pytest.raises(ValueError):
        preflight("independent", "0" * 64)
    with pytest.raises(ValueError):
        thread_settings({"OMP_NUM_THREADS": "8"})


def test_execution_rejects_unbound_destination_before_running(tmp_path, monkeypatch):
    from independent_evaluation.release import THREADS

    for name in THREADS:
        monkeypatch.setenv(name, "1")
    from independent_evaluation.run import execute

    (tmp_path / "predictions").mkdir()
    with pytest.raises(ValueError, match="manifest"):
        execute("development", tmp_path, None)
    with pytest.raises(ValueError, match="owner"):
        execute("independent", tmp_path, None)


def test_unknown_panel_never_reaches_a_tape_even_in_verification(monkeypatch):
    from independent_evaluation import design, evaluator
    from independent_evaluation.verify import verify_outcome
    from simulator import workload

    def denied(*args, **kwargs):
        raise AssertionError("unexpected random draws")

    monkeypatch.setattr(evaluator, "primitive_tape", denied)
    monkeypatch.setattr(workload, "primitive_tape", denied)
    monkeypatch.setattr(design, "rng", denied)
    for panel in ("fixture-typo", "independent"):
        with pytest.raises(ValueError, match="release"):
            inventory(panel)
        with pytest.raises(ValueError, match="release"):
            evaluator.public_history(panel, "A000")
        with pytest.raises(ValueError, match="release"):
            evaluator.outcome(panel, "A000", ())
        with pytest.raises(ValueError, match="release"):
            verify_outcome(panel, "A000", (), {})


def test_development_cannot_write_into_prior_evidence_or_reserved_run(tmp_path):
    from independent_evaluation.models import RESULTS
    from independent_evaluation.run import check_destination

    link = tmp_path / "alias"
    link.symlink_to(RESULTS.parent / "issue-17")
    for path in (
        link / "new",
        RESULTS / "evaluation",
        RESULTS / "evaluation" / "new",
        RESULTS.parent / "development",
    ):
        with pytest.raises(ValueError):
            check_destination("development", path)
    check_destination("development", tmp_path / "new")


def test_worker_failure_drains_other_finished_results_before_raising():
    from concurrent.futures import Future

    from independent_evaluation.run import collect_jobs

    submitted = []

    def submit(key):
        submitted.append(key)
        job = Future()
        if key == "B":
            job.set_exception(ArithmeticError("fixture"))
        else:
            job.set_result(key.lower())
        return job

    saved = {}
    failures = []
    with pytest.raises(ArithmeticError):
        collect_jobs(list("ABCDEFGH"), submit, saved.__setitem__, failures)
    assert saved == {"A": "a", "C": "c", "D": "d", "E": "e", "F": "f"}
    assert submitted == list("ABCDEF")
    assert failures == [{"stage": "prediction", "key": "B", "error": "ArithmeticError"}]


def test_release_is_bound_to_exact_source_and_two_reviews():
    from independent_evaluation.release import verify_freeze

    snapshot = {"source": {"simulator/workload.py": "fixture"}}
    record = {
        "commit": "74f91bd7820a4bc3147d26da6df0a81dd6c04756",
        "tree": "ce6b661b2976a1d9a00e484c173d898a71355253",
        "reviews": {"engineering": "pass", "science": "pass"},
        "feasible": True,
        "snapshot": snapshot,
    }
    verify_freeze(record, snapshot)
    for key, value in (
        ("reviews", {"science": "pass"}),
        ("tree", "0" * 40),
        ("feasible", False),
        ("snapshot", {}),
    ):
        with pytest.raises(ValueError):
            verify_freeze({**record, key: value}, snapshot)


def test_completed_jobs_preserve_prior_checkpoint_after_interrupted_run(tmp_path):
    from concurrent.futures import Future

    from independent_evaluation.run import Stage, collect_jobs

    keys = ["A000", "B000", "C000"]
    stage = Stage(tmp_path, "predictions", keys, "fixed")

    def submit(key):
        job = Future()
        if key == "B000":
            job.set_exception(RuntimeError("fixture"))
        else:
            job.set_result(key)
        return job

    with pytest.raises(RuntimeError):
        collect_jobs(keys, submit, stage.save, [])
    pending = stage.pending()
    assert pending == ["B000"]
    first = (stage.folder / "A000.json").stat().st_ino
    stage.save(pending[0], "B000")
    assert not stage.pending()
    assert stage.seal() == stage.seal()
    assert (stage.folder / "A000.json").stat().st_ino == first


def test_source_check_rejects_shadow_packages_before_allocation(tmp_path):
    from independent_evaluation.release import check_imports

    with pytest.raises(ValueError, match="outside"):
        check_imports({"experiments.config": tmp_path / "experiments/config.py"})
    check_imports(
        {
            "experiments.config": LOCK.parents[3]
            / "feasibility_pilot/experiments/config.py"
        }
    )
