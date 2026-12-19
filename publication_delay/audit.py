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
from telemetry_sufficiency.custody import file_hash, read
from telemetry_sufficiency.parquet_evidence import read_fit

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
    for idx, z in enumerate(("reference", "contention", "publisher", "all")):
        group = [row for row in estimates if z in ("all", row[0])]
        labels = np.array(
            [("reference", "contention", "publisher").index(r[0]) for r in group]
        )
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


def _verify_rows(rows, roots, seeds):
    for r, root, seed in zip(rows, roots, seeds, strict=True):
        if (r["key"], r["fold"], r["seed"], r["work"]) != (
            root.key,
            root.fold,
            seed,
            root.cut_work_s,
        ):
            raise ValueError("Panel identity mismatch")
        if (
            len(r["steps"]) != 12
            or len(r["records"]) != 12
            or [observed_log(t[-1]) for t in r["records"]] != r["logs"]
        ):
            raise ValueError("Incomplete calibration trace")


def audit(panel):
    receipt = read(panel / "summary.json")
    roots, seeds, original = panel_inputs()
    if any(
        file_hash(panel / name) != value for name, value in receipt["evidence"].items()
    ):
        raise ValueError("Panel digest mismatch")
    plan = read(KNOWN / "summary.json")
    results = {
        "temporal": _temporal(roots),
        "eligible": None,
        "panel": file_hash(panel / "summary.json"),
    }
    for name in ["D0", *plan["qualified"]]:
        rows = [read(panel / f"{name}-{i:02}.json") for i in range(36)]
        _verify_rows(rows, roots, seeds)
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
                name == plan["preferred"]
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
