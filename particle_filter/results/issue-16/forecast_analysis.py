"""Verify the issue #16 forecast budget directly from paired outcome counts."""

import json
from pathlib import Path
import sys

import numpy as np

import analyse
import forecast_budget as study
from particle_filter.validation.budgets import rollout_variation
from particle_filter.validation.development import development_inventory
from particle_filter.validation.panel_execution import Panel
from telemetry_sufficiency.custody import file_hash, read


def _receipt(folder):
    prior = study.reference()
    report = analyse._receipt(folder, {"particles-1024.json", "seeds.json"})
    for key in (
        "validation_sha256",
        "validation_status",
        "physical_digest",
        "model_digest",
        "source_digest",
        "training_inventory_digests",
        "slots",
        "seed",
        "workers",
        "packages",
        "python",
        "diagnostics_only",
    ):
        if report.get(key) != prior[key]:
            raise ValueError(f"Changed forecast input {key}")
    if (
        report["driver_sha256"] != file_hash(study.__file__)
        or report["state_sha256"] != study.STATE_SHA
        or report["threads"] != dict.fromkeys(study.THREADS, "1")
    ):
        raise ValueError("Changed driver, state evidence or thread settings")
    panel = Panel(None, report, folder, 0, report["seed"])
    purposes = (
        "filter",
        "fixed-K-256",
        "fixed-K-512",
        "fixed-K-1024",
        "coupled-loss",
        "coupled-repeat",
    )
    if read(folder / "seeds.json") != {p: panel.seeds(p, 4) for p in purposes}:
        raise ValueError("Changed forecast seeds")
    return report


def _check_stages(report, fixed, candidate):
    stages = report["stages"]
    forecasts = {f"fixed-{variant}-{k}" for k in fixed for variant in study.VARIANTS}
    counts = [1024]
    if candidate:
        forecasts.update(
            f"{batch}-{n}" for batch in study.run.BATCHES for n in study.POPULATIONS
        )
        counts.append(2048)
    filters = {f"particles-{n}" for n in counts}
    files = (
        {"seeds.json"}
        | {f"{name}.json" for name in filters}
        | {f"cells-{name}.json" for name in forecasts}
    )
    if set(stages) != forecasts | filters or set(report["evidence_digests"]) != files:
        raise ValueError("Incomplete or unexpected stage inventory")
    for n in counts:
        name = f"particles-{n}.json"
        prior = study.POPULATIONS[n]
        if (
            file_hash(prior / name) != report["evidence_digests"][name]
            or file_hash(prior / f"steps-{n}.json") != report["trace_digests"][str(n)]
        ):
            raise ValueError("Posterior replay differs from PR #19")
    for stage in stages.values():
        if (
            stage["jobs"] != 144
            or not 0 < stage["wall_s"] < np.inf
            or not 0 < stage["max_worker_rss_mib"] < np.inf
        ):
            raise ValueError("Incomplete stage measurement")
    measured = report["setup_s"] + sum(s["wall_s"] for s in stages.values())
    if not (
        report["limit_s"] == study.LIMIT_S
        and 0 < report["setup_s"] <= measured <= report["elapsed_s"] <= study.LIMIT_S
        and 0 < report["parent_peak_mib"] < np.inf
    ):
        raise ValueError("Invalid resource measurement")


def _decision(fixed):
    passed = [
        k
        for k, variants in fixed.items()
        if all(v["passes"] for v in variants.values())
    ]
    expected = [256, 512]
    if 256 not in passed and 512 in passed:
        expected.append(1024)
    if sorted(fixed) != expected:
        raise ValueError("Incorrect forecast progression")
    return next((k for k in expected if k in passed and 2 * k in passed), None)


def conditional_loss_change(first, repeat, targets):
    """Product of independent errors estimates squared conditional forecast error."""
    small, large = [
        (a[..., 2] - targets[..., None]) * (b[..., 2] - targets[..., None])
        for a, b in zip(first, repeat, strict=True)
    ]
    changes = large - small
    by_seed = changes.mean(axis=(0, 1))
    return dict(
        larger_minus_smaller_mse=float(by_seed.mean()),
        seed_sd=float(by_seed.std(ddof=1)),
        by_seed=by_seed.tolist(),
        per_regime=changes.mean(axis=(1, 2)).tolist(),
    )


def _sensitivity(folder, report, k):
    targets = {r.key: r.promote - r.hold for r in development_inventory() if r.panel}
    y = np.array([targets[s["root"]] for s in report["slots"]]).reshape(3, 12)
    first, repeat = [
        [analyse.risks_from_cells(folder, f"{batch}-{n}", k) for n in (1024, 2048)]
        for batch in ("coupled-loss", "coupled-repeat")
    ]
    return analyse.forecast_change(first, repeat, y) | {
        "conditional_loss": conditional_loss_change(first, repeat, y)
    }


def _ordered_checks(report):
    """Canonical manifest keys are text. Plot and report K in numerical order."""
    return sorted(
        (int(key), checks) for key, checks in report["seed_variation"].items()
    )


def assess(folder):
    report = _receipt(folder)
    fixed = {}
    for k, recorded in _ordered_checks(report):
        fixed[k] = {
            label: rollout_variation(
                analyse.risks_from_cells(folder, f"fixed-{label}-{k}", k)
            )
            for label in study.VARIANTS
        }
        if fixed[k] != recorded:
            raise ValueError("Fixed-posterior results disagree with counts")
    candidate = _decision(fixed)
    _check_stages(report, fixed, candidate)
    verdict = "PASS" if candidate else "FAIL"
    if (
        report["decision"] != verdict
        or report["candidate_k"] != candidate
        or report["sensitivity_complete"] != bool(candidate)
    ):
        raise ValueError("Budget decision or follow-up differs from evidence")
    return dict(
        decision=verdict,
        candidate_k=candidate,
        fixed=fixed,
        sensitivity=_sensitivity(folder, report, candidate) if candidate else None,
    )


if __name__ == "__main__":
    print(json.dumps(assess(Path(sys.argv[1])), allow_nan=False, separators=(",", ":")))
