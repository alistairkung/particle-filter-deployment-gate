"""Small fixtures for the independent reconstruction of the sealed results."""

from types import SimpleNamespace

import pytest

import recheck


def test_hold_only_forecasts_preserve_negative_increments():
    cells = dict(hold_only=130, both=1, promote_only=4, neither=121, fallbacks=0)
    assert recheck.risks(cells) == (131 / 256, 5 / 256, -126 / 256)
    with pytest.raises(ValueError):
        recheck.risks({**cells, "neither": 120})


def test_windows_use_deadlines_and_strict_miss_fraction():
    def write(tick, delay):
        return SimpleNamespace(arrival=tick, eligible=True, commit=tick + delay)

    rows = [write(29_750_000_000, 250_000_000) for _ in range(19)]
    rows.append(write(29_750_000_000, 250_000_001))
    rows.append(write(119_750_000_001, 990_000_000))
    windows, breach = recheck.endpoint(rows)
    assert windows[0] == dict(eligible=20, misses=1)
    assert breach == 0 and windows[-1]["eligible"] == 0
    rows.append(write(29_750_000_001, 250_000_001))
    assert recheck.endpoint(rows)[1] == 1


def test_contrast_sign_and_degenerate_cases():
    assert recheck.direction([0.0, 0.2], 0.01) == "inconclusive"
    assert recheck.direction([0.1, 0.2], 0.0) == "degenerate"
    assert recheck.direction([-0.2, -0.1], 0.01) == "favours comparator"
    assert recheck.direction([0.1, 0.2], 0.01) == "favours full PF"


def test_replay_cannot_expand_the_population(monkeypatch):
    def unexpected(*args, **kwargs):
        raise AssertionError("new simulation")

    monkeypatch.setattr(recheck, "primitive_tape", unexpected)
    with pytest.raises(ValueError, match="inventory"):
        recheck.replay("A100", [], {})


def test_altered_envelope_stops_reconstruction(tmp_path):
    record = tmp_path / "row.json"
    record.write_text('{"sha256":"wrong","payload":{"hold":1}}')
    with pytest.raises(ValueError, match="row.json"):
        recheck.read(record)
