import pytest


def test_paired_statistics_preserve_negative_targets_and_flag_zero_variance():
    from independent_evaluation.analysis import analyse

    rows = []
    for z in "ABC":
        for j in range(2):

            def forecast(probability):
                return dict(
                    hold=probability,
                    promote=0.0,
                    regime_probabilities=[0, 1, 0],
                    mean_work_s=0.03,
                )

            rows.append(
                dict(
                    key=f"{z}{j}",
                    regime=z,
                    pending=j,
                    work_s=0.02,
                    hold=1,
                    promote=0,
                    predictions=dict(
                        full=forecast(1), history=forecast(j), ablated=forecast(0)
                    ),
                )
            )
    report, draws = analyse(rows, 0, dict.fromkeys("ABC", 0.02), "development")
    assert report["primary"]["gain"] == 0.5
    assert report["primary"]["variance"] == pytest.approx(1 / 12)
    assert report["ablation"]["interpretation"] == "degenerate"
    assert len(draws["primary"]) == 10000
    assert draws["ablation"] == [1.0] * 10000
    pop = report["populations"]["all"]
    assert pop["models"]["full"]["accuracy"] == pytest.approx(1 / 3)
    assert pop["models"]["full"]["posterior_work_rmse_s"] == pytest.approx(0.01)
    assert pop["models"]["full"]["calibration"]["low"]["hold"][9]["n"] == 3
    assert pop["regime_mean_rmse_s"] == 0
    with pytest.raises(ValueError):
        analyse(rows[:5], 0, dict.fromkeys("ABC", 0.02), "development")


def test_report_uses_first_trace_in_each_condition_and_labels_timing_only():
    from independent_evaluation.report import report

    traces = {
        z + "000": [dict(regime_probabilities=[1, 0, 0], mean_work_s=0.01)] * 12
        for z in "ABC"
    }
    metrics = dict(
        increment_mse=0.125,
        hold_brier=0.1,
        promote_brier=0.2,
        accuracy=0.75,
        regime_brier=0.3,
        posterior_work_rmse_s=0.042,
    )
    population = dict(
        models={
            k: metrics
            for k in (
                "full",
                "history",
                "age",
                "prior",
                "current",
                "ablated",
                "half-life-60",
                "half-life-240",
            )
        }
    )
    comparison = dict(
        gain=0.0,
        interval=[-0.04, 0.04],
        achieved_half_width=0.04,
        interpretation="inconclusive",
    )
    result = report(
        dict(
            primary=comparison,
            ablation=comparison,
            populations={z: population for z in ["all", "A", "B", "C"]},
        ),
        traces,
        "development",
    )
    assert "Timing only" in result["table"]
    assert "<svg" in result["traces"]
    assert "<svg" in result["scores"]
    assert "42.00" in result["table"]
    assert "inconclusive" in result["table"]


def test_reconstruction_frequencies_keep_regime_and_backlog_denominators():
    from independent_evaluation.analysis import reconstruction_counts

    rows = [
        dict(
            regime="C", pending=20, predictions={"ablated": {"cells": {"fallbacks": 2}}}
        ),
        dict(
            regime="B", pending=15, predictions={"ablated": {"cells": {"fallbacks": 1}}}
        ),
    ]
    cells = reconstruction_counts(rows, 15)
    assert cells["C"]["high"]["ablated"] == dict(fallbacks=2, pairs=256)
    assert cells["all"]["low"]["ablated"] == dict(fallbacks=1, pairs=256)
    assert cells["all"]["all"]["ablated"] == dict(fallbacks=3, pairs=512)


def test_bootstrap_audit_uses_separate_stream_without_replacing_primary():
    from independent_evaluation.analysis import audit_intervals
    from independent_evaluation.design import bootstrap_seed

    rows = [
        dict(
            key=f"{z}{i}",
            regime=z,
            hold=0,
            promote=0,
            predictions={
                m: dict(hold=0.0, promote=p)
                for m, p in (("history", i / 3), ("full", 0.5), ("ablated", 0.75))
            },
        )
        for i in range(4)
        for z in "ABC"
    ]
    audit = audit_intervals(rows, "development")
    assert audit["seed"] != bootstrap_seed("development")
    assert audit["intervals"]["ablation"] == [0.3125, 0.3125]
    assert audit["intervals"]["primary"][0] < 0 < audit["intervals"]["primary"][1]
