"""Deterministic checks on the development risk comparison."""

import json
from pathlib import Path

import numpy as np
import pytest

from analyse import analyse, filter_seed_variance, forecast_change


def test_retained_panel_recomputes_the_reported_failures():
    results = Path(__file__).parent
    summary = analyse(results / "panel")
    for version in ("original", "corrected"):
        for check in summary[version]["doublings"].values():
            assert not check["gate"]["passes"]
    for check in summary["forecasts"]["fixed"].values():
        assert not check["passes"]
    assert json.loads(json.dumps(summary)) == json.loads(
        (results / "summary.json").read_text()
    )


def test_filter_covariance_centres_each_history_and_uses_sample_denominator():
    first = np.zeros((3, 12, 4, 3))
    first[:, 1:] = 0.5
    first[1, 0, :, 0] = [0, 0, 1, 1]
    result = filter_seed_variance(first, 1 - first)
    assert result["B"] == pytest.approx([-1 / 36, 0, 0])
    assert result["pooled"] == pytest.approx([-1 / 108, 0, 0])


def test_independent_risk_differences_keep_negative_cross_products_and_signed_loss():
    small = np.zeros((3, 12, 4, 3))
    first, second = small.copy(), small.copy()
    first[2, 0, 0] = [0.5, 0.25, -0.25]
    second[2, 0, 0] = [0.25, 0.5, 0.25]
    y = -np.ones((3, 12))
    change = forecast_change((small, first), (small, second), y)
    expected = np.array([0.125, 0.125, -0.0625])
    products = change["conditional_change_squared"]
    assert products["C"] == pytest.approx(expected / 48)
    assert products["pooled"] == pytest.approx(expected / 144)
    assert change["raw_rms"]["C"] == pytest.approx([0.5, 0.25, 0.25] / np.sqrt(48))
    assert change["loss"]["larger_minus_smaller_mse"] == pytest.approx(
        (0.75**2 - 1) / 144
    )
    assert change["repeat_loss"]["larger_minus_smaller_mse"] == pytest.approx(
        (1.25**2 - 1) / 144
    )
