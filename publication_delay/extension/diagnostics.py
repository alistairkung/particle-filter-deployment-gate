"""Audit paired state changes and characterise weight concentration by condition."""

import argparse
from importlib import import_module
import json
from pathlib import Path

import numpy as np

from telemetry_sufficiency.custody import file_hash, read

from ..state_audit import aligned_mass
from . import doubling, inputs
from .inputs import STUDY, verify_prior

D0 = {
    1024: (
        "extension",
        "b331b4f684275550d299dd3df9caffa334cf1711e6b0fd74e848dbfcdc553098",
    ),
    2048: (
        "bounded",
        "340a7cad49aaa53162a6080f4250d3cb097c225b2ae3201fda82109173e49021",
    ),
}


def original_panel(n):
    name, checksum = D0[n]
    folder = STUDY.parent / "issue-16" / name / "panel"
    if file_hash(folder / "convergence.json") != checksum:
        raise ValueError("Changed D0 reference")
    receipt = read(folder / "convergence.json")
    base = read(inputs.ARCHIVE / "convergence.json")
    for key in (
        "seed",
        "slots",
        "training_inventory_digests",
        "physical_digest",
        "model_digest",
    ):
        if receipt[key] != base[key]:
            raise ValueError(f"D0 mismatch in {key}")
    _files(folder, receipt, n)
    return folder


def _files(folder, receipt, n):
    for name in (f"steps-{n}.json", f"particles-{n}.json"):
        if file_hash(folder / name) != receipt["evidence_digests"][name]:
            raise ValueError("Changed traces or particles")


def _metrics(runs, n, truth, work):
    def field(key):
        return np.array([[s[key] for s in t] for t in runs])

    mass = field("regime_probabilities")
    counts = field("regime_counts")
    ess = field("ess")
    peak = field("max_weight")
    ancestors = field("unique_ancestors")
    absent = (mass == 0) | (counts == 0)
    cuts = mass[:, -1]
    prediction = field("mean_work_s")[:, -1]
    states = np.column_stack([cuts, prediction]).reshape(-1, 4, 4)
    return dict(
        n_runs=len(runs),
        seed_sd=np.sqrt(states.var(axis=1, ddof=1).mean(axis=0)).tolist(),
        accuracy=float((cuts.argmax(axis=1) == truth).mean()),
        brier=float(((cuts - np.eye(3)[truth]) ** 2).sum(axis=1).mean()),
        work_rmse_ms=float(np.sqrt(((prediction - work) ** 2).mean()) * 1000),
        median_ess=float(np.median(ess)),
        min_ess=float(ess.min()),
        mean_inverse_ess=float((1 / ess).mean()),
        mean_n_over_ess=float((n / ess).mean()),
        max_weight=float(peak.max()),
        median_peak=float(np.median(peak.max(axis=1))),
        resampling_rate=float(field("resampled")[:, :-1].mean()),
        absent_updates=absent.sum(axis=(0, 1)).tolist(),
        cut_absent=absent[:, -1].sum(axis=0).tolist(),
        true_cut_absent=int(absent[np.arange(len(runs)), -1, truth].sum()),
        cut_mean_count=counts[:, -1].mean(axis=0).tolist(),
        cut_min_ancestors=int(ancestors[:, -1].min()),
        cut_median_ancestors=float(np.median(ancestors[:, -1])),
        median_ancestor_fraction=float(np.median(ancestors[:, -1]) / n),
        fallbacks=int(field("fallbacks").sum()),
    )


def describe(folder, n, roots):
    original = import_module("particle_filter.results.issue-16.analyse")
    original._traces(folder, n)
    rows = read(folder / f"steps-{n}.json")
    aligned_mass(rows)
    truth = np.repeat(np.arange(3), 48)
    work = np.repeat([r.cut_work_s for r in roots], 4)
    result = {}
    for i, z in enumerate(("A", "B", "C", "all")):
        block = slice(48 * i, 48 * (i + 1)) if i < 3 else slice(None)
        result[z] = _metrics(rows[block], n, truth[block], work[block])
    return result


def changes(before, after, n):
    def values(folder, count):
        mass = aligned_mass(read(folder / f"steps-{count}.json"))
        states = np.array(read(folder / f"particles-{count}.json")["states"])
        if not np.array_equal(mass[..., -1, :], states[..., :3]):
            raise ValueError("Trace and cut mass disagree")
        return states, mass

    small, x = values(before, n)
    large, y = values(after, 2 * n)
    squared = (y - x) ** 2
    b = squared[1, ..., 1].mean(axis=1)
    report = doubling.comparison(small, large)
    report["candidate"] = n if report["change"]["passes"] else None
    report.update(
        trajectory_rms=np.sqrt(squared.mean(axis=(1, 2))).tolist(),
        b_rms_by_history_step=np.sqrt(b).tolist(),
        b_share=(b[:, -1] / b[:, -1].sum()).tolist() if b[:, -1].any() else None,
        b_trajectories={str(k): v[1, ..., 1].tolist() for k, v in ((n, x), (2 * n, y))},
    )
    return report


def verify_state(folder):
    roots, draws = verify_prior()
    report = read(folder / "convergence.json")
    _files(folder, report, 4096)
    if (
        report["prior"] != inputs.PINS
        or report["driver"] != file_hash(doubling.__file__)
        or report["inputs"] != file_hash(inputs.__file__)
        or report["model"] != "D2"
        or report["half_life_s"] != 120
        or report["master"] != 5701012
        or report["slots"] != [r.key for r in roots]
        or report["folds"] != [r.fold for r in roots]
        or report["stages"]["particles-4096"]["jobs"] != 144
        or read(folder / "seeds.json") != draws
        or file_hash(folder / "seeds.json") != report["evidence_digests"]["seeds.json"]
    ):
        raise ValueError("Changed doubling design")
    final = changes(STUDY / "state", folder, 2048)
    for key in ("change", "candidate", "pooled", "per_root_mse"):
        if report[key] != final[key]:
            raise ValueError("Changed doubling verdict")
    return roots, final


def audit(folder):
    roots, final = verify_state(folder)
    baseline = STUDY / "state"
    d0 = {n: original_panel(n) for n in D0}
    results = {f"D0-{n}": describe(path, n, roots) for n, path in d0.items()}
    for n in (1024, 2048, 4096):
        results[f"D2-{n}"] = describe(folder if n == 4096 else baseline, n, roots)
    return dict(
        receipt=file_hash(folder / "convergence.json"),
        metrics=results,
        original=changes(baseline, baseline, 1024),
        reference=changes(d0[1024], d0[2048], 1024),
        final=final,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    print(json.dumps(audit(parser.parse_args().folder), allow_nan=False, indent=2))
