"""The extension must stay paired with the original 512-particle evidence."""

from pathlib import Path
import shutil

import pytest

from assess_extension import assess
from telemetry_sufficiency.custody import read, save

EXTENSION = Path(__file__).parent / "extension"


def test_extension_reproduces_summary_and_original_seed_variability():
    import json

    result = assess(EXTENSION / "panel")
    assert json.loads(json.dumps(result)) == read(EXTENSION / "summary.json")
    previous = read(EXTENSION.parent / "summary.json")["corrected"]["seed_rms"]
    assert result["seed_rms"][512] == previous["512"]


@pytest.mark.parametrize(
    "key,value",
    [
        ("seed", 0),
        ("slots", []),
        ("baseline_sha256", "unverified"),
        ("training_inventory_digests", []),
        ("stages", {}),
        ("particle_change", {}),
    ],
)
def test_extension_rejects_changed_pairings_and_incomplete_records(
    tmp_path, key, value
):
    panel = shutil.copytree(EXTENSION / "panel", tmp_path / "panel")
    path = panel / "convergence.json"
    save(path, read(path) | {key: value})
    with pytest.raises(ValueError, match="mismatch|complete filtering|disagrees"):
        assess(panel)
