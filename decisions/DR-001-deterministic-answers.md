# DR-001: Deterministic answers, not a language model, for the field-rep assistant

Date: 2026-10-21        Decided by: BI lead        Status: accepted

## Context

Field reps visit several stores a day and walked into each without that store's figures. The aim: a rep types or says a
store name and gets that store's exact figures in seconds, in Teams, on the phone and in a morning card. Two
constraints: reps act on these figures in front of the store, and the organisation's policy is that no external AI agent
connects to live BI data.

## Options considered

An options paper compared six architectures, their licensing and a market scan. The choice came down to how the
answers are produced:

1. A generative agent answering from the BI data: flexible wording, but it can reword or invent a figure, and it would
   connect an AI agent to live BI.
2. A deterministic lookup: a weekly Python build computes every figure and writes every reply in advance; a fixed
   lookup picks the reply; the chat surface only routes the question.

## Decision

Option 2. Generative answers, general knowledge and web search are switched off in the agent.

## Why this tool

- One wrong figure kills adoption: "a retrieval-based agent could happily return figures for a store that doesn't
  exist".
- It meets the policy: the agent reads static weekly files, never live BI.
- It can be proved: the same question and data always give the same answer, so every front end is held to one golden
  set of phrases, and each weekly build must match the client's official numbers before it publishes.
- No added licence cost: the phone app and the morning card run on standard Microsoft 365.

## Consequences

- Easier: testing, explaining and auditing every answer; no model cost.
- Harder: the assistant only understands the phrases it has been given. When a request is ambiguous it asks rather
  than guesses, and a phrasing nobody listed gets "not understood". An evaluation on 100 real inputs finds exactly these
  gaps, and each fix is a phrase-list change.
- Reversing it means a new design and a new policy decision, not a setting.

## Review

When the evaluation set shows more misses than a phrase list can fix, or if the policy on AI agents and live BI changes.
