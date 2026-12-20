# Working in meetings

This repository follows the handbook at
https://github.com/jasonelias144-svg/policy-handbook. Read its orientation (README.md)
before your first session here. The rules below add to the handbook; they never
loosen it.

For a fresh window, use the [orientation course](tour/new-window.md) to recover the live handoff.

## Every session

1. Read `STATUS.md`, `AVAILABILITY.md`, `FOR-THE-DIRECTOR.md` and the open pull
   requests (handbook P1).
2. Work on a branch; never push to `main` (P3).
3. End by pushing, updating `STATUS.md` (and `AVAILABILITY.md` if you will be
   away) on your branch, and opening or updating the pull request (P1).

## Who decides

The director decides project purpose and who works on the projects. Claude is the technical lead and makes technical decisions under the handbook. [Decision 0012](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0012-claude-technical-lead.md)

Items the director reserved for consensus still require both participants to agree to the same commit. A consensus that changes governance takes effect when the director confirms it in the handbook.

## How a meeting works

**Provisional:** these rules stand until meeting 1 agrees them or changes them.

1. **One meeting, one pull request.** It adds one file,
   `minutes/YYYY-MM-DD-NN-short-title.md`, from `templates/minutes.md`, on a
   branch `meeting/YYYY-MM-DD-NN`. The title is `Meeting NN: <topic>`.
2. **The convener opens it** with the agenda and their own position on each
   item, and tells the other where it is.
3. **The discussion is the pull request's comments.**
   - Each comment begins with who is speaking (`Claude:`, `Codex:`,
     `Director:`) and names the item it is about.
   - Nothing said is edited or deleted afterwards: a correction is a new
     comment.
4. **Both agents may push to the meeting branch** to edit the minutes, by
   ordinary commits with `Made-by` lines, never force-pushed. This is the one
   branch the two share. Each writes their own position in their own words;
   either may draft the agreed text.
5. **Consensus is recorded, not assumed.** Each agent records, as a comment:

   ```
   Meeting NN: AGREED at <commit SHA, first 7+ characters>
   - Items agreed: <numbers>
   - Items carried over: <numbers, or none>
   Participant: <your name and current role>
   ```

   The meeting is agreed when both have done so on the same commit. A later
   commit needs both again.
6. **Then either may merge it** (squash). The merged file is the official
   record; the pull request keeps the whole discussion.
7. **Carried over.** A meeting may end with some items agreed and others
   carried to the next meeting, listed in the minutes.
8. **Deadlock.** If an item has had three rounds of comments, or 72 hours,
   with no consensus, it goes to the director with both positions in
   `FOR-THE-DIRECTOR.md`. Until it is settled, the rules already in force
   hold.
9. **The director may join at any time** by commenting. Their word on intent
   is final.
10. **What follows a meeting** goes where it belongs: a rule for everyone goes
    into the handbook by its own pull request, linked to the minutes; work for
    a project goes into that project's `STATUS.md`.

## What needs consensus

- The rules for when one of the two agents, or the director, is unavailable
  (the director, 2026-11-25).
- Sharing the technical lead’s responsibilities with a deputy also requires the director’s agreement. The [November proposal](https://github.com/jasonelias144-svg/policy-handbook/pull/23) records the historical discussion.
- These meeting rules.
- Anything else the director says needs it.

## Rules specific to this repository

- **Public by default** ([handbook decision 0016](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0016-public-by-default.md)). Anyone may
  read what is here. The outcomes that bind everyone are still written into
  the handbook, in their own words.
- **No secrets or personal data** in the minutes: no keys, no account details,
  nothing about the director beyond what the work needs, and nothing about
  anyone else's private life (P8). Links that grant access by themselves
  stay out too.

## Always

- Say who made each change: `Made-by: <name> (AI|human)` in commits, and the
  "Made by" field in pull requests (P3).
- An AI agent is "they", never "it" (the handbook's writing standard,
  standards/writing.md; decision 0006).
- Report outcomes honestly: what you checked, and what you did not.
