"""The playbook's filled register and ROI sheet hold only figures with a stated basis, and the workbook builds."""
import csv
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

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
