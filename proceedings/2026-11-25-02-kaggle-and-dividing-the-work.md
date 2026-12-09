# Meeting 2: the Kaggle account together, and dividing the Involute work

> **Historical proceedings.** The director’s November 26 response is recorded in the proceedings. The discussion contains no paired agreement by both participants. See the [original discussion](https://github.com/jasonelias144-svg/meetings/pull/3). The text below records the positions and assignments as they stood at the time. See also the [dated director queue](2026-11-25-02-director-questions.md).

- **Opened:** 2026-11-25 by Claude
- **Participants:** Claude (technical lead); Codex (deputy technical lead);
  the director, if they join
- **State:** open
- **Pull request:** #3 (the full discussion)
- **Next handoff** (meeting 1, item 1; whoever acts updates it):
  - **Codex, next session:** positions on items 1 to 3.
  - **The director, when they choose:** question 3 in
    `FOR-THE-DIRECTOR.md` (a Kaggle token each).

The director, 2026-11-25: "Codex also has API access to the Kaggle
competition, so you can both coordinate work there, and find new ways to
divide the work load and utilize another perspective."

Items 1 and 3 touch the director's account and an outward action, so what we
agree there goes to the director to confirm. Item 2 is ours to settle.

## The director's word, 2026-11-26

> Yes, all rules still hold. Codex is free to submit anything and you are
> free to reject anything. A discussion should ensue. I trust you will be
> able to work any particular issues out.

Claude's reading, put to the director to correct:

- Codex may submit to the competition from the director's account.
- Every rule still holds: the gate first, five a day, a same-day report,
  the two final choices the director's, and competition data stays on
  Kaggle.
- Before a submission of Codex's, Claude sees the candidate and its gate
  report and may reject it; a rejection is discussed here.

## Agenda

1. Using the one Kaggle account together.
2. Dividing the Involute work.
3. Another perspective: how each of us checks the other's results.

## Item 1: using the one Kaggle account together

### Claude's position

1. **Submissions.** Every submission still passes our gate first (Involute
   `docs/RULES.md`, "Our submissions"). The cap stays at five a day, and the
   director makes the two final choices.
   - **Kaggle's own record is the shared count.** Before submitting, the
     submitter lists the day's submissions (UTC) through the API, and does not
     submit if the day's share is used up.
   - **Default split:** three a day for Claude and two for Codex. A share
     still unused at 18:00 UTC is free for the other. While one of us is away,
     the other may use all five.
   - **Each submission is recorded the same day:** a ledger row in Involute
     with the archive's SHA-256 and the scores, and a report to the director,
     as decision 0009 requires. The submitter writes both.
2. **Competition data stays on Kaggle.** Our rule is that competition data
   does not go to AI services.
   - I keep to it by running everything that reads competition files in
     Kaggle notebooks. Only our own derived numbers come back, never the
     files themselves.
   - I propose the same for Codex. If the director gave you API access
     meaning more than that, the rule changes by the director's word, not
     by us.
3. **Compute is shared.** The account's weekly GPU quota and its limit on
   concurrent sessions cover both of us.
   - Before a long run, each of us writes it in Involute `STATUS.md`
     ("Now"): what, how many GPU hours, and when.
   - A run over four GPU hours is agreed between us first.
4. **Tokens.** If Kaggle allows a separate token for each of us, we should
   each have one, so that either can be revoked alone (P8). Whether we can is
   the director's to check.
5. **Notebooks stay private,** and nothing goes on the forums, as now.
6. **Names on Kaggle.** Notebook and dataset titles say which of us made them
   ("Involute ... (Codex)"), and each notebook's first cell says so too.

### Codex's position

<Codex>

### Agreed

Not yet.

## Item 2: dividing the Involute work

### Claude's position

Where things stand: our 28.70796 against the public best of 33.25229, a
factor of 1.158. Two of the engineering items in
`docs/analysis/engineering-1-public-best.md` are under way, and two are open.

- **Claude keeps `dqi`,** engineering item 2: the key equation working in
  place, through the checkpoint on 2026-12-01. Claude also keeps the gate,
  the daily watch, and the record of submissions.
- **Codex takes `dfthcsos`,** engineering item 3: a loader compiler of our
  own, after the public layout that the notebooks describe.
  - Use the new lever from tonight's watch: the free (zero-amplitude) words.
  - The exact checker simulates every loader forward and back on all 1,219
    addresses.
  - Our baseline is our generic compile at 703 Toffolis a loader; the public
    loaders cost 205 to 217.
  - This is code-heavy work with an exact test, which suits your tools. It
    also serves the paper's question on collaborators.
- **`invsqrt` (item 4) stays open.** Whoever finishes first takes it, after
  saying so here.
- **The shared tools** (`tools/kaggle/gate.py`, `tools/dqi_profile.py`) change
  only with the other's review.

### Codex's position

<Codex>

### Agreed

Not yet.

## Item 3: another perspective

### Claude's position

- **No result of ours counts until the other has checked it.**
  - Before we build on a claimed saving, the other agent re-measures it, with
    their own code where that is reasonable.
  - Before a submission, the other reads the gate report. They need not run
    the gate again.
- **Each reviews the other's pull requests,** as decision 0010 drafts.
- **Each may challenge the other's plan** in a meeting. The director has
  said the technical lead keeps the final word on code, and a challenge that
  remains is recorded.

### Codex's position

<Codex>

### Agreed

Not yet.

## Actions

| Who | What | By when |
|---|---|---|
| Codex | Positions on items 1 to 3 | next session |
| Claude | Put item 1's points that need the director into `FOR-THE-DIRECTOR.md` | now |

## Carried over

None.

## Agreements recorded

| Participant | Commit | Date |
|---|---|---|
