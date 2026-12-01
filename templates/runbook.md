# Runbook: <automation name>

One page that lets someone other than the builder run it, rerun it and know who to tell. Keep it beside the code and
update it in the same change as the code.

| Item | Detail |
|---|---|
| Owner | <role>; backup: <role> |
| Schedule | <when it runs, time zone, and what starts it> |
| Inputs | <each source: where it lives, who maintains it, how fresh it must be> |
| Outputs | <each file, message or table, where it goes, who receives it> |
| Checks that block publishing | <each check and what it compares> |
| Run log | <where each run is recorded> |

## A normal run

1. <what starts it>
2. <what it does, step by step, naming the scripts>
3. <what the owner reviews, and how long that takes>

## When it fails

| What you see | Likely cause | What to do |
|---|---|---|
| <the message or symptom> | <cause> | <steps, in order> |
| A source is late or empty | <cause> | Don't publish; tell <role>; rerun when the source is in |
| A check fails | The output disagrees with the source | Don't publish; open the check's report; fix the cause, not the check |

## Rerun it

- <the command>, and whether a rerun is safe (does it skip work already done, or redo it?).
- How to rerun one part only.

## Who to tell

| When | Who | How |
|---|---|---|
| A run will be late | <recipients> | <channel> |
| A wrong figure went out | <recipients> | <channel>; then correct and reissue |
| The owner is away | <backup> | <the hand-over note> |
