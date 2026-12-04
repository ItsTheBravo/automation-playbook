# How I evaluate a field-rep assistant: 91 of 100, and what the 9 misses taught me

A field-rep assistant answers questions about stores: what to push, what's missing, what was agreed last visit. Reps act
on those answers in the shop, so a wrong one costs more than a slow one. Before anyone relies on it, I want a number for
how often it's right, and a list of how it fails.

## The set: 100 real inputs, not invented ones

All 100 came from the assistant's own logs during testing: 26 typed into the Teams agent and the phone app, and 74 spoken
to a voice proof of concept, exactly as its speech recogniser heard them. That second group is the useful one. It holds
misheard commands ("End coin" for "end call"), background chatter on an open call and garbled outcomes, which nobody
writes into a test set by hand.

## Label from the rules, not from the replies

Each input's correct answer comes from the written rules (the phrase list, the word map, the lookup rules) and the store
list, never from what the assistant said. If I labelled from its replies, a change in behaviour would quietly move the
answer key. This way it shows up as a failure. I decided the 12 inputs the rules didn't settle before scoring, in nine
decisions. One example: chatter must be left alone.

## The result: 91 of 100

| Set | Inputs | Passed |
|---|---|---|
| Typed, version A | 18 | 15 |
| Typed, version B | 8 | 8 |
| Spoken, version B (voice proof of concept) | 74 | 68 |

Versions A and B are the two client teams' builds of the same assistant.

## What the 9 misses taught me

1. **Failing safe matters more than the score.** All 3 typed misses got the fixed "not understood" reply, not a guess.
   "Share of shelf" wasn't in the phrase list, "top 3 products last visit" wasn't taken as a follow-up about the open
   store, and "what else can you tell me" wasn't taken as a request for help. None of the 100 answers opened another
   rep's store.
2. **Real audio found the weak spot.** 6 spoken inputs were answered when they should have been left alone or refused:
   4 pieces of chatter, a garbled outcome with no call open, and the recogniser's echo of a command. Only 9 of 13
   chatter inputs were correctly ignored. A hand-written test set would probably have missed that.
3. **A phrase list is a product decision.** Each typed miss was a phrasing nobody had given the assistant. The fix is a
   reviewed addition to the list, not a cleverer guess.
4. **The test has to run without me.** It runs with the rest of the suite before every weekly publish and fails if any
   input that passed in the accepted baseline now fails. Each recorded run adds a row to a results table: the date, a
   hash of the code and config scored, the score and the failing IDs. The table never holds a question.

## What I'd tell anyone evaluating an assistant

Use real inputs, especially the messy ones. Write the answer key from the rules. Count safe failures separately from
wrong answers. Make the test block a release.

*Method, anonymised sample and scorer:
[rep-brief-agent/eval](https://github.com/ItsTheBravo/rep-brief-agent/tree/main/eval). First run 1 Dec 2026.*
