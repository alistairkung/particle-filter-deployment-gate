"""The comparison preserves root pairing and the development-only evidence boundary."""

import json
from pathlib import Path
import shutil

import numpy as np
import pytest

import compare
import evaluate
from telemetry_sufficiency.custody import file_hash, read, save

ROOT = Path(__file__).parent


def test_reproduce_development_summary_and_sample_sizes():
    result = evaluate.evaluate(ROOT / "panel")
    assert json.loads(json.dumps(result)) == read(ROOT / "summary.json")
    groups = result["comparison"]["populations"]
    for group, n in zip(("all", "A", "B", "C"), (36, 12, 12, 12), strict=True):
        assert groups[group]["n"] == n
        models = groups[group]["models"]
        assert set(models) == {"prior", "age", "current", "history", "full", "ablated"}
        for model in models.values():
            for action in ("hold", "promote"):
                bins = model["calibration"]
                assert sum(row["n"] for row in bins["all"][action]) == n
                assert (
                    sum(
                        row["n"]
                        for key in ("low", "high", "unavailable")
                        for row in bins[key][action]
                    )
                    == n
                )


def test_posterior_roundoff_is_distinct_from_missing_mass():
    assert evaluate._valid_mass([0, 0, 1.0000000000000009])
    for mass in ([0, 0, 1.001], [0.5, 0, 0.4], [-0.1, 0.1, 1], [0, np.nan, 1]):
        assert not evaluate._valid_mass(mass)


def test_shared_posterior_and_forecast_seeds(monkeypatch):
    from unittest.mock import MagicMock

    panel = MagicMock()
    panel.run.side_effect = [
        ([MagicMock(steps=[]) for _ in range(36)], 1),
        ([], 1),
        ([], 1),
    ]
    compare._predict(panel)
    filters, full, ablated = (call.args[2] for call in panel.run.call_args_list)
    assert len(filters) == len(full) == len(ablated) == 36
    for f, x, y in zip(filters, full, ablated, strict=True):
        assert f[0] == x[0] == y[0]
        assert f[2] == x[2] == y[2]
        assert x[1] is y[1] and x[3] == y[3] == 256
        assert x[4] is False and y[4] is True


@pytest.mark.parametrize(
    "file", ["full.json", "ablated.json", "seeds.json", "steps.json"]
)
def test_reject_invalid_records_even_with_new_file_hashes(tmp_path, file):
    panel = shutil.copytree(ROOT / "panel", tmp_path / "panel")
    values = read(panel / file)
    if file == "seeds.json":
        values.reverse()
    elif file == "steps.json":
        values[0][-1]["regime_probabilities"] = [0, 0, 0]
    elif file == "full.json":
        values[0]["both"] += 1
    else:
        values[0]["fallbacks"] = 1
    save(panel / file, values)
    report = read(panel / "convergence.json")
    report["evidence_digests"][file] = file_hash(panel / file)
    save(panel / "convergence.json", report)
    with pytest.raises(ValueError, match="cells|seeds|trace"):
        evaluate.evaluate(panel)
