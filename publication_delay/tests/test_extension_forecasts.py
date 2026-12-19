import pytest


def test_checks_both_budgets_and_both_variants_without_promoting_512():
    from publication_delay.extension.budget import selected

    fixed = {
        k: {v: {"passes": True} for v in ("full", "ablated")} for k in ("256", "512")
    }
    assert selected(fixed) == 256
    for k in fixed:
        for variant in fixed[k]:
            fixed[k][variant]["passes"] = False
            assert selected(fixed) is None
            fixed[k][variant]["passes"] = True
    with pytest.raises(ValueError):
        selected({"256": fixed["256"]})


def test_misaligned_cut_and_incomplete_trace_are_rejected():
    from publication_delay.extension.budget import validate_cut
    from particle_filter.filter import Posterior, Update
    from particle_filter.model.physical import Boundary
    from dataclasses import asdict, replace
    import json

    trace = Update(0, (0,), 2, 0.5, False, 2, (1, 1, 0), 0, (0.5, 0.5, 0.0), 0.0)
    cut = Posterior(0, ("A", "B"), (Boundary(), Boundary()), (0.5, 0.5), None, (trace,))
    expected = json.loads(json.dumps([asdict(trace)]))
    validate_cut(cut, expected, 2, None)
    for bad in (
        replace(cut, weights=(0.1, 0.9)),
        replace(cut, steps=()),
        replace(cut, regimes=("B", "B")),
    ):
        with pytest.raises(ValueError):
            validate_cut(bad, expected, 2, None)
    with pytest.raises(ValueError):
        validate_cut(cut, expected, 3, None)


def test_budget_preflight_proves_earlier_decisions():
    from publication_delay.extension.budget import allowed, forecast_seeds

    assert len(allowed()) == 36
    groups = forecast_seeds()
    assert (
        len({s for rows in groups.values() for batch in rows for s in batch}) == 5 * 144
    )


def test_reconstruct_fixed_forecast_noise_and_reject_missing_pair(tmp_path):
    from publication_delay.extension.forecast_audit import fixed_checks
    from telemetry_sufficiency.custody import save

    for k in (256, 512):
        for method in ("full", "ablated"):
            rows = [
                dict(
                    hold_only=i % 2 * k // 8,
                    promote_only=0,
                    both=0,
                    neither=k - i % 2 * k // 8,
                    fallbacks=0,
                )
                for i in range(144)
            ]
            save(tmp_path / f"cells-fixed-{method}-{k}.json", rows)
    checks = fixed_checks(tmp_path)
    assert checks["256"]["full"]["increment_variance"] == pytest.approx(1 / 192)
    assert not checks["512"]["ablated"]["passes"]
    rows[0]["neither"] -= 1
    save(tmp_path / "cells-fixed-ablated-512.json", rows)
    with pytest.raises(ValueError):
        fixed_checks(tmp_path)
