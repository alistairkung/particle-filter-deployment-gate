import pytest


def test_prior_is_the_failed_study_and_frozen_inputs_match_all_folds():
    from publication_delay.extension.inputs import verify_prior, original_laws
    from publication_delay.panel import fitted_delay

    roots, draws = verify_prior()
    assert len(roots) == 36
    assert len(set(x for batch in draws for x in batch)) == 144
    for f, model in enumerate(original_laws()):
        assert model.new_commits is not None
        assert model.delay.beta.tolist() == fitted_delay(f, "D0").laws[0].beta.tolist()


def test_reuse_rejects_modified_prior(tmp_path):
    from publication_delay.extension.inputs import verify_prior

    (tmp_path / "state").mkdir()
    (tmp_path / "state/convergence.json").write_text("{}")
    with pytest.raises(ValueError, match="prior"):
        verify_prior(tmp_path)


def test_doubling_requires_all_components_in_each_condition():
    import numpy as np
    from publication_delay.extension.doubling import comparison

    x = np.zeros((3, 12, 4, 4))
    x[..., 0] = 1
    assert comparison(x, x)["candidate"] == 2048
    for j, size in ((1, 0.031), (3, 0.011)):
        y = x.copy()
        y[1, ..., j] = size
        if j == 1:
            y[1, ..., 0] -= size
        result = comparison(x, y)
        assert result["candidate"] is None
        assert result["pooled"][j] < size
    with pytest.raises(ValueError):
        comparison(x, x[:2])


def test_temporary_posterior_cache_round_trip_and_hash_check(tmp_path):
    from publication_delay.extension.doubling import cache, recover
    from particle_filter.filter import Posterior
    from particle_filter.model.physical import Boundary, Visit
    from simulator.observations import Reading

    cut = Posterior(
        0,
        ("B",),
        (Boundary(2, (Visit(1, 5),), "ack", 123),),
        (1.0,),
        Reading(-5000000000, 0, 0, 2, 0.3, 8.4, 0.06),
        (),
    )
    path = tmp_path / "cuts.gz"
    digest = cache(path, [cut])
    assert recover(path, digest) == [cut]
    with pytest.raises(FileExistsError):
        cache(path, [cut])
    with pytest.raises(ValueError):
        recover(path, "wrong")


def test_audit_reconstructs_the_failed_doubling_and_equal_count_controls():
    from publication_delay.extension.diagnostics import (
        describe,
        changes,
        original_panel,
    )
    from publication_delay.panel import STUDY, panel_inputs

    roots, _, _ = panel_inputs()
    before = describe(STUDY / "state", 1024, roots)
    after = describe(STUDY / "state", 2048, roots)
    reference = describe(original_panel(2048), 2048, roots)
    assert before["B"]["seed_sd"][1] == pytest.approx(0.03641, abs=0.00001)
    assert after["B"]["seed_sd"][1] == pytest.approx(0.01883, abs=0.00001)
    assert after["B"]["cut_absent"][1] == 0
    assert reference["all"]["n_runs"] == 144
    result = changes(STUDY / "state", STUDY / "state", 1024)
    assert result["change"]["B"]["regime_rms"][1] == pytest.approx(0.035190179)
    assert sum(result["b_share"][i] for i in (1, 3, 10)) == pytest.approx(
        0.6063, abs=0.001
    )
    assert result["candidate"] is None


def test_continuation_requires_a_verified_2048_nomination():
    from publication_delay.extension.sequential import eligible, screen

    assert len(eligible()) == 36
    state = dict(brier=0.1, rmse_ms=50, lost_at_cut=0)
    base = dict.fromkeys("ABC", state)
    assert screen(base, base, 0.02, [0.01, 0.04])
    assert not screen(base, base, -0.01, [0.01, 0.04])
    assert not screen(base, base, 0.02, [-0.01, 0.04])
    assert not screen(base, {**base, "B": dict(state, brier=0.14)}, 0.02, [0.01, 0.04])
    assert not screen(base, {**base, "C": dict(state, rmse_ms=61)}, 0.02, [0.01, 0.04])


def test_evidence_figures_are_exclusive_and_cover_both_doublings(tmp_path):
    from publication_delay.extension.figures import render

    folder = tmp_path / "figures"
    render(folder)
    for name in ("stability", "histories"):
        assert (folder / f"{name}.png").read_bytes().startswith(b"\x89PNG")
    with pytest.raises(FileExistsError):
        render(folder)
