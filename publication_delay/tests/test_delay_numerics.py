import numpy as np
import pytest


def test_numerical_preflight_ties_to_candidate_and_existing_draws():
    from publication_delay.numerics import inputs, seeds
    from particle_filter.validation.panel_execution import Panel

    roots, model = inputs()
    assert model == "D2"
    assert len(roots) == 36
    panel = Panel(None, {}, None, 0, 5701012)
    assert seeds(panel, "filter") == panel.seeds("filter", 4)
    panel.seed += 1
    with pytest.raises(ValueError):
        seeds(panel, "filter")


def test_state_thresholds_require_each_condition_and_record_seed_spread():
    from publication_delay.numerics import state_result

    first = np.zeros((3, 12, 4, 4))
    first[..., 0] = 1
    second = first.copy()
    second[1, :, :, 1] = 0.031
    second[1, :, :, 0] -= 0.031
    assert state_result(first, first)["change"]["passes"]
    result = state_result(first, second)
    assert not result["change"]["passes"]
    assert result["pooled_rms"][0] < 0.03
    assert result["change"]["B"]["regime_rms"][1] == pytest.approx(0.031)
    second[1, 1, 2, 3] = 0.1
    assert state_result(first, second)["rms_seed_sd"]["2048"][1][-1] > 0


def test_state_audit_requires_all_aligned_runs_and_preserves_repeats():
    from publication_delay.state_audit import aligned_mass

    steps = [
        dict(end_ns=end, regime_probabilities=[1.0, 0.0, 0.0])
        for end in range(-55_000_000_000, 1, 5_000_000_000)
    ]
    rows = [steps] * 144
    values = aligned_mass(rows)
    assert values.shape == (3, 12, 4, 12, 3)
    with pytest.raises(ValueError):
        aligned_mass(rows[:-1])
    with pytest.raises(ValueError):
        aligned_mass([steps[::-1], *rows[1:]])


def test_state_audit_rejects_missing_or_changed_evidence(tmp_path):
    from publication_delay.state_audit import check_files
    from telemetry_sufficiency.custody import file_hash

    with pytest.raises(ValueError):
        check_files(tmp_path, {})
    names = ["seeds.json"] + [
        f"{kind}-{n}.json" for n in (1024, 2048) for kind in ("steps", "particles")
    ]
    for name in names:
        (tmp_path / name).write_text("[]")
    hashes = {name: file_hash(tmp_path / name) for name in names}
    check_files(tmp_path, hashes)
    (tmp_path / names[-1]).write_text("[{}]")
    with pytest.raises(ValueError):
        check_files(tmp_path, hashes)
