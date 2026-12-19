"""Join completed development forecasts to #17 outcomes and score fixed methods."""

import argparse
from importlib import import_module
from pathlib import Path
import sys

import numpy as np

from particle_filter.evaluation import _paired_interval, score_roots
from telemetry_sufficiency.custody import file_hash, read, save

from ..panel import PREVIOUS, panel_inputs
from . import budget, continuation
from .forecast_audit import verify_stages
from .inputs import EXTENSION
from .sequential import verify

# #17 imports its adjacent driver, which resolves the frozen #16 scripts.
sys.path.insert(0, str(PREVIOUS.parent))
original = import_module("particle_filter.results.issue-17.evaluate")
legacy = import_module("particle_filter.results.issue-16.forecast_analysis")
BOOTSTRAP = 57012504


def reference():
    receipt = original._verify(PREVIOUS)
    rows = original._join(PREVIOUS, receipt)
    if (
        score_roots(rows, seed=570112)
        != read(PREVIOUS.parent / "summary.json")["comparison"]
    ):
        raise ValueError("Changed original development comparison")
    return rows


def estimates(full, ablated, cut, training_means):
    mass = cut["regime_probabilities"]
    if (
        not original._valid_mass(mass)
        or sum(cut["regime_counts"]) != 2048
        or not 0 <= cut["mean_work_s"] < np.inf
    ):
        raise ValueError("Invalid comparison state")
    return dict(
        full=original._prediction(full, mass, cut["mean_work_s"]),
        ablated=original._prediction(
            ablated, mass, float(np.dot(mass, training_means))
        ),
    )


def paired_scores(rows):
    result = score_roots(rows, seed=BOOTSTRAP)
    groups = [
        sorted((r for r in rows if r["regime"] == z), key=lambda r: r["key"])
        for z in "ABC"
    ]
    result["D0_minus_D2"] = _paired_interval(groups, "D0", BOOTSTRAP)
    old = []
    for row in rows:
        preds = row["predictions"]
        old.append(
            row
            | {
                "predictions": {
                    "full": preds["D0"],
                    "ablated": preds["D0-ablated"],
                    "history": preds["history"],
                }
            }
        )
    reference_scores = score_roots(old, seed=BOOTSTRAP)
    result.update(
        D0_primary=reference_scores["primary"], D0_ablation=reference_scores["ablation"]
    )
    return result


def _verified_predictions(folder):
    report = read(folder / "convergence.json")
    k = continuation.candidate()
    roots = budget.allowed()
    checks = {f"{b}-{n}": 144 for b in continuation.BATCHES for n in (2048, 4096)}
    files = {f"cells-{label}.json" for label in checks} | {
        "comparison-seeds.json",
        "seeds.json",
        "full.json",
        "ablated.json",
    }
    jobs = checks | {"repeat-1-3": 108, "full": 36, "ablated": 36}
    verify_stages(folder, report, files, jobs)
    if (
        report["driver"] != file_hash(continuation.__file__)
        or report["budget"] != file_hash(EXTENSION / "budget-audit.json")
        or report["k"] != k
        or report["larger_n"] != 4096
        or read(folder / "seeds.json") != budget.forecast_seeds()
        or read(folder / "comparison-seeds.json") != panel_inputs()[1]
    ):
        raise ValueError("Changed follow-up streams or settings")
    sequential, _ = verify(budget.SEQUENTIAL)
    full, ablated = [read(folder / f"{m}.json") for m in budget.VARIANTS]
    if any(len(v) != len(roots) for v in (sequential, full, ablated)):
        raise ValueError("Incomplete forecast inventory")
    return sequential, full, ablated


def _joined(folder):
    sequential, full, ablated = _verified_predictions(folder)
    means = {
        r["key"]: r["training_means"]
        for r in original._evaluator(read(PREVIOUS / "convergence.json"))
    }
    rows = []
    for item, trace, joint, replaced in zip(
        reference(), sequential, full, ablated, strict=True
    ):
        if item["key"] != trace["key"] or any(s["fallbacks"] for s in trace["steps"]):
            raise ValueError("Mismatched root or reconstruction failure")
        cut = trace["steps"][-1]
        fold = trace["fold"]
        predictions = item["predictions"]
        old = dict(D0=predictions["full"], **{"D0-ablated": predictions["ablated"]})
        revised = estimates(joint, replaced, cut, means[item["key"]])
        rows.append(
            {
                key: item[key]
                for key in (
                    "key",
                    "regime",
                    "work_s",
                    "hold",
                    "promote",
                    "pending",
                    "backlog_median",
                )
            }
            | dict(fold=fold, predictions=predictions | old | revised)
        )
    return rows


def _sensitivity(folder, rows):
    targets = np.array([r["promote"] - r["hold"] for r in rows]).reshape(3, 12)
    first, repeat = [
        [budget.risks(folder, f"{name}-{n}", 256) for n in (2048, 4096)]
        for name in continuation.BATCHES
    ]
    return legacy.analyse.forecast_change(first, repeat, targets) | dict(
        conditional_loss=legacy.conditional_loss_change(first, repeat, targets)
    )


def _fixed(rows):
    target = np.array([r["promote"] - r["hold"] for r in rows])[:, None]
    history = [r["predictions"]["history"] for r in rows]
    temporal = np.array([p["promote"] - p["hold"] for p in history])[:, None]
    full, ablated = [
        (
            budget.risks(continuation.BUDGET, f"fixed-{method}-256", 256)[
                ..., 2
            ].reshape(36, 4)
            - target
        )
        ** 2
        for method in budget.VARIANTS
    ]
    values = dict(primary=(temporal - target) ** 2 - full, ablation=ablated - full)
    return {
        k: dict(by_batch=v.mean(axis=0).tolist(), sd=float(v.mean(axis=0).std(ddof=1)))
        for k, v in values.items()
    }


def score(folder, output):
    output.mkdir(parents=True, exist_ok=False)
    rows = _joined(folder)
    fallbacks = {
        p.name: sum(x["fallbacks"] for x in read(p))
        for p in folder.glob("cells-*.json")
    }
    save(output / "joined.json", rows)
    save(
        output / "summary.json",
        dict(
            bootstrap=BOOTSTRAP,
            source=file_hash(__file__),
            receipt=file_hash(folder / "convergence.json"),
            joined=file_hash(output / "joined.json"),
            comparison=paired_scores(rows),
            fixed=_fixed(rows),
            original_fixed=original._batch_sensitivity(rows),
            sensitivity=_sensitivity(folder, rows),
            sensitivity_fallbacks=fallbacks,
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    score(args.folder, args.output)
