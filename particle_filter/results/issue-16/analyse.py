"""Recompute issue #16 from retained development receipts. No simulation."""

import json
import math
from pathlib import Path
import sys

import numpy as np

from particle_filter.validation.budgets import particle_change, rollout_variation
from particle_filter.validation.convergence import paired_loss_change, validate_evidence
from particle_filter.validation.development import development_inventory
from simulator.workload import rng
from telemetry_sufficiency.custody import file_hash, read

RESULTS = Path(__file__).resolve().parents[1]
COUNTS = (128, 256, 512)
PAIRS = 64
VALIDATION = "f21303572608f3dd3bb15ed0a7475e6691ef736580d65884185f76e4c34932f7"


def _receipt(folder, required):
    report = read(folder / "convergence.json")
    if report["status"] != "diagnostics-only" or not report["development_only"]:
        raise ValueError("Expected completed development diagnostics")
    if not required.issubset(report["evidence_digests"]):
        raise ValueError("Missing evidence digest")
    for name, expected in report["evidence_digests"].items():
        if Path(name).name != name or file_hash(folder / name) != expected:
            raise ValueError(f"Mismatch for {name}")
    return report


def _check_producer(report, panels):
    validation = validate_evidence(
        RESULTS / "issue-15/report/validation.json", VALIDATION, diagnostics_only=True
    )
    expected = dict(
        validation_sha256=VALIDATION,
        validation_status=validation["status"],
        driver_sha256=file_hash(Path(__file__).with_name("run.py")),
        pairs=PAIRS,
        particle_counts=list(COUNTS),
    )
    for key in ("source_digest", "model_digest", "physical_digest"):
        expected[key] = validation[key]
    for key, value in expected.items():
        if report.get(key) != value:
            raise ValueError(f"Unexpected producer setting {key}")
    jobs = {"benchmark-one-prefix": 1, "benchmark-one-pair": 1}
    jobs.update({name: 144 for name in panels})
    for name, count in jobs.items():
        stage = report.get("stages", {}).get(name, {})
        if stage.get("jobs") != count or not all(
            0 < stage.get(field, 0) < math.inf
            for field in ("wall_s", "max_worker_rss_mib")
        ):
            raise ValueError(f"Missing or incomplete stage {name}")


def _check_panel(folder):
    forecasts = {"fixed-full-64", "fixed-ablated-64"}
    forecasts.update(
        f"coupled-{batch}-{n}" for n in COUNTS for batch in ("loss", "repeat")
    )
    panels = forecasts | {f"particles-{n}" for n in COUNTS}
    required = {"emissions.json", "seeds.json", "readings.json"}
    required.update(f"{name}.json" for name in panels)
    required.update(f"steps-{n}.json" for n in COUNTS)
    required.update(f"cells-{name}.json" for name in forecasts)
    report = _receipt(folder, required)
    _check_producer(report, panels)
    seeds = read(folder / "seeds.json")
    for purpose in ("filter", "fixed-K-64", "coupled-loss", "coupled-repeat"):
        generator = rng(report["seed"], "development-convergence", purpose)
        if not np.array_equal(
            seeds[purpose], generator.integers(2**63 - 1, size=(36, 4))
        ):
            raise ValueError(f"Incorrect seeds for {purpose}")
    original = RESULTS / "development/convergence"
    replay = RESULTS / "structure-refactor/convergence"
    historical = {"particles-128.json", "particles-256.json"}
    for before in (_receipt(original, historical), _receipt(replay, historical)):
        for key in ("slots", "seed", "training_inventory_digests"):
            if before[key] != report[key]:
                raise ValueError(f"Panel mismatch for {key}")
    for name in historical:
        if read(original / name) != read(replay / name):
            raise ValueError("Historical replay differs")
    return report


def _by_condition(values):
    """Average equally over roots and filter repeats, keeping output columns."""
    return dict(zip("ABC", values.mean(axis=(1, 2)).tolist(), strict=True)) | {
        "pooled": values.mean(axis=(0, 1, 2)).tolist()
    }


def _rms(values):
    return {k: np.sqrt(v).tolist() for k, v in _by_condition(values**2).items()}


def _state_checks(folder, counts):
    states = {
        n: np.asarray(read(folder / f"particles-{n}.json")["states"]) for n in counts
    }
    comparisons = {}
    for n in counts[1:]:
        change = states[n] - states[n // 2]
        comparisons[n] = dict(
            gate=particle_change(states[n // 2], states[n]),
            rms=_rms(change),
            root_mse=np.mean(change**2, axis=2).tolist(),
        )
    return dict(
        doublings=comparisons,
        seed_rms={
            n: _rms(a.std(axis=2, ddof=1, keepdims=True)) for n, a in states.items()
        },
    )


def _trace_statistics(runs, n):
    def field(key):
        return np.array([[s[key] for s in steps] for steps in runs])

    mass = field("regime_probabilities")
    counts = field("regime_counts")
    ess, resampled = field("ess"), field("resampled")
    if (
        ess.shape != (48, 12)
        or not ((ess >= 1 - 1e-10) & (ess <= n + 1e-10)).all()
        or not (mass >= 0).all()
        or not np.allclose(mass.sum(axis=-1), 1)
        or (counts < 0).any()
        or not (counts.sum(axis=-1) == n).all()
        or np.any((mass[resampled] == 0) & (counts[resampled] > 0))
        or (np.diff(field("unique_ancestors"), axis=1) > 0).any()
        or not np.array_equal(resampled[:, :-1], ess[:, :-1] < n / 2)
        or resampled[:, -1].any()
    ):
        raise ValueError("Inconsistent filter updates")
    # Without resampling a particle can still be present with exactly zero weight.
    absent = (counts == 0) | (mass == 0)
    recovered = absent[:, :-1] & ~absent[:, 1:]
    ancestors = field("unique_ancestors")[:, -1]
    return dict(
        median_min_ess=float(np.median(ess.min(axis=1))),
        median_peak_weight=float(np.median(field("max_weight").max(axis=1))),
        median_cut_ancestors=float(np.median(ancestors)),
        one_cut_ancestor=int((ancestors == 1).sum()),
        resamples_by_step=resampled.sum(axis=0).tolist(),
        zero_mass_by_step=(mass == 0).sum(axis=0).tolist(),
        majority_by_step=(mass > 0.5).sum(axis=0).tolist(),
        absent_by_step=absent.sum(axis=0).tolist(),
        zero_mass_with_particles=((mass == 0) & (counts > 0)).sum(axis=(0, 1)).tolist(),
        recoveries=recovered.sum(axis=(0, 1)).tolist(),
        fallbacks=int(field("fallbacks").sum()),
    )


def _traces(folder, n):
    runs = read(folder / f"steps-{n}.json")
    cut = np.array(
        [
            [*steps[-1]["regime_probabilities"], steps[-1]["mean_work_s"]]
            for steps in runs
        ]
    )
    states = read(folder / f"particles-{n}.json")["states"]
    if not np.array_equal(cut.reshape(3, 12, 4, 4), states):
        raise ValueError("Cut does not match trace")
    return {
        z: _trace_statistics(runs[48 * i : 48 * (i + 1)], n)
        for i, z in enumerate("ABC")
    }


def forecast_change(first, repeat, targets):
    """Two independent coupled batches on the same fixed pair of populations."""
    small, large = first
    again_small, again_large = repeat
    delta = large - small
    again = again_large - again_small
    return dict(
        raw_rms=_rms(delta),
        repeat_rms=_rms(again),
        conditional_change_squared=_by_condition(delta * again),
        loss=paired_loss_change(small[..., 2], large[..., 2], targets),
        repeat_loss=paired_loss_change(
            again_small[..., 2], again_large[..., 2], targets
        ),
    )


def filter_seed_variance(first, repeat):
    """Within-root covariance of independent batches sharing each filter seed.

    Independent Monte Carlo errors have zero expected cross-product. The
    remaining covariance estimates the between-filter variance at fixed N.
    """
    x = first - first.mean(axis=2, keepdims=True)
    y = repeat - repeat.mean(axis=2, keepdims=True)
    seeds = first.shape[2]
    return _by_condition(x * y * seeds / (seeds - 1))


def risks_from_cells(folder, name, pairs):
    cells = read(folder / f"cells-{name}.json")
    for row in cells:
        if type(row.get("fallbacks")) is not int or not 0 <= row["fallbacks"] <= pairs:
            raise ValueError(f"Invalid reconstruction fallback count in {name}")
    counts = np.array(
        [
            (row["hold_only"], row["promote_only"], row["both"], row["neither"])
            for row in cells
        ]
    )
    if (
        counts.shape != (144, 4)
        or counts.dtype.kind not in "iu"
        or (counts < 0).any()
        or not (counts.sum(axis=1) == pairs).all()
    ):
        raise ValueError(f"Invalid paired counts in {name}")
    hold, promote, both, _ = counts.T
    values = np.column_stack((hold + both, promote + both, promote - hold)) / pairs
    return values.reshape(3, 12, 4, 3)


def _risks(folder, name):
    risks = risks_from_cells(folder, name, PAIRS)
    data = read(folder / f"{name}.json")
    if data["action_order"] != ["hold", "promote", "increment"] or not np.array_equal(
        data["risks"], risks
    ):
        raise ValueError(f"Paired counts disagree with risks in {name}")
    return risks


def _forecasts(folder, report):
    fixed = {
        k: rollout_variation(_risks(folder, f"fixed-{k}-64"))
        for k in ("full", "ablated")
    }
    if fixed != report["seed_variation"]:
        raise ValueError("Fixed-posterior variation disagrees with receipt")
    targets = {r.key: r.promote - r.hold for r in development_inventory() if r.panel}
    y = np.array([targets[s["root"]] for s in report["slots"]]).reshape(3, 12)
    first = {n: _risks(folder, f"coupled-loss-{n}") for n in COUNTS}
    repeat = {n: _risks(folder, f"coupled-repeat-{n}") for n in COUNTS}
    return dict(
        fixed=fixed,
        filter_seed_variance={
            n: filter_seed_variance(first[n], repeat[n]) for n in first
        },
        doublings={
            n: forecast_change(
                (first[n // 2], first[n]),
                (repeat[n // 2], repeat[n]),
                y,
            )
            for n in COUNTS[1:]
        },
    )


def analyse(folder):
    report = _check_panel(folder)
    corrected = _state_checks(folder, COUNTS)
    for n, check in corrected["doublings"].items():
        if check["gate"] != report["particle_change"][str(n)]:
            raise ValueError("Particle comparison disagrees with receipt")
    return dict(
        original=_state_checks(RESULTS / "development/convergence", COUNTS[:2]),
        corrected=corrected,
        traces={n: _traces(folder, n) for n in COUNTS},
        forecasts=_forecasts(folder, report),
    )


if __name__ == "__main__":
    print(
        json.dumps(analyse(Path(sys.argv[1])), allow_nan=False, separators=(",", ":"))
    )
