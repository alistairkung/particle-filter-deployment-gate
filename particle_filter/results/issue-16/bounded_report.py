"""Render the appendix and both plots from a verified development panel."""

from pathlib import Path
import sys

import matplotlib
import numpy as np

from bounded_analysis import assess
from plot_extension import plot_series

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _probability(value):
    if value == 0:
        return "0"
    return "<0.0001" if value < 0.0001 else f"{value:.4f}"


def _table(title, rows):
    lines = [
        f"## {title}",
        "",
        "| Particles | Condition | P(A) | P(B) | P(C) | Mean work (ms) |",
        "|---:|---|---:|---:|---:|---:|",
    ]
    for label, metrics in rows:
        for condition, values in metrics.items():
            probabilities = " | ".join(map(_probability, values[:3]))
            lines.append(
                f"| {label} | {condition} | {probabilities} | {1000 * values[3]:.2f} |"
            )
    return lines + [""]


def appendix(results):
    populations = results["populations"]
    changes = results["doublings"]
    lines = [
        "# Appendix · Corrected observation likelihood",
        "",
        "Each condition contributes 12 histories with four filter seeds each. "
        "Pooling weights all 36 histories equally. "
        "The paired test requires every probability RMS ≤ 0.030 and work RMS ≤ 10 ms "
        "in each condition. Decisions use unrounded values. "
        "The seed table gives the square root of the mean within-history sample variance.",
        "",
        "[Findings and decisions](README.md) · [Unrounded results](summary.json)",
        "",
    ]
    lines += _table(
        "RMS change between paired populations",
        ((f"{n // 2:,} → {n:,}", row["rms"]) for n, row in changes.items()),
    )
    lines += _table(
        "RMS seed standard deviation at fixed population",
        ((f"{n:,}", row["seed_rms"]) for n, row in populations.items()),
    )
    lines += [
        "## Filter cost",
        "",
        "Each stage covers 144 runs on six workers. "
        "The 128–512 stages come from the verification replay. "
        "Worker RSS is the largest individual process high-water mark recorded "
        "during the stage. Processes can persist across stages.",
        "",
        "| Particles | Wall time (s) | Peak worker RSS (MiB) |",
        "|---:|---:|---:|",
    ]
    for n, row in populations.items():
        stage = row["stage"]
        lines.append(
            f"| {n:,} | {stage['wall_s']:.1f} | {stage['max_worker_rss_mib']:.1f} |"
        )
    return "\n".join(lines) + "\n"


def _plot_b(changes, output):
    """Compare the last two doublings on one absolute probability scale."""
    last = list(changes)[-2:]
    matrices = [changes[n]["b_probability_rms_by_history_and_step"] for n in last]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), layout="constrained")
    for ax, n, values in zip(axes, last, matrices, strict=True):
        mesh = ax.imshow(
            values, cmap="Blues", vmin=0, vmax=np.max(matrices), aspect="auto"
        )
        ax.set_title(f"{n // 2:,} → {n:,} particles", loc="left", weight="bold")
        ax.set_xticks(range(12), [*range(-55, 0, 5), "Cut"])
        ax.set_yticks(range(12), [f"B{i}" for i in range(12)])
        ax.set_xlabel("Observation end time (s relative to cut)")
        ax.tick_params(length=0, labelsize=9)
        ax.spines[:].set_visible(False)
    fig.colorbar(mesh, ax=axes, shrink=0.85, label="RMS change in P(B)")
    fig.savefig(output, dpi=170)
    plt.close(fig)


def render(results, output):
    output.mkdir(parents=True, exist_ok=True)
    (output / "APPENDIX.md").write_text(appendix(results))
    seed = {n: row["seed_rms"] for n, row in results["populations"].items()}
    change = {n: row["rms"] for n, row in results["doublings"].items()}
    plot_series(seed, change, output / "convergence.png")
    _plot_b(results["doublings"], output / "background.png")


if __name__ == "__main__":
    render(assess(Path(sys.argv[1])), Path(sys.argv[2]))
