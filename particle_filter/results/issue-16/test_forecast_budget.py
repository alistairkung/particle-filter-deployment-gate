"""Budget selection uses the joint pooled criterion before any loss comparison."""

import json
from pathlib import Path
import shutil

import numpy as np
import pytest

import forecast_analysis as analysis
import forecast_budget as study
from telemetry_sufficiency.custody import file_hash, read, save

BUNDLE = Path(__file__).parent / "forecast-budget"


@pytest.mark.parametrize(
    "failures,expected,counts",
    [
        (set(), 256, [256, 512]),
        ({256}, 512, [256, 512, 1024]),
        ({512}, None, [256, 512]),
        ({256, 512}, None, [256, 512]),
        ({256, 1024}, None, [256, 512, 1024]),
    ],
)
def test_both_variants_must_pass_two_adjacent_budgets(
    monkeypatch, failures, expected, counts
):
    calls = []

    def batch(panel, posteriors, name, purpose, k, rate, *, fixed, ablated):
        calls.append((purpose, ablated))
        assert fixed
        risks = np.zeros((3, 12, 4, 3))
        if ablated and k in failures:
            risks[:, :, :, 1:] = np.array([0, 0, 0.1, 0.1])[:, None]
        return risks, rate

    monkeypatch.setattr(study, "_batch", batch)
    panel = analysis.Panel(None, dict(seed_variation={}), None, 0, 0)
    assert study._select(panel, [])[0] == expected
    assert calls == [(f"fixed-K-{k}", a) for k in counts for a in (False, True)]
    assert (
        analysis._decision(
            {int(k): v for k, v in panel.report["seed_variation"].items()}
        )
        == expected
    )


def test_fixed_posterior_repeats_and_matched_variants(monkeypatch, tmp_path):
    panel = analysis.Panel(None, {"evidence_digests": {}}, tmp_path, 0, study.run.SEED)
    calls = []
    from particle_filter.forecast import Forecast

    def run(name, worker, jobs, *, estimate):
        calls.append(jobs)
        return [Forecast(0, 1, 0, 255, 0)] * 144, 1

    monkeypatch.setattr(panel, "run", run)
    for fixed, ablated in ((True, False), (True, True), (False, False)):
        study._batch(
            panel,
            list(range(144)),
            str(len(calls)),
            "fixed-K-256",
            256,
            60,
            fixed=fixed,
            ablated=ablated,
        )
    for i, (full, ablated, coupled) in enumerate(zip(*calls, strict=True)):
        assert full[1] == ablated[1] == 4 * (i // 4)
        assert full[2] == ablated[2] and full[4] is False and ablated[4] is True
        assert coupled[1] == i
    assert len({job[2] for job in calls[0]}) == 144


def test_independent_batch_errors_keep_their_sign():
    zero = np.zeros((3, 12, 4, 3))
    plus, minus = zero.copy(), zero.copy()
    plus[0, 0, 0, 2] = 0.25
    minus[0, 0, 0, 2] = -0.5
    result = analysis.conditional_loss_change(
        (zero, plus), (zero, minus), np.zeros((3, 12))
    )
    assert result["larger_minus_smaller_mse"] == pytest.approx(-0.125 / 144)
    assert result["seed_sd"] == pytest.approx(0.125 / 72)


def test_measured_result_reproduces():
    summary = analysis.assess(BUNDLE / "panel")
    assert json.loads(json.dumps(summary)) == read(BUNDLE / "summary.json")


@pytest.mark.parametrize(
    "filename", ["seeds.json", "cells-fixed-ablated-256.json", "particles-1024.json"]
)
def test_changes_even_with_recomputed_file_hash_are_detected(tmp_path, filename):
    folder = shutil.copytree(BUNDLE / "panel", tmp_path / "panel")
    path = folder / filename
    content = read(path)
    if filename == "seeds.json":
        content["fixed-K-256"][0][0] += 1
    elif filename.startswith("cells"):
        content[0]["both"] += 1
    else:
        content["states"][0][0][0][3] += 1
    save(path, content)
    report = read(folder / "convergence.json")
    report["evidence_digests"][filename] = file_hash(path)
    save(folder / "convergence.json", report)
    with pytest.raises(ValueError, match="seeds|counts|replay"):
        analysis.assess(folder)


def test_time_limit_preserves_partial_evidence_without_a_selection(
    monkeypatch, tmp_path
):
    from unittest.mock import MagicMock

    executor, pool, alarms = MagicMock(), MagicMock(), MagicMock()
    executor.return_value.__enter__.return_value = pool
    monkeypatch.setattr(study, "signal", alarms)
    monkeypatch.setattr(study, "ProcessPoolExecutor", executor)
    monkeypatch.setattr(study, "_prepare", lambda report: ([], []))

    def interrupt(panel):
        panel.evidence("partial.json", [1])
        alarms.signal.call_args.args[1](alarms.SIGALRM, None)

    monkeypatch.setattr(study, "_measure", interrupt)
    folder = tmp_path / "interrupted"
    study.investigate(folder)
    pool.kill_workers.assert_called_once_with()
    assert alarms.setitimer.call_args_list[0].args == (alarms.ITIMER_REAL, 21540)
    alarms.setitimer.assert_called_with(alarms.ITIMER_REAL, 0)
    alarms.signal.assert_called_with(alarms.SIGALRM, alarms.signal.return_value)
    report = read(folder / "convergence.json")
    assert report["status"] == "resource-limit" and report["decision"] == "INCONCLUSIVE"
    assert report["candidate_k"] is None and not report["sensitivity_complete"]
    assert read(folder / "partial.json") == [1]


@pytest.mark.parametrize("count", [None, -1, 257, True, 1.5])
def test_invalid_reconstruction_count_is_rejected(tmp_path, count):
    from analyse import risks_from_cells

    filename = "cells-fixed-full-256.json"
    rows = read(BUNDLE / "panel" / filename)
    if count is None:
        del rows[0]["fallbacks"]
    else:
        rows[0]["fallbacks"] = count
    save(tmp_path / filename, rows)
    with pytest.raises(ValueError, match="fallback count"):
        risks_from_cells(tmp_path, "fixed-full-256", 256)


def test_optional_third_budget_follows_512_in_report_order():
    checks = {"1024": {}, "256": {}, "512": {}}
    ordered = analysis._ordered_checks({"seed_variation": checks})
    assert [k for k, _ in ordered] == [256, 512, 1024]
