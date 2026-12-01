# Automation-lead playbook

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

## Run it

```powershell
python -m pip install -r requirements.txt
python tools/write_register.py     # rewrite the CSVs from their source
python tools/build_workbook.py     # automation_playbook.xlsx (not kept in the repository)
python -m pytest -q
```
