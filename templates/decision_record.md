# Decision record: why this tool

One short record per decision that would be expensive to reverse: a platform, an architecture, a data source, a rule
about what the automation may do. Number them (DR-001, DR-002) and keep them beside the build. Never edit an old record;
write a new one that replaces it.

```
# DR-<number>: <the decision in one line>

Date: <yyyy-mm-dd>        Decided by: <role>        Status: proposed | accepted | replaced by DR-<n>

## Context
What problem, which constraint (deadline, licences, policy, data access), and who is affected.

## Options considered
1. <option> : what it would take, what it would cost, what could go wrong
2. <option> : ...
3. Do nothing : what happens if we don't build it

## Decision
The option chosen, in one sentence.

## Why this tool
The reasons, each one checkable: a policy, a measured figure, a licence fact, a test result. No reason that is only taste.

## Consequences
What gets easier, what gets harder, what must now be tested or monitored, and the cost of reversing it.

## Review
When to look at this again, and what fact would change the decision.
```

Two real records written this way: [DR-001](../decisions/DR-001-deterministic-answers.md) and
[DR-002](../decisions/DR-002-cloud-flow-not-a-pc.md).
