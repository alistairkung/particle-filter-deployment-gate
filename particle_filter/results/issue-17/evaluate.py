"""Score the frozen development predictions. This module never generates forecasts."""

import json
from pathlib import Path
import sys

import numpy as np

import compare
import analyse
from particle_filter.evaluation import score_roots
from particle_filter.forecast import Forecast
from particle_filter.validation.development import (
    DEVELOPMENT,
    development_inventory,
    protocol_digest,
)
from particle_filter.validation.sequential_validation import _state_diagnostics
from simulator.workload import rng
from telemetry_sufficiency import CONDITIONS
from telemetry_sufficiency.parquet_evidence import read_fit
from telemetry_sufficiency.custody import file_hash, read


def _verify(folder):
    compare.check_budget()
    report = analyse._receipt(
        folder, {"steps.json", "seeds.json", "full.json", "ablated.json"}
    )
    prior = read(compare.BUDGET / "convergence.json")
    for field in (
        "diagnostics_only",
        "slots",
        "training_inventory_digests",
        "seed",
        "validation_sha256",
        "validation_status",
        "physical_digest",
        "source_digest",
        "model_digest",
        "packages",
        "python",
        "workers",
        "threads",
    ):
        if report[field] != prior[field]:
            raise ValueError(f"Changed comparison input {field}")
    if (
        report["driver_sha256"] != file_hash(compare.__file__)
        or report["budget_sha256"] != compare.BUDGET_SHA
        or report["particles"] != 1024
        or report["pairs"] != 256
        or report["comparison_seed"] != 570112
        or read(folder / "seeds.json") != compare.seeds()
    ):
        raise ValueError("Changed forecast configuration or seeds")
    stages = report["stages"]
    if set(stages) != {"filter", "full", "ablated"} or any(
        s["jobs"] != 36
        or not 0 < s["wall_s"] < np.inf
        or not 0 < s["max_worker_rss_mib"] < np.inf
        for s in stages.values()
    ):
        raise ValueError("Expected three complete comparison stages")
    measured = report["setup_s"] + sum(s["wall_s"] for s in stages.values())
    if not (
        0 < report["setup_s"] <= measured <= report["elapsed_s"] < np.inf
        and 0 < report["parent_peak_mib"] < np.inf
    ):
        raise ValueError("Invalid comparison timing or memory")
    return report


def _direct_estimates(saved, row, fold):
    if saved["fold"] != fold:
        raise ValueError("Direct predictor fold mismatch")
    estimates = {}
    for method in ("prior", "age", "current", "history"):
        prediction = saved["predictions"][method]
        actions = row["predictions"][method]
        if any(prediction[key] != actions[key] for key in ("hold", "promote")):
            raise ValueError("Direct risk mismatch")
        estimates[method] = dict(
            **actions,
            regime_probabilities=prediction["condition"],
            mean_work_s=prediction["unfinished"],
        )
    return estimates


def _evaluator(report):
    # The #16 chain pins the PR #18 validation bundle including these five folds.
    data = compare.STUDY.parent / "issue-15"
    validation = read(data / "report/validation.json")
    if validation["protocol_digests"]["sequential"] != protocol_digest("sequential"):
        raise ValueError("Changed direct prediction or sequential evaluation inputs")
    inventory = development_inventory()
    expected = {r.key: r for r in inventory if r.panel}
    saved = {r["key"]: r for r in read_fit(DEVELOPMENT)["oof"]}
    rows = {}
    for fold, training in enumerate(report["training_inventory_digests"]):
        prior = read(data / "sequential" / f"fold-{fold}.json")
        if prior["training_digest"] != training:
            raise ValueError("Changed comparison fold")
        means = [
            float(
                np.mean(
                    [
                        r.cut_work_s
                        for r in inventory
                        if r.fold != fold and r.condition == z
                    ]
                )
            )
            for z in CONDITIONS
        ]
        for row in prior["roots"]:
            root = expected[row["key"]]
            if (
                root.key in rows
                or root.fold != fold
                or row["regime"] != "ABC"[CONDITIONS.index(root.condition)]
                or (row["hold"], row["promote"], row["work_s"])
                != (root.hold, root.promote, root.cut_work_s)
            ):
                raise ValueError("Inconsistent development outcome")
            if not np.isclose(
                means[CONDITIONS.index(root.condition)],
                row["conditional_mean_work_s"],
                atol=1e-12,
                rtol=0,
            ):
                raise ValueError("Conditional work mean mismatch")
            rows[root.key] = row | dict(
                training_means=means,
                direct=_direct_estimates(saved[root.key], row, fold),
            )
    if set(rows) != set(expected):
        raise ValueError("Incomplete development inventory")
    return [rows[slot["root"]] for slot in report["slots"]]


def _prediction(cells, mass, work):
    risk = Forecast(**cells)
    if (
        any(type(v) is not int or v < 0 for v in cells.values())
        or risk.pairs != compare.K
        or risk.fallbacks
    ):
        raise ValueError("Invalid forecast cells or reconstruction fallback")
    return dict(
        hold=risk.hold,
        promote=risk.promote,
        regime_probabilities=mass,
        mean_work_s=work,
    )


def _valid_mass(mass):
    # Summing 1,024 nonnegative weights can exceed one by a few ulps.
    return (
        len(mass) == 3
        and all(p >= 0 for p in mass)
        and np.isclose(sum(mass), 1, rtol=0, atol=1e-12)
    )


def _weighted_cut(trace):
    times = range(-55_000_000_000, 1, 5_000_000_000)
    if len(trace) != len(times) or trace[-1]["resampled"]:
        raise ValueError("Expected twelve readings and a weighted cut trace")
    for step, end in zip(trace, times, strict=True):
        counts = step["regime_counts"]
        if (
            step["end_ns"] != end
            or not _valid_mass(step["regime_probabilities"])
            or not 0 <= step["mean_work_s"] < np.inf
            or len(counts) != 3
            or sum(counts) != compare.N
            or any(type(v) is not int or v < 0 for v in counts)
            or step["fallbacks"]
        ):
            raise ValueError("Invalid weighted posterior trace")
    return trace[-1]


def _join(folder, report):
    full, ablated, steps = [
        read(folder / f"{name}.json") for name in ("full", "ablated", "steps")
    ]
    rows = []
    for row, joint, replaced, trace in zip(
        _evaluator(report), full, ablated, steps, strict=True
    ):
        cut = _weighted_cut(trace)
        mass = cut["regime_probabilities"]
        ablated_work = float(np.dot(mass, row["training_means"]))
        rows.append(
            dict(
                key=row["key"],
                regime=row["regime"],
                work_s=row["work_s"],
                hold=row["hold"],
                promote=row["promote"],
                pending=row["pending"],
                backlog_median=row["backlog_median"],
                conditional_mean_work_s=row["conditional_mean_work_s"],
                posterior_regime=cut["regime_probabilities"],
                posterior_work_s=cut["mean_work_s"],
                predictions=row["direct"]
                | dict(
                    full=_prediction(joint, mass, cut["mean_work_s"]),
                    ablated=_prediction(replaced, mass, ablated_work),
                ),
            )
        )
    return rows


def _batch_sensitivity(rows):
    # The four repeats are different futures on one earlier posterior per root.
    def loss(method):
        risks = analyse.risks_from_cells(compare.BUDGET, f"fixed-{method}-256", 256)
        return (risks[..., 2].reshape(36, 4) - outcomes[:, None]) ** 2

    outcomes = np.array([r["promote"] - r["hold"] for r in rows])
    history = [r["predictions"]["history"] for r in rows]
    direct = np.array([x["promote"] - x["hold"] for x in history])
    full = loss("full")
    contrasts = dict(
        primary=(direct - outcomes)[:, None] ** 2 - full,
        ablation=loss("ablated") - full,
    )
    return {
        k: dict(by_batch=v.mean(axis=0).tolist(), sd=float(v.mean(axis=0).std(ddof=1)))
        for k, v in contrasts.items()
    }


def _nominal(rows):
    # For each true nominal condition count A, B and tied decisions separately.
    result = {}
    for method in rows[0]["predictions"]:
        result[method] = {}
        for regime in "AB":
            probabilities = np.array(
                [
                    row["predictions"][method]["regime_probabilities"]
                    for row in rows
                    if row["regime"] == regime
                ]
            )
            diff = probabilities[:, 0] - probabilities[:, 1]
            result[method][regime] = [
                int(mask.sum()) for mask in (diff > 0, diff < 0, diff == 0)
            ]
    return result


def _audit_intervals(rows):
    # Post-review check only. Leave the prespecified inference unchanged.
    seed = int(
        rng(
            compare.SEED, "issue-17", "bootstrap-verification"
        ).bit_generator.random_raw()
    )
    audit = score_roots(rows, seed=seed)
    return dict(
        seed=seed,
        primary=audit["primary"]["interval"],
        ablation=audit["ablation"]["interval"],
    )


def evaluate(folder):
    report = _verify(folder)
    rows = _join(folder, report)
    return dict(
        comparison=score_roots(rows, seed=compare.SEED),
        state=_state_diagnostics(rows),
        nominal=_nominal(rows),
        bootstrap_audit=_audit_intervals(rows),
        fixed_batch_sensitivity=_batch_sensitivity(rows),
    )


if __name__ == "__main__":
    print(
        json.dumps(evaluate(Path(sys.argv[1])), allow_nan=False, separators=(",", ":"))
    )
