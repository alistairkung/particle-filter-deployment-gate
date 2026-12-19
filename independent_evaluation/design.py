"""Fixed inventory rules. No evaluator tape generation here."""

from contextvars import ContextVar
from dataclasses import dataclass
from hashlib import sha256

from simulator.workload import rng

NAMESPACE = "aims5701-pf-27-d2-v1"
PARTICLES = 2048
PAIRS = 256
SIZE = {"development": 12, "independent": 100}


# Only the coordinator has a release. Spawned prediction workers start closed.
_release = ContextVar("release", default=False)


def require_release(panel):
    if panel == "development":
        return
    if panel != "independent" or not _release.get():
        raise ValueError("No release for this panel")


@dataclass(frozen=True)
class Draws:
    filter: int
    forecast: int


@dataclass(frozen=True)
class Slot:
    key: str
    draws: Draws


def bootstrap_seed(panel, *, audit=False):
    require_release(panel)
    purpose = "bootstrap-audit" if audit else "bootstrap"
    return int.from_bytes(
        sha256(f"{NAMESPACE}/{panel}/{purpose}".encode()).digest(), "big"
    )


def inventory(panel):
    require_release(panel)
    allocation = rng(NAMESPACE, panel, "allocation")
    count = 3 * SIZE[panel]
    seeds = [int(x) for x in allocation.bit_generator.random_raw(2 * count)]
    if (
        len(set(seeds) | {bootstrap_seed(panel), bootstrap_seed(panel, audit=True)})
        != 2 * count + 2
    ):
        raise ValueError("Stream collision")
    keys = [f"{z}{i:03}" for z in "ABC" for i in range(SIZE[panel])]
    return [
        Slot(key, Draws(seeds[2 * j], seeds[2 * j + 1])) for j, key in enumerate(keys)
    ]
