"""Render the known-state appendix from saved out-of-fold distributions."""

import argparse
from pathlib import Path

import numpy as np
from matplotlib.figure import Figure

from telemetry_sufficiency.custody import file_hash, read, save

from .known import NAMES
from .panel import KNOWN, STUDY


def calibration(evidence):
    cells = {}
    for z, letter in enumerate("ABC"):
        for age in range(9):
            mask = (evidence["reg"] == z) & (evidence["age"] == age)
            if not mask.any():
                continue
            observed = np.eye(9)[evidence["observed"][mask]].mean(axis=0)
            cell = dict(n=int(mask.sum()), observed=observed.tolist())
            for name in NAMES:
                error = observed - evidence[name][mask].mean(axis=0)
                cell[name] = dict(
                    error=error.tolist(), tv=float(np.abs(error).sum() / 2)
                )
            cells[letter, age] = cell
    return cells


COLORS = ["#546176", "#AD490D", "#086A68"]
BANDS = ["0", "0–.025", ".025–.1", ".1–.5", ".5–2", "2–5", "5–10", "10–20", ">20"]


def _score_figure(summary, out):
    fig = Figure(figsize=(9, 4.1), layout="constrained")
    ax = fig.subplots()
    labels = ["All intervals", "A · Reference", "B · Elevated", "C · Slow"]
    for j, key in enumerate(("D1-D0", "D2-D0")):
        contrast = summary["contrasts"][key]
        x = [contrast["mean"], *contrast["regime"].values()]
        y = -np.arange(4) + (0.12 if j == 0 else -0.12)
        ax.scatter(x, y, color=COLORS[j + 1], s=42, label=key.replace("-", " − "))
        ax.plot(contrast["interval"], [y[0]] * 2, color=COLORS[j + 1], lw=1.7)
        for value, row in zip(x, y):
            ax.text(
                value + 0.007,
                row,
                f"{value:+.4f}",
                va="center",
                fontsize=9,
                color=COLORS[j + 1],
            )
    ax.set(
        yticks=-np.arange(4),
        yticklabels=labels,
        xlim=(-0.005, 0.141),
        ylim=(-3.47, 0.56),
        xlabel="Change in conditional log probability (nats per reading)",
    )
    ax.axvline(0, color="#8B96AA", lw=0.9)
    ax.spines[["top", "left", "right"]].set_visible(False)
    ax.grid(axis="x", alpha=0.18)
    ax.legend(frameon=False, ncols=2, loc="upper right")
    ax.set_title(
        "Held-out delay scores at known states", loc="left", weight="bold", pad=14
    )
    fig.savefig(out / "scores.png", dpi=200)


def _calibration_figure(cells, out):
    fig = Figure(figsize=(10, 6.5), layout="constrained")
    axes = fig.subplots(1, 3, sharey=True)
    keys = sorted(cells)
    for ax, name in zip(axes, NAMES):
        values = np.array([cells[k][name]["error"][1:] for k in keys])
        image = ax.imshow(values * 100, cmap="RdBu_r", vmin=-25, vmax=25, aspect="auto")
        ax.set(
            xticks=range(8), xticklabels=range(1, 9), title=name, xlabel="Delay band"
        )
        for i, k in enumerate(keys):
            if i and k[0] != keys[i - 1][0]:
                ax.axhline(i - 0.5, color="black", lw=1)
        for i, j in zip(*np.where(abs(values) >= 0.05)):
            ax.text(
                j,
                i,
                f"{100 * values[i, j]:+.0f}",
                ha="center",
                va="center",
                color="white" if abs(values[i, j]) > 0.15 else "#182730",
                fontsize=8,
            )
    axes[0].set(
        yticks=range(len(keys)),
        yticklabels=[f"{z}  ·  {a}   ({cells[z, a]['n']:,})" for z, a in keys],
        ylabel="Regime  ·  age band  (readings)",
    )
    fig.colorbar(
        image,
        ax=axes,
        shrink=0.76,
        extend="both",
        label="Observed minus predicted (percentage points)",
    )
    fig.suptitle("Conditional publication-delay calibration", weight="bold")
    fig.savefig(out / "calibration.png", dpi=200)


def _appendix(cells, folds):
    lines = [
        "# Publication delay · Known-state appendix",
        "",
        "All 14,400 held-out readings enter once. Bands in seconds are "
        + ", ".join(f"{i} = {b}" for i, b in enumerate(BANDS))
        + ". Band 0 is a singleton. Other finite bands exclude the left edge and include the right.",
        "",
        "## Conditional calibration",
        "",
        "For each represented age band, compare observed delay-band proportions with the mean predicted vector. Total variation is half the sum of absolute differences, shown in percentage points. These pooled descriptive errors differ from the repeated fold triggers. Small cells are noisy. The JSON contains every signed difference.",
        "",
        "| Regime | Age band | Readings | D0 | D1 | D2 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for (z, a), cell in cells.items():
        values = " | ".join(f"{100 * cell[m]['tv']:.2f}" for m in NAMES)
        lines.append(f"| {z} | {a} | {cell['n']} | {values} |")
    lines += [
        "",
        "## Training support per fold",
        "",
        "Cells show ranges over five training complements. A history can contribute to multiple bands. Zero means absent, with only feasible uniform smoothing available to an unrepresented band in D2.",
        "",
        "| Regime | Delay band | Observations | Histories |",
        "|---|---:|---:|---:|",
    ]
    for z in "ABC":
        for j in range(9):
            counts = [[f["train"][z][k][j] for f in folds] for k in ("counts", "roots")]
            lines.append(
                f"| {z} | {j} | "
                + " | ".join(f"{min(v)}–{max(v)}" for v in counts)
                + " |"
            )
    lines += [
        "",
        "## Standardised ordinal parameters",
        "",
        "Ranges use training-fold scales. B and C offsets are relative to A in D0 and D1. D2 has no free offsets. Cutpoints are labelled by the represented band below the cut. The number of folds matters for incomplete support.",
        "",
        "| Model | Term | Folds | Min | Max | SD |",
        "|---|---|---:|---:|---:|---:|",
    ]
    slopes = [
        "Start work",
        "End work",
        "Prior pending",
        "Staleness",
        "Unavailable",
        "Marks",
        "Pending",
        "Age band",
    ]
    for name in NAMES:
        for i, group in enumerate("ABC" if name == "D2" else ["joint"]):
            terms = {}
            for fold in folds:
                law = fold["models"][name]["parameters"]["laws"][i]
                labels = [
                    "A offset",
                    "B offset",
                    "C offset",
                    *slopes,
                    "B × pending",
                    "B × age",
                    "C × pending",
                    "C × age",
                ]
                for j, beta in enumerate(law["beta"]):
                    if j == 0 or (name == "D2" and j < 3):
                        continue
                    terms.setdefault(labels[j], []).append(beta)
                for band, cut in zip(
                    law["categories"][:-1], law["cutpoints"], strict=True
                ):
                    terms.setdefault(f"Cut after {band}", []).append(cut)
            for term, v in terms.items():
                lines.append(
                    f"| {name} {group} | {term} | {len(v)} | {min(v):.4f} | {max(v):.4f} | {np.std(v, ddof=1):.4f} |"
                )
    return "\n".join(lines) + "\n"


def render(out):
    out.mkdir(parents=True, exist_ok=False)
    summary = read(KNOWN / "summary.json")
    if any(file_hash(KNOWN / k) != v for k, v in summary["evidence"].items()):
        raise ValueError("Changed held-out evidence")
    folds = [read(KNOWN / f"fold-{i}.json") for i in range(5)]
    records = []
    for i in range(5):
        with np.load(KNOWN / f"held-{i}.npz") as raw:
            records.append(dict(raw))
    cells = calibration(
        {k: np.concatenate([r[k] for r in records]) for k in records[0]}
    )
    save(out / "calibration.json", {f"{z}-{a}": v for (z, a), v in cells.items()})
    (out / "APPENDIX.md").write_text(_appendix(cells, folds))
    _score_figure(summary, out)
    _calibration_figure(cells, out)


def cut_probabilities():
    folder = STUDY / "panel"
    receipt = read(folder / "summary.json")
    values = []
    for name in ("D0", "D2"):
        row = []
        for i in range(12, 24):
            path = folder / f"{name}-{i:02}.json"
            if file_hash(path) != receipt["evidence"][path.name]:
                raise ValueError("Changed sequential evidence")
            case = read(path)
            if case["condition"] != "B":
                raise ValueError("Expected elevated demand")
            row.append(case["steps"][-1]["regime_probabilities"][1])
        values.append(row)
    return np.array(values)


def discrimination(path):
    before, after = cut_probabilities()
    fig = Figure(figsize=(8, 3.8), layout="constrained")
    ax = fig.subplots()
    x = np.arange(len(before))
    ax.vlines(x, before, after, color="#ABB4BF", lw=2)
    ax.axhline(0.5, ls="--", color="#778395", lw=1)
    ax.scatter(
        x,
        before,
        s=48,
        facecolors="white",
        edgecolors=COLORS[0],
        lw=1.5,
        label="D0",
        zorder=3,
    )
    ax.scatter(x, after, s=19, color=COLORS[2], label="D2", zorder=4)
    ax.set(
        xticks=x,
        xticklabels=[f"B{i}" for i in x],
        ylim=(-0.04, 1.06),
        ylabel="Posterior probability of B",
        xlabel="Development history",
    )
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title(
        "Elevated demand at the decision time", loc="left", weight="bold", pad=15
    )
    ax.legend(loc="lower right", bbox_to_anchor=(1, 1), ncols=2, frameon=False)
    with path.open("xb") as stream:
        fig.savefig(stream, format="png", dpi=180)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--include-panel", action="store_true")
    args = parser.parse_args()
    render(args.output)
    if args.include_panel:
        discrimination(args.output / "cuts.png")
