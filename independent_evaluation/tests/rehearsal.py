"""Exercise development recovery in scratch space and compare with the prior archive."""

import json
import sys
from collections import defaultdict
from contextlib import redirect_stdout
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

from independent_evaluation.design import inventory
from independent_evaluation.models import RESULTS
from independent_evaluation.records import digest, read
from independent_evaluation.run import execute
from particle_filter.validation.development import DEVELOPMENT, development_inventory
from telemetry_sufficiency.parquet_evidence import rows


def check_against_archive(records):
    roots = development_inventory()
    panel = {
        f"{letter}{r.index:03}": r
        for letter, condition in zip("ABC", ("reference", "contention", "publisher"))
        for r in roots
        if r.condition == condition and r.panel
    }
    histories = defaultdict(list)
    for row in rows(DEVELOPMENT, "observations"):
        key = row.pop("key")
        histories[key].append(row)
    branches = {}
    for branch in rows(DEVELOPMENT, "branches"):
        key = branch.pop("key"), branch.pop("branch")
        branches[key] = dict(branch, windows=[])
    for window in rows(DEVELOPMENT, "windows"):
        windows = branches[window.pop("key"), window.pop("branch")]["windows"]
        if window.pop("window_index") != len(windows):
            raise ValueError("Unexpected development window order")
        windows.append(window)
    for slot, (history, truth) in records.items():
        root = panel[slot]
        if history != histories[root.key] or truth["work_s"] != root.cut_work_s:
            raise ValueError("Development history or cut mismatch")
        for action in ("hold", "promote"):
            if truth["branches"][action] != branches[root.key, action]:
                raise ValueError("Development branch mismatch")


def _prediction(directory, key):
    return read(directory / "predictions" / f"{key}.json")["data"]["row"]


def _outcome(directory, key):
    return read(directory / "outcomes" / f"{key}.json")["data"]


def verify_recovery(scratch):
    source = RESULTS / "rehearsal"
    keys = [slot.key for slot in inventory("development")]
    records = {
        key: (_prediction(source, key)["history"], _outcome(source, key))
        for key in keys
    }
    check_against_archive(records)

    # Recreate a stop after 35 predictions. Timing changes a new checkpoint's
    # envelope, so compare rows and outcomes separately from their parent seals.
    copyfile(source / "manifest.json", scratch / "manifest.json")
    (scratch / "predictions").mkdir()
    preserved = {}
    for key in keys[:-1]:
        relative = Path("predictions") / f"{key}.json"
        path = scratch / relative
        copyfile(source / relative, path)
        preserved[path] = path.stat().st_ino
    execute("development", scratch, None)
    if any(path.stat().st_ino != inode for path, inode in preserved.items()):
        raise ValueError("Existing checkpoint replaced")
    for key in keys:
        if _prediction(source, key) != _prediction(scratch, key):
            raise ValueError("Prediction replay mismatch")
        if _outcome(source, key) != _outcome(scratch, key):
            raise ValueError("Outcome replay mismatch")
    artifacts = {}
    for name in ("streams", "bootstrap", "bootstrap-audit", "summary", "report"):
        original = read(source / f"{name}.json")
        if read(scratch / f"{name}.json") != original:
            raise ValueError(f"Recovery mismatch in {name}")
        artifacts[name] = digest(original)
    if (
        read(source / "verified.json")["rows"]
        != read(scratch / "verified.json")["rows"]
    ):
        raise ValueError("Joined data differ")
    return dict(
        development_histories=len(keys),
        preserved_predictions=len(preserved),
        repeated_prediction=keys[-1],
        matched_action_windows=len(keys) * 8,
        identical_payloads=artifacts,
    )


if __name__ == "__main__":
    with TemporaryDirectory() as directory, redirect_stdout(sys.stderr):
        receipt = verify_recovery(Path(directory))
    print(json.dumps(receipt, indent=2, sort_keys=True))
