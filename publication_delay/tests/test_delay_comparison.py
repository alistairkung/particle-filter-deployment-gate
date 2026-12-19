import numpy as np
import pytest


def test_selection_requires_size_certainty_folds_and_condition_guard():
    from publication_delay.comparison import selection

    def result(mean=0.02, bound=0.01, folds=4, worst=0.0):
        return dict(
            mean=mean,
            simultaneous=[bound, 0.05],
            positive_folds=folds,
            regime={"A": worst, "B": 0.02, "C": 0.05},
        )

    for failed in (
        result(0.009),
        result(bound=0),
        result(folds=3),
        result(worst=-0.011),
    ):
        assert selection(failed, failed, result()) == ([], "D0")
    assert selection(result(), result(), result(0.001)) == (["D1", "D2"], "D1")
    assert selection(result(), result(), result()) == (["D1", "D2"], "D2")
    assert selection(result(0.005), result(), result()) == (["D2"], "D2")


def test_root_bootstrap_keeps_fold_condition_and_all_twelve_readings_paired():
    from publication_delay.comparison import paired

    folds = []
    for fold in range(5):
        gains = np.array(
            [[1.0] * 12, [-1.0] * 12, [2.0] * 12, [2.0] * 12, [3.0] * 12, [3.0] * 12]
        )
        regime = np.array(
            [[0] * 12] * 2 + [[0] * 6 + [1] * 6] * 2 + [[0] * 6 + [2] * 6] * 2
        )
        folds.append((regime, np.stack([gains, 2 * gains, gains], axis=-1)))
    first = paired(folds)
    assert first == paired(folds)
    assert first[0]["mean"] == pytest.approx(5 / 3)
    assert first[0]["regime"] == {"A": 1.25, "B": 2.0, "C": 3.0}
    assert first[0]["interval"] == pytest.approx([1.4666666667, 1.8666666667])
    assert first[1]["interval"] == pytest.approx(2 * np.array(first[0]["interval"]))


def test_held_out_delay_cells_reproduce_direction_and_preserve_lag_pairs():
    from publication_delay.known import diagnostics

    roots = ["r1", "r2"]
    labels = np.array([0] * 4)
    age = np.array([3, 3, 3, 3])
    probs = np.zeros((4, 9))
    probs[:, 1:3] = [0.8, 0.2]
    observed = np.array([2, 2, 1, 1])
    report = diagnostics(roots, labels, age, observed, probs, np.full(4, 0.5), 0)
    cell = report["A"]["delay_band_2_given_age_3"]
    assert cell["roots"] == 2 and cell["observations"] == 4
    assert cell["observed"] == 0.5 and cell["predicted"] == 0.2
    assert report["A"]["delay_lag1"]["observed"] == pytest.approx((0.4**2 + 0.1**2) / 2)


def test_original_reproduction_check_rejects_missing_baseline(tmp_path):
    from publication_delay.known import verify_original

    with pytest.raises(FileNotFoundError):
        verify_original(tmp_path)


def test_designated_train_and_validation_inventory_and_no_overwrite(tmp_path):
    from particle_filter.validation.development import development_inventory
    from publication_delay.known import partition, run

    roots = development_inventory()
    received = []
    for fold in range(5):
        train, held = partition(roots, fold)
        assert len(train) == 960 and len(held) == 240
        assert set(train).isdisjoint(held)
        received += held
    assert set(received) == set(roots)
    with pytest.raises(ValueError):
        partition([roots[0], *roots[1:-1], roots[0]], 1)
    with pytest.raises(FileExistsError):
        run(tmp_path, tmp_path)
