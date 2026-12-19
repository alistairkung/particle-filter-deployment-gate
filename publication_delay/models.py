"""Delay-only alternatives using the existing constrained ordinal likelihood."""

from dataclasses import dataclass, replace

import numpy as np

from particle_filter.model.emission_families import OrdinalBands
from particle_filter.model.likelihood import _Design
from particle_filter.model.outbox_support import BAND_UPPER


def interactions(x):
    """D0 columns end with current count and ordinal age after training scaling."""
    return np.column_stack((x, x[:, 1:2] * x[:, -2:], x[:, 2:3] * x[:, -2:]))


def within_regime(x):
    # Remove all intercepts. Preserve the three unused columns to keep the
    # frozen solver's ridge on every slope and only on slopes.
    capped = x.copy()
    capped[:, :3] = 0.0
    return capped


@dataclass
class Delay:
    name: str
    transforms: tuple
    laws: tuple

    def matrix(self, reg, features):
        if self.name != "D2":
            base = self.transforms[0].matrix(reg, features)
            return interactions(base) if self.name == "D1" else base
        matrix = np.empty((len(reg), features.shape[1] + 3))
        for z, design in enumerate(self.transforms):
            mask = reg == z
            matrix[mask] = design.matrix(reg[mask], features[mask])
        return matrix

    def probabilities(self, x, feasible, smoothing=0.001):
        if self.name != "D2":
            return self.laws[0].probabilities(x, feasible, smoothing)
        result = np.empty((len(x), len(BAND_UPPER)))
        for z, law in enumerate(self.laws):
            selected = x[:, z] == 1
            if selected.any():
                result[selected] = law.probabilities(
                    within_regime(x[selected]), feasible[selected], smoothing
                )
        return result

    def apply(self, emission):
        return replace(emission, designs=(*emission.designs[:3], self), delay=self)


def fit_delay(name, reg, features, observed, feasible):
    if name not in ("D0", "D1", "D2") or set(reg) != {0, 1, 2}:
        raise ValueError("Require a planned specification and all regimes")
    if name != "D2":
        design = _Design.fit(features)
        x = design.matrix(reg, features)
        if name == "D1":
            x = interactions(x)
        return Delay(name, (design,), (OrdinalBands.fit(x, observed, feasible),))
    designs = []
    laws = []
    for z in range(3):
        mask = reg == z
        subset = features[mask]
        design = _Design.fit(subset)
        x = within_regime(design.matrix(reg[mask], subset))
        designs.append(design)
        laws.append(OrdinalBands.fit(x, observed[mask], feasible[mask]))
    return Delay(name, tuple(designs), tuple(laws))


@dataclass
class DelayData:
    reg: np.ndarray
    features: np.ndarray
    observed: np.ndarray
    feasible: np.ndarray


def delay_data(samples):
    """Select the existing delay inputs after counting marks, pending rows and age."""
    from particle_filter.model.likelihood import _context_columns, _reading_columns
    from particle_filter.model.outbox_support import feasible_delay_bands

    contexts, readings = zip(*samples)
    reg, base, prev, prior_age = _context_columns(contexts)
    marks, pending, age, delay = _reading_columns(readings)
    if not np.all(marks > 0):
        raise ValueError(
            "Expected defined delays throughout this fixed development study"
        )
    bands = np.searchsorted(BAND_UPPER, age)
    features = np.column_stack((base, marks, pending, bands))
    observed = np.searchsorted(BAND_UPPER, delay)
    support = feasible_delay_bands(reg, marks, prev, prior_age, age, pending)
    if not support[np.arange(len(reg)), observed].all():
        raise ValueError("Observed band outside physical support")
    return DelayData(reg, features, observed, support)
