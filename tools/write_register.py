"""Write the playbook's filled register and ROI sheet (CSV). Kept as code so each figure's source sits beside it.

    python tools/write_register.py

Only figures on record are filled in. "Not measured" means nobody has timed it; it is never a guess.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER_FIELDS = ["Automation", "What it does", "Owner", "Trigger", "Systems", "Hours saved", "Basis"]
NOT_MEASURED = "Not measured"
OWNER = "Me"
REGISTER = [
    ("Weekly scorecard build", "Builds two weekly field-sales scorecard decks (84 charts) from source data, checks every "
     "distribution figure against the dashboard before publishing, and sends a build summary", f"{OWNER} (a colleague runs "
          "it from a setup kit when I'm away)", "Weekly, Mondays", "Python; Power BI (DAX over REST); SQL; "
     "PowerPoint; Outlook; Windows Task Scheduler", "About 16 hours a week by hand; about 10 minutes with the app from "
     "June 2026; about 1 minute of review with the pipeline from October 2026",
     "Before: timed each week. After: the app's hands-on time (owner), then the review time; 23 to 33 minutes of "
     "unattended machine time not counted"),
    ("Weekly scorecard app export", "Previews the weekly decks and exports them to PDF and PowerPoint in headless "
     "Chromium, with per-chunk retries, rerun-safe output and a run log", OWNER, "By hand, weekly", "Streamlit; Python; "
     "Playwright; PowerPoint", "Counted in the weekly scorecard build",
     "Part of the weekly scorecard build; not counted again here"),
    ("Morning data pull and dashboard refresh", "Runs a dashboard's SQL queries each morning, lands the results on a team "
     "site, then refreshes the Power BI dataflow and models in the service", OWNER, "Scheduled: daily 07:00",
     "Python; SQL; Parquet; SharePoint; Power BI dataflow and REST API", NOT_MEASURED, ""),
    ("Field-rep assistant (two client teams)", "A weekly build of every store's brief, answered by a deterministic lookup "
     "in a Teams agent, a phone app and a 07:00 morning card; no AI-written answers", OWNER, "Weekly build; questions on "
     "demand", "Python; Copilot Studio; Power Apps; Power Automate; Office Scripts; SharePoint lists",
     "7.2 minutes before, 0.8 minutes now, per store brief",
     "Stopwatch with 5 reps at the 18 Nov 2026 onboarding session; about 58 minutes a rep a day across 9 planned calls"),
    ("Assistant evaluation set", "Scores the assistant on 100 real inputs with labelled answers whenever its code or "
     "phrase list changes, and keeps a results table", OWNER, "Every weekly build and every change", "Python; pytest",
     "Not applicable (a quality check)", ""),
    ("Weekly assistant usage summary", "Counts each week's users, briefs, questions, failures and model cost (always "
     "zero: no model is called) for both assistants, aggregates only", OWNER,      "Scheduled: Mondays 07:00 (switched on "
          "1 Dec 2026)", "Power Automate; SharePoint lists; Teams", NOT_MEASURED, ""),
    ("KPI hub", "Scores two countries' KPIs from one schema and checks the outputs against the source before publishing",
     OWNER, "Monthly", "Python; Power BI; GitHub Actions", "About 20 hours a month of manual scoring before; about 5 "
     "minutes of hands-on time a month now", "Both stated by the owner (the time now on 7 Dec 2026); not timed"),
    ("Dashboard audit", "Read-only audit of Power BI models and reports, with an exceptions register", OWNER,
     "After a dashboard changes, before a client review, and at least monthly", "Python; Power BI REST API; DAX; Fabric "
     "item definitions", NOT_MEASURED, ""),
    ("SOP library publisher", "Turns Markdown SOPs into house-style Word copies on the team site and rebuilds the index "
     "workbook", OWNER, "Whenever an SOP is written or changed", "Python; Word; Excel; SharePoint", NOT_MEASURED, ""),
    ("Request desk", "Intake for data-team requests: request type, requester, owner, priority and needed-by date, with a "
     "Monday digest", OWNER, "Continuous; Monday digest", "Copilot Studio; SharePoint lists; Planner; Teams workflows",
     NOT_MEASURED, ""),
    ("Weekly field compliance decks", "A weekly compliance report and a deck per rep, with a photo audit and an SQL-to-DAX "
     "reconciliation", OWNER, "Weekly, on request", "Python; SQL; DAX; PowerPoint", NOT_MEASURED, ""),
    ("Monthly field newsletter", "Builds the field team's monthly newsletter from the month's visit and KPI data", OWNER,
     "Monthly, in the first working days", "Python; SQL; KPI pipeline", NOT_MEASURED, ""),
    ("Monthly bonus results", "Publishes the month's bonus results once the scores are final", OWNER, "Monthly",
     "KPI pipeline; Excel; SharePoint", NOT_MEASURED, ""),
    ("Visit photo bank", "Pulls visit photos into a searchable Power BI photo bank", OWNER, "By hand for now; a daily "
     "pull is planned", "Python; SQL; Power BI", NOT_MEASURED, ""),
    ("Distribution PDFs on request", "Exports distribution reports to PDF from the Power BI service", OWNER,
     "On request, about monthly", "Python; Power BI; Fabric REST API", NOT_MEASURED, ""),
    ("Test-versus-control impact analysis", "Compares stores that got a field intervention with matched stores that "
     "didn't, from weekly sales data", OWNER, "Weekly once scheduled; quarterly review slides", "Python; SQL; Excel",
     NOT_MEASURED, ""),
    ("Journey-plan scripts", "A weekly journey-plan summary and an export of plan attachments from Outlook", OWNER,
     "Weekly", "Python; PowerShell; Outlook", NOT_MEASURED, ""),
    ("Store list consolidation", "Merges and de-duplicates store lists from several sources, with an audit trail", OWNER,
     "When a source list changes", "Python", NOT_MEASURED, ""),
    ("Code mirror to private repositories", "Copies each build's code and SOPs, with no data, to private repositories",
     OWNER, "After a build's code or SOP changes", "Python; Git; GitHub", NOT_MEASURED, ""),
]
ROI_FIELDS = ["Automation", "Unit", "Before (hands-on)", "After (hands-on)", "Saved per unit (minutes)",
              "Units to date", "Hours saved to date", "Basis", "Build hours", "Added licence cost", "Notes"]
ROI = [
    ("Field-rep assistant", "Store brief", "7.2 minutes", "0.8 minutes", 6.4, "", "",
     "Stopwatch with 5 reps at the 18 Nov 2026 onboarding session; a small benchmark, not a population average", "",
     "None, by design", "About 58 minutes a rep a day across 9 planned calls a day (journey-plan median); briefs to date "
     "left blank here: see the production telemetry in the assistant's repository"),
    ("Weekly scorecard build", "Week", "About 16 hours",
     "About 10 minutes (app, from June 2026); about 1 minute (pipeline, from October 2026)", 950, 25, 396,
     "Before: timed each week (owner, confirmed 15 Dec 2026). Every week counted at the app's 10 minutes, so the pipeline "
     "weeks' extra 9 minutes aren't counted; machine time and development time not counted", "", "",
     "25 weekly cycles, weeks of 1 Jun to 23 Nov 2026: one every week since 1 Jun (owner), less one week made by hand. "
     "Replaces two rows that counted these weeks twice (15 Dec 2026). The period decks every 4 weeks aren't counted"),
    ("KPI hub", "Month", "About 20 hours", "About 5 minutes", 1195, "", "",
     "Both stated by the owner (the time now on 7 Dec 2026); not timed", "", "",
     "Months run to date not recorded, so no hours saved to date"),
]


def write(path: Path, fields: list[str], rows: list[tuple]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        writer.writerows(rows)


def main() -> int:
    write(ROOT / "register" / "automation_register.csv", REGISTER_FIELDS, REGISTER)
    write(ROOT / "register" / "roi.csv", ROI_FIELDS, ROI)
    write(ROOT / "templates" / "automation_register.csv", REGISTER_FIELDS, [])
    write(ROOT / "templates" / "roi.csv", ROI_FIELDS, [])
    print(f"register: {len(REGISTER)} automations; ROI: {len(ROI)} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
