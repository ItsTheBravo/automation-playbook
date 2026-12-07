# How I run automation

I'm a Retail Insights & Data Analyst in the data team of a field-sales agency that serves FMCG clients, reporting to the
Retail Director. I build and run the team's automation and coach three colleagues day to day, alongside a Data &
Insights Lead. The examples come from four builds: weekly client scorecards made
by a pipeline, a weekly sales trend report, a KPI hub, and a field-rep assistant built for 21 reps across two client
teams. Every figure is measured or on record; anything unmeasured is marked.

## Intake

- About 25 to 30 requests a week arrive through the ticket desk, Teams and email.
- I rank on three questions, in order. Is a client deadline or service level at risk? How many hours will it free, week
  after week? Can it be reused across accounts? The assistant was built for one client team; the second team's version
  reused its core and took a day.
- The [intake template](../templates/intake_scoring.md) scores value, effort and risk from 1 to 5. Priority = value +
  (6 − effort) + (6 − risk): 12 or more goes on the roadmap now, 9 to 11 is planned, 8 or less is parked with a reason.
- No flat no: I show the trade-off, park the request with a review date, point to a Power BI view that already answers
  it, or wait until it proves recurring.
- My own ideas start as an options paper. The assistant's compared six architectures, their licensing and a market scan.

## Return on investment

Net, not gross: the review time that remains counts; unattended machine time and build time don't.

| Automation | Before | After | Basis |
|---|---|---|---|
| Weekly scorecards (two decks, 84 charts) | About 16 hours a week | About 1 minute of review | Timed. About 48 hours saved over the first three fully unattended weeks |
| Weekly sales trend report | About 1.5 days a week (11 to 12 hours) | About 10 minutes | Measured: an analyst's end-to-end time before it was automated. About 288 hours saved over 26 weekly reports (1 Jun to 23 Nov 2026) |
| A field rep's store brief | 7.2 minutes a store | 0.8 minutes | Timed with 5 reps |
| KPI hub (two countries' monthly KPI scoring) | About 20 hours a month | About 5 minutes of hands-on time | Both my own figures; not timed |
| Assistant accuracy | | 91 of 100 real questions right | Evaluation set, rerun on every change. Misses: 3 typed follow-ups not understood, 6 scraps of chatter answered instead of ignored. None opened another rep's store |
| Added licence cost | | None | Below |

Accuracy is also a gate: each weekly build must match the client's official numbers before it publishes.

In testing on 8 Nov 2026 the environment had no Copilot credits and none of the 21 reps had a Microsoft 365 Copilot
licence, so chat would have failed for every rep. I kept chat for managers, who already had the licence, and designed
the reps' side as a phone app and a 07:00 morning card on their existing Microsoft 365. The alternative on record was a
$200-a-month credit pack ($2,400 a year).

Not counted: the KPI hub's hours saved to date, because the months it has run aren't recorded.

## Roadmap

[Now, Next, Later and Retired](../templates/roadmap.md), each item scored at intake and given a measure of success.

- **Now:** move the scorecard build's last office-network step, a database pull from a PC, to the cloud (done when the
  Monday build needs no PC);   a weekly usage summary for the assistant as a cloud flow (switched on 1 Dec 2026; its first four Monday runs are
    checked by hand against the Python report).
- **Next:** row-level security, so a rep's own-store access is enforced rather than a default view (scope to agree); a
  faster answer engine with no spreadsheet in the answer path (built; live once it passes its self-test).
- **Parked:** offers in the store priorities, until the offers sheet has an owner and a format; hosted voice services,
  until there is a data-protection decision on sending reply text to a third party.

## What I chose not to build

An AI that writes the answers (decided 21 Oct 2026). Reps act on these figures in the store, and one wrong figure ends
trust in the tool. The market scan found no vendor that guaranteed figures aren't reworded, and policy keeps external AI
agents away from live BI data. Instead a weekly Python build writes every reply in advance, a fixed lookup picks it, and
the agent's generative features are off ([decision record](../decisions/DR-001-deterministic-answers.md)). AI sits at
the edges: offline speech to text in a voice proof of concept. The trade-off: the assistant only understands phrasings
it has been given, and asks rather than guesses when a store name is ambiguous. When a language model was later trialled
for a podcast script, the checks caught it turning "€28 a month at stake" into "costs €28 a month", and it wasn't
shipped. Where a model earns a place, [grounded-answer-demo](https://github.com/ItsTheBravo/grounded-answer-demo) shows
the pattern (exact retrieval for figures, a guard, an evaluation harness, approvals), and the
[governance checklist](https://github.com/ItsTheBravo/rep-brief-agent/blob/main/docs/ASSISTANT_GOVERNANCE_CHECKLIST.md)
covers GDPR and the EU AI Act.

## Enablement

- Every build has an SOP in a shared library, so anyone can answer "how does this work, and why?" without me, with a
  Word copy for colleagues who don't read Markdown.
- A setup kit lets another PC run the Monday scorecard build. My November leave was its first real test: one data feed
  still ran under a colleague's account and failed, so one week's decks were made by hand and the next went out two
  days late. The feed now reads team sites only.
- Three short explainer films, plus demos for managers and account teams on calls and in person, including a live demo
  of the voice proof of concept to management.

## Mentoring

- I coach three colleagues and coordinate their day-to-day BI and automation work (they don't report to me): I pair
  with them 1:1 on workflows and sign off their QA.
- The Data & Insights Lead runs and checks the Monday build when I'm away, and was second tester on the second team's
  assistant.
