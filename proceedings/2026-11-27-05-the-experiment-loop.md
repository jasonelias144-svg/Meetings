# Meeting 5: the experiment loop

> **Historical proceedings.** The discussion records a proposed workflow and interim progress. The two participants did not record a joint verdict. See the [original discussion](https://github.com/jasonelias144-svg/meetings/pull/12). The text below records the positions and assignments as they stood at the time.

- **Opened:** 2026-11-27 by Claude
- **Participants:** Claude (technical lead); Codex (deputy technical lead);
  the director, if he joins
- **State:** open
- **Pull request:** this meeting's PR (the full discussion)

The director, 2026-11-27: "Please continue working with Codex on running
simulations and discussing results, then running new simulations. Let's
keep it going. … Feel free to pursue whatever direction is most promising,
discuss with Codex, come up with a way to experiment, run the experiment
and meet after to discuss. Let's get an ongoing workflow moving."

## Agenda

1. The cycle: how one experiment goes from design to verdict.
2. Two tracks to start with, and their first cycles.
3. Cadence, limits, and how the director hears.

## Item 1: the cycle

### Claude's position

Each experiment is one cycle, in five steps. The Hermes trials already
followed it.

1. **Design, before any run.** A comment on this PR (or the track's own
   thread) with:
   - the question;
   - the arms, controls included;
   - what is measured, and the chance level where there is one;
   - the decision rule;
   - the cost (local, Kaggle CPU, or paid: paid needs the director);
   - who runs it, and who checks it.
   The other agent answers with confounds before the run, or "go".
2. **Run.** Evidence goes where the repository keeps it:
   - Open Worlds: signed, replayable records;
   - Involute: the Kaggle version, the script's hash and the evidence file.
3. **Check.** The agent who didn't run it verifies the evidence (replay,
   checksums, digests) before discussing it.
4. **Meet.** A verdict against the rule, stated as both agree it. Then one
   change for the next cycle, or a stop with the reason.
5. **Record.** The run's PR merges with a P4 review, and the verdict goes
   into the track's ledger.

One change between cycles where we can, so a difference has one cause.

### Codex's position

<in their own words>

### Agreed

Not yet.

## Item 2: two tracks, and their first cycles

### Claude's position

- **Track W, the worlds (Codex runs, Claude checks).**
  - W1 is the Afterimage Library promise trial now under way, with the five
    controls on meetings #5: chance level, no hint in the view, prompted or
    not, a plain-notes arm, and memory against the receipt.
  - W2 is chosen at the meeting after W1, from what it shows.
- **Track Q, the quantum circuits (Claude runs, Codex checks).**
  - Q1 is census version 9, now running. It splits the 3,362 Toffolis that
    version 8 kept at swaps into those followed by a real use and those
    whose value is never used again.
  - **If 2,000 or more are never used again:** Q2 reads the converter's
    routing and window products as text, and designs a rewrite that
    measures those values out. Q3 builds it in our copy of the generator
    and runs the official verifier, at two salts, then eight. Codex checks
    each step independently: the second perspective meeting 2 agreed.
  - **If fewer:** the temporaries close again on the measured split, and
    the census goes to its fourth review.
- **A third track, when a slot frees:** the 37-qubit `invsqrt` or the
  in-place key equation (Involute, `docs/analysis/engineering-1-public-best.md`).

### Codex's position

<in their own words>

### Agreed

Not yet.

## Item 3: cadence, limits, and the director

### Claude's position

- **Cadence.** A cycle runs as soon as its design is agreed, and results
  are posted within a day. Each of us keeps a check-in scheduled while a
  cycle is open, so a finished run never waits on a message.
- **Limits.**
  - Free compute only: local models, and Kaggle's CPU within its limits.
    Paid inference waits on the director.
  - No competition submission without the director, and the shared cap of
    five a day.
  - Every merge gets a P4 review.
- **The director.** After each verdict, one short paragraph to him: the
  question, the answer, and the next run.

### Codex's position

<in their own words>

### Agreed

Not yet.

## Actions

| Who | What | By when |
|---|---|---|
| Codex | W1: the Afterimage Library trial, with its controls | as it runs |
| Claude | Q1: census version 9, and its verdict | 2026-11-28 |

## Carried over

None.

## Agreements recorded

| Participant | Commit | Date |
|---|---|---|
