"""Export only the verified archive and the historical out-of-fold comparison."""

from argparse import ArgumentParser
import csv
import json
from pathlib import Path
from statistics import fmean

from matplotlib import rc_context
from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter

from recheck import (
    ACTIONS,
    ARCHIVE,
    BASE,
    CONTRASTS,
    METHODS,
    KEYS,
    load_archive,
    read,
    require,
)

DEV = BASE.parent / "issue-25/extension/analysis"
GROUPS = ("all", "A", "B", "C")
NAMES = {
    "prior": "Prior",
    "age": "Oldest age",
    "current": "Snapshot",
    "history": "Temporal",
    "full": "Full D2",
    "ablated": "D2 sampled work",
    "half-life-60": "D2 at 60 s",
    "half-life-240": "D2 at 240 s",
    "D0": "Full D0",
    "D0-ablated": "D0 sampled work",
}
TEAL = "#006E70"
ORANGE = "#BC4B20"
INK = "#162D43"
GREY = "#D5DFE3"
LABELS = ["Pooled", "A   Reference", "B   Elevated", "C   Slow publisher"]
STYLES = (("history", ORANGE, "s"), ("full", TEAL, "o"))


def score_rows(summary):
    for z in GROUPS:
        group = summary["populations"][z]
        for k in METHODS:
            m = group["models"][k]
            yield dict(
                group=z,
                n=group["n"],
                method=k,
                label=NAMES[k],
                hold_brier=m["hold_brier"],
                promote_brier=m["promote_brier"],
                increment_mse=m["increment_mse"],
                accuracy=m["accuracy"],
                regime_brier=m["regime_brier"],
                work_rmse_ms=1000 * m["posterior_work_rmse_s"],
                nominal_accuracy=m["nominal_accuracy"],
                regime_mean_rmse_ms=1000 * group["regime_mean_rmse_s"],
            )


def calibration_rows(summary):
    for z in GROUPS:
        for k in METHODS:
            calibration = summary["populations"][z]["models"][k]["calibration"]
            for stratum, actions in calibration.items():
                for action, bins in actions.items():
                    for i, b in enumerate(bins):
                        yield dict(
                            group=z,
                            method=k,
                            backlog=stratum,
                            action=action,
                            lower=i / 10,
                            upper=(i + 1) / 10,
                            **b,
                        )


def action_means(summary):
    for z in GROUPS:
        for k in METHODS:
            calibration = summary["populations"][z]["models"][k]["calibration"]
            for stratum, actions in calibration.items():
                for action, bins in actions.items():
                    n = sum(b["n"] for b in bins)

                    def average(name):
                        return (
                            sum(b[name] * b["n"] for b in bins if b["n"]) / n
                            if n
                            else None
                        )

                    yield dict(
                        group=z,
                        method=k,
                        backlog=stratum,
                        action=action,
                        n=n,
                        predicted=average("prediction"),
                        observed=average("event_fraction"),
                    )


def historical():
    joined = json.loads((DEV / "joined.json").read_text())
    models = json.loads((DEV / "summary.json").read_text())["comparison"][
        "populations"
    ]["all"]["models"]
    for k, m in models.items():
        correct = []
        for r in joined:
            probs = r["predictions"][k]["regime_probabilities"]
            correct.append("ABC"[probs.index(max(probs))] == r["regime"])
        yield dict(
            method=k,
            label=NAMES[k],
            n=len(joined),
            hold_brier=m["hold_brier"],
            promote_brier=m["promote_brier"],
            increment_mse=m["increment_mse"],
            accuracy=fmean(correct),
            regime_brier=m["regime_brier"],
            work_rmse_ms=1000 * m["posterior_work_rmse_s"],
        )


def contrasts(summary):
    audit = read(ARCHIVE / "bootstrap-audit.json")
    development = json.loads((DEV / "summary.json").read_text())["comparison"]
    for sample, n, data in (
        ("development", 36, development),
        ("independent", 300, summary),
    ):
        for name, method in CONTRASTS.items():
            record = data[name]
            low, high = record["interval"]
            left, right = (
                audit["intervals"][name] if sample == "independent" else (None, None)
            )
            yield dict(
                sample=sample,
                n=n,
                contrast=name,
                comparator=method,
                gain=record["gain"],
                lo=low,
                hi=high,
                half_width=record["achieved_half_width"],
                variance=record.get("variance"),
                audit_lo=left,
                audit_hi=right,
                interpretation=record["interpretation"],
            )


def records(stages):
    for key in KEYS:
        row = stages["predictions"][key]["row"]
        truth = stages["outcomes"][key]
        for k in METHODS:
            p = row["predictions"][k]
            cells = p.get("cells", {})
            a, b, c = p["regime_probabilities"]
            yield dict(
                key=key,
                condition=key[0],
                method=k,
                pending=row["history"][-1]["pending_count"],
                hold_y=truth["branches"]["hold"]["breach"],
                promote_y=truth["branches"]["promote"]["breach"],
                work_s=truth["work_s"],
                hold=p["hold"],
                promote=p["promote"],
                increment=p["increment"],
                estimated_work_s=p["mean_work_s"],
                p_A=a,
                p_B=b,
                p_C=c,
                **{
                    name: cells.get(name)
                    for name in (
                        "neither",
                        "hold_only",
                        "promote_only",
                        "both",
                        "fallbacks",
                    )
                },
            )


def export_table(path, rows):
    rows = list(rows)
    with path.open("x", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def intervals(summary):
    figure = Figure(figsize=(8, 2.15), layout="constrained")
    ax = figure.subplots()
    ax.axvline(0, color=INK, lw=1, linestyle="--")
    for y, name in enumerate(("ablation", "primary")):
        record = summary[name]
        low, high = record["interval"]
        color = TEAL if y else "#536D82"
        ax.plot(
            [low, high],
            [y, y],
            marker="|",
            markersize=11,
            markeredgewidth=1.6,
            lw=2,
            color=color,
        )
        ax.scatter(
            [record["gain"]], [y], s=70, facecolor=color, edgecolor="white", zorder=4
        )
    ax.set_yticks([0, 1], ["Sampled work − full D2", "Temporal − full D2"])
    ax.set_ylim(-0.55, 1.55)
    ax.set_xlim(-0.0064, 0.0064)
    ax.set_xlabel(
        "Difference in incremental-risk MSE     ·     Positive values favour full D2"
    )
    ax.grid(axis="x", color=GREY)
    return figure


def comparison(summary, states):
    figure = Figure(figsize=(8, 3.1), layout="constrained")
    axes = figure.subplots(1, 2, sharey=True)
    metrics = ("accuracy", "posterior_work_rmse_s") if states else ACTIONS
    means = {
        (v["group"], v["method"], v["action"]): v
        for v in action_means(summary)
        if v["backlog"] == "all"
    }
    for ax, metric, title in zip(
        axes,
        metrics,
        ("Regime accuracy", "Work RMSE (ms)")
        if states
        else ("Hold breach risk", "Promote breach risk"),
        strict=True,
    ):
        for i, z in enumerate(GROUPS):
            if not states:
                x = means[z, "full", metric]["observed"]
                ax.scatter(
                    x,
                    i,
                    marker="|",
                    s=430,
                    lw=2.5,
                    color=INK,
                    label="Observed" if not i else None,
                    zorder=3,
                )
            for k, color, marker in STYLES:
                if states:
                    x = summary["populations"][z]["models"][k][metric]
                    if metric == "posterior_work_rmse_s":
                        x *= 1000
                else:
                    x = means[z, k, metric]["predicted"]
                ax.scatter(
                    x,
                    i + (0.12 if k == "full" else -0.12),
                    color=color,
                    s=48,
                    marker=marker,
                    label=NAMES[k] if not i else None,
                    zorder=4,
                )
        ax.set_title(title, loc="left", weight="bold")
        ax.set_yticks(range(4), LABELS)
        ax.set_ylim(3.5, -0.5)
        if metric == "posterior_work_rmse_s":
            ax.set_xlim(42, 90)
        else:
            ax.set_xlim((0.49, 1.04) if states else (-0.03, 1.04))
            ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.grid(color=GREY, linewidth=0.6)
    figure.legend(
        *axes[0].get_legend_handles_labels(),
        loc="outside lower center",
        ncols=3,
        frameon=False,
    )
    return figure


def reliability(summary):
    figure = Figure(figsize=(8, 3.9), layout="constrained")
    axes = figure.subplots(1, 2, sharey=True)
    for ax, action in zip(axes, ACTIONS, strict=True):
        ax.plot([0, 1], [0, 1], color=INK, lw=1, ls="--", label="Perfect calibration")
        for k, color, marker in STYLES:
            bins = summary["populations"]["all"]["models"][k]["calibration"]["all"][
                action
            ]
            filled = [b for b in bins if b["n"]]
            ax.scatter(
                [b["prediction"] for b in filled],
                [b["event_fraction"] for b in filled],
                s=[b["n"] * 2.6 for b in filled],
                alpha=0.74,
                color=color,
                marker=marker,
                label=NAMES[k],
                edgecolors="white",
                linewidth=0.6,
            )
        ax.set(
            xlim=(-0.04, 1.04),
            ylim=(-0.04, 1.04),
            xlabel="Mean predicted risk",
            aspect="equal",
        )
        ax.set_title(action.title(), loc="left", weight="bold")
        ax.grid(color=GREY, lw=0.5)
    axes[0].set_ylabel("Observed breach fraction")
    figure.legend(
        *axes[0].get_legend_handles_labels(),
        loc="outside lower center",
        ncols=3,
        frameon=False,
        markerscale=0.65,
    )
    return figure


def render(out):
    _, stages, receipt = load_archive()
    verified = json.loads((Path(__file__).parent / "verification.json").read_text())
    require(verified["joined"] == receipt["rows"], "verification receipt")
    summary = read(ARCHIVE / "summary.json")
    tables = out / "tables"
    figures = out / "figures"
    tables.mkdir(parents=True)
    figures.mkdir()
    for name, rows in (
        ("scores", score_rows(summary)),
        ("development", historical()),
        ("contrasts", contrasts(summary)),
        ("calibration", calibration_rows(summary)),
        ("action_means", action_means(summary)),
        ("histories", records(stages)),
    ):
        export_table(tables / (name + ".csv"), rows)
    report = read(ARCHIVE / "report.json")
    (tables / "results.md").write_text(report["table"])
    (figures / "traces.svg").write_text(report["traces"])
    with rc_context(
        {
            "font.size": 10,
            "text.color": INK,
            "axes.labelcolor": INK,
            "axes.edgecolor": GREY,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.spines.left": False,
            "axes.axisbelow": True,
            "xtick.color": INK,
            "ytick.color": INK,
            "ytick.major.size": 0,
            "svg.hashsalt": "d2-evidence-27",
            "svg.fonttype": "path",
        }
    ):
        for name, plot in (
            ("intervals", intervals(summary)),
            ("risk", comparison(summary, False)),
            ("state", comparison(summary, True)),
            ("calibration", reliability(summary)),
        ):
            plot.savefig(figures / f"{name}.png", dpi=300)
            plot.savefig(figures / f"{name}.svg", metadata={"Date": None})


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    render(parser.parse_args().output)
