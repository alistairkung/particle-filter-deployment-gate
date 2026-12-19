"""Paired development comparisons. No action outcomes enter model selection."""

import numpy as np


def selection(d1, d2, extra):
    def improved(result):
        return (
            result["mean"] >= 0.01
            and result["simultaneous"][0] > 0
            and result["positive_folds"] >= 4
        )

    qualified = [
        name
        for name, result in (("D1", d1), ("D2", d2))
        if improved(result) and min(result["regime"].values()) > -0.01
    ]
    if len(qualified) == 2 and improved(extra):
        return qualified, "D2"
    return qualified, qualified[0] if qualified else "D0"


def paired(folds):
    """Within each training split resample root vectors by assigned cut regime."""
    rng = np.random.default_rng(57012501)
    boot = np.zeros((10000, 3))
    for labels, differences in folds:
        assigned = labels[:, -1]
        for z in range(3):
            roots = differences[assigned == z].mean(axis=1)
            if len(roots) < 2 or len(roots) * 3 != len(labels):
                raise ValueError("Expected balanced whole histories")
            indices = rng.integers(len(roots), size=(len(boot), len(roots)))
            boot += roots[indices].mean(axis=1) / (3 * len(folds))
    labels = np.concatenate([z for z, _ in folds])
    estimates = np.concatenate([v for _, v in folds])
    results = []
    for i in range(3):
        gain = estimates[:, :, i]
        by_fold = [float(v[:, :, i].mean()) for _, v in folds]
        results.append(
            dict(
                mean=float(gain.mean()),
                by_fold=by_fold,
                positive_folds=sum(x > 0 for x in by_fold),
                regime={
                    letter: float(gain[labels == z].mean())
                    for z, letter in enumerate("ABC")
                },
                interval=np.quantile(boot[:, i], [0.025, 0.975]).tolist(),
                simultaneous=np.quantile(
                    boot[:, i], [0.025 / 3, 1 - 0.025 / 3]
                ).tolist(),
            )
        )
    return results
