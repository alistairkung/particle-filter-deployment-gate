"""Render fixed-order tables and vector plots only after the complete join."""

from io import StringIO

LABELS = {
    "prior": "Prior",
    "age": "Oldest age",
    "current": "Snapshot",
    "history": "Temporal",
    "ablated": "D2 sampled work",
    "full": "D2 full",
    "half-life-60": "D2 half-life 60 s",
    "half-life-240": "D2 half-life 240 s",
}


def report(summary, traces, panel):
    from matplotlib import rc_context

    title = (
        "Timing only · in-sample development"
        if panel == "development"
        else "Independent evaluation"
    )
    with rc_context({"svg.hashsalt": "aims5701-pf-27", "font.size": 10}):
        return dict(
            table=_table(summary, title),
            traces=_traces(traces, title),
            scores=_scores(summary["populations"]["all"]["models"], title),
        )


def _table(summary, title):
    lines = [
        f"# {title}",
        "",
        "| Group | Predictor | Hold Brier | Promote Brier | Increment MSE | Regime Brier | Accuracy | Work RMSE (ms) |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for group in ("all", "A", "B", "C"):
        for key, label in LABELS.items():
            m = summary["populations"][group]["models"][key]
            lines.append(
                f"| {group} | {label} | {m['hold_brier']:.6f} | {m['promote_brier']:.6f} | "
                f"{m['increment_mse']:.6f} | {m['regime_brier']:.6f} | {m['accuracy']:.1%} | "
                f"{1000 * m['posterior_work_rmse_s']:.2f} |"
            )
    lines += [
        "",
        "| Increment MSE difference | Mean | Paired 95% interval | Half-width | Direction |",
        "|---|---:|---:|---:|---|",
    ]
    for key, label in (
        ("primary", "Temporal − full"),
        ("ablation", "Sampled work − full"),
    ):
        result = summary[key]
        lo, hi = result["interval"]
        lines.append(
            f"| {label} | {result['gain']:+.6f} | [{lo:+.6f}, {hi:+.6f}] | "
            f"{result['achieved_half_width']:.6f} | {result['interpretation']} |"
        )
    return "\n".join(lines) + "\n"


def _svg(figure):
    for axis in figure.axes:
        axis.spines[["top", "right"]].set_visible(False)
    svg = StringIO()
    figure.savefig(svg, format="svg", metadata={"Date": None})
    return svg.getvalue()


def _scores(models, title):
    from matplotlib.figure import Figure

    figure = Figure(figsize=(10, 4), layout="constrained")
    axes = figure.subplots(1, 3, sharey=True)
    labels = list(LABELS.values())
    for axis, (metric, name) in zip(
        axes,
        (
            ("increment_mse", "Increment MSE"),
            ("hold_brier", "Hold Brier"),
            ("promote_brier", "Promote Brier"),
        ),
        strict=True,
    ):
        values = [models[key][metric] for key in LABELS]
        colors = [
            "#126988" if k == "full" else "#B75329" if k == "history" else "#657480"
            for k in LABELS
        ]
        axis.barh(labels, values, color=colors, height=0.54)
        axis.set_title(name, loc="left")
        axis.set_xlim(left=0)
        axis.grid(axis="x", alpha=0.18)
    axes[0].invert_yaxis()
    figure.suptitle(title + " · pooled losses (lower is better)")
    return _svg(figure)


def _traces(traces, title):
    from matplotlib.figure import Figure

    figure = Figure(figsize=(10, 5), layout="constrained")
    axes = figure.subplots(2, 3, sharex=True, sharey="row")
    for j, z in enumerate("ABC"):
        key = z + "000"
        steps = traces[key]
        ticks = range(-55, 1, 5)
        for i, color in enumerate(("#126988", "#B75329", "#633E88")):
            axes[0, j].plot(
                ticks,
                [s["regime_probabilities"][i] for s in steps],
                label="ABC"[i],
                color=color,
                linestyle=("-", "--", ":")[i],
            )
        axes[0, j].set_ylim(-0.02, 1.02)
        axes[0, j].set_title(key, loc="left")
        axes[1, j].plot(
            ticks, [s["mean_work_s"] * 1000 for s in steps], color="#194F43"
        )
        axes[1, j].set_xlabel("Seconds to decision")
    for axis in axes.flat:
        axis.grid(axis="y", alpha=0.18)
    axes[0, 0].set_ylabel("Regime probability")
    axes[1, 0].set_ylabel("Unfinished DB work (ms)")
    axes[0, 2].legend(ncols=3, frameon=False, loc="lower right", bbox_to_anchor=(1, 1))
    figure.suptitle(title + " · first history per condition")
    return _svg(figure)
