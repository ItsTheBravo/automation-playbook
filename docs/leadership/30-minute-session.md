# A 30-minute internal session: how the field-rep assistant gets its answers right

For the data team, account managers and field managers. Internal only: the live demo shows real store data.

**By the end, everyone can:**

- say why the assistant never writes its own figures;
- ask it the kinds of question it understands;
- say what to do when it answers "not understood".

## Before

- Book 30 minutes, on a call or in a room with a screen.
- That morning, check the demo login opens a store brief and the phone app loads.
- Make the attendance sheet: `python tools/build_attendance.py --date <yyyy-mm-dd>` writes `attendance.xlsx`. The
  filled copy holds names, so it stays in the team's private files.

## Agenda

| Minutes | Part | What happens |
|---|---|---|
| 0 to 5 | The problem | Pulling a store brief together took 7.2 minutes by hand, and 0.8 minutes with the assistant (stopwatch with 5 reps, 18 Nov 2026). Reps act on these figures in the shop, so one wrong figure ends trust in the tool |
| 5 to 15 | Live demo | Ask for a store brief, then a follow-up about the open store, then log an outcome. Show what happens with an unclear store name (the "which store did you mean?" list) and with a question it doesn't know (the fixed "not understood" reply) |
| 15 to 23 | How it stays right | A weekly build writes every reply in advance and must match the scorecard before it publishes. The evaluation: 91 of 100 real inputs right, the 9 misses, and why each failed safe ([write-up](../writeups/evaluating-a-field-rep-assistant.md)) |
| 23 to 28 | Questions | Note any phrasing it should learn: a reviewed addition to the phrase list is how it improves |
| 28 to 30 | One thing to try | Each person names one question they'll ask it this week; note it on the sheet |

## After

- Fill in the sheet: who attended, a 1-to-5 "was it useful?", the thing each will try, and any follow-up asked for.
- Send the follow-ups within the week.
- Outside the team, share totals only (how many attended, the average score), never names.

## Alternative topic: Power BI as code

Same 30 minutes, same sheet.

- **0 to 5:** why a report built by hand drifts from its model.
- **5 to 15:** one schema generating the model, the dictionary and the report
  ([kpi-hub](https://github.com/ItsTheBravo/kpi-hub)).
- **15 to 23:** a report written as code and validated in CI
  ([pbir-report-generator](https://github.com/ItsTheBravo/pbir-report-generator)).
- **23 to 30:** questions, and one thing to try.
