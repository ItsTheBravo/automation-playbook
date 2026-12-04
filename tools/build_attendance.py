"""A blank attendance sheet for an internal session, in the house style. The filled copy holds names, so it stays private.

    python tools/build_attendance.py                              # attendance.xlsx for the 30-minute assistant session
    python tools/build_attendance.py --title "Power BI as code" --date 2027-01-14 --out pbi_session.xlsx

Room for 30 people. The total row counts who attended and averages the 1-to-5 "was it useful?" score; only those totals
are shared outside the team.
"""
from __future__ import annotations

import argparse
import datetime as dt
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

from build_workbook import CHARCOAL, CREAM, FONT, ROOT, TAUPE, TERRACOTTA

BEIGE, GREY, LINE = "F3EDE3", "7A736A", "BFBFBF"
FIELDS = [("Attendee", 40), ("Role or team", 30), ("Attended", 15), ("Useful (1-5)", 15),
          ("One thing they'll try", 70), ("Follow-up asked for", 70)]
PLACES = 30
TITLE = "How the field-rep assistant gets its answers right"
HEADER = 11


def build(out: Path, title: str = TITLE, date: dt.date | None = None) -> Path:
    book = Workbook()
    ws = book.active
    ws.title = "Attendance"
    ws.sheet_properties.tabColor = CHARCOAL
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 90

    def put(row: int, col: int, value=None, **font) -> None:
        cell = ws.cell(row, col, value)
        cell.font = Font(name=FONT, size=font.pop("size", 11), color=font.pop("color", CHARCOAL), **font)

    put(1, 1, "Session attendance", size=20, bold=True)
    ws.row_dimensions[1].height = 32
    put(3, 1, "Session", size=13, bold=True, color=TERRACOTTA)
    for row, (label, value) in enumerate([("Title", title), ("Date", date), ("Presenter", None),
                                          ("Length", "30 minutes"), ("Format", None)], start=4):
        put(row, 1, label, bold=True)
        put(row, 2, value)
        if label == "Date":
            ws.cell(row, 2).number_format = "dd mmm yyyy"
    put(HEADER - 1, 1, "Attendees", size=13, bold=True, color=TERRACOTTA)

    grey_line = Side(style="thin", color=LINE)
    for col, (name, width) in enumerate(FIELDS, start=1):
        put(HEADER, col, name, bold=True, color=CREAM)
        cell = ws.cell(HEADER, col)
        cell.fill = PatternFill("solid", fgColor=CHARCOAL)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(left=grey_line, right=grey_line, top=grey_line,
                             bottom=Side(style="medium", color=TERRACOTTA))
        ws.column_dimensions[cell.column_letter].width = width
    ws.row_dimensions[HEADER].height = 26

    first, last = HEADER + 1, HEADER + PLACES
    taupe = Side(style="thin", color=TAUPE)
    for row in range(first, last + 1):
        for col, (name, _) in enumerate(FIELDS, start=1):
            put(row, col)
            cell = ws.cell(row, col)
            cell.border = Border(top=taupe, bottom=taupe)
            cell.alignment = Alignment(vertical="top", wrap_text=col >= 5)
            if name == "Useful (1-5)":
                cell.number_format = "0"

    attended = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True)
    attended.add(f"C{first}:C{last}")
    useful = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    useful.add(f"D{first}:D{last}")
    ws.add_data_validation(attended)
    ws.add_data_validation(useful)

    total, listed, share = last + 1, last + 2, last + 3
    for col in range(1, len(FIELDS) + 1):
        put(total, col, bold=True)
        ws.cell(total, col).fill = PatternFill("solid", fgColor=BEIGE)
    ws.cell(total, 1).value = "Total"
    ws.cell(total, 3).value = f'=COUNTIF(C{first}:C{last},"Yes")'
    ws.cell(total, 3).number_format = "0"
    ws.cell(total, 4).value = f'=IFERROR(AVERAGE(D{first}:D{last}),"-")'
    ws.cell(total, 4).number_format = "0.0"
    put(listed, 1, "Names listed", color=GREY)
    put(listed, 3, f"=COUNTA(A{first}:A{last})", color=GREY)
    ws.cell(listed, 3).number_format = "0"
    put(share, 1, "Share who attended", color=GREY)
    put(share, 3, f'=IFERROR(C{total}/C{listed},"-")', color=GREY)
    ws.cell(share, 3).number_format = "0.0%"
    for row in (listed, share):
        for col in range(1, len(FIELDS) + 1):
            if ws.cell(row, col).value is None:
                put(row, col, color=GREY)

    ws.freeze_panes = ws.cell(first, 2)
    ws.auto_filter.ref = f"A{HEADER}:{ws.cell(HEADER, len(FIELDS)).column_letter}{last}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{HEADER}:{HEADER}"
    book.save(out)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--title", default=TITLE)
    parser.add_argument("--date", type=dt.date.fromisoformat, help="the session's date, yyyy-mm-dd")
    parser.add_argument("--out", type=Path, default=ROOT / "attendance.xlsx")
    args = parser.parse_args()
    print(f"wrote {build(args.out, args.title, args.date)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
