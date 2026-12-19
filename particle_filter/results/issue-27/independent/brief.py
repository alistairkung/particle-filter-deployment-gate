"""Typeset the standalone findings from the checked exhibits using ReportLab."""

import argparse
import csv
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
W, H = A4
X = 40
WIDTH = W - 2 * X
INK = "#142E45"
TEAL = "#006E70"
MUTED = "#415D6F"
RULE = "#C8D8DC"


def data(name):
    with (HERE / "tables" / f"{name}.csv").open() as src:
        return list(csv.DictReader(src))


def text(c, x, y, value, size=10, font="Regular", color=INK, right=False):
    c.setFont(font, size)
    c.setFillColor(colors.HexColor(color))
    draw = c.drawRightString if right else c.drawString
    draw(x, H - y, value)


def rule(c, y):
    c.setStrokeColor(colors.HexColor(RULE))
    c.setLineWidth(0.65)
    c.line(X, H - y, W - X, H - y)


def paragraph(c, y, body, limit, size=10, color=INK):
    style = ParagraphStyle(
        "body",
        fontName="Regular",
        fontSize=size,
        leading=size * 1.44,
        textColor=colors.HexColor(color),
    )
    p = Paragraph(body, style)
    _, height = p.wrap(WIDTH, H)
    if y + height > limit:
        raise ValueError((body, y + height, limit))
    p.drawOn(c, X, H - y - height)


def page(c, num, label, title):
    text(c, X, 38, "AIMS5701     /     INDEPENDENT EVALUATION", 9, "Bold", TEAL)
    text(c, W - X, 38, label.upper(), 8.5, "Bold", MUTED, True)
    rule(c, 50)
    text(c, X, 86, title, 22, "Serif")
    rule(c, 789)
    text(
        c,
        X,
        808,
        "19 DEC 2026    /    FREEZE  a7b09f2    /    EVIDENCE  bc9c057",
        8,
        "Regular",
        MUTED,
    )
    text(c, W - X, 808, f"{num:02d}    /    04", 8.5, "Bold", TEAL, True)


def heading(c, y, value):
    text(c, X, y, value, 12, "Bold", TEAL)


def chart(c, y, name, height):
    width = min(
        WIDTH,
        height
        * 8
        / {"intervals": 2.15, "state": 3.1, "risk": 3.1, "calibration": 3.9}[name],
    )
    c.drawImage(
        str(HERE / "figures" / f"{name}.png"),
        (W - width) / 2,
        H - y - height,
        width,
        height,
        preserveAspectRatio=True,
        mask="auto",
    )


def table(c, y, headers, rows, edges, step=22, highlight=()):
    for i, row in enumerate([headers, *rows]):
        top = y + i * step
        selected = i in highlight
        if i == 0 or selected:
            c.setFillColor(colors.HexColor(INK if i == 0 else "#E3F1EF"))
            c.rect(X, H - top - step, WIDTH, step, stroke=0, fill=1)
        for j, (cell, edge) in enumerate(zip(row, edges, strict=True)):
            text(
                c,
                X + edge,
                top + 0.5 * step + 3,
                cell,
                8.6 if i == 0 else 9.1,
                "Bold" if i == 0 or selected else "Regular",
                "#FFFFFF" if i == 0 else INK,
                j != 0,
            )
        if i:
            rule(c, top + step)


def primary(c):
    page(c, 1, "01   Findings", "Did filtering improve risk prediction?")
    paragraph(
        c,
        102,
        "The independent comparison was inconclusive. Temporal logistic regression had slightly lower mean squared error than the full D2 particle filter. The paired interval includes differences favouring either method, so the experiment establishes neither superiority nor equivalence.",
        167,
        11,
    )
    heading(c, 185, "Paired losses across 300 independent histories")
    chart(c, 199, "intervals", 133)
    comparisons = [r for r in data("contrasts") if r["sample"] == "independent"]
    rows = []
    for label, r in zip(
        ("Temporal − full D2", "Sampled work − full D2"), comparisons, strict=True
    ):
        lo, hi = float(r["lo"]), float(r["hi"])
        rows.append(
            [
                label,
                f"{float(r['gain']):+.6f}",
                f"[{lo:+.6f}, {hi:+.6f}]",
                f"{float(r['half_width']):.6f}",
            ]
        )
    table(
        c,
        344,
        ["Increment MSE difference", "Estimate", "Paired 95% interval", "Half-width"],
        rows,
        [7, 245, 413, 507],
    )
    paragraph(
        c,
        420,
        "Temporal minus full D2 is the primary comparison. The second contrast asks whether estimating unfinished work helps. Both use 10,000 whole-history resamples within condition, keeping forecasts fixed.",
        474,
        9.5,
        MUTED,
    )
    heading(c, 492, "Predictor performance on the same 300 histories")
    rows = []
    for r in data("scores"):
        if r["group"] == "all":
            rows.append(
                [
                    r["label"],
                    *[
                        f"{float(r[k]):.5f}"
                        for k in ("hold_brier", "promote_brier", "increment_mse")
                    ],
                    f"{float(r['accuracy']):.1%}",
                    f"{float(r['regime_brier']):.5f}",
                    f"{float(r['work_rmse_ms']):.2f}",
                ]
            )
    table(
        c,
        507,
        ["Predictor", "Hold", "Promote", "Inc. MSE", "Accuracy", "Reg. Brier", "Work"],
        rows,
        [7, 172, 241, 317, 384, 451, 508],
        step=21,
        highlight=(4, 5),
    )
    paragraph(
        c,
        709,
        "Hold and Promote are Brier scores. Accuracy and multiclass Brier score describe operating regime. Work is unfinished database service RMSE in milliseconds. Lower losses and higher accuracy are better. The 60 s and 240 s variants are descriptive. The primary half-life remains 120 s.",
        779,
        9.5,
        MUTED,
    )
    c.showPage()


def actions(c):
    page(c, 2, "02   Action risk", "Where the forecasts missed")
    paragraph(
        c,
        102,
        "D2 predicted an average breach risk of 32.7% under Hold and 64.2% under Promote. The observed frequencies were 38.7% and 69.7%. Subtracting the two forecasts cancelled much of their shared underprediction.",
        161,
        10.5,
    )
    heading(c, 176, "Predicted and observed breach frequencies")
    chart(c, 185, "risk", 190)
    paragraph(
        c,
        383,
        "Under elevated demand, 83 of 100 Hold branches and all 100 Promote branches breached. D2 predicted 56.5% and 80.3%. Temporal regression also underestimated both risks. Under reference demand, both methods overestimated Hold risk.",
        440,
        9.6,
        MUTED,
    )
    heading(c, 459, "Calibration by fixed probability decile")
    chart(c, 470, "calibration", 222)
    paragraph(
        c,
        702,
        "Each point represents one occupied forecast bin. Area scales with the number of histories. Pooled means hide differences by condition and backlog. In the 147 histories with at most 15 pending rows, D2 predicted 33.6% Hold risk against 44.9% observed. All slow-publisher histories fell in the higher backlog group.",
        779,
        9.5,
        MUTED,
    )
    c.showPage()


def state(c):
    page(c, 3, "03   State estimates", "Elevated demand was harder to detect")
    paragraph(
        c,
        101,
        "Full D2 correctly classified 249 of 300 histories. It identified 91 reference histories and all 100 slow publishers, yet labelled 42 elevated-demand histories as reference. Temporal regression identified 72 elevated-demand histories and 81 reference histories.",
        166,
        10.5,
    )
    heading(c, 182, "Operating regime and unfinished database work")
    chart(c, 192, "state", 197)
    paragraph(
        c,
        398,
        "In A and B combined, temporal regression distinguished reference from elevated demand 76.5% of the time, versus 74.5% for D2. The largest work error occurred in B, where D2 had 83.72 ms RMSE against 65.47 ms for temporal regression.",
        455,
        9.6,
        MUTED,
    )
    heading(c, 477, "Sensitivity to the assumed transition half-life")
    scores = data("scores")
    rows = []
    for method, label in (
        ("half-life-60", "60 s"),
        ("full", "120 s   ·   primary"),
        ("half-life-240", "240 s"),
    ):
        items = {r["group"]: r for r in scores if r["method"] == method}
        item = items["all"]
        rows.append(
            [
                label,
                f"{float(item['increment_mse']):.6f}",
                *[f"{float(items[g]['accuracy']):.0%}" for g in "ABC"],
                f"{float(item['regime_brier']):.5f}",
                f"{float(item['work_rmse_ms']):.2f}",
            ]
        )
    table(
        c,
        491,
        ["Half-life", "Inc. MSE", "A", "B", "C", "Reg. Brier", "Work (ms)"],
        rows,
        [7, 200, 248, 296, 344, 427, 508],
        highlight=(2,),
    )
    paragraph(
        c,
        594,
        "The 60 s variant had the lowest descriptive incremental loss. Faster switching coincided with better recognition of B and worse recognition of A. No model was reselected. Columns A, B and C show classification accuracy within each condition.",
        655,
        9.6,
    )
    heading(c, 678, "Perfect classification at the cut can hide fragile inference")
    paragraph(
        c,
        691,
        "Two slow-publisher histories briefly lost all weight on the correct regime. Both recovered before the decision. In this condition the primary filter retained a median of 24 distinct initial ancestors at the cut, with a minimum of two. Every history remained in the analysis.",
        780,
        10,
    )
    c.showPage()


def interpretation(c):
    page(c, 4, "04   Interpretation", "Which development findings held up?")
    paragraph(
        c,
        103,
        "The small forecasting differences changed sign. The development advantage in unfinished-work estimation also reversed. The two populations use different histories and fits, so their scores are reported separately.",
        157,
        10.5,
    )
    heading(c, 178, "Development and independent evidence")
    table(
        c,
        192,
        ["Quantity", "Development  ·  36", "Independent  ·  300"],
        [
            ["Temporal incremental MSE", "0.191058", "0.212253"],
            ["Full D2 incremental MSE", "0.190244", "0.212557"],
            ["Temporal − full D2", "+0.000814", "−0.000304"],
            ["Sampled work − full D2", "+0.001313", "−0.000641"],
            ["Work RMSE, temporal / D2", "55.84 / 52.97 ms", "61.79 / 68.93 ms"],
            ["Regime accuracy, temporal / D2", "100% / 88.9%", "84.3% / 83.0%"],
        ],
        [7, 348, 507],
        highlight=(3,),
    )
    paragraph(
        c,
        356,
        "The out-of-fold development ablation interval was positive, but one auxiliary simulation batch reversed direction. The independent interval spans zero. We found no clear forecasting benefit from history-specific work estimates.",
        413,
        9.5,
        MUTED,
    )
    heading(c, 430, "How the comparison was made")
    paragraph(
        c,
        446,
        "Final fits used all 1,200 development histories. The final comparison used 100 unseen histories per condition, twelve five-second readings and one matched pair of 120-second futures per history. Hold kept Java traffic at 25%. Promote raised it to 60%. Each method predicted Promote risk minus Hold risk. We squared its error against the paired binary outcome difference.",
        553,
    )
    heading(c, 562, "How far the evidence extends")
    paragraph(
        c,
        578,
        "The owner accepted residual observation miscalibration prospectively. D2 uses separate delay laws by regime, 2,048 particles and 256 matched forecast pairs per variant. Its pooled numerical pass was narrow. The intervals condition on fixed fits and finite forecasts. They omit extra fitting and simulation variability. The synthetic design cannot establish deployment readiness.",
        682,
    )
    heading(c, 695, "Execution and verification")
    paragraph(
        c,
        710,
        "A single run took 3 h 00 min 24 s. All 307,200 forecast pairs and 300 observed pairs reconciled. Both independent reviews passed. No exclusions, replacements, model changes or partial comparisons occurred.",
        778,
        9.6,
        MUTED,
    )
    c.showPage()


def build(fonts, path):
    for face, name in (
        ("Regular", "DejaVuSans"),
        ("Bold", "DejaVuSans-Bold"),
        ("Serif", "DejaVuSerif-Bold"),
    ):
        pdfmetrics.registerFont(TTFont(face, str(fonts / (name + ".ttf"))))
    if path.exists():
        raise FileExistsError(path)
    c = canvas.Canvas(str(path), pagesize=A4, invariant=True, pageCompression=1)
    c.setTitle("AIMS5701 | Independent evaluation of the D2 particle filter")
    c.setAuthor("AIMS5701")
    c.setSubject(
        "Incremental deployment breach risk under matched simulator continuations"
    )
    c.setCreator("AIMS5701 research extension")
    for draw in (primary, actions, state, interpretation):
        draw(c)
    c.save()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fonts", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.fonts, args.output)
