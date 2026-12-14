"""Generate tables and first-in-inventory traces for the development comparison."""

from pathlib import Path
import sys

import matplotlib
import numpy as np

from evaluate import evaluate
from telemetry_sufficiency.custody import read

matplotlib.use("Agg")
import matplotlib.pyplot as plt

METHODS = {
    "history": "Temporal history",
    "full": "Full PF",
    "ablated": "Regime-conditional work",
    "prior": "Action prior",
    "age": "Oldest age",
    "current": "Current snapshot",
}


def _calibration(bins):
    count = sum(cell["n"] for cell in bins)
    if not count:
        return "—"
    rates = [
        sum(cell[key] * cell["n"] for cell in bins if cell["n"]) / count
        for key in ("prediction", "event_fraction")
    ]
    return f"{count} · {rates[0]:.3f} / {rates[1]:.3f}"


def appendix(summary):
    populations = summary["comparison"]["populations"]
    lines = [
        "# Appendix · Development comparison",
        "",
        "Each condition has 12 held-out histories. Scores use one paired outcome per history. "
        "Lower scores are better. [Findings](README.md) · [All calibration deciles and scores](summary.json)",
        "",
        "## Predictive performance",
        "",
        "| Condition | Method | Hold Brier | Promote Brier | Signed increment MSE |",
        "|---|---|---:|---:|---:|",
    ]
    for z in ("all", "A", "B", "C"):
        for method, label in METHODS.items():
            score = populations[z]["models"][method]
            lines.append(
                f"| {z} | {label} | {score['hold_brier']:.5f} | {score['promote_brier']:.5f} | {score['increment_mse']:.5f} |"
            )
    lines += [
        "",
        "## Calibration by latest pending count",
        "",
        "Each cell shows the number of histories, mean prediction and observed fraction. "
        "Low includes the training-fold median. High is above it. A dash means no histories. "
        "The linked JSON gives all ten fixed probability bins by action, method, condition and stratum.",
        "",
        "| Method | Action | All | Low | High | Unavailable |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for method, label in METHODS.items():
        bins = populations["all"]["models"][method]["calibration"]
        for action in ("hold", "promote"):
            cells = [
                _calibration(bins[group][action])
                for group in ("all", "low", "high", "unavailable")
            ]
            lines.append(f"| {label} | {action} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "## Hidden-state estimates",
        "",
        "Entries give multiclass Brier / unfinished-work RMSE (ms). "
        "The ablated estimate averages the three training-fold work means using the inferred regime probabilities.",
        "",
        "| Method | All | A | B | C |",
        "|---|---:|---:|---:|---:|",
    ]
    for method, label in METHODS.items():
        cells = []
        for z in ("all", "A", "B", "C"):
            scores = populations[z]["models"][method]
            brier = scores["regime_brier"]
            value = "<.00001" if brier < 0.00001 else f"{brier:.5f}"
            cells.append(f"{value} / {1000 * scores['posterior_work_rmse_s']:.1f}")
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "## Nominal publisher discrimination",
        "",
        "Counts show which of A and B received greater probability, retaining ties.",
        "",
        "| Method | True A · A / B / tie | True B · A / B / tie |",
        "|---|---:|---:|",
    ]
    for method, label in METHODS.items():
        counts = summary["nominal"][method]
        cells = [" / ".join(map(str, counts[z])) for z in "AB"]
        lines.append(f"| {label} | {cells[0]} | {cells[1]} |")
    return "\n".join(lines) + "\n"


def traces(panel, output):
    steps = read(panel / "steps.json")
    fig, axes = plt.subplots(2, 3, figsize=(10, 5), sharex=True, sharey="row")
    fig.subplots_adjust(
        left=0.1, right=0.98, bottom=0.13, top=0.81, hspace=0.15, wspace=0.13
    )
    for col, title in enumerate(
        ("A0 · Reference", "B0 · Elevated demand", "C0 · Slow publisher")
    ):
        row = steps[12 * col]
        time = np.array([s["end_ns"] for s in row]) / 1e9
        mass = np.array([s["regime_probabilities"] for s in row])
        work = [s["mean_work_s"] * 1000 for s in row]
        top, bottom = axes[:, col]
        top.set_title(title, loc="left", weight="bold", fontsize=11)
        for label, values, color, style in zip(
            "ABC",
            mass.T,
            ("#006980", "#bd4e0c", "#7055a6"),
            ("-o", "--s", "-^"),
            strict=True,
        ):
            top.plot(time, values, style, color=color, label=f"P({label})", ms=3.5)
        bottom.plot(time, work, "-o", color="#294e5d", ms=3.5)
        bottom.set_xlabel("Seconds relative to cut")
        bottom.set_xticks(range(-50, 1, 10))
        for ax in (top, bottom):
            ax.spines[:].set_visible(False)
            ax.tick_params(length=0, pad=5)
            ax.grid(axis="y", color="#e1e6e9", lw=0.8)
            ax.set_axisbelow(True)
    axes[0, 0].set_ylabel("Regime probability")
    axes[1, 0].set_ylabel("Mean work (ms)")
    axes[1, 0].set_ylim(bottom=0)
    fig.legend(
        *axes[0, 0].get_legend_handles_labels(),
        loc="upper center",
        ncol=3,
        frameon=False,
    )
    fig.savefig(output, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    panel, output = map(Path, sys.argv[1:])
    summary = evaluate(panel)
    output.mkdir(exist_ok=True, parents=True)
    (output / "APPENDIX.md").write_text(appendix(summary))
    traces(panel, output / "traces.png")
