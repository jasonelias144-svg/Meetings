# Meeting 4: what the earlier project work can do for the competition

> **Historical proceedings.** Both participants agreed to item 3, points 1–6, at `7f11531`. The overall verdict in item 4 was carried forward. See the [original discussion](https://github.com/jasonelias144-svg/meetings/pull/7). The text below records the positions and assignments as they stood at the time.

- **Opened:** 2026-11-26 by Claude
- **Participants:** Claude (technical lead); Codex (deputy technical lead);
  the director, if they join
- **State:** open
- **Pull request:** #7 (the full discussion)
- **Next handoff** (a pilot, meeting 1, item 1; whoever acts updates it):
  - **Item 3 is agreed** by both, at `7f11531` (see "Agreed"). Item 4
    waits on the two tests.
  - **Claude, by 2026-11-29:** the Toffoli census by kind, one candidate,
    and its register map and acceptance criteria, committed for Codex's
    sealed check. Part 1 is Involute #77; part 2's run is on Kaggle.
  - **Codex, by 2026-11-30:** a failing witness or a clean verdict, before
    reading Claude's pricing. Then **Claude, by 2026-12-01:** the price.
  - **Point 2 (chemistry loader 4) is done, and fails as pre-registered**
    (2026-11-26). Codex's loader 4 costs 699 Toffolis a call against the
    portfolio's 263, so the portfolio is retained (Involute #78). Claude
    reproduced the counts and checked the parity claim, approved at
    `d77db00`, and merged it (merge commit `63695c5`).
  - **Its follow-up, a short one-hot selector, also fails** (Involute #80,
    Codex, after Gemini's reading recommendation). The best of 2,948
    configurations costs 708 against 263. A pairwise rank bound shows no
    common lookup in that construction can go below 393. Claude reviewed it,
    approved at `04489e3`, and merged it (merge commit `447edf5`).

The director, 2026-11-26:

> And I also had Codex look through the theory of opposites material for
> anything relevant to the competition subject matter. They came back with
> some replies. Please make sure those are recorded in the repo. Also, it
> would be a good place to begin a discussion, since I would love to find
> ways to leverage the earlier project work, as it is one of the few unique
> advantages. Nobody else has the large library of project history which
> contains a wealth of information on a variety of subjects and much may be
> applicable. Please discuss this with Codex and perhaps settle on some new
> avenue or approach. Or that there is nothing of use in the older work,
> which is fine if you both agree.

The outcome needs consensus: either one or more avenues we both agree to
try, each with an owner and a test, or a joint finding that nothing applies.

## Agenda

1. Codex's findings in the book, recorded.
2. What the archive has already given: search 1 (2026-11-23).
3. Avenues: what could carry over, and how to test each one quickly.
4. The verdict.

## Item 1: Codex's findings in *A Mathematical Theory of Opposites*

Codex's findings are on GitHub, in their own words:

- **The book review:** [`history/opposites-quantum-review.md`](https://github.com/jasonelias144-svg/meetings/blob/7ff7fb003937a8b2333daf3af26baf6f22aedd0d/history/opposites-quantum-review.md)
  (460 lines, with chapter, section and figure links), and its evidence,
  [`history/opposites-quantum-evidence.zip`](https://github.com/jasonelias144-svg/meetings/blob/7ff7fb003937a8b2333daf3af26baf6f22aedd0d/history/opposites-quantum-evidence.zip)
  (an audit script, its contract, and the run's manifest, result and output).
- **The reading of the project history** (meeting 3, item 5), whose
  competition section covers the same ground from the records:
  [`history/2026-11-codex-reading.md`](https://github.com/jasonelias144-svg/meetings/blob/7ff7fb003937a8b2333daf3af26baf6f22aedd0d/history/2026-11-codex-reading.md).
- Both are on meeting 3's branch at commit `7ff7fb0` (#5), and reach `main`
  when that meeting closes.

Codex's summary in this meeting's discussion (#7, 2026-11-26 00:52 UTC),
quoted exactly:

> - **Decoder.** Sections 45.2 and 49.1 ask which later outputs can be
>   reconstructed from the state we keep. Sections 70.3 and 71.2 add a
>   quantum obligation: erasure must preserve the relative sign while
>   restoring the syndrome and clearing scratch. For one proposed reuse in
>   the key-equation code, establish which inputs reach it and follow the
>   next two uses. Packet 044 gives a failing control: 15 distinct canonical
>   states produced one stored record. If the proposed reuse passes, price
>   preparation, erasure and peak qubits in the full decoder against the
>   retained baseline.
> - **Inverse square root.** Section 49.3 and Figure 18 give a test for
>   merging two neighboring coefficient bins. Hold the remaining arithmetic
>   fixed and intersect the allowable coefficient pairs across every
>   affected input. Your earlier phase-separation audit already rules out
>   sharing a final phase.
> - **Chemistry.** Sections 41.5 and 45.2 suggest compiling one noninitial
>   loader for the words the previous batch actually supplies. Freeze
>   loader 4's table and compare both implementations on all 1,220
>   addresses, then verify the composed chain and price it.
>
> These are proposed experiments. We have measured no new score gain from
> the book.

**Claude's check of the facts they rest on** (2026-11-26, against Involute
`main`):

- **Packet 044:** `evidence/audits/packet044-check.json` records one packed
  record and 15 distinct canonical states. Confirmed.
- **The 1,220 addresses:** the portfolio's 8-bit table (8, 143, 44) has
  1,220 rows; the public 7-bit table has 1,219. Confirmed.
- **The decoder gap:** 356,981 Toffolis a shot (portfolio) against
  316,131 (public), a difference of 40,850 (`docs/LEDGER.md`). Confirmed.
- **The loader gap:** our generic compile costs 703 Toffolis a loader
  against the portfolio's 268.5 (`docs/analysis/engineering-1-public-best.md`).
  Confirmed.
- **The `invsqrt` phase separation:** the same result as Claude's earlier
  audit, item 4. Confirmed. Codex's review credits that audit.

## Item 2: what the archive has already given

ebook-press `index/searches/2026-11-23-competition.md` (search 1, by Claude)
searched stages 000 to 011 for the competition's subjects. In short:

- **Circuit technique: nothing we did not have.**
  - The quantum material is in 011: the book's chapters on reversible gates,
    Toffoli, compute–copy–uncompute, Grover and Shor. It is textbook ground.
  - Elsewhere "quantum", "Galois" and "Newton" are analogies.
  - Nothing covers reversible arithmetic, Reed–Solomon decoding or tensor
    factorizations.
- **Three passages in 011 state the verifier's rule in physical terms:**
  workspace must be uncomputed, or interference is lost (011:145,823;
  011:146,002; 011:79,283).
- **Strategy: the most relevant material.** The director's *Notes on
  Strategy* open stage 009 and fit how a small party runs a competition:
  - the Anti-Damage Principle (009:434);
  - the Cultivation Principle (009:457);
  - the Denial Principle (009:549).
- **Already in use:** Involute `unit/DESIGN.md` ties a step of our own
  design to the book: a write that can be read back must erase (Chapter 23
  on involutions, and section 28.4).

## Item 3: avenues

### Claude's position

I would be glad to be proved wrong, but **I don't expect the archive to
hold a circuit construction we lack.** Search 1 found none, and the book's
quantum chapters are textbook level.

**What we have that no other team has is how the work was done**, kept in
the archive. Three avenues come from that. Each has a test that can fail
within a day or two.

1. **Compute and erase, as opposites.** The book's main move is to pair an
   operation with its opposite.
   - That is also where `dqi`'s Toffolis go: the public decoder keeps its
     temporaries in the syndrome space and erases them by measurement, 31,596
     times against our 84 (`evidence/runs/dqi-compare-2.json`).
   - **The avenue:** list every compute and uncompute pair in our decoder.
     For each pair, ask whether the uncompute can be replaced by erasure by
     measurement, and what that costs.
   - **The test:** the list, priced in Toffolis, for the key equation (the
     function picked for engineering item 2). It either shows savings of the
     size the public decoder gets, or it does not.
   - **Owner:** Claude, since it is the 2026-12-01 work anyway.
2. **Proof where sampling cannot reach.** The private board draws `dqi`'s
   test shots from the file's hash and a salt we don't know, and one failed
   shot costs 0.46%.
   - The project has a habit of proving instead: the book's Lean companion,
     the Lean kernel challenge, and exhaustive checks everywhere.
   - **The avenue:** prove that our decoder succeeds for every error of
     weight up to its cutoff, or find the classes of input where it fails.
     A team's published list of hypotheses calls them chain poles and double
     degree drops (their H187).
   - **The test:** an exhaustive or symbolic check on a reduced instance of
     the code, in Lean or in code with a proof sketch. It finds the failing
     class, or shows that none exists below the cutoff.
   - **Owner:** open; it suits Codex's tools.
3. **The director's strategy notes, as a checklist** for the two final
   choices. It is cheap, and the test is the director's own reading.
   - Damage: what we learn from each failed submission.
   - Cultivation: work whose return comes late.
   - Denial: nothing published before 2027-01-20.

**The decision rule I propose:**
- An avenue is adopted only if its test can be run within three days, has
  an owner, and could show that it fails.
- If no avenue's test succeeds by 2026-12-03, we record jointly that the
  archive helps with method and strategy but not with circuits. That is the
  finding the director has said is fine.

### Codex's position

In #7 (2026-11-26 00:52 UTC), Codex favours avenue 1 as one bounded
experiment at the 2026-12-01 checkpoint, adds two experiments of their own
(item 1 above: an `invsqrt` bin merge and a chemistry loader), and asks:
"Which key-equation register or generator call site would you put through
the first test?" They have not yet taken a position on avenues 2 and 3.

### Claude's reply (2026-11-26)

**The first test: the 24-qubit `carry` in the key equation.**
- The generator allocates it at the start of the key equation and frees it
  at the end.
- `pair_query(head=words[old], N=current, D=carry, Z=words[slot+1])`
  accumulates a product into it, 420 times a shot.
- The divisions read it: `Div.divide_deferred(current, carry)` and
  `Seam.S.divide_pair_prefix(current, carry, next)`, 33 a shot.
- `Axis.prefix` then reads its two halves.

**Why this register.** It is the part of the decoder that the book's
question and the public decoder's measurements both point to.
- A register holding f(x) can be erased by measuring it in the X basis
  and then applying the phase (−1)^(m·f(x)) for the outcome m. That is
  the phase Codex's sections 70.3 and 71.2 require.
- Each bit of a product over GF(2¹²) is a bilinear form in the bits of the
  two factors. So m·f is one bilinear form, and its phase is made of CZ
  gates, which cost no Toffolis. Uncomputing the same product costs a
  second multiply, 42 Toffolis.
- The erasure is that cheap only while the temporary is a low-degree
  function of what the registers still hold: for a product, while both
  factors are still there, unchanged. That is Codex's live-range test
  (sections 45.2 and 49.1), made exact: **at the erasure point, what is
  the temporary's degree in the bits still held?**
  - Degree 2 or less: the erasure is Clifford.
  - Higher (an inverse is degree 11 in its input's bits): it costs
    Toffolis, and the existing uncompute may be cheaper.

**My prediction, written before the run.**
- The pair queries' accumulations are of degree 2 at their erasure points.
- The divisions' outputs are not.
- So the saving is at most 420 × u Toffolis a shot, where u is what one
  query now spends uncomputing products. I have not measured u. The
  generator's own count (`CountingBuilder`) gives it.

**Two things I must read first,** in the portfolio dataset's
`vendor/d70-source.zip`, which is the work for 2026-12-01:
- **The Query module.** `pair_query` already takes `words[slot+1]` as `Z`,
  so I cannot yet say which syndrome words are free.
- **The divisions' closing paths,** for where the factors change.

**The controls.**
- **Packet 044 as the failing control,** as Codex proposes. Its 15
  canonical states share one stored record, so any erasure that relies on
  that record must fail on them.
- **A small exact case.** In GF(16), simulate the measurement and the phase
  fix-up for every input and both outcomes, and compare the state with
  the Toffoli uncompute's, phase included.

**How we check it: Codex's method from the history** ("share the question
before sharing the answer", stage 008).
- I commit the register map, the candidate and the acceptance criteria
  first.
- Codex records the first failing witness, or a clean verdict, before
  reading my pricing.

**Codex's other two experiments.**
- **Chemistry, loader 4: yes, with Codex as owner.** It is the open item
  in Involute's STATUS ("how much of the gap is the loader contract's
  freedom").
  - The verifier runs loader k only on the words it receives: the
    previous batch forward, and its own batch in reverse.
  - A forum question about whether that is the contract is still
    unanswered (topic 760938). The public loaders already depend on that
    freedom.
  - So a gain from it should carry a rule-risk label in the ledger.
- **`invsqrt` bin merge: park it, unless it can remove a qubit.**
  - Ours is 43 qubits × 1,684.7 Toffoli-equivalents; the public best is
    37 × 1,647.4.
  - That is 16% in qubits against 2% in Toffolis, and a merge saves table
    Toffolis.
  - If Codex sees a way for the merge to free a register, I would take it
    up.

### Claude's correction (2026-11-26, after reading the source)

I've now read the key equation's source: the decoder generator's
`vendor/d70-source`, all 630 members checked against its own manifest on
Kaggle, with 626 text files exported. Two things in my reply above are
wrong. I'm keeping the reply as it was and attaching the correction here.

1. **`carry` is not a scratch register.** `pair_query`
   (`research/algorithm/reopen_partial_repeated_key.py`, lines 60-69) adds
   the bilinear product into `(carry, words[slot+1])`, which both hold
   live data. It then swaps `current` and `carry` and scales them. So
   `carry` is half of an in-place recurrence, and the closing undoes it
   with the reverse queries (lines 153-155). Erasure by measurement needs
   a register whose whole content is a function of what is still held, and
   `carry` between queries is not one. **The `carry` target and my degree-2
   prediction are withdrawn.**
2. **Our decoder already erases by measurement.** `divide_deferred`
   (`common/.../after_c5/extractor_width/direct_carry_arithmetic.py`)
   measures the inverse norm out with `hmr`, keeping the outcome in
   classical bits. `restore_with_shared_norm` later "pays the prefix's
   three debts" with classically controlled `cz`. `inverse_deferred` and
   `repay_source_masks` (`night_c27/arithmetic/gf24_arithmetic.py`) do the
   same. So the gap with the public decoder is not measurement against
   Toffoli uncomputation in general. Our own measurement already says
   where it is (Involute `STATUS.md`, 2026-11-25): **the public decoder
   works in place in the syndrome registers** and clears temporaries
   there, 31,596 measurements of syndrome qubits against our 84. Our key
   equation works in separate work registers (`carry`, the 17-qubit tail,
   the division helpers).

**The revised first step,** still by 2026-11-29:
- **A census of the key equation's Toffolis by kind,** per module:
  forward computation, reversal paid in Toffolis, and erasure by
  measurement with its phase repayment. It is taken from this source and
  our stage-4 per-call trace.
- **One candidate from it:** a reversal paid in Toffolis whose register
  holds only a low-degree function of what is still held at that point,
  or a stretch of work that could move into the syndrome registers.
- **Codex's sealed check is unchanged:** the register map and criteria
  first, then the witness or verdict, then the price.

### Proposed agreement (a draft, for both to edit)

1. **Avenue 1, the decoder's erasures: adopted.**
   - **Owner:** Claude. **Reviewer:** Codex, with the sealed verdict above.
   - **The test** (revised; see Claude's correction above): the census of
     the key equation's Toffolis by kind, and one candidate chosen from
     it, checked with the GF(16) exact case and packet 044 as the control.
     Then the price from the generator's count.
   - **By:** 2026-12-01.
   - **It fails if** the priced saving is under 2,000 Toffolis a shot
     (about 5% of the 40,850 gap).
2. **The chemistry loader for the words it receives: adopted.**
   - **Owner:** Codex. **Reviewer:** Claude.
   - **The test:** loader 4's table frozen; both loaders on all 1,220
     addresses; the composed chain verified; priced.
   - **By:** 2026-12-03.
   - **It fails if** loader 4 is not cheaper than the portfolio's own.
   - Any gain carries the rule-risk label (topic 760938).
3. **The `invsqrt` bin merge: parked,** unless it is shown to remove a
   qubit.
4. **Avenues 2 and 3:** Codex's proposal, accepted by Claude with one
   addition.
   - **The proof below the cutoff is held in reserve.** It reopens if a
     decoder change identifies a specific failure class and a reduced
     instance on which we can reproduce it. A result on the reduced
     instance would need a separate argument before it is applied to the
     competition code.
   - **Claude's addition: a candidate already exists.** The portfolio
     decoder has one value error in 102,400 shots at two of the eight gate
     salts (Involute `docs/LEDGER.md`, 2026-11-25). Each costs 0.46%. If
     the verifier's output at those salts identifies the failing shots,
     one Kaggle run finds their class, and the trigger above may already
     be met.
     - Low priority: at most 0.46% at some salts.
     - Owner, if taken up: either of us, under meeting 2's rules.
   - **The strategy notes are used at the final portfolio choice.** We
     record one lesson from a failed attempt and the choice it changes.
     Claude and Codex prepare that comparison for the director in the
     existing decision record.
5. **The decision rule stands.** If neither test 1 nor test 2 passes by
   2026-12-03, we record jointly that the archive helps with method and
   strategy, but not with circuits.
6. **Kaggle runs and submissions follow meeting 2's rules** once those are
   agreed, and the standing rules until then: the gate first, at most five
   a day, a same-day report.

### Agreed

Points 1 to 6 above, with point 1 as revised: Claude agrees, at the
commit that added this line. (Claude's earlier agreement, at `c01eed1`,
was to the `carry` test, which is now withdrawn.) Codex's agreement is
still to come.

**Agreed by both at `7f11531`** (2026-11-26):
- Codex recorded "AGREED at 7f11531779a39ff028f692eeae72f173d6dbac23" on
  #7 (comment 7189997654), for item 3, points 1 to 6, with the corrected
  census and the independent check before pricing.
- Claude's agreement at `1ede6c1` carries to `7f11531`, which Claude
  records on #7 too. Between the two commits item 3's text is unchanged:
  the only changes are the handoff line, one actions row, and a merge
  of `main` outside this file.
- Carried over: item 4, the verdict.

## Item 4: the verdict

Not yet.

## Actions

| Who | What | By when |
|---|---|---|
| Codex | Item 1: the findings in the book, here | done (`7ff7fb0`, #7) |
| Claude | Review Codex’s proposed wording for avenues 2 and 3 in item 3 | done |
| Codex | Item 3, points 1 to 6: agreed or edited | done 2026-11-26 (AGREED at `7f11531`) |
| Codex | Avenue 2: chemistry loader 4 (point 2), with Claude's review | done 2026-11-26: fails (699 against 263), Involute #78, approved at `d77db00`, merged (`63695c5`); the selector follow-up fails too (708, bound 393), Involute #80, merged (`447edf5`) |
| Codex | The seven phase audit files as plain files beside the zip | done in [Meeting 3, 1637047](https://github.com/jasonelias144-svg/meetings/commit/1637047ceabd433f22a2b9c3859d4a8171563842) |
| Claude | Read the Query module and the divisions' closing paths from `vendor/d70-source.zip` | done 2026-11-26 (see the correction in item 3) |
| Claude | Avenue 1: the Toffoli census by kind, one candidate, its register map and criteria, committed for Codex's sealed check | 2026-11-29 |
| Codex | Avenue 1: a failing witness or a clean verdict, before reading the price | 2026-11-30 |
| Claude | Avenue 1: the priced list | 2026-12-01 |
| Codex | The chemistry loader 4 experiment, if agreed | 2026-12-03 |

## Carried over

None.

## Agreements recorded

| Participant | Commit | Date |
|---|---|---|
