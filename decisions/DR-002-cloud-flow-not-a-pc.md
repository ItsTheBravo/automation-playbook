# DR-002: A cloud flow, not a scheduled task on a PC, for the weekly usage summary

Date: 2026-12-01        Decided by: BI lead        Status: accepted (built; not yet switched on)

## Context

The field-rep assistants log every question and outcome to lists in the organisation's Microsoft 365 tenant. A weekly
summary was needed: users, briefs, questions, failures and model cost, aggregates only. The existing usage report is a
Python script that reads exported logs on a PC.

## Options considered

1. A Windows scheduled task running the Python report weekly: quickest, but it only runs when that PC is on, signed in
   and connected.
2. A Power Automate flow in the tenant, on the owner's existing SharePoint and Teams connections, built from code with
   the same definitions as the Python report.
3. A Power BI page with scheduled refresh: needs the lists' credentials set up in the service and a published report.

## Decision

Option 2: a flow every Monday at 07:00 that counts the week before for both assistants, adds one row per assistant to a
weekly list and posts the figures to the owner.

## Why this tool

- The rule for every build: "None of this should rely on my machine." A flow runs in the tenant whether or not any PC is
  on.
- No new access or licence: the connections already exist, and the same code-deployment pattern already deploys the
  assistant's morning card flow.
- One definition: the flow is generated from the Python report's own constants, and a test fails if they drift.

## Consequences

- Easier: nothing to keep running on a PC; a history of weekly figures in a list.
- Harder: flow expressions are harder to unit-test than Python, so the first live run is checked by hand against the
  Python report on the same week.
- The flow's run history holds the log rows it read; only the owner can see it, as with the lists themselves.

## Review

After the first four weekly runs: if every week matches the Python report, stop the manual comparison.
