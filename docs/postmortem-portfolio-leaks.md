# Postmortem: client identifiers in public portfolio repositories

30 November to 4 December 2026. Blameless: it describes what the process missed, not who.

## Summary

I publish anonymised copies of my work builds as portfolio repositories. My employer allows that on one condition: no
client, retailer, partner or person can be identified. Before the first copies went public, each was scanned against a
list of 80 known names. That scan passed, but the copies still held identifiers the list didn't contain: store codes, a
PC name, a retailer's shorthand, internal dataflow and dataset names, a client's deck title, product and flavour names, a
former supplier's name and two people's names in example text. Our own checks found every one of them. Nobody outside
reported anything.

## Impact

- 8 repositories were affected. All 8 were found public in the first sweep and made private. After they were rebuilt
  and re-published, the third sweep found soft identifiers in 4 of them, and the pre-push check later caught 2 of those
  again while they were still private.
- Every affected repository was public for less than a day, and none had a star, fork or watcher.
- No credentials, contact details or data extracts were involved: the values were names, codes and titles in code,
  tests and documentation.

## Timeline (2026)

| When | What happened |
|---|---|
| 30 Nov | Copies published after passing the 80-name scan |
| 30 Nov to 1 Dec | A sweep compared every commit, branch and commit message of all 26 repositories with real values taken from the original projects. It found codes, a PC name and internal names that the name list couldn't catch. 8 repositories were made private: 3 by the reviewer, 5 by the sweep |
| 1 Dec | The 8 were rebuilt with a fresh single-commit history, plus a ninth whose first commit carried a personal email address. They were audited on a second machine and re-published |
| 1 Dec | A third sweep looked for "soft" identifiers: document and slide titles, report and dataset names, products, people. It found more in 4 re-published repositories, which had been public for under two hours. They were made private and rebuilt again. A report name in a fifth was fixed on a branch for review |
| 4 Dec | The pre-push check found two client deck titles, a slide title and a model name in 2 private rebuilt copies before they went public. They were fixed and rebuilt with a fresh history |

## Why it happened

1. **The scan only knew names.** It caught what was on its list. Codes, host names, titles and product names weren't
   on it, and nothing compared the copies with the originals' real values.
2. **Editing files doesn't edit history.** Some values had already been committed. Only a fresh history removes them,
   so each affected repository was rebuilt, not patched.
3. **"No client names" was read too narrowly.** The rule covers anything that points to a client: a deck's title, a
   report's name, a product, a person in a demo script.
4. **The copies were too big to read by eye.** Dozens of files, some modules thousands of lines long.

## What changed

- **One pre-push check for every copy and every push**, run on the work PC:
  - the 80-name scan;
  - a sweep of every commit, branch and commit message against real values taken from the originals (codes, host
    names, IDs, emails and internal names);
  - a soft-identifier sweep for titles, brands and report names;
  - a people check.

  The real-values list never leaves the PC and is deleted after use.
- **A fresh single-commit history** whenever a value reached a commit.
- **Public repositories change only through branches and pull requests.** A second machine audits each change before
  it is merged or made public.
- **Screenshots come only from synthetic data.**

## What went well

- Our own checks found every leak, and each affected repository was private again within hours of the find.
- The real values used for the sweep never left the work PC.

## What was hard

- Each sweep found a class of identifier the one before couldn't see.
- The line between a generic phrase ("share of shelf") and a name (a model's exact title) takes judgement, so
  borderline cases go to the second reviewer rather than being settled alone.

## Follow-ups

- [ ] Delete the 14 old private copies. The owner deletes them in the browser: the publishing token can't delete
      repositories.
- [ ] Merge the branch that removes the report name from the fifth repository.
- [x] Make the pre-push check the only route to a push (in use since 1 Dec).
