# Intake scoring: value, effort, risk

Score every automation request the same way before anything is built, so "what do we do first, and what do we say no
to" has a written answer. Score in a short call with the requester; write the scores and one line of reasons in the
register's intake sheet ([intake_scoring.csv](intake_scoring.csv)).

## The three scores (1 to 5)

| Score | Value: what it gives back | Effort: what it costs to build and keep | Risk: what happens if it is wrong |
|---|---|---|---|
| 1 | Under an hour a month saved; nobody waits on it | Under a day; no new access | Nobody would notice; internal only |
| 2 | A few hours a month, or a minor annoyance removed | A few days; existing tools | Caught by an existing check before anyone sees it |
| 3 | A few hours a week, or one recurring deadline made safer | One to two weeks; one new data source or connection | Visible to the team; quick to correct |
| 4 | A day a week, or a client deliverable made reliable | Several weeks; new access, a new platform or a client sign-off | Reaches a client or the field; a correction needs explaining |
| 5 | More than a day a week, or something that can't be done by hand at all | A quarter or more; ongoing support | Money, people's data or a contract depends on it |

Measure value in hands-on hours, net: count the review time that remains, not the machine time, and never count the
build time as a saving. If nobody has timed the manual work, time one run before scoring.

## The priority

**Priority = Value + (6 − Effort) + (6 − Risk)**, from 3 to 15.

| Priority | What happens |
|---|---|
| 12 to 15 | Do next: it goes on the roadmap's Now column |
| 9 to 11 | Plan it: Next column, with the missing facts listed |
| 8 or less | Park it: tell the requester why and what would change the score |

A risk of 5 always needs a named sign-off from the business owner before the build starts, whatever the priority.

## Worked example (made up)

A request to email a weekly stock file to the field team: value 2 (about 2 hours a month), effort 2 (a few days, existing
tools), risk 2 (a check catches an empty file). Priority = 2 + 4 + 4 = 10: plan it, Next column.
