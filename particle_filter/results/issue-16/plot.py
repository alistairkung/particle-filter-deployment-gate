"""Plot the same two filter repeats on two influential development histories."""

from pathlib import Path
import sys

import matplotlib
import numpy as np

from telemetry_sufficiency.custody import read

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot(folder, output):
    runs = read(folder / "steps-128.json")
    fig, axes = plt.subplots(3, 2, figsize=(9, 6), sharex=True, sharey="row")
    fig.subplots_adjust(
        left=0.105, bottom=0.115, top=0.80, right=0.965, hspace=0.25, wspace=0.12
    )
    fig.text(
        0.045, 0.932, "Same readings, different estimates", fontsize=16, weight="bold"
    )
    fig.text(
        0.045,
        0.881,
        "128 particles. Shading marks the first five-second interval after the change.",
        fontsize=10,
    )
    for col, (slot, regime, title) in enumerate(
        [(18, 1, "B6   Elevated background"), (27, 2, "C3   Slow publisher")]
    ):
        axes[0, col].set_title(title, loc="left", weight="bold", fontsize=11, pad=9)
        for repeat, color, style in [(1, "#006980", "-"), (2, "#c04d15", "--")]:
            steps = runs[4 * slot + repeat]
            times = [s["end_ns"] / 1e9 for s in steps]
            curves = (
                [s["regime_probabilities"][regime] for s in steps],
                [s["ess"] for s in steps],
                [1000 * s["mean_work_s"] for s in steps],
            )
            for ax, values in zip(axes[:, col], curves, strict=True):
                ax.plot(
                    times,
                    values,
                    style,
                    marker="o" if repeat == 1 else "s",
                    color=color,
                    ms=3.5,
                    lw=1.7,
                    label=f"Repeat {repeat}",
                )
        for ax in axes[:, col]:
            ax.axvspan(-30, -25, color="#e7ebed", zorder=-1)
            ax.spines[:].set_visible(False)
            ax.tick_params(length=0, pad=5, labelsize=9)
            ax.grid(axis="y", color="#d5dce0", lw=0.6)
            ax.set_axisbelow(True)
            ax.set_xticks(np.arange(-50, 1, 10))
        axes[1, col].axhline(64, ls=":", color="#5d6770", lw=1)
        axes[2, col].set_xlabel("Interval end relative to decision (s)", labelpad=7)
    axes[0, 0].set(yticks=[0, 0.5, 1], ylim=(-0.05, 1.05), ylabel="P(B) or P(C)")
    axes[1, 0].set(yticks=[0, 64, 128], ylim=(-5, 133), ylabel="ESS")
    axes[2, 0].set(yticks=[0, 100, 200], ylim=(-8, 210), ylabel="Mean work (ms)")
    fig.legend(
        *axes[0, 0].get_legend_handles_labels(),
        loc="upper right",
        bbox_to_anchor=(0.98, 0.984),
        frameon=False,
        ncol=2,
    )
    fig.savefig(output, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    plot(Path(sys.argv[1]), sys.argv[2])
