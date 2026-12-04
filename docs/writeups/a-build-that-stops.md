# A build that stops instead of publishing a wrong number

Every Monday a client gets two scorecard decks: 84 charts on store coverage, distribution and space for a field team.
Built by hand, they took about 16 hours a week (timed). Since October 2026 a scheduled build has made them, and review
takes about a minute.

The time saved isn't the interesting part. What made it safe to automate is one rule: **when the build can't show that a
figure is right, it stops.**

## What "right" means

Before a deck can be published, the build checks it three ways:

- **Against the dashboard the client already trusts.** Every distribution figure in both decks (80 of 80 in each) is
  compared with the same figure in the Power BI dashboard, for this week and last. Any difference stops publication.
- **Against last week's deck.** Earlier weeks must be unchanged and this week added. Each week-on-week callout must equal
  its chart's last two points. Every page is compared with last week's PDF, with every changed pixel marked.
- **Against its sources.** Every source must have refreshed that morning, and every data model must have the shape the
  build expects. A failed source marks the deck as a draft. Nothing fills the gap with a guess or a blank page.

Each Monday a summary goes to me and a colleague: what was built, what was checked, and anything that stopped it.

## When it stopped for real

In November, while I was on leave, one data feed still ran under a colleague's account, and it failed. The build didn't
publish. That week's decks were made by hand, and the next week's went out two days late. It cost a hand-built week and a
late one, but the build never published a figure it couldn't check. The feed now reads only from team sites, so it no
longer depends on one person's account.

## Why the checks can be trusted

When the client's field-data system changed, the rules were checked against the data team's own rebuild. They matched on
699 of 699, 1,083 of 1,083 and 1,101 of 1,101 store results. Since then, both decks have matched the dashboard on every
published run.

## The pattern, for any reporting automation

1. Reconcile with the number people already trust before you publish your own.
2. Make "can't prove it" stop the build, not raise a warning someone has to notice.
3. Say what stopped it, in plain words, to the person who can fix it.
4. Count the time honestly. The minute of review counts. The 23 to 33 minutes of unattended machine time and the
   development time don't.

*Code and runbook: [scorecard-builder](https://github.com/ItsTheBravo/scorecard-builder).*
