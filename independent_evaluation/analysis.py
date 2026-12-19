"""Decision 12 metrics. Independently reconstruct paired intervals from signed errors."""

from statistics import fmean

import numpy as np

from particle_filter.evaluation import score_roots
from telemetry_sufficiency.scoring import BOOTSTRAPS

from .design import PAIRS, bootstrap_seed

CONTRASTS = {"primary": "history", "ablation": "ablated"}


def _difference(row, comparator):
    def loss(method):
        p = row["predictions"][method]
        return (p["promote"] - p["hold"] - (row["promote"] - row["hold"])) ** 2

    return loss(comparator) - loss("full")


def resample(rows, seed):
    generator = np.random.Generator(np.random.PCG64(seed))
    samples = np.zeros((BOOTSTRAPS, 2))
    variance = np.zeros(2)
    for z in "ABC":
        group = sorted((r for r in rows if r["regime"] == z), key=lambda r: r["key"])
        gains = np.array(
            [[_difference(r, m) for m in CONTRASTS.values()] for r in group]
        )
        indices = generator.integers(len(group), size=(BOOTSTRAPS, len(group)))
        samples += gains[indices].mean(axis=1) / 3
        variance += gains.var(axis=0, ddof=1) / (9 * len(group))
    return {
        k: samples[:, i].tolist() for i, k in enumerate(CONTRASTS)
    }, variance.tolist()


def _diagnostics(population, rows, means):
    errors = [(r["work_s"] - means[r["regime"]]) ** 2 for r in rows]
    population["regime_mean_rmse_s"] = fmean(errors) ** 0.5
    population["outcomes"] = {
        f"{h}{p}": sum((r["hold"], r["promote"]) == (h, p) for r in rows)
        for h in (0, 1)
        for p in (0, 1)
    }
    for method, scores in population["models"].items():
        confusion = np.zeros((3, 3), dtype=int)
        nominal = np.zeros((2, 2), dtype=int)
        for r in rows:
            truth = "ABC".index(r["regime"])
            probabilities = r["predictions"][method]["regime_probabilities"]
            confusion[truth, np.argmax(probabilities)] += 1
            if truth < 2:
                nominal[truth, np.argmax(probabilities[:2])] += 1
        scores.update(
            accuracy=float(confusion.trace() / len(rows)),
            confusion=confusion.tolist(),
            nominal_confusion=nominal.tolist(),
            nominal_accuracy=float(nominal.trace() / nominal.sum())
            if nominal.sum()
            else None,
        )


def analyse(rows, median, means, panel):
    seed = bootstrap_seed(panel)
    report = score_roots(rows, seed=seed, backlog_median=median)
    draws, variances = resample(rows, seed)
    for name, variance in zip(CONTRASTS, variances, strict=True):
        contrast = report[name]
        interval = np.quantile(draws[name], [0.025, 0.975])
        if not np.allclose(interval, contrast["interval"], rtol=0, atol=1e-12):
            raise ValueError("Bootstrap reconstruction failed")
        contrast["variance"] = variance
        if variance <= 0:
            contrast["interpretation"] = "degenerate"
    for group, population in report["populations"].items():
        subset = [r for r in rows if group in ("all", r["regime"])]
        _diagnostics(population, subset, means)
    report["forecast_reconstruction"] = reconstruction_counts(rows, median)
    return report, draws


def reconstruction_counts(rows, median):
    """Count closure fallbacks within evaluator strata after the complete join."""
    counts = {}
    for row in rows:
        backlog = "low" if row["pending"] <= median else "high"
        for name, prediction in row["predictions"].items():
            if "cells" not in prediction:
                continue
            for group in ("all", row["regime"]):
                strata = counts.setdefault(group, {})
                for stratum in ("all", backlog):
                    methods = strata.setdefault(stratum, {})
                    cell = methods.setdefault(name, dict(fallbacks=0, pairs=0))
                    cell["fallbacks"] += prediction["cells"]["fallbacks"]
                    cell["pairs"] += PAIRS
    return counts


def audit_intervals(rows, panel):
    """Independent stream check only. It never enters the directional rule."""
    seed = bootstrap_seed(panel, audit=True)
    draws, _ = resample(rows, seed)
    return dict(
        seed=seed,
        intervals={
            name: np.quantile(samples, [0.025, 0.975]).tolist()
            for name, samples in draws.items()
        },
    )
