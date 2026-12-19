import numpy as np
import pytest


def test_only_pending_and_age_band_receive_b_and_c_deviations():
    from publication_delay.models import interactions

    x = np.column_stack((np.eye(3), np.tile([11, 12, 13, 14, 15, 16, 17, 18], (3, 1))))
    expanded = interactions(x)
    np.testing.assert_array_equal(expanded[:, :11], x)
    np.testing.assert_array_equal(
        expanded[:, 11:], [[0, 0, 0, 0], [17, 18, 0, 0], [0, 0, 17, 18]]
    )


def test_separate_fits_are_invariant_to_changes_in_other_regimes_and_obey_masks():
    from publication_delay.models import fit_delay

    reg = np.repeat(np.arange(3), 18)
    x = np.tile(np.arange(18)[:, None], (3, 8)).astype(float)
    bands = np.tile([1, 2, 3], 18)
    legal = np.ones((54, 9), bool)
    legal[:, 0] = False
    fit = fit_delay("D2", reg, x, bands, legal)
    other = x.copy()
    other[reg == 2] *= 25
    revised = fit_delay("D2", reg, other, bands, legal)
    assert len(fit.laws) == 3
    for i in range(2):
        np.testing.assert_array_equal(fit.laws[i].beta, revised.laws[i].beta)
        np.testing.assert_array_equal(fit.laws[i].cutpoints, revised.laws[i].cutpoints)
        assert not np.any(fit.laws[i].beta[:3])
    assert fit.transforms[2].mean[0] == 8.5
    assert revised.transforms[2].mean[0] == 212.5
    for name in ("D0", "D1", "D2"):
        model = fit_delay(name, reg, x, bands, legal)
        legal[0, 1:3] = False
        probs = model.probabilities(model.matrix(reg, x), legal)
        np.testing.assert_allclose(probs.sum(axis=1), 1)
        assert np.all(probs[~legal] == 0)
        assert np.all(probs[legal] > 0)
        legal[0, 1:3] = True
    with pytest.raises(ValueError):
        fit_delay("D2", reg[:36], x[:36], bands[:36], legal[:36])


def test_delay_rows_follow_frozen_d0_and_leave_the_other_three_laws_unchanged():
    from particle_filter.model.likelihood import fit_emission
    from particle_filter.validation.development import training_samples
    from particle_filter.validation.development_replay import replay_development
    from publication_delay.models import delay_data, fit_delay
    from telemetry_sufficiency import CONDITIONS

    intervals = [replay_development(z, i) for z in CONDITIONS for i in range(4)]
    samples = list(training_samples(intervals))
    original = fit_emission(samples)
    data = delay_data(samples)
    assert len(data.observed) == 144
    d0 = fit_delay("D0", data.reg, data.features, data.observed, data.feasible)
    np.testing.assert_array_equal(d0.laws[0].beta, original.delay.beta)
    np.testing.assert_array_equal(d0.laws[0].cutpoints, original.delay.cutpoints)
    for name in ("D1", "D2"):
        fitted = fit_delay(name, data.reg, data.features, data.observed, data.feasible)
        updated = fitted.apply(original)
        for field in ("age", "marks", "nb", "hurdle", "new_commits"):
            assert getattr(updated, field) is getattr(original, field)
        p = fitted.probabilities(fitted.matrix(data.reg, data.features), data.feasible)
        p0 = d0.probabilities(d0.matrix(data.reg, data.features), data.feasible)
        for i in range(0, 144, 7):
            c, r = samples[i]
            j = data.observed[i]
            assert updated.log_likelihood(c, r) - original.log_likelihood(
                c, r
            ) == pytest.approx(np.log(p[i, j] / p0[i, j]), abs=1e-11)
