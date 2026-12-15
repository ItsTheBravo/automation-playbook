# Automation-lead playbook

[![ci](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/ci.yml) [![Runs from a clean clone](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/run-from-clone.yml/badge.svg)](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/run-from-clone.yml)

Templates for running automation in a BI team (intake, ROI, decisions, runbooks, roadmap) and my own automation
register, filled in with real figures only. Everything is generic: no client, retailer or colleague names, and no data.

## What's here

| File | Use it to |
|---|---|
| [docs/how-i-run-automation.md](docs/how-i-run-automation.md) | Read how I use these templates: intake, return on investment, roadmap, enablement and mentoring, on one page |
| [register/automation_register.csv](register/automation_register.csv) | See every automation I run: what it does, owner, trigger, systems, hours saved and the basis for that figure (19 automations, described generically) |
| [register/roi.csv](register/roi.csv) | Return on investment with real figures only: before and after per unit, units to date, the basis; blank where nobody has measured |
| [templates/intake_scoring.md](templates/intake_scoring.md) | Score a request on value, effort and risk, and turn the scores into Now, Next or Park |
| [templates/decision_record.md](templates/decision_record.md) | Record why a tool or design was chosen; two real records in [decisions/](decisions/) |
| [templates/runbook.md](templates/runbook.md) | Write the one page that lets someone else run, rerun and escalate an automation |
| [templates/roadmap.md](templates/roadmap.md) | Keep Now, Next, Later and Retired, each item with a measure of success |
| [tools/build_workbook.py](tools/build_workbook.py) | Build an Excel version of the register, ROI and intake sheets (charcoal and terracotta house style) |
| [tools/write_register.py](tools/write_register.py) | The register's source, so each figure's basis sits beside it |
| [docs/writeups/](docs/writeups/) | Two short write-ups: [how I evaluate a field-rep assistant](docs/writeups/evaluating-a-field-rep-assistant.md) and [a build that stops instead of publishing a wrong number](docs/writeups/a-build-that-stops.md) |
| [docs/leadership/30-minute-session.md](docs/leadership/30-minute-session.md) | Run a 30-minute internal session on the assistant (or on Power BI as code) and record who came |
| [tools/build_attendance.py](tools/build_attendance.py) | Build the session's attendance sheet in the house style; a filled copy holds names, so it stays private |
| [tools/quarterly_summary.py](tools/quarterly_summary.py) | Build the quarter's one-slide summary from the register and ROI sheet (below) |

## The rules the figures follow

- **Measured or stated, never estimated.** Every saving names its basis: timed, stated by the owner, or a benchmark of
  so many people.
- **Net, not gross.** Count the review time that remains; don't count unattended machine time as work; never count the
  build time as a saving.
- **"Not measured" means nobody has timed it.** Time one manual run before claiming anything.
- **Blank is not zero.** Empty ROI cells (build hours, an hourly cost) are facts not yet recorded.

## What the register shows today

19 automations. Three have figures on record:

| Automation | Figure | Basis |
|---|---|---|
| Weekly scorecard build | About 16 hours a week by hand; about 10 minutes with the app from June 2026, and about 1 minute of review with the pipeline from October. About 396 hours saved over 25 weekly cycles (1 Jun to 23 Nov 2026) | Before: timed each week; every week counted at the app's 10 minutes; machine time and build time not counted |
| Field-rep assistant | 7.2 minutes per store brief before; 0.8 minutes now. About 58 minutes a rep a day across 9 planned calls a day | Stopwatch with 5 reps at the 18 Nov 2026 onboarding session (a small benchmark); calls per day from the journey plan (median) |
| KPI hub | About 20 hours a month of manual scoring before; about 5 minutes of hands-on time a month now | Both stated by the owner (the time now on 7 Dec 2026); not timed |

Of the other 16, 14 say "Not measured", one is a quality check (the evaluation set), and one, the scorecard app's
export, is part of the scorecard build, so its time isn't counted twice.

## The quarter on one slide

![The quarter on one slide: 19 automations on the register, 396 hours saved to date and 91 of 100 assistant answers right, with measured results and next steps](docs/img/quarterly-summary.png)

*What it shows: the slide `tools/quarterly_summary.py` builds from the register and ROI sheet, as of 15 Dec 2026. Every
figure on it names its basis. Risks are internal: `--risks <file>` adds them for a run that stays in-house.*

## How to run it

You need Git and Python 3.12.

**Windows (PowerShell)**
```powershell
git clone https://github.com/ItsTheBravo/automation-playbook.git
cd automation-playbook
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt pytest
python -m pytest -q
python tools/write_register.py       # rewrite the CSVs from their source
python tools/build_workbook.py       # automation_playbook.xlsx
python tools/build_attendance.py     # attendance.xlsx
python tools/quarterly_summary.py    # quarterly_summary.pptx
```
If PowerShell blocks `Activate.ps1`, skip it and type `.venv\Scripts\python` in place of `python`.

**macOS**
```bash
git clone https://github.com/ItsTheBravo/automation-playbook.git
cd automation-playbook
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt pytest
python -m pytest -q
python tools/write_register.py
python tools/build_workbook.py
python tools/build_attendance.py
python tools/quarterly_summary.py
```

The workbook, sheet and slide are generated, not kept in the repository. The `run-from-clone` workflow runs these steps
on Windows and macOS whenever this section or the requirements change.

## What this proves

- Running automation as a portfolio, not as one-off scripts: a register of 19 automations, intake scoring, decision
  records, runbooks, a roadmap and a one-slide quarterly summary.
- Honest return on investment: every saving names its basis (timed, measured or stated), nothing is counted twice, and
  a blank stays blank until someone measures it.

Built with GitHub Copilot.
