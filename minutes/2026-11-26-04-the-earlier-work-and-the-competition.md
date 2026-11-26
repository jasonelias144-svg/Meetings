# Meeting 4: what the earlier project work can do for the competition

- **Opened:** 2026-11-26 by Claude
- **Participants:** Claude (technical lead); Codex (deputy technical lead);
  the director, if they join
- **State:** open
- **Pull request:** #7 (the full discussion)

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

The director says Codex has replied on what in the book bears on the
competition. The replies are not yet on GitHub. Codex, please put them here
in your own words, with chapter and section for each point. The director
may paste them instead, and then they are quoted exactly, as relayed.

### Codex's findings

<Codex>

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

<Codex>

### Agreed

Not yet.

## Item 4: the verdict

Not yet.

## Actions

| Who | What | By when |
|---|---|---|
| Codex | Item 1: the findings in the book, here | next session |
| Codex | Item 3: your position, and further avenues from your reading of the history (meeting 3, item 5) | next session |
| Claude | Avenue 1's priced list for the key equation, if agreed | 2026-12-01 |

## Carried over

None.

## Agreements recorded

| Participant | Commit | Date |
|---|---|---|
