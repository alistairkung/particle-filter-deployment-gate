"""Selection is governed by the per-condition state limits, not pooled RMS."""

from pathlib import Path
import time

import numpy as np
import pytest

import bounded_run
from particle_filter.validation.panel_execution import Panel, ResourceLimit
from telemetry_sufficiency.custody import read


@pytest.mark.parametrize(
    "first,second,candidate",
    [(0.0, None, 1024), (0.04, 0.0, 2048), (0.04, 0.04, None)],
)
def test_stops_at_first_pass_or_ceiling(
    monkeypatch, tmp_path, first, second, candidate
):
    # A change of .04 in B only passes a pooled check but fails the actual gate.
    states = np.array(read(bounded_run.PREVIOUS / "particles-1024.json")["states"])
    calls = []

    def measure(panel, n, estimate):
        calls.append(n)
        step = first if n == 2048 else second
        transfer = np.where(states[1, :, :, 0] > 0.5, step, -step)
        states[1, :, :, 0] -= transfer
        states[1, :, :, 1] += transfer
        return states.copy(), 1.0

    monkeypatch.setattr(bounded_run, "_measure", measure)
    report = dict(particle_change={}, state_candidate=None)
    panel = Panel(None, report, tmp_path, time.monotonic() + 60, bounded_run.run.SEED)
    bounded_run.compare(panel, bounded_run.reference())
    assert calls == ([2048] if second is None else [2048, 4096])
    assert report["state_candidate"] == candidate


def test_insufficient_time_stops_before_submitting_jobs(tmp_path):
    panel = Panel(None, {}, tmp_path, time.monotonic() + 1, bounded_run.run.SEED)
    with pytest.raises(ResourceLimit, match="particles-2048"):
        bounded_run.compare(panel, bounded_run.reference())


def test_retained_results_include_the_historical_failures_and_stop_on_schedule():
    import json
    from bounded_analysis import assess

    root = Path(__file__).parent
    results = assess(root / "bounded/panel")
    assert json.loads(json.dumps(results)) == read(root / "bounded/summary.json")
    original = read(root / "summary.json")["corrected"]
    extension = read(root / "extension/summary.json")
    for n in (128, 256, 512, 1024):
        source = extension if n == 1024 else original
        assert results["populations"][n]["seed_rms"] == source["seed_rms"][str(n)]
    for n in (256, 512, 1024):
        source = extension if n == 1024 else original["doublings"][str(n)]
        assert results["doublings"][n]["rms"] == source["rms"]
        assert not results["doublings"][n]["gate"]["passes"]


@pytest.mark.parametrize(
    "key,value",
    [
        ("seed", 0),
        ("previous_sha256", "unlinked"),
        ("stages", {}),
        ("filter_elapsed_s", 3601),
        ("state_candidate", 4096),
    ],
)
def test_rejects_changed_evidence(tmp_path, key, value):
    import shutil
    from bounded_analysis import assess
    from telemetry_sufficiency.custody import save

    folder = shutil.copytree(Path(__file__).parent / "bounded/panel", tmp_path / "copy")
    path = folder / "convergence.json"
    save(path, read(path) | {key: value})
    with pytest.raises(ValueError, match="mismatch|stages|filtering time|candidate"):
        assess(folder)


def test_inflight_timeout_stops_workers_and_keeps_completed_evidence(
    monkeypatch, tmp_path
):
    from types import SimpleNamespace
    from unittest.mock import MagicMock

    pool, executor, alarms = MagicMock(), MagicMock(), MagicMock()
    executor.return_value.__enter__.return_value = pool
    monkeypatch.setattr(bounded_run, "ProcessPoolExecutor", executor)
    monkeypatch.setattr(bounded_run, "signal", alarms)
    monkeypatch.setattr(bounded_run, "time", SimpleNamespace(monotonic=lambda: 0))

    # Use a matching environment without fitting models or starting workers.
    prior = {}

    def prepare(report):
        for key in ("workers", "python", "packages"):
            prior[key] = report[key]
        return [], []

    monkeypatch.setattr(bounded_run, "reference", lambda: prior)
    monkeypatch.setattr(bounded_run.run, "_prepare", prepare)
    monkeypatch.setattr(bounded_run.extend, "_check_inputs", lambda *_: None)

    def interrupt(panel, prior):
        panel.evidence("completed.json", [1])
        handler = alarms.signal.call_args.args[1]
        handler(alarms.SIGALRM, None)

    monkeypatch.setattr(bounded_run, "compare", interrupt)
    folder = tmp_path / "interrupted"
    bounded_run.investigate(folder)

    pool.kill_workers.assert_called_once_with()
    armed, cancelled = alarms.setitimer.call_args_list
    assert armed.args == (alarms.ITIMER_REAL, 3570)
    assert cancelled.args == (alarms.ITIMER_REAL, 0)
    alarms.signal.assert_called_with(alarms.SIGALRM, alarms.signal.return_value)
    report = read(folder / "convergence.json")
    assert report["status"] == "resource-limit"
    assert report["state_candidate"] is None
    assert "completed.json" in report["evidence_digests"]
    assert read(folder / "completed.json") == [1]
