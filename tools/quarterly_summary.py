"""The quarter on one slide: the register, hours saved to date, measured results and what's next.

    python tools/quarterly_summary.py                                     # quarterly_summary.pptx, as of today
    python tools/quarterly_summary.py --quarter "Q4 2026" --as-of 2026-12-04
    python tools/quarterly_summary.py --risks risks.txt                   # adds a Risks column, one risk a line

The counts and hours come from register/ (the CSVs write_register.py keeps). The measured results and next steps are
listed below, each from a record: the register, the evaluation and the roadmap in docs/how-i-run-automation.md. Risks
are internal, so they come only from a file you pass and are never kept here. The deck is generated, not kept in the
repository; docs/img/quarterly-summary.png is a picture of it.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

import write_register

ROOT = Path(__file__).resolve().parents[1]
CHARCOAL, CREAM, TERRACOTTA, BEIGE, TAUPE, GREY = "2B2A28", "FAF7F2", "B5532A", "F3EDE3", "E6DED2", "7A736A"
FONT = "Aptos"
NO_FIGURE = {write_register.NOT_MEASURED, "Not applicable (a quality check)", "Counted in the weekly scorecard build"}

MEASURED = [   # short forms of the register's figures; a test checks each number is in the register or the evaluation
    ("Weekly scorecards", "about 16 hours a week by hand, now about 1 minute of review", "timed"),
    ("Weekly sales trend report", "about 1.5 days a week, now about 10 minutes", "measured by the analyst"),
    ("Assistant accuracy", "91 of 100 real inputs right", "evaluation set, 1 Dec 2026"),
]
NEXT = [       # the roadmap's Now and Next, and DR-002's review
    "Move the scorecard build's last PC step to the cloud",
    "A faster answer engine with no spreadsheet in the answer path",
    "Check the usage summary's first four Monday runs against the Python report",
]


def read(name: str) -> list[dict]:
    with (ROOT / "register" / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def figures() -> dict:
    register, roi = read("automation_register.csv"), read("roi.csv")
    saved = [row for row in roi if row["Hours saved to date"]]
    return {"automations": len(register),
            "measured": sum(row["Hours saved"] not in NO_FIGURE for row in register),
            "hours": sum(float(row["Hours saved to date"]) for row in saved),
            "hours_from": "; ".join(f"{row['Automation']}, {row['Units to date']} {row['Unit'].lower()}s" for row in saved)}


def text(slide, box: tuple[float, float, float, float], lines: list[tuple[str, int, str, bool]], fill: str | None = None):
    left, top, width, height = (Inches(v) for v in box)
    if fill:
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor.from_string(fill)
        shape.line.color.rgb = RGBColor.from_string(TAUPE)
        shape.shadow.inherit = False
        frame = shape.text_frame
    else:
        frame = slide.shapes.add_textbox(left, top, width, height).text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.TOP
    frame.margin_left = frame.margin_right = Inches(0.15)
    for i, (words, size, colour, bold) in enumerate(lines):
        paragraph = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        paragraph.alignment = PP_ALIGN.LEFT
        paragraph.space_after = Pt(4)
        run = paragraph.add_run()
        run.text = words
        run.font.name, run.font.size, run.font.bold = FONT, Pt(size), bold
        run.font.color.rgb = RGBColor.from_string(colour)


def build(out: Path, quarter: str, as_of: dt.date, risks: list[str] | None = None) -> Path:
    f = figures()
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(13.333), Inches(7.5)
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor.from_string(CREAM)

    text(slide, (0.5, 0.35, 12.3, 0.7), [(f"Automation summary, {quarter} to {as_of.day} {as_of:%b %Y}", 28, CHARCOAL,
                                          True)])
    text(slide, (0.5, 1.0, 12.3, 0.4), [("Real figures only: each names its basis. Unmeasured savings are left out, not "
                                         "estimated.", 13, GREY, False)])
    rule = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.45), Inches(12.3), Emu(28000))
    rule.fill.solid()
    rule.fill.fore_color.rgb = RGBColor.from_string(TERRACOTTA)
    rule.line.fill.background()
    rule.shadow.inherit = False

    tiles = [(f"{f['automations']}", "automations on the register",
              f"described generically; {f['measured']} with a measured saving"),
             (f"{f['hours']:,.0f} hours", "saved to date", f"{f['hours_from']}; measured before, net of the time still spent"),
             ("91 of 100", "assistant answers right", "evaluation set of real inputs, first run 1 Dec 2026")]
    for i, (big, caption, basis) in enumerate(tiles):
        text(slide, (0.5 + i * 4.15, 1.75, 3.95, 1.55),
             [(big, 30, TERRACOTTA, True), (caption, 14, CHARCOAL, True), (basis, 10, GREY, False)], fill=BEIGE)

    columns = [("Measured results", [f"{name}: {what} ({basis})" for name, what, basis in MEASURED])]
    columns += [("Risks", risks)] if risks else []
    columns += [("Next", NEXT)]
    width = (12.25 - 0.2 * (len(columns) - 1)) / len(columns)
    for i, (heading, items) in enumerate(columns):
        text(slide, (0.5 + i * (width + 0.2), 3.55, width, 3.3),
             [(heading, 16, TERRACOTTA, True)] + [(f"•  {item}", 12, CHARCOAL, False) for item in items])

    text(slide, (0.5, 6.95, 12.3, 0.35), [("Sources: register/automation_register.csv, register/roi.csv, the evaluation "
                                           "set, and the roadmap in docs/how-i-run-automation.md", 9, GREY, False)])
    deck.save(out)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--quarter", help='e.g. "Q4 2026" (default: the quarter of --as-of)')
    parser.add_argument("--as-of", type=dt.date.fromisoformat, default=dt.date.today(), help="yyyy-mm-dd")
    parser.add_argument("--out", type=Path, default=ROOT / "quarterly_summary.pptx")
    parser.add_argument("--risks", type=Path, help="a text file, one risk a line: adds a Risks column")
    args = parser.parse_args()
    quarter = args.quarter or f"Q{(args.as_of.month - 1) // 3 + 1} {args.as_of.year}"
    risks = [line.strip() for line in args.risks.read_text(encoding="utf-8-sig").splitlines()
             if line.strip()] if args.risks else None
    print(f"wrote {build(args.out, quarter, args.as_of, risks)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
