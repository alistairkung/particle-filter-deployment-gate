"""Require a reviewed source and model lock before constructing an independent inventory."""

import os
import platform
import subprocess
import sys
from contextlib import contextmanager
from importlib.metadata import version
from pathlib import Path

from particle_filter.validation.development import DEVELOPMENT, model_digest
from telemetry_sufficiency.custody import file_hash

from .design import NAMESPACE, PAIRS, PARTICLES, SIZE, _release
from .models import LOCK, RESULTS, WORKERS
from .records import digest, read

ROOT = Path(__file__).resolve().parents[1]
THREADS = (
    "VECLIB_MAXIMUM_THREADS",
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
)
BASE = "74f91bd7820a4bc3147d26da6df0a81dd6c04756"
SIMULATOR = "aa48b7aabb2113be41eeba787b4c49af601f8c00"
MODEL = "073dea99c912c1cf8e59e90049d6adf915fdd0a8e5770e2427cf04493a4f8b5a"


def thread_settings(environment):
    values = {name: environment.get(name) for name in THREADS}
    if set(values.values()) != {"1"}:
        raise ValueError("Set all numerical library thread limits to one")
    return values


def _git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def check_imports(modules):
    """The legacy pilot imports experiments.* via an appended path."""
    for name, path in modules.items():
        package = name.split(".")[0]
        if package in {
            "experiments",
            "independent_evaluation",
            "publication_delay",
            "particle_filter",
            "simulator",
            "telemetry_sufficiency",
        }:
            base = ROOT / "feasibility_pilot" if package == "experiments" else ROOT
            if not Path(path).resolve().is_relative_to(base / package):
                raise ValueError(f"Loaded {name} outside its reviewed source")


def snapshot():
    check_imports(
        {
            name: m.__file__
            for name, m in sys.modules.copy().items()
            if getattr(m, "__file__", None)
        }
    )
    directories = [
        ".",
        "independent_evaluation",
        "publication_delay",
        "particle_filter",
        "particle_filter/model",
        "particle_filter/validation",
        "telemetry_sufficiency",
        "simulator",
        "feasibility_pilot/experiments",
    ]
    files = [p for d in directories for p in sorted((ROOT / d).glob("*.py"))]
    files.extend((ROOT / "particle_filter/configs").glob("*.toml"))
    files.extend(
        [
            RESULTS / "PROTOCOL_AMENDMENT.md",
            LOCK,
            ROOT / "feasibility_pilot/requirements.lock",
            ROOT / "requirements-storage.lock",
            ROOT / "docs/simulator-v1-verification.json",
            ROOT / "feasibility_pilot/configs/pilot.toml",
        ]
    )
    lock = read(LOCK)
    if digest(lock) != MODEL or model_digest() != lock["source"]:
        raise ValueError("Changed model lock")
    if any(
        file_hash(DEVELOPMENT / name) != expected
        for name, expected in lock["inputs"].items()
    ):
        raise ValueError("Changed development input")
    if _git("diff", "--name-only", SIMULATOR, "--", "simulator") or _git(
        "diff",
        "--name-only",
        BASE,
        "--",
        "particle_filter",
        "telemetry_sufficiency",
        "feasibility_pilot",
        ":(exclude)particle_filter/results/issue-25",
        ":(exclude)particle_filter/results/issue-27",
    ):
        raise ValueError("Frozen research differs")
    if _git(
        "diff",
        "--name-only",
        "92029223dcdc8579fb79baac1e73bbce6c894456",
        "--",
        "publication_delay",
        "particle_filter/results/issue-25",
    ):
        raise ValueError("Selected D2 implementation or evidence differs")
    packages = [
        s.split("==")[0]
        for p in (
            ROOT / "feasibility_pilot/requirements.lock",
            ROOT / "requirements-storage.lock",
        )
        for s in p.read_text().splitlines()
        if s
    ]
    return dict(
        source={str(p.relative_to(ROOT)): file_hash(p) for p in files},
        simulator_tree=_git("rev-parse", SIMULATOR + ":simulator"),
        model=MODEL,
        packages={n: version(n) for n in packages},
        python=platform.python_version(),
        host=platform.platform(),
        cpus=os.cpu_count(),
        workers=WORKERS,
        threads=thread_settings(os.environ),
        namespace=NAMESPACE,
        particles=PARTICLES,
        pairs=PAIRS,
        sizes=SIZE,
    )


def preflight(panel, authorisation):
    if panel == "development":
        return snapshot()
    freeze = RESULTS / "freeze.json"
    if (
        panel != "independent"
        or not authorisation
        or not freeze.is_file()
        or file_hash(freeze) != authorisation
    ):
        raise ValueError("Explicit owner release of this exact freeze required")
    relative = str(freeze.relative_to(ROOT))
    if _git("rev-parse", "HEAD:" + relative) != _git("hash-object", relative):
        raise ValueError("Freeze must be committed")
    record = read(freeze)
    actual = snapshot()
    verify_freeze(record, actual)
    return actual


def verify_freeze(record, actual):
    if (
        record["reviews"] != {"science": "pass", "engineering": "pass"}
        or record["feasible"] is not True
        or record["snapshot"] != actual
        or record["tree"] != _git("rev-parse", record["commit"] + "^{tree}")
        or _git("diff", "--name-only", record["commit"], "--", *actual["source"])
        or _git(
            "diff", "--cached", "--name-only", record["commit"], "--", *actual["source"]
        )
    ):
        raise ValueError("Preconditions for independent evaluation not satisfied")


@contextmanager
def released_run(panel, authorisation):
    snapshot = preflight(panel, authorisation)
    token = _release.set(panel == "independent")
    try:
        yield snapshot
    finally:
        _release.reset(token)
