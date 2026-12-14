"""Plot changes across counts and across seeds on separate B and C scales."""

from pathlib import Path
import sys

import matplotlib
import numpy as np

import analyse
from assess_extension import assess
from extend import BASE

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot(folder, output):
    latest = assess(folder)
    original = analyse._state_checks(BASE, analyse.COUNTS)
    seed = original["seed_rms"] | latest["seed_rms"]
    change = {n: row["rms"] for n, row in original["doublings"].items()}
    change[1024] = latest["rms"]
    plot_series(seed, change, output)


def plot_series(seed, change, output):
    x = np.arange(len(seed))
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.9))
    fig.subplots_adjust(left=0.075, right=0.975, top=0.77, bottom=0.21, wspace=0.22)
    for ax, condition, name, ymax in (
        (axes[0], "B", "Elevated background", 0.10),
        (axes[1], "C", "Slow publisher", 0.50),
    ):
        dispersion = [max(row[condition][:3]) for row in seed.values()]
        paired = [max(row[condition][:3]) for row in change.values()]
        ax.set_title(f"{condition}    {name}", loc="left", fontsize=12, weight="bold")
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=6)
        ax.grid(axis="y", color="#e0e5e8", linewidth=0.7)
        ax.set_axisbelow(True)
        ax.axhline(
            0.03, color="#505a61", lw=1.2, ls=":", label="Doubling limit (0.030)"
        )
        ax.plot(
            x,
            dispersion,
            "--s",
            color="#b34b11",
            ms=5,
            lw=1.8,
            label="Within-history seed SD (RMS)",
        )
        ax.plot(
            x[1:],
            paired,
            "-o",
            color="#006980",
            ms=6,
            lw=2.2,
            label="RMS change from previous N",
        )
        ax.set_xticks(x, [f"{n:,}" for n in seed])
        ax.set(
            xlabel="Particles (N)",
            ylim=(-0.04 * ymax, ymax),
            xlim=(-0.15, x[-1] + 0.15),
        )
        ax.set_yticks(np.linspace(0, ymax, 6))
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles[::-1],
        labels[::-1],
        loc="upper center",
        frameon=False,
        ncol=3,
        fontsize=9.5,
        columnspacing=1.6,
    )
    fig.text(
        0.075,
        0.03,
        "Largest cut regime-probability component in each condition. Vertical scales differ.",
        color="#374650",
        fontsize=9.5,
    )
    fig.savefig(output, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    plot(Path(sys.argv[1]), sys.argv[2])
