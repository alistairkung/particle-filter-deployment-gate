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


def test_budget_audit_permits_exactly_256_and_pairs_four_seeds_in_slot_order():
    from publication_delay.extension.continuation import candidate, assemble

    assert candidate() == 256
    first = [4 * i for i in range(36)]
    other = [i for i in range(144) if i % 4]
    assert assemble(first, other) == list(range(144))
    with pytest.raises(ValueError):
        assemble(first, other[:-1])


def test_compare_reference_and_candidate_on_shared_independent_bootstrap():
    from publication_delay.extension.scoring import paired_scores, reference

    rows = reference()
    for row in rows:
        p = row["predictions"]
        p["D0"] = p["full"]
        p["D0-ablated"] = p["ablated"]
    summary = paired_scores(rows)
    assert summary["primary"]["gain"] == pytest.approx(-0.002901, abs=0.000001)
    assert summary["ablation"]["gain"] == pytest.approx(0.000962, abs=0.000001)
    assert summary["D0_minus_D2"]["gain"] == 0
    assert summary["D0_minus_D2"]["interpretation"] == "degenerate"
    assert summary["D0_primary"] == summary["primary"]
    assert summary["D0_ablation"] == summary["ablation"]
    assert paired_scores(rows[::-1])["primary"] == summary["primary"]


def test_join_rejects_corrupt_paired_counts_or_state():
    from publication_delay.extension.scoring import estimates

    state = dict(
        mean_work_s=0.02,
        regime_probabilities=[0.0, 1.0, 0.0],
        regime_counts=[0, 2048, 0],
    )
    cells = dict(hold_only=1, promote_only=3, both=6, neither=246, fallbacks=0)
    p = estimates(cells, cells, state, [0.1, 0.2, 0.3])
    assert p["full"]["hold"] == 7 / 256
    assert p["full"]["promote"] == 9 / 256
    assert p["ablated"]["mean_work_s"] == 0.2
    for bad in (dict(cells, both=5), dict(cells, fallbacks=1)):
        with pytest.raises(ValueError):
            estimates(cells, bad, state, [0.1, 0.2, 0.3])
    with pytest.raises(ValueError):
        estimates(
            cells, cells, dict(state, regime_counts=[0, 1024, 0]), [0.1, 0.2, 0.3]
        )


def test_retained_forecast_and_figure_reconstruction(tmp_path):
    from publication_delay.extension.inputs import EXTENSION
    from publication_delay.extension.scoring import score
    from publication_delay.extension.figures import render
    from telemetry_sufficiency.custody import read

    folder = tmp_path / "scores"
    score(EXTENSION / "forecast", folder)
    for name in ("joined.json", "summary.json"):
        assert read(folder / name) == read(EXTENSION / "analysis" / name)
    render(tmp_path / "images")
    assert (tmp_path / "images/forecasts.png").read_bytes().startswith(b"\x89PNG")
