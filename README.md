# Automation-lead playbook

[![ci](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/ci.yml) [![Runs from a clean clone](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/run-from-clone.yml/badge.svg)](https://github.com/ItsTheBravo/automation-playbook/actions/workflows/run-from-clone.yml)

Templates for running automation in a BI team (intake, ROI, decisions, runbooks, roadmap) and my own automation
register, filled in with real figures only. Everything is generic: no client, retailer or colleague names, and no data.

## What's here

| File | Use it to |
|---|---|
| [docs/how-i-run-automation.md](docs/how-i-run-automation.md) | Read how I use these templates: intake, return on investment, roadmap, enablement and mentoring, on one page |
| [register/automation_register.csv](register/automation_register.csv) | See every automation I run: what it does, owner, trigger, systems, hours saved and the basis for that figure (20 automations, described generically) |
| [register/roi.csv](register/roi.csv) | Return on investment with real figures only: before and after per unit, units to date, the basis; blank where nobody has measured |
| [templates/intake_scoring.md](templates/intake_scoring.md) | Score a request on value, effort and risk, and turn the scores into Now, Next or Park |
| [templates/decision_record.md](templates/decision_record.md) | Record why a tool or design was chosen; two real records in [decisions/](decisions/) |
| [templates/runbook.md](templates/runbook.md) | Write the one page that lets someone else run, rerun and escalate an automation |
| [templates/roadmap.md](templates/roadmap.md) | Keep Now, Next, Later and Retired, each item with a measure of success |
| [tools/build_workbook.py](tools/build_workbook.py) | Build an Excel version of the register, ROI and intake sheets (charcoal and terracotta house style) |
| [tools/write_register.py](tools/write_register.py) | The register's source, so each figure's basis sits beside it |
| [docs/postmortem-portfolio-leaks.md](docs/postmortem-portfolio-leaks.md) | Read a blameless postmortem of a real incident: client identifiers found in public portfolio repositories, and the checks that now run before every push |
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

20 automations. Four have figures on record:

| Automation | Figure | Basis |
|---|---|---|
| Weekly scorecard build | About 16 hours a week by hand; about 1 minute of review now. About 48 hours saved over the first 3 fully unattended weeks | Before: timed each week; machine time and build time not counted |
| Weekly sales trend report | About 1.5 days (11 to 12 hours) a week before; about 10 minutes now | Before: an analyst's measured end-to-end time, as stated by the owner |
| Field-rep assistant | 7.2 minutes per store brief before; 0.8 minutes now | Timed with 5 reps (a small benchmark) |
| KPI hub | Replaces about 20 hours a month of manual scoring | Stated by the owner; the time it takes now is not yet recorded |

Of the other 16, 14 say "Not measured", one is a quality check (the evaluation set), and one, the scorecard app's
export, is part of the scorecard build, so its time isn't counted twice.

## The quarter on one slide

![The quarter on one slide: 20 automations on the register, 48 hours saved to date and 91 of 100 assistant answers right, with measured results, risks and next steps](docs/img/quarterly-summary.png)

*What it shows: the slide `tools/quarterly_summary.py` builds from the register and ROI sheet, as of 4 Dec 2026. Every
figure on it names its basis.*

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

- Running automation as a portfolio, not as one-off scripts: a register of 20 automations, intake scoring, decision
  records, runbooks, a roadmap and a one-slide quarterly summary.
- Honest return on investment: every saving names its basis (timed, measured or stated), nothing is counted twice, and
  a blank stays blank until someone measures it.
- Operational maturity: a blameless postmortem of a real incident, and the pre-push checks it led to.

Built with GitHub Copilot.
