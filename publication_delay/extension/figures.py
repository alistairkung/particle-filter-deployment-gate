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


def _forecasts():
    fixed = read(EXTENSION / "budget-audit.json")["fixed"]
    results = read(EXTENSION / "analysis/summary.json")["comparison"]
    fig = Figure(figsize=(11, 4.6), layout="constrained")
    left, right = fig.subplots(1, 2, gridspec_kw={"width_ratios": [1, 1.12]})
    for i, (variant, color) in enumerate((("full", NEW), ("ablated", BASE))):
        for j, k in enumerate(("256", "512")):
            values = fixed[k][variant]["pooled_rms"]
            left.scatter(
                np.arange(3) + (i - 0.5) * 0.12,
                values,
                marker="o" if j == 0 else "s",
                facecolors=color if j == 0 else "white",
                edgecolors=color,
                s=48,
                lw=1.6,
                label=f"{variant.title()} · {k}",
                zorder=3,
            )
    left.axhline(0.03, ls="--", color="#333A44", lw=1)
    left.annotate(
        "0.0299868",
        xy=(0.94, 0.0299868124),
        xytext=(0.9, 0.0322),
        ha="center",
        fontsize=9,
        arrowprops=dict(arrowstyle="-", color=NEW),
    )
    left.set(
        xticks=[0, 1, 2],
        xticklabels=["Hold", "Promote", "Increment"],
        xlim=(-0.42, 2.42),
        ylim=(0.014, 0.034),
        ylabel="Pooled RMS of batch SD",
    )
    left.legend(loc="lower center", ncols=2, frameon=False, fontsize=8)
    left.set_title(
        "Forecast variability against the .030 limit",
        loc="left",
        fontsize=11,
        weight="bold",
    )
    _clean(left)
    labels = ["Temporal − D0", "Temporal − D2", "D0 − D2", "Ablated − D2"]
    for i, name in enumerate(("D0_primary", "primary", "D0_minus_D2", "ablation")):
        row = results[name]
        color = BASE if i == 0 else NEW
        right.plot(row["interval"], [-i, -i], lw=2.4, color=color)
        right.scatter(row["gain"], -i, s=44, color=color, zorder=3)
        right.text(
            row["gain"],
            -i + 0.2,
            f"{row['gain']:+.5f}",
            ha="center",
            color=color,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5),
            fontsize=9,
        )
    right.axvline(0, ls="--", color="#333A44", lw=1)
    right.set(
        yticks=-np.arange(4),
        yticklabels=labels,
        ylim=(-3.5, 0.68),
        xlim=(-0.019, 0.019),
        xlabel="Signed increment MSE difference",
    )
    right.set_title(
        "Paired 95% intervals on 36 histories", loc="left", fontsize=11, weight="bold"
    )
    right.spines[["top", "left", "right"]].set_visible(False)
    right.tick_params(axis="y", length=0)
    fig.suptitle(
        "Numerical precision and development forecast contrasts", weight="bold"
    )
    return fig


def render(folder):
    folder.mkdir(parents=True, exist_ok=False)
    data = read(EXTENSION / "state-audit.json")
    _stability(data).savefig(folder / "stability.png", dpi=180)
    _forecasts().savefig(folder / "forecasts.png", dpi=180)
    _histories(data).savefig(folder / "histories.png", dpi=180)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    render(parser.parse_args().folder)
