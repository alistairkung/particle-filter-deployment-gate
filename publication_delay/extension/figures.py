"""Render the retained D2 comparisons, including the original failure."""

import argparse
from pathlib import Path

from matplotlib.figure import Figure
import numpy as np

from telemetry_sufficiency.custody import read
from .inputs import EXTENSION

OLD = "#A54517"
NEW = "#00736B"
BASE = "#5A6880"
SERIES = (
    ("reference", "D0  1,024 → 2,048", BASE),
    ("original", "D2  1,024 → 2,048", OLD),
    ("final", "D2  2,048 → 4,096", NEW),
)


def _clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.20)


def _stability(data):
    fig = Figure(figsize=(10, 4.6), layout="constrained")
    axes = fig.subplots(1, 2)
    for j, (key, label, color) in enumerate(SERIES):
        changes = data[key]["change"]
        shifts = [changes[z] for z in "ABC"]
        for i, values in enumerate(
            (
                [max(s["regime_rms"]) for s in shifts],
                [s["work_rms_s"] * 1000 for s in shifts],
            )
        ):
            ax = axes[i]
            ax.bar(
                np.arange(3) + (j - 1) * 0.245,
                values,
                width=0.22,
                color=color,
                label=label,
            )
    for ax, threshold, title in zip(
        axes,
        (0.03, 10),
        ("Largest regime probability change", "Mean unfinished DB work change (ms)"),
        strict=True,
    ):
        ax.axhline(threshold, color="#252E3E", ls="--", lw=1)
        ax.text(2.4, threshold * 1.024, f"Limit {threshold}", ha="right", fontsize=9)
        ax.set(
            xticks=np.arange(3),
            xticklabels=["A · Reference", "B · Elevated", "C · Slow"],
            ylim=(0, threshold * 1.37),
            ylabel="Paired RMS change",
        )
        ax.set_title(title, loc="left", fontsize=11, weight="bold")
        _clean(ax)
    fig.suptitle("Particle-count stability by operating condition", weight="bold")
    fig.legend(
        *axes[0].get_legend_handles_labels(),
        loc="outside lower center",
        ncols=3,
        frameon=False,
    )
    return fig


def _histories(data):
    fig = Figure(figsize=(10.3, 4.8), layout="constrained")
    left, right = fig.subplots(1, 2)
    x = np.arange(-55, 1, 5)
    for key, label, color in SERIES[1:]:
        series = data[key]
        trajectory = np.array(series["trajectory_rms"])[1, :, 1]
        left.plot(x, trajectory, color=color, marker="o", label=label, ms=4)
        cuts = np.array(series["b_rms_by_history_step"])[:, -1]
        right.scatter(range(12), cuts, s=37, color=color, label=label, zorder=3)
    left.axvline(-30, color=BASE, ls=":")
    left.text(-29, 0.002, "Onset", fontsize=9, color=BASE)
    left.set(xlabel="Seconds to decision", ylabel="RMS change in P(B)", ylim=(0, 0.04))
    left.set_title(
        "Across all elevated-demand histories", loc="left", fontsize=11, weight="bold"
    )
    right.vlines(
        range(12),
        *[
            np.array(data[k]["b_rms_by_history_step"])[:, -1]
            for k in ("original", "final")
        ],
        color="#BDC5CE",
    )
    right.set(
        xticks=range(12),
        xticklabels=[f"B{i}" for i in range(12)],
        ylim=(-0.002, 0.073),
        xlabel="History",
        ylabel="RMS change in P(B)",
    )
    right.tick_params(axis="x", labelsize=9)
    right.set_title("At the cut, by history", loc="left", fontsize=11, weight="bold")
    for ax in (left, right):
        _clean(ax)
    fig.legend(
        *left.get_legend_handles_labels(),
        loc="outside lower center",
        ncols=2,
        frameon=False,
    )
    fig.suptitle("D2 disagreement under elevated demand", weight="bold")
    return fig


def render(folder):
    folder.mkdir(parents=True, exist_ok=False)
    data = read(EXTENSION / "state-audit.json")
    _stability(data).savefig(folder / "stability.png", dpi=180)
    _histories(data).savefig(folder / "histories.png", dpi=180)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    render(parser.parse_args().folder)
