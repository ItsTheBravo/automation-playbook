"""Build automation_playbook.xlsx from the CSVs, in the warm editorial house style (charcoal and terracotta on cream).

    python tools/build_workbook.py            # writes automation_playbook.xlsx next to this repo's README

Sheets: Register (the filled register), ROI (real figures only), Intake scoring (with the priority formula). The
workbook is generated, not kept in the repository.
"""
from __future__ import annotations

import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "automation_playbook.xlsx"
CHARCOAL, CREAM, TERRACOTTA, TAUPE = "2B2A28", "FAF7F2", "B5532A", "E6DED2"
FONT = "Aptos"
NOTES = {"What it does", "Basis", "Notes", "Reasons", "Request", "Systems", "Hours saved", "Before (hands-on)",
         "After (hands-on)", "Trigger", "Owner"}
NUMBERS = {"Saved per unit (minutes)": "#,##0.0;-#,##0.0;\"-\"", "Units to date": "0", "Hours saved to date":
           "#,##0;-#,##0;\"-\"", "Value (1-5)": "0", "Effort (1-5)": "0", "Risk (1-5)": "0", "Priority": "0"}


def read(path: Path) -> tuple[list[str], list[list[str]]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    return rows[0], rows[1:]


def width(name: str) -> int:
    if name in ("Automation", "Request"):
        return 34
    if name in ("What it does", "Basis", "Notes", "Reasons"):
        return 70
    if name in NOTES:
        return 40
    return 15


def sheet(book: Workbook, title: str, heading: str, fields: list[str], rows: list[list], tab: str,
          blank_rows: int = 0, formula: str | None = None) -> None:
    ws = book.create_sheet(title)
    ws.sheet_properties.tabColor = tab
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 90
    ws["A1"] = heading
    ws["A1"].font = Font(name=FONT, size=20, bold=True, color=CHARCOAL)
    ws.row_dimensions[1].height = 32
    header_row = 3
    thin = Side(style="thin", color=TAUPE)
    for col, name in enumerate(fields, start=1):
        cell = ws.cell(header_row, col, name)
        cell.font = Font(name=FONT, size=11, bold=True, color=CREAM)
        cell.fill = PatternFill("solid", fgColor=CHARCOAL)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(left=Side(style="thin", color="BFBFBF"), right=Side(style="thin", color="BFBFBF"),
                             top=Side(style="thin", color="BFBFBF"), bottom=Side(style="medium", color=TERRACOTTA))
        ws.column_dimensions[get_column_letter(col)].width = width(name)
    ws.row_dimensions[header_row].height = 26
    body = [list(row) for row in rows] + [[""] * len(fields) for _ in range(blank_rows)]
    for offset, values in enumerate(body, start=1):
        r = header_row + offset
        for col, name in enumerate(fields, start=1):
            value = values[col - 1] if col - 1 < len(values) else ""
            if name in NUMBERS and value not in ("", None):
                try:
                    value = float(value) if "." in str(value) else int(value)
                except ValueError:
                    pass
            cell = ws.cell(r, col, value if value != "" else None)
            cell.font = Font(name=FONT, size=11, color=CHARCOAL)
            cell.border = Border(top=thin, bottom=thin)
            cell.alignment = Alignment(vertical="top", wrap_text=name in NOTES)
            if name in NUMBERS:
                cell.number_format = NUMBERS[name]
        if formula:
            column = fields.index("Priority") + 1
            letters = {name: get_column_letter(fields.index(name) + 1) for name in ("Value (1-5)", "Effort (1-5)",
                                                                                   "Risk (1-5)")}
            ws.cell(r, column, formula.format(row=r, **{k.split(" ")[0].lower(): v for k, v in letters.items()}))
    for row in ws.iter_rows(min_row=1, max_row=header_row + len(body), max_col=len(fields)):
        for cell in row:
            if cell.font.name != FONT:
                cell.font = Font(name=FONT, size=11, color=CHARCOAL)
    ws.freeze_panes = ws.cell(header_row + 1, 2)
    ws.auto_filter.ref = f"A{header_row}:{get_column_letter(len(fields))}{header_row + len(body)}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{header_row}:{header_row}"


def build(out: Path = OUT) -> Path:
    book = Workbook()
    book.remove(book.active)
    fields, rows = read(ROOT / "register" / "automation_register.csv")
    sheet(book, "Register", "Automation register", fields, rows, CHARCOAL)
    fields, rows = read(ROOT / "register" / "roi.csv")
    sheet(book, "ROI", "Return on investment: real figures only", fields, rows, TERRACOTTA)
    fields, rows = read(ROOT / "templates" / "intake_scoring.csv")
    sheet(book, "Intake scoring", "Intake scoring: value, effort, risk", fields, rows, "A89F91", blank_rows=10,
          formula="=IF(COUNT({value}{row},{effort}{row},{risk}{row})=3,{value}{row}+(6-{effort}{row})+(6-{risk}{row}),\"\")")
    book.save(out)
    return out


if __name__ == "__main__":
    print(f"wrote {build()}")
