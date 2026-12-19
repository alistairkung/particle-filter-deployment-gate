"""Read-only receipt checks. Never acquire a release or call the independent path."""

from independent_evaluation.models import LOCK, RESULTS
from independent_evaluation.records import read
from independent_evaluation.release import THREADS, snapshot, verify_freeze
from telemetry_sufficiency.custody import file_hash


def test_reviewed_freeze_matches_development_rehearsal_and_executable(monkeypatch):
    for name in THREADS:
        monkeypatch.setenv(name, "1")
    record = read(RESULTS / "freeze.json")
    actual = snapshot()
    # Source checks must also run on other hosts. Production preflight
    # compares the entire snapshot, including the measured execution host.
    for field in ("host", "cpus"):
        actual[field] = record["snapshot"][field]
    verify_freeze(record, actual)
    assert actual == read(RESULTS / "rehearsal/manifest.json")["snapshot"]
    assert record["training"]["identities"] == read(LOCK)["identities"]
    for name, expected in record["evidence"].items():
        assert file_hash(RESULTS / name) == expected
    assert record["volume"] == dict(
        histories=300,
        methods=8,
        filter_runs=900,
        forecast_combinations=1200,
        forecast_pairs=307200,
        hypothetical_continuations=614400,
        evaluator_pairs=300,
    )
