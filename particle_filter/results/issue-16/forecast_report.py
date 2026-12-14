"""Render the development forecast appendix and pooled convergence plot."""

from pathlib import Path
import sys

import matplotlib
import numpy as np

from forecast_analysis import assess
from telemetry_sufficiency.custody import read

matplotlib.use("Agg")
import matplotlib.pyplot as plt

LABELS = {"full": "Full", "ablated": "Regime-conditional work"}


def _triplet(values):
    return " / ".join(f"{value:.5f}" for value in values)


def appendix(summary, receipt):
    lines = [
        "# Appendix · Forecast-pair stability",
        "",
        "[Particle-state tables](../bounded/APPENDIX.md) · [Forecast findings](README.md) · [Unrounded estimates](summary.json)",
        "",
        "## Fixed 1,024-particle posteriors",
        "",
        "Entries give RMS within-history seed SD for hold / promote / signed increment. "
        "Each condition has 12 histories. Pooled estimates average the 36 sample variances "
        "before taking square roots. The .030 test applies to each pooled component. "
        "The last numerical column estimates the finite-K addition to signed MSE.",
        "",
        "| K | Variant | A | B | C | Pooled | Added MSE | Test |",
        "|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for k, checks in summary["fixed"].items():
        for label, result in checks.items():
            groups = result["per_regime_rms"]
            cells = [_triplet(groups[z]) for z in "ABC"] + [
                _triplet(result["pooled_rms"])
            ]
            status = "Pass" if result["passes"] else "Fail"
            lines.append(
                f"| {k:,} | {LABELS[label]} | {' | '.join(cells)} | "
                f"{result['increment_variance']:.7f} | {status} |"
            )
    if summary["sensitivity"]:
        lines += [
            "",
            "## Signed loss sensitivity to doubling N",
            "",
            "Full forecast, 2,048 minus 1,024. Each repeat uses one filter seed per "
            "history, held fixed across two independent forecast batches. "
            "SD is the sample standard deviation of the four repeat means. "
            "The conditional estimate multiplies errors from the two batches at each N.",
            "",
            "| Estimate | A | B | C | Pooled | SD | Repeat 0 | Repeat 1 | Repeat 2 | Repeat 3 |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for key, label in (
            ("loss", "Batch 1"),
            ("repeat_loss", "Batch 2"),
            ("conditional_loss", "Conditional"),
        ):
            row = summary["sensitivity"][key]
            values = [
                *row["per_regime"],
                row["larger_minus_smaller_mse"],
                row["seed_sd"],
                *row["by_seed"],
            ]
            lines.append(
                f"| {label} | " + " | ".join(f"{v:+.6f}" for v in values) + " |"
            )
    lines += [
        "",
        "## Computational cost",
        "",
        "All stages use six workers with 144 jobs each. Worker RSS is the maximum "
        "individual process high-water mark recorded in the stage. Workers persist across stages.",
        "",
        "| Stage | Pairs | Wall (s) | Pairs/s | Peak worker RSS (MiB) |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, stage in receipt["stages"].items():
        if name.startswith("particles"):
            pairs = rate = "—"
        else:
            k = (
                int(name.split("-")[-1])
                if name.startswith("fixed")
                else summary["candidate_k"]
            )
            pairs = f"{k * 144:,}"
            rate = f"{k * 144 / stage['wall_s']:.1f}"
        lines.append(
            f"| {name} | {pairs} | {stage['wall_s']:.1f} | {rate} | {stage['max_worker_rss_mib']:.1f} |"
        )
    return "\n".join(lines) + "\n"


def plot(fixed, output):
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.7), sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.18, top=0.76, wspace=0.1)
    x = np.arange(len(fixed))
    for i, (ax, title) in enumerate(
        zip(axes, ("Hold", "Promote", "Signed increment"), strict=True)
    ):
        ax.set_title(title, loc="left", weight="bold")
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=5)
        ax.grid(axis="y", color="#e1e6e9", linewidth=0.8)
        ax.set_axisbelow(True)
        ax.axhline(0.030, color="#51585e", ls=":", label="Limit (0.030)")
        for label, style, color in (
            ("full", "-o", "#006980"),
            ("ablated", "--s", "#b34b11"),
        ):
            values = [row[label]["pooled_rms"][i] for row in fixed.values()]
            ax.plot(
                x,
                values,
                style,
                color=color,
                mfc="none" if label == "ablated" else color,
                lw=1.9,
                ms=10 if label == "ablated" else 5,
                label=LABELS[label],
            )
        ax.set_xticks(x, [f"{k:,}" for k in fixed])
        ax.set(xlabel="Forecast pairs (K)", xlim=(-0.15, x[-1] + 0.15))
    axes[0].set_ylabel("Pooled RMS seed SD")
    axes[0].set_ylim(0, max(0.04, axes[0].get_ylim()[1]))
    fig.legend(
        *axes[0].get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False
    )
    fig.savefig(output, dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    panel, output = map(Path, sys.argv[1:])
    results = assess(panel)
    output.mkdir(parents=True, exist_ok=True)
    (output / "APPENDIX.md").write_text(
        appendix(results, read(panel / "convergence.json"))
    )
    plot(results["fixed"], output / "convergence.png")
