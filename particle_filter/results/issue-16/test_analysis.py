"""Deterministic checks on the development risk comparison."""

import json
from pathlib import Path
import shutil

import numpy as np
import pytest

from analyse import analyse, filter_seed_variance, forecast_change
from telemetry_sufficiency.custody import file_hash, read, save

RESULTS = Path(__file__).parent


def test_retained_panel_recomputes_the_reported_failures():
    summary = analyse(RESULTS / "panel")
    for version in ("original", "corrected"):
        for check in summary[version]["doublings"].values():
            assert not check["gate"]["passes"]
    for check in summary["forecasts"]["fixed"].values():
        assert not check["passes"]
    assert json.loads(json.dumps(summary)) == read(RESULTS / "summary.json")


def test_verification_replay_reproduces_every_original_data_file():
    initial = read(RESULTS / "first-pass.json")
    for name, expected in initial["evidence_digests"].items():
        assert file_hash(RESULTS / "panel" / name) == expected


@pytest.mark.parametrize(
    "key,value,reason",
    [
        ("source_digest", "wrong", "source_digest"),
        ("validation_sha256", "wrong", "validation_sha256"),
        ("stages", {}, "incomplete stage"),
        ("evidence_digests", {}, "Missing evidence digest"),
    ],
)
def test_analysis_rejects_unbound_evidence(tmp_path, key, value, reason):
    folder = shutil.copytree(RESULTS / "panel", tmp_path / "panel")
    receipt = folder / "convergence.json"
    save(receipt, read(receipt) | {key: value})
    with pytest.raises(ValueError, match=reason):
        analyse(folder)


@pytest.mark.parametrize(
    "name,reason",
    [
        ("steps-128.json", "Inconsistent filter updates"),
        ("cells-fixed-full-64.json", "Invalid paired counts"),
        ("fixed-full-64.json", "disagree with risks"),
    ],
)
def test_analysis_checks_contents_even_when_file_hash_matches(tmp_path, name, reason):
    folder = shutil.copytree(RESULTS / "panel", tmp_path / "panel")
    path = folder / name
    data = read(path)
    if name.startswith("steps"):
        data[0][-1]["resampled"] = True
    elif name.startswith("cells"):
        data[0]["both"] += 1
    else:
        data["risks"][0][0][0][0] += 1 / 64
    save(path, data)
    report = read(folder / "convergence.json")
    report["evidence_digests"][name] = file_hash(path)
    save(folder / "convergence.json", report)
    with pytest.raises(ValueError, match=reason):
        analyse(folder)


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
