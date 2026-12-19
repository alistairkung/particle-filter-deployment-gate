import json

from recheck import ARCHIVE, read


def test_exports_keep_population_boundaries_and_empty_bins():
    import exhibits

    scores = read(ARCHIVE / "summary.json")
    independent = list(exhibits.score_rows(scores))
    assert len(independent) == 32
    assert [r["n"] for r in independent].count(300) == 8
    assert all(r["method"] != "D0" for r in independent)
    bins = list(exhibits.calibration_rows(scores))
    assert len(bins) == 2560
    assert sum(r["n"] for r in bins if r["backlog"] == "unavailable") == 0
    assert all(r["prediction"] is None for r in bins if not r["n"])
    development = json.loads((exhibits.DEV / "summary.json").read_text())
    assert development["comparison"]["populations"]["all"]["n"] == 36
