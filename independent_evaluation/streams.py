"""Re-derive the allocation independently, including the nested physical tape keys."""

from hashlib import sha256

import numpy as np

from .design import NAMESPACE, PAIRS, PARTICLES, SIZE, bootstrap_seed, require_release


def _entropy(name):
    return int(sha256(name.encode()).hexdigest(), 16)


def _physical_keys(draws):
    for i in range(PARTICLES):
        seed = _entropy(f"{draws.filter}/pf/propagate/{i}")
        yield from np.random.PCG64(seed).random_raw(12)
    for k in range(PAIRS):
        seed = _entropy(f"{draws.forecast}/pf-forecast/future/{k}")
        yield np.random.PCG64(seed).random_raw()


def audit(panel, slots):
    require_release(panel)
    base = f"{NAMESPACE}/{panel}"
    count = 3 * SIZE[panel]
    expected = np.random.PCG64(_entropy(f"{base}/allocation")).random_raw(2 * count)
    actual = [n for s in slots for n in (s.draws.filter, s.draws.forecast)]
    if len(set(actual)) != 2 * count or actual != expected.tolist():
        raise ValueError("Invalid master seed allocation")
    streams = {_entropy(f"{base}/allocation")}
    for purpose in ("bootstrap", "bootstrap-audit"):
        seed = bootstrap_seed(panel, audit=purpose == "bootstrap-audit")
        if seed != _entropy(f"{base}/{purpose}") or seed in streams or seed in actual:
            raise ValueError("Invalid bootstrap stream")
        streams.add(seed)
    # One shared set across all half-lives and the work ablation. Each raw
    # word becomes a separate simulator root in the particle-filter namespace.
    keys = np.fromiter(
        (key for s in slots for key in _physical_keys(s.draws)),
        dtype="<u8",
        count=count * (12 * PARTICLES + PAIRS),
    )
    checksum = sha256(keys.tobytes()).hexdigest()
    keys.sort()
    if (keys[1:] == keys[:-1]).any():
        raise ValueError("Repeated hypothetical tape")
    return dict(
        unique_physical_keys=len(keys),
        distinct_master_draws=len(actual),
        bootstrap_streams=2,
        ordered_keys_sha256=checksum,
    )
