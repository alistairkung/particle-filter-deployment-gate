"""Reopen the failed #25 comparison with archived coefficients and readings."""

from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict

import numpy as np

from particle_filter.model.emission_families import OrdinalBands
from particle_filter.model.likelihood import Emission, _Design
from particle_filter.model.physical import Closure
from particle_filter.validation import development as dev
from particle_filter.validation.panel_execution import Panel, PublicCase
from telemetry_sufficiency.custody import file_hash, read

from ..known import ORIGINAL, partition
from ..numerics import seeds
from ..panel import STUDY, fitted_delay, panel_inputs
from ..state_audit import assess

EXTENSION = STUDY / "extension"
ARCHIVE = STUDY.parent / "issue-16/panel"
PINS = {
    "state/convergence.json": "fa8bfc8c2ed17ddea8e62818532dbe7618cac250387ffccb95f87e634d580ef7",
    "state-audit.json": "35f7a97bc474b0076781f98a5afe052786663739415447dfe70698aca9447d57",
    "known/summary.json": "fee8aedbf269a49b64d4c5f56f08bfbd5dfcb9b8a76a3d219385fd35472b95ac",
    "extension/PLAN.md": "dfb02ece5e838a7fe248484754c8195f37e726eb4da72d0a9d78f6f4dc4b845b",
    "../issue-16/panel/convergence.json": "cfb7488a8411c6563b03f4394d0142dcd6c36243d772209f23a7279c75c91df7",
}


def verify_prior(study=STUDY):
    for name, value in PINS.items():
        if file_hash(study / name) != value:
            raise ValueError(f"Changed prior evidence in {name}")
    verified = assess(study / "state")
    if verified != read(study / "state-audit.json") or verified["change"]["passes"]:
        raise ValueError("Expected the original failed doubling")
    original = read(ARCHIVE / "convergence.json")
    for name in ("emissions.json", "readings.json", "seeds.json"):
        if file_hash(ARCHIVE / name) != original["evidence_digests"][name]:
            raise ValueError(f"Changed #16 {name}")
    roots, _, _ = panel_inputs()
    draws = seeds(Panel(None, {}, None, 0, 5701012), "filter")
    if (
        dev.study_source_digest() != original["source_digest"]
        or [r.key for r in roots] != [s["root"] for s in original["slots"]]
        or draws != read(ARCHIVE / "seeds.json")["filter"]
        or draws != read(study / "state/seeds.json")
    ):
        raise ValueError("Incompatible numerical comparison")
    return roots, draws


def _arrays(mapping):
    return {key: np.asarray(value) for key, value in mapping.items()}


def original_laws():
    laws = []
    for fold, row in enumerate(read(ARCHIVE / "emissions.json")):
        d0 = read(STUDY / f"known/fold-{fold}.json")["models"]["D0"]["parameters"]
        if row["delay"] != d0["laws"][0] or row["designs"][3] != d0["transforms"][0]:
            raise ValueError("Changed D0 delay law")
        laws.append(
            Emission(
                designs=tuple(_Design(**_arrays(x)) for x in row["designs"]),
                age=OrdinalBands(**_arrays(row["age"])),
                delay=OrdinalBands(**_arrays(row["delay"])),
                **_arrays(
                    {key: row[key] for key in ("marks", "hurdle", "nb", "new_commits")}
                ),
            )
        )
    return laws


def _restore_fold(fold, original, roots, replays):
    training, _ = partition(roots, fold)
    saved = read(ORIGINAL / f"fold-{fold}.json")
    if (
        file_hash(ORIGINAL / f"fold-{fold}.json")
        != read(ORIGINAL / "summary.json")["fold_evidence"][str(fold)]
    ):
        raise ValueError("Changed thresholds")
    histories = [replays[r.key] for r in training]
    closure = Closure((t.regime, t.end) for history in histories for t in history)
    work = {z: [] for z in "ABC"}
    for history in histories:
        cut = history[-1]
        work[cut.regime].append(cut.end.work_ns)
    return dev.FoldFit(
        fitted_delay(fold, "D2").apply(original),
        closure,
        work,
        saved["thresholds"],
        saved["training_digest"],
        float(np.median([h[-1].reading.pending_count for h in histories])),
    )


def restore(panel_roots):
    """Reconstruct donor tables in their original order, without optimisation."""
    roots = dev.development_inventory()
    with ProcessPoolExecutor(6) as pool:
        replays = dict(
            zip(
                (r.key for r in roots),
                pool.map(dev.replay_root, roots, chunksize=4),
                strict=True,
            )
        )
    cases = [
        PublicCase(tuple(t.reading for t in replays[r.key]), r.fold)
        for r in panel_roots
    ]
    if [[asdict(t) for t in c.history] for c in cases] != read(
        ARCHIVE / "readings.json"
    ):
        raise ValueError("Changed public readings")
    fits = [
        _restore_fold(f, law, roots, replays) for f, law in enumerate(original_laws())
    ]
    if [fit.training_digest for fit in fits] != read(STUDY / "state/convergence.json")[
        "training"
    ]:
        raise ValueError("Changed training complements")
    return fits, cases
