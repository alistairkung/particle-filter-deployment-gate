from copy import deepcopy

import pytest

from independent_evaluation.evaluator import outcome, public_history
from independent_evaluation.records import digest
from independent_evaluation.tests.rehearsal import check_against_archive


def test_prior_development_archive_detects_wrong_history_or_branch():
    from dataclasses import asdict

    readings = public_history("development", "B003")
    history = [asdict(r) for r in readings]
    result = outcome("development", "B003", readings)
    record = {"B003": (history, result)}
    frozen = digest(record)
    check_against_archive(record)
    assert digest(record) == frozen
    changed = deepcopy(record)
    changed["B003"][1]["branches"]["promote"]["windows"][1]["eligible"] += 1
    with pytest.raises(ValueError):
        check_against_archive(changed)
    with pytest.raises(ValueError):
        check_against_archive({"A003": (history, result)})
