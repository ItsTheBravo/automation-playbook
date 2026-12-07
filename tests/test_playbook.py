"""The playbook's filled register and ROI sheet hold only figures with a stated basis, and the workbook builds."""
import csv
import datetime as dt
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_attendance  # noqa: E402
import build_workbook  # noqa: E402
import write_register  # noqa: E402


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_the_csvs_are_what_the_script_writes(tmp_path, monkeypatch):
    monkeypatch.setattr(write_register, "ROOT", tmp_path)
    write_register.main()
    for name in ("register/automation_register.csv", "register/roi.csv"):
        assert (tmp_path / name).read_text(encoding="utf-8") == (ROOT / name).read_text(encoding="utf-8"), name


def test_every_automation_is_complete_and_every_saving_states_its_basis():
    register = rows(ROOT / "register" / "automation_register.csv")
    assert len(register) >= 10
    for row in register:
        assert all(row[field].strip() for field in ("Automation", "What it does", "Owner", "Trigger", "Systems",
                                                    "Hours saved")), row["Automation"]
        if row["Hours saved"] not in (write_register.NOT_MEASURED, "Not applicable (a quality check)"):
            assert row["Basis"].strip(), f"{row['Automation']}: a figure with no basis"


def test_the_roi_rows_add_up_and_name_registered_automations():
    names = {row["Automation"] for row in rows(ROOT / "register" / "automation_register.csv")}
    for row in rows(ROOT / "register" / "roi.csv"):
        assert any(name.startswith(row["Automation"]) for name in names), row["Automation"]
        assert row["Basis"].strip()
        if row["Saved per unit (minutes)"] and row["Units to date"] and row["Hours saved to date"]:
            worked_out = float(row["Saved per unit (minutes)"]) * float(row["Units to date"]) / 60
            assert abs(worked_out - float(row["Hours saved to date"])) < 1, row["Automation"]


def test_the_intake_example_follows_the_priority_rule():
    for row in rows(ROOT / "templates" / "intake_scoring.csv"):
        value, effort, risk = (int(row[f"{name} (1-5)"]) for name in ("Value", "Effort", "Risk"))
        assert int(row["Priority"]) == value + (6 - effort) + (6 - risk)


def test_the_workbook_builds_in_the_house_style(tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    book = openpyxl.load_workbook(build_workbook.build(tmp_path / "playbook.xlsx"))
    assert book.sheetnames == ["Register", "ROI", "Intake scoring"]
    header = book["Register"]["A3"]
    assert (header.fill.fgColor.rgb[-6:], header.font.color.rgb[-6:], header.font.name) == ("2B2A28", "FAF7F2", "Aptos")
    assert book["Register"]["A3"].border.bottom.color.rgb[-6:] == "B5532A"
    assert str(book["Intake scoring"]["G4"].value).startswith("=IF(COUNT(")


def test_the_attendance_sheet_builds_in_the_house_style(tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    ws = openpyxl.load_workbook(build_attendance.build(tmp_path / "a.xlsx", date=dt.date(2027, 1, 14)))["Attendance"]
    header = ws.cell(build_attendance.HEADER, 1)
    assert (header.fill.fgColor.rgb[-6:], header.font.color.rgb[-6:], header.font.name) == ("2B2A28", "FAF7F2", "Aptos")
    assert header.border.bottom.color.rgb[-6:] == "B5532A"
    first, last = build_attendance.HEADER + 1, build_attendance.HEADER + build_attendance.PLACES
    assert ws.cell(last + 1, 3).value == f'=COUNTIF(C{first}:C{last},"Yes")'
    assert {str(v.sqref) for v in ws.data_validations.dataValidation} == {f"C{first}:C{last}", f"D{first}:D{last}"}
    assert ws.freeze_panes == f"B{first}"


def test_the_quarterly_slide_takes_its_figures_from_the_register(tmp_path):
    pptx = pytest.importorskip("pptx")
    import quarterly_summary

    figures = quarterly_summary.figures()
    register = rows(ROOT / "register" / "automation_register.csv")
    assert figures["automations"] == len(register)
    deck = pptx.Presentation(quarterly_summary.build(tmp_path / "q.pptx", "Q4 2026", dt.date(2026, 12, 4)))
    assert len(deck.slides) == 1
    words = " ".join(shape.text_frame.text for shape in deck.slides[0].shapes if shape.has_text_frame)
    assert f"{figures['hours']:,.0f} hours" in words and "Q4 2026 to 4 Dec 2026" in words
    register_text = " ".join(" ".join(row.values()) for row in register)
    for name, what, basis in quarterly_summary.MEASURED:
        if basis.startswith("evaluation set"):      # the evaluation's score, not a register figure
            continue
        for number in re.findall(r"\d+(?:\.\d+)?", what):
            assert number in register_text, (name, number)


def test_the_quarterly_slide_lists_risks_only_when_given(tmp_path):
    pptx = pytest.importorskip("pptx")
    import quarterly_summary

    def words(risks=None):
        deck = pptx.Presentation(quarterly_summary.build(tmp_path / "q.pptx", "Q4 2026", dt.date(2026, 12, 4), risks))
        return " ".join(shape.text_frame.text for shape in deck.slides[0].shapes if shape.has_text_frame)

    assert "Risks" not in words()
    assert "Risks" in words(["A feed has no owner"]) and "A feed has no owner" in words(["A feed has no owner"])
