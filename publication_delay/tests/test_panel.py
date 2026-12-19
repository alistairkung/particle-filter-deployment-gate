import numpy as np
import pytest


def test_sequential_log_probability_conditions_on_actual_age_and_delay():
    from publication_delay.panel import observed_log

    rows = {
        "age_band_2": (1, 0.7),
        "delay_band_1_given_age_2": (0, 0.8),
        "delay_band_2_given_age_2": (1, 0.2),
    }
    assert observed_log(rows) == pytest.approx(np.log(0.2))
    with pytest.raises(ValueError):
        observed_log({"delay_band_1_given_age_1": (1, 0.0)})


def test_state_comparison_checks_each_condition_and_true_cut_support():
    from publication_delay.panel import provisional, state_scores

    rows = []
    for z in range(3):
        for i in range(2):
            p = np.eye(3)[z].tolist()
            rows.append(
                dict(
                    condition="ABC"[z],
                    work=0.05,
                    steps=[
                        dict(
                            regime_probabilities=p,
                            mean_work_s=0.04,
                            ess=250,
                            unique_ancestors=22,
                            max_weight=0.03,
                        )
                    ]
                    * 12,
                )
            )
    result = state_scores(rows)
    assert result["all"]["accuracy"] == 1
    assert result["B"]["rmse_ms"] == pytest.approx(10.0)
    assert result["A"]["brier"] == 0
    assert provisional(result, result, [0.01, 0.05])
    assert not provisional(result, result, [-0.01, 0.05])
    other = state_scores(rows)
    for field, value in (("rmse_ms", 22.0), ("brier", 0.031), ("lost_at_cut", 2)):
        revised = {**other, "B": {**other["B"], field: value}}
        assert not provisional(result, revised, [0.01, 0.05])


def test_candidate_reloads_saved_fold_fits_and_paired_d0_traces():
    from publication_delay.panel import fitted_delay, panel_inputs

    roots, seeds, steps = panel_inputs()
    assert len(roots) == len(seeds) == len(steps) == 36
    assert len(set(seeds)) == 36
    for name, count in (("D0", 1), ("D2", 3)):
        fit = fitted_delay(0, name)
        assert len(fit.laws) == count
        assert all(np.all(np.diff(law.cutpoints) > 0) for law in fit.laws)


def test_paired_validation_preserves_root_level_variation():
    from publication_delay.panel import paired_gain

    rows = [
        dict(condition=z, key=f"{z}{i}", logs=[0.0] * 12)
        for z in "ABC"
        for i in range(2)
    ]
    changed = [dict(r, logs=[-1.0] * 12) for r in rows]
    assert paired_gain(rows, changed) == (-1.0, [-1.0, -1.0])
    with pytest.raises(ValueError):
        paired_gain(rows, changed[::-1])


def test_audit_requires_positive_gain_and_separates_flag_bootstrap():
    from publication_delay.audit import confirmed, flag_seed

    assert not confirmed(
        dict(gain=float("nan"), interval=[0.01, 0.03], provisional=True)
    )
    assert not confirmed(dict(gain=0.0, interval=[0.01, 0.03], provisional=True))
    assert confirmed(dict(gain=0.02, interval=[0.01, 0.03], provisional=True))
    seeds = [flag_seed(f) for f in range(5)]
    assert len(set(seeds)) == 5
    assert not set(seeds).intersection({570112, 57012501, 57012503})


def test_audit_requires_completed_traces_before_assessing_selection(tmp_path):
    from publication_delay.audit import audit

    with pytest.raises(FileNotFoundError):
        audit(tmp_path)


def test_audit_rejects_mislabelled_prediction_records_even_with_updated_digest(
    tmp_path,
):
    from shutil import copytree

    from publication_delay.audit import audit
    from publication_delay.panel import STUDY
    from telemetry_sufficiency.custody import file_hash, read, save

    folder = copytree(STUDY / "panel", tmp_path / "panel")
    assert audit(folder) == read(STUDY / "audit.json")
    row = folder / "D2-12.json"
    data = read(row)
    data["records"][-1][1] = "A"
    save(row, data)
    receipt = read(folder / "summary.json")
    receipt["evidence"][row.name] = file_hash(row)
    save(folder / "summary.json", receipt)
    with pytest.raises(ValueError, match="alignment"):
        audit(folder)


def test_audit_rejects_partial_digest_inventory(tmp_path):
    from shutil import copytree

    from publication_delay.audit import audit
    from publication_delay.panel import STUDY
    from telemetry_sufficiency.custody import read, save

    folder = copytree(STUDY / "panel", tmp_path / "panel")
    receipt = read(folder / "summary.json")
    del receipt["evidence"]["D2-27.json"]
    save(folder / "summary.json", receipt)
    with pytest.raises(ValueError, match="inventory"):
        audit(folder)
