import numpy as np
import pytest


def test_conditional_calibration_keeps_nonempty_age_cells_and_signed_errors():
    from publication_delay.reporting import calibration

    evidence = dict(
        reg=np.array([1, 1, 0]), age=np.array([3, 3, 0]), observed=np.array([2, 3, 1])
    )
    p = np.zeros((3, 9))
    p[:, 1] = 1
    p[:2, 1:4] = [0, 0.8, 0.2]
    cells = calibration({**evidence, **dict.fromkeys(("D0", "D1", "D2"), p)})
    assert set(cells) == {("B", 3), ("A", 0)}
    cell = cells["B", 3]
    assert cell["n"] == 2
    assert cell["D1"]["error"][2] == pytest.approx(-0.3)
    assert cell["D0"]["tv"] == pytest.approx(0.3)


def test_report_rebuilds_from_out_of_fold_records_without_replacing_files(tmp_path):
    from publication_delay.reporting import render

    out = tmp_path / "report"
    render(out)
    assert "14,400" in (out / "APPENDIX.md").read_text()
    assert (out / "calibration.png").read_bytes().startswith(b"\x89PNG")
    assert (out / "scores.png").read_bytes().startswith(b"\x89PNG")
    with pytest.raises(FileExistsError):
        render(out)


def test_sequential_figure_uses_paired_slots_and_matches_observed_cut_hits(tmp_path):
    from publication_delay.reporting import cut_probabilities, discrimination

    values = cut_probabilities()
    assert values.shape == (2, 12)
    assert (values > 0.5).sum(axis=1).tolist() == [7, 8]
    discrimination(tmp_path / "cuts.png")
    with pytest.raises(FileExistsError):
        discrimination(tmp_path / "cuts.png")
