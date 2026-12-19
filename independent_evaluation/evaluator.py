"""Private prefix and matched outcome custody. No prediction functions."""

from simulator.observations import parse_history
from simulator.replay import run_future
from simulator.workload import primitive_tape
from telemetry_sufficiency import CONDITIONS, plant

from .design import NAMESPACE, SIZE, require_release
from .records import digest


def _tape(panel, key, phase):
    require_release(panel)
    condition = CONDITIONS["ABC".index(key[0])]
    index = int(key[1:])
    if index not in range(SIZE[panel]) or key != f"{key[0]}{index:03}":
        raise ValueError("Unexpected root")
    root = (
        (plant.NAMESPACE, condition, panel, index)
        if panel == "development"
        else (NAMESPACE, condition, index)
    )
    config = plant.CONFIG
    return condition, primitive_tape(
        config,
        root,
        phase,
        reference_rate=config.reference,
        extra_rate=config.extra if condition == "contention" else 0,
        extra_after_ns=plant.ONSET if phase == "prefix" else None,
    )


def public_history(panel, key):
    condition, prefix = _tape(panel, key, "prefix")
    _, cut = plant.start_prefix(condition, prefix)
    return parse_history(cut["history"])


def outcome(panel, key, history):
    condition, prefix = _tape(panel, key, "prefix")
    _, future = _tape(panel, key, "future")
    branches = {}
    shared = None
    for name, share in (("hold", plant.CONFIG.hold), ("promote", plant.CONFIG.promote)):
        model, cut = plant.start_prefix(condition, prefix)
        if parse_history(cut["history"]) != history or (
            shared is not None and cut != shared
        ):
            raise ValueError("Prefix reconstruction failed")
        shared = cut
        run_future(model, future, share)
        branches[name] = dict(
            **plant.endpoint(model),
            cut_digest=cut["state_digest"],
            future_digest=digest(future),
            admissions_digest=plant.verify_admissions(model, prefix, future, share),
        )
    return dict(
        branches=branches,
        work_s=shared["truth"]["unfinished"],
        prefix_digest=shared["prefix_digest"],
    )
