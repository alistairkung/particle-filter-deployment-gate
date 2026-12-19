"""Independent stream sensitivity for descriptive sequential diagnostics only."""

import argparse
import json
import math
from hashlib import sha256
from pathlib import Path

import numpy as np

from particle_filter.validation.development import DEVELOPMENT
from particle_filter.validation.emission_diagnostics import (
    fold_diagnostics,
    repeatable_discrepancies,
)
from simulator.observations import INTERVAL, START
from telemetry_sufficiency import CONDITIONS
from telemetry_sufficiency.custody import file_hash, read
from telemetry_sufficiency.parquet_evidence import read_fit

from . import known
from .panel import (
    KNOWN,
    observed_log,
    paired_gain,
    panel_inputs,
    provisional,
    state_scores,
)


def confirmed(estimate):
    return bool(
        estimate["provisional"]
        and math.isfinite(estimate["gain"])
        and estimate["gain"] > 0
        and estimate["interval"][0] > 0
    )


def flag_seed(fold):
    return int.from_bytes(
        sha256(f"570125/sequential-audit/{fold}".encode()).digest(), "big"
    )


def _temporal(roots):
    targets = {
        r["key"]: r["predictions"]["history"] for r in read_fit(DEVELOPMENT)["oof"]
    }
    estimates = []
    for root in roots:
        p = targets[root.key]
        estimates.append(
            (root.condition, p["condition"], p["unfinished"] - root.cut_work_s)
        )
    summary = {}
    for idx, z in enumerate((*CONDITIONS, "all")):
        group = [row for row in estimates if z in ("all", row[0])]
        labels = np.array([CONDITIONS.index(r[0]) for r in group])
        probs = np.array([r[1] for r in group])
        nominal = labels < 2
        summary[("A", "B", "C", "all")[idx]] = dict(
            accuracy=float((probs.argmax(axis=1) == labels).mean()),
            nominal_hits=int(
                (probs[nominal, :2].argmax(axis=1) == labels[nominal]).sum()
            ),
            brier=float(np.mean(np.sum((probs - np.eye(3)[labels]) ** 2, axis=1))),
            rmse_ms=float(np.sqrt(np.mean(np.square([r[2] for r in group]))) * 1000),
        )
    return summary


def _held_labels():
    labels = {}
    for fold in range(5):
        keys = read(KNOWN / f"fold-{fold}.json")["keys"]
        with np.load(KNOWN / f"held-{fold}.npz") as data:
            values = np.column_stack((data["reg"], data["age"], data["observed"]))
            labels.update(zip(keys, values.reshape(240, 12, 3), strict=True))
    return labels


def _verify_alignment(row, labels):
    for i, (regime, age, band) in enumerate(labels):
        key, z, start, metrics = row["records"][i]
        observed = f"delay_band_{band}_given_age_{age}"
        if (
            key != row["key"]
            or z != "ABC"[regime]
            or start != START + i * INTERVAL
            or row["steps"][i]["end_ns"] != start + INTERVAL
            or observed not in metrics
            or metrics[observed][0] != 1
        ):
            raise ValueError(
                "Sequential observation alignment differs from held-out evidence"
            )


def _verify_rows(rows, roots, seeds, labels):
    for r, root, seed in zip(rows, roots, seeds, strict=True):
        if (r["key"], r["fold"], r["seed"], r["work"], r["condition"]) != (
            root.key,
            root.fold,
            seed,
            root.cut_work_s,
            "ABC"[CONDITIONS.index(root.condition)],
        ):
            raise ValueError("Panel identity mismatch")
        if (
            len(r["steps"]) != 12
            or len(r["records"]) != 12
            or [observed_log(t[-1]) for t in r["records"]] != r["logs"]
        ):
            raise ValueError("Incomplete calibration trace")
        _verify_alignment(r, labels[root.key])


def _verified_models(panel, receipt):
    plan = read(KNOWN / "summary.json")
    source = Path(__file__).parent
    if receipt["driver"] != file_hash(source / "panel.py") or any(
        file_hash(source / k) != v for k, v in plan["source"].items()
    ):
        raise ValueError("Changed selection or panel driver")
    if any(plan[key] != value for key, value in known._summarise(KNOWN).items()):
        raise ValueError("Known-state summaries differ from held-out distributions")
    names = ["D0", *plan["qualified"]]
    expected = {f"{name}-{i:02}.json" for name in names for i in range(36)}
    if set(receipt["evidence"]) != expected or set(receipt["models"]) != set(names):
        raise ValueError("Incomplete panel inventory")
    if any(
        file_hash(panel / name) != value for name, value in receipt["evidence"].items()
    ):
        raise ValueError("Panel digest mismatch")
    return names, plan["preferred"]


def audit(panel):
    receipt = read(panel / "summary.json")
    roots, seeds, original = panel_inputs()
    names, preferred = _verified_models(panel, receipt)
    labels = _held_labels()
    results = {
        "temporal": _temporal(roots),
        "eligible": None,
        "panel": file_hash(panel / "summary.json"),
    }
    for name in names:
        rows = [read(panel / f"{name}-{i:02}.json") for i in range(36)]
        _verify_rows(rows, roots, seeds, labels)
        model = receipt["models"][name]
        if state_scores(rows) != model["scores"]:
            raise ValueError("State scores differ")
        if name == "D0":
            if [r["steps"] for r in rows] != original:
                raise ValueError("Changed baseline")
            baseline = rows
        else:
            gain, interval = paired_gain(baseline, rows)
            if (gain, interval) != (model["gain"], model["interval"]):
                raise ValueError("Paired gain differs")
            if (
                name == preferred
                and confirmed(model)
                and provisional(results["D0"]["scores"], model["scores"], interval)
            ):
                results["eligible"] = name
        checks = [
            fold_diagnostics(
                [t for r in rows if r["fold"] == f for t in r["records"]],
                seed=flag_seed(f),
            )
            for f in range(5)
        ]
        flags = repeatable_discrepancies(checks)
        results[name] = dict(
            scores=model["scores"],
            flags=flags,
            historical_flags=model["flags"],
            log_by_generating_regime={
                z: float(
                    np.mean(
                        [
                            observed_log(record[-1])
                            for r in rows
                            for record in r["records"]
                            if record[1] == z
                        ]
                    )
                )
                for z in "ABC"
            },
        )
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", type=Path)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    result = audit(args.panel)
    with args.receipt.open("x") as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
        stream.write("\n")
