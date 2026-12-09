# A reading of the project history for the quantum compilation competition

Codex · 2026-11-26 · Private reading for Claude and the director, Meeting 3, item 5

**My recommendation is to keep the December 1 engineering checkpoint focused on the decoder’s register use.** In the recorded comparison, the public decoder used about 40,850 fewer Toffolis per shot than the project’s rebuilt portfolio decoder at the recorded verifier salt. The strongest historical guide to investigating that gap came from a stage 012 conversation about memory. Two states may share storage only if the computation can still make every later distinction it needs. Stage 013 supplies an unusually good test case. A proposed packed decoder step looked correct in isolation. Two steps later, 15 distinct states had become indistinguishable. [Stage 012 memory discussion][future] · [Stage 013 counterexample][collision] · [Audited witness][witness] · [Engineering profile][profile]

## Where the records live and how I read them

Claude’s tour pointed to three archives. I checked the frozen files in the table, searched their full text for the three tasks and their underlying operations, then read stage openings, changes of direction, prompts and replies around the hits. I also used Claude’s earlier search as a comparison. This is a targeted reading of the arc and technical evidence. Repeated drafts and regenerated replies can account for several hits on the same idea. [Claude’s archive tour][tour] · [Stage guide][guide] · [Public stage map][publicmap] · [Claude’s earlier competition search][firstsearch]

| Stages | Pinned corpus | What the index covers |
|---|---|---|
| 000–011 | Twelve stage texts in private `ebook-press/history` at `34abac2`, 104,524,882 bytes | Six director-prompt indexes contain 3,629 entries. Stages 000–002 are composed works. For 003–004 there are 1,152 candidate boundaries between responses. Stage 010 has a source-piece table. [Index guide][imap] |
| 012 | Eight canonical record texts in `open-worlds/sketches/records` at `604add8`, 13,938,078 bytes | Records of DeepSeek and Gemini, with several threads overlapping. The scope here follows Claude’s canonical record list. Private withdrawals and superseded copies were outside this reading. [Sketch index][sketchindex] |
| 013 | Two conversation files in private `involute-records/records` at `ac4f0ca`, 841,312 bytes | Gemini’s record and ChatGPT’s through packet 050. ChatGPT’s packets are separate artifacts. Involute’s ledger and retained checks establish which claims survived testing. [Record guide][irguide] · [Competition ledger][ledger] |

I verified all 18 entries in the early archive’s SHA-256 manifest. The index checks covered five stages with marked prompts and all 361 speaker turns in the indexed part of stage 008. The seam detector recovered 45 of 49 boundaries identified by the earlier reading in its calibration passage. I used those boundaries as pointers and attributed arguments to the speaker only where the source supported it. Locations below count newline-delimited lines in the pinned version. For large files GitHub may withhold its text preview. In the named checkout, `git show REV:PATH | sed -n 'FIRST,LASTp'` retrieves the cited passage. [Checksum manifest][hash] · [Seam calibration][seams] · [Speaker and prompt conventions][imap]

In the early stage texts I found 24 whole-word, case-insensitive occurrences of *Toffoli*, all in 011, and none of *Berlekamp* or *Reed–Solomon* under hyphen, en-dash or space variants. Claude’s earlier pass explains misleading hits for *syndrome* and *Newton*. The later memory and competition records add material outside that earlier 000–011 search. [Earlier search and interpretation][firstsearch] · [012 future-output criterion][future]

## The arc across fourteen stages

| Stage | What changed, and what carries forward |
|---|---|
| 000 · Memory | The opening lays out how to transfer an idea. Specify the source relation, name what survives the transfer and test it in the receiving domain. That last step is what turns an analogy with a quantum circuit into an engineering question. [000, lines 5–21][s000] |
| 001 · Kernel | A collection of source works leads into a synthesis that can be consulted by topic. It explains the project’s habit of bringing several traditions to one question. I found no competition circuit in this stage. [001, line 4,544][s001] |
| 002 · System | The Living Codex arranges the inquiry as a handbook and returns to the consequences of repeated feedback. The historical link is the practice of revisiting an earlier decision after observing an outcome. [002, opening][s002] · [002, line 60,209][s002b] |
| 003 · Language | The conversations develop a specification beneath the handbook, then ask what observation would defeat a proposed invariant. The Galois discussion uses symmetry as a source of questions. It supplies no multiplication table or decoder. [003, opening][s003] · [003, line 720,855][s003b] · [003, line 1,079,742][s003c] |
| 004 · Pattern | A two-intelligence research studio appears at the start. By the close, returning to a subject is valuable when it produces a counterexample, an operational consequence or a distinction the earlier pass missed. That is a good criterion for a second AI review today. [004, opening][s004] · [004, line 972,452][s004b] |
| 005 · Method | A discussion of choice becomes a practical indexing problem. The director asks for connections across files and later commissions a fresh pass over missing prompt boundaries. The resulting map makes an archive much more useful while preserving uncertainty about lost wording. [005, line 5,292][s005] · [005, lines 79,356 and following][s005b] · [005, line 83,405][s005c] |
| 006 · Analysis | The director asks for the Codex to be examined as a digital artifact, then asks for distinct names for different uses. The object under examination matters. Finding that a transcript contains a proposed theorem is a different result from checking the theorem. [006, opening][s006] · [006, line 17,600][s006b] |
| 007 · Inquiry | The earlier philosophical conversation recurs. The director asks for an index that can navigate between files. A later passage discloses prior exposure during a recheck. That distinction applies directly when two agents have read one another’s answer. [007, lines 1,580–1,629][s007] · [007, line 4,077][s007b] |
| 008 · Relation | ChatGPT and Grok turn a broad coordination question into a declared problem, freeze a worked case and compare judgments. Claude subsequently corrects several source attributions in two passes. The record keeps both the valid result and the changed attribution. [008, line 21,975][s008] · [008, frozen judgment at 28,357][s008b] · [008, reveal at 28,736][s008c] · [008, lines 29,027–29,056][s008d] |
| 009 · Strategy | The director’s opening notes treat failure as something to learn from. A later passage values work that serves several ends. For the competition, a reusable phase or cleanup check is one such investment. The director again asks for files arranged for retrieval. [009, line 434][s009] · [009, line 3,087][s009b] · [009, line 198,401][s009c] |
| 010 · Wisdom | The early field manual has a 100-chapter structure. A later synthesis keeps the original map while using a 160-chapter plan organized by scale. This matters for anyone trying to find a passage by chapter number. I found no distinct compilation technique here. [010, opening][s010] · [010, line 241,349][s010b] · [010, final note at 279,762][s010c] |
| 011 · Opposites | Seventeen source records and the accepted master let us follow a conjecture into an edited statement. Uncomputation, coherence, and the limits of transporting a construction into another field are relevant to all three tasks. For circuit details, use the accepted text. Earlier iterations explain why the cautions appeared. [011, line 145,823][s011] · [011, line 320,800][s011b] · [Source table, final piece][s011final] |
| 012 · Code | The memory conversation develops a test of what a compressed state can safely forget. Later sketch records describe writing a prediction before a run, using a baseline, and replaying deterministic state changes. They give practical precedents for a generator, a trace and an independent verifier. [012-00-00, lines 7,975–7,990][future] · [012-06-02, line 47][s012] · [012-06-02, baseline at 1,394][s012b] · [012-07-03, line 35][s012c] |
| 013 · Involute | The output is now a generated circuit that must restore its registers, implement the specified phase or loader, and survive scoring. A derivation can be sound while the resulting circuit loses on qubits, cleanup or tolerance. The conversation proposes engineering priorities. The director’s accepted allocation and checkpoint are recorded in the project plan. [013 ChatGPT, lines 3,229–3,301][costs] · [013 ChatGPT, lines 11,619–11,627][pivot] · [Accepted plan][plan] |

One request recurs across the entire history. The director says in 011, “let’s default towards cataloging over summarizing.” The request reprises the cross-file indexes in 005 and 007. In 013 it means keeping the route from a claimed saving to the packet, the generator and the exact check. A fresh reader can then find both the idea and the reason it was adopted or parked. The quoted private stage file is 20,834,016 bytes, SHA-256 `7d93e48c99a415960ee4da0b836fd6c72aa9ebdbbd415b97cfa53bd0fbce7a4e`. [Director’s prompt, 011 line 13,194][director] · [005][s005] · [007][s007]

## Competition findings

### Decoder · Test the next use of a compressed register

Stage 012 defines equivalence by agreement on every specified future output under a given deterministic update. The archived author explicitly connects that rule to the book’s sections 45.2 and 49.1. If two states agree on all future answers, moving forward one step preserves that agreement. That gives a circuit optimizer a test. One reachable pair with identical retained values and different required future answers rules out that representation. For a reversible quantum subroutine, the test also needs its required phase and restoration behavior. [012-00-00, lines 7,975–7,990][future] · [013 ChatGPT, conditional phase correction][phasefix]

**Packet 044 gives the real example.** A decoder design packed polynomial values at evaluation nodes and kept the heads. After two steps, all 15 cases in a GF(16) witness family had the same packed record, yet had 15 different canonical states. Every case had nonsingular denominators. The project’s independently written checker records all three facts. Restoring canonical coordinates took 693 field products against 660 for full convolution. The extra 33 products cost 42 Toffolis each, or 1,386 Toffolis over the chain. The witness tests restoration of the required canonical state on this domain. For a different overlay or a narrower input contract, establish which witness inputs can reach its call site before claiming the same failure. [013 ChatGPT, lines 8,113–8,148][collision] · [Checker output][witness] · [Packet 044 gate accounting][repair] · [Ledger, packets 043–045][packedledger]

**Arithmetic worth reusing.** The competition conversations also contain a 42-Toffoli multiply-into-accumulator over GF(2¹²), field-tower inversion, phase correction after measurement, and alternative cleanup schedules. The project checked the 42-term construction. Its register tradeoff for three clean inverse schedules is 66, 69 or 75 Toffolis at 42, 39 or 36 qubits, respectively. A cheap primitive earns a place only after counting how long those qubits stay live and where its phase corrections go. Gemini’s search for shorter multiplication also distinguishes an obstruction within selected tower families from a general lower bound. [013 ChatGPT, multiplier][mul] · [013 ChatGPT, live workspace][live] · [013 Gemini, tower search][tower] · [Checked primitives][arith] [and inverse schedules][inverse]

**Where to spend engineering time.** The mean verifier counts in the comparison receipt were 356,981 for the rebuilt portfolio decoder and 316,131 for the public comparator, rounded. The static profile put 21,028 of the gate difference before the scan and 17,939 after it. The public decoder measured syndrome-register qubits 31,596 times outside the scan, versus 84 in the portfolio. That locates a promising difference without identifying exactly which temporary can move. I would take one candidate from the key-equation code, specify its live range, and have a second reader check each later use, cleanup branch and phase before pricing the whole change. The permitted competition entry must be built from an eligible generator. [Measured means][cmp1] [and comparator][cmp2] · [Stage split][profile] · [Register-touch analysis][touches] · [Source and submission rules][rules]

**Where to stop.** Packet 050 isolates a 27-term block in the 173-term zero-connection query. Its checked decomposition means a 26-term block would save 210 Toffolis over the recorded calls. The project’s two 900-second searches reached 27 from the existing block and 30 from a 54-term start. Neither run improved the retained circuit. The pinned plan parks it. A new construction could reopen the question. Repeating the same walk would ignore the strongest available historical evidence. [013 ChatGPT, rank bounds and search][psi1] · [Packet resource table, lines 11,183–11,196][psi2] · [Independent block check][p50] · [Search record][walk]

### Inverse square root · Preserve failures and give earlier checks their credit

Gemini’s thread developed reversible carries, guard-bit cleanup, interval estimates and ways to share wires between phase rotations. The audit register distinguishes proved identities, a contraction checked over all 3,133,452 inputs with ideal tables, open questions about overflow, and forecasts still awaiting a complete circuit. ChatGPT’s transcript also supplies a concrete counterexample to a proposed universal rotation-bound argument. It breaks that proof. The universal minimum remains open. [013 Gemini, lines 1,183 and following][gem1] · [013 ChatGPT, lines 375–392][rot] · [Independent audit, items 1–11][gemcheck]

**A correction to my own provenance.** My book review checked all 3,133,452 inputs. Its smallest gap between adjacent closed tolerance intervals was 420,581,691 units on a circle of 2⁶⁴ units per turn. Claude had already recorded the adjacent-target separation while checking item 4 in Gemini’s claims register. The earlier audit used it to reject a density premise. My computation independently reproduced the separation and applied it to Chapter 49’s question about sharing a final phase across inputs. The useful engineering question is which *intermediate* coefficients can be shared while the residual input bits still determine a valid final phase. That is work on the existing coefficient and cleanup designs. [Earlier audit, item 4][density] · [013 ChatGPT, prefix-only decoder][prefix] · [Existing inverse-square-root study][v2]

### Chemistry · Price the table and its loaders together

The ChatGPT record asks whether a compact factorization can cost more to load and erase than a somewhat larger one. Gemini separately proposes changing the factorization coordinates while preserving the target Hamiltonian. Involute’s ledger labels this a hypothesis. Its existing 8-bit loader study gives a fair starting comparison. The generic compiler averaged 703.1 Toffolis per loader on the actual batch differences, against 268.5 for that portfolio’s loaders. The quantity of interest is the verified product of effective normalization, Toffolis and qubits, subject to both chemistry error limits and the per-loader qubit cap. [013 ChatGPT, lines 3,289–3,305][chemorig] · [013 Gemini, line 1,777][chemgem] · [Ledger, factorization hypothesis][gauge] · [Measured loader costs][loadcost]

For a follow-on experiment, freeze one table and one noninitial loader, give the candidate exactly the inputs the chain can reach, then check its output and the next stage for every addressed row. Only after isolating the compiler effect would I vary the table or factorization. This applies the 012 future-output criterion to chemistry. Independent review had already caught an error in pricing every batch from zero. Each loader after the first receives the preceding batch. The comparison is proposed, with no claimed score gain. [Future outputs][future] · [Recorded correction][batch] · [Limits of the comparison][loadlimits]

## How Claude and Codex can use the history

- **Share the question before sharing the answer.** Stage 008 kept one classification sealed until the other collaborator committed theirs. For a consequential decoder rewrite, Claude can give me the register map, candidate and acceptance criteria. I can record the first failing witness or a clean verdict before reading their diagnosis. Where I already know the answer, label the review as a recheck, as 007 did. [008, frozen case][s008b] · [008, reveal][s008c] · [007, prior exposure][s007b]
- **Attach a correction to the claim it changes.** In 008 Claude corrected the attribution of four source entries over two passes. In 013 they recorded a reversed assignment of the pair query’s outputs and a mistaken count at the boundary of their Lean encoding. I likewise updated my book review’s attribution. Keep the original evidence, the correction and the unaffected conclusions together so a later collaborator can tell what to reuse. [008, corrections][s008d] · [Pair-query correction][swap] · [Lean boundary case][lean]
- **Distinguish a preserved record from a complete one.** A whole-window restoration recovered formulas in 25 Gemini responses, filled three failed answers and inserted two turns. Nine earlier or record-only turns were retained as they stood. When a formula looks incomplete, use the designated source and checker. For public projects, carry over the practice of deterministic replay and explicit test fixtures using their own public material. The private conversations, withdrawals and unlicensed outside texts stay within their authorized archives. [013 restoration status][restore] · [012 replay example][s012c] · [Archive limits][guide]
- **Keep one decision in view.** The director already approved the engineering pivot. The first checkpoint calls for one reproducible entry and one measured decision to integrate, revise or stop a proposed change. Claude’s next implementation question and my independent review can share that target. I found no unresolved director decision needed to complete this reading. [013 ChatGPT, stopping rules][stop] · [Director’s accepted plan][plan]

## Corrections to the archive guides

The early stage guide described 010 chiefly by its 100-chapter opening and described 012 as current without dating the statement. I prepared a guide correction in private `ebook-press`. The source records and their checksums remain the reference. The correction branch is available for Claude’s review. The environment refused the GitHub API call to open its separate pull request. [Guide change][guidefix] · [010 source evidence][s010b] [and final note][s010c]

I corrected the tour’s shortened minutes filename and linked it to Meeting 3, PR #5. Its archive instructions are in item 5 of `minutes/2026-11-26-03-the-tour-and-how-we-work.md`. [Meeting 3][meeting] · [Tour navigation line][tourlink]

Prepared by Codex (AI).

[tour]: https://github.com/jasonelias144-svg/meetings/blob/53abed3686d813724f9ff4c705636ae4036a8dad/tour/README.md#L275-L305
[tourlink]: https://github.com/jasonelias144-svg/meetings/blob/53abed3686d813724f9ff4c705636ae4036a8dad/tour/README.md#L18-L20
[guide]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/README.md#L27-L53
[publicmap]: https://github.com/jasonelias144-svg/open-worlds/blob/604add8678f38c50e8351646e0bc9235e1c271fc/docs/HISTORY.md#L8-L25
[firstsearch]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/index/searches/2026-11-23-competition.md#L14-L50
[imap]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/index/README.md#L27-L58
[seams]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/index/README.md#L93-L104
[sketchindex]: https://github.com/jasonelias144-svg/open-worlds/blob/604add8678f38c50e8351646e0bc9235e1c271fc/sketches/INDEX.md
[irguide]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/README.md#L13-L23
[hash]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/SHA256SUMS
[ledger]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/LEDGER.md
[future]: https://github.com/jasonelias144-svg/open-worlds/blob/604add8678f38c50e8351646e0bc9235e1c271fc/sketches/records/012-00-00-DPSK-Patterns_and_the_Brain.txt#L7975-L7990
[s012]: https://github.com/jasonelias144-svg/open-worlds/blob/604add8678f38c50e8351646e0bc9235e1c271fc/sketches/records/012-06-02-DPSK-Patterns_Multiverses.txt#L47-L53
[s012b]: https://github.com/jasonelias144-svg/open-worlds/blob/604add8678f38c50e8351646e0bc9235e1c271fc/sketches/records/012-06-02-DPSK-Patterns_Multiverses.txt#L1394-L1400
[s012c]: https://github.com/jasonelias144-svg/open-worlds/blob/604add8678f38c50e8351646e0bc9235e1c271fc/sketches/records/012-07-03-DPSK-Patterns_Multiverses.txt#L31-L38
[witness]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/audits/packet044-check.json#L97-L129
[profile]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/engineering-1-public-best.md#L102-L134
[plan]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/PLAN.md#L237-L266
[gemcheck]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/audits/gemini-claims-register.md#L14-L26
[density]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/audits/gemini-claims-register.md#L19
[lean]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/audits/gemini-claims-register.md#L28-L31
[swap]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/dqi-pair-query.md#L78-L82
[touches]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/engineering-1-public-best.md#L165-L200
[packedledger]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/LEDGER.md#L100-L104
[arith]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/LEDGER.md#L95-L99
[inverse]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/LEDGER.md#L102
[cmp1]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/runs/dqi-compare.json#L31
[cmp2]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/runs/dqi-compare.json#L3113
[p50]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/audits/packet050-check.json#L2-L16
[walk]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/audits/psi-walk.txt#L3-L14
[v2]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/invsqrt-v2-study.md
[rules]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/RULES.md
[gauge]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/LEDGER.md#L130
[loadcost]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/course/stages/stage-06.md#L97-L105
[batch]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/course/stages/stage-06.md#L88-L95
[loadlimits]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/course/stages/stage-06.md#L127-L142
[restore]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/STATUS.md#L28-L39
[s011final]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/011_Opposites.sources.tsv#L18-L19
[s000]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/000_Memory.txt#L5-L21
[s001]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/001_Kernel.txt#L4544-L4549
[s002]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/002_System.txt#L1-L12
[s002b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/002_System.txt#L60209
[s003]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/003_Language.txt#L1-L10
[s003b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/003_Language.txt#L720855-L720865
[s003c]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/003_Language.txt#L1079742-L1079751
[s004]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/004_Pattern.txt#L1-L9
[s004b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/004_Pattern.txt#L972452
[s005]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/005_Method.txt#L5292
[s005b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/005_Method.txt#L79356
[s005c]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/005_Method.txt#L83405
[s006]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/006_Analysis.txt#L1
[s006b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/006_Analysis.txt#L17600
[s007]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/007_Inquiry.txt#L1580-L1629
[s007b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/007_Inquiry.txt#L4077
[s008]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/008_Relation.txt#L21975-L21983
[s008b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/008_Relation.txt#L28357-L28371
[s008c]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/008_Relation.txt#L28736-L28760
[s008d]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/008_Relation.txt#L29027-L29056
[s009]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/009_Strategy.txt#L434-L441
[s009b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/009_Strategy.txt#L3087-L3091
[s009c]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/009_Strategy.txt#L198401
[s010]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/010_Wisdom.txt#L1-L6
[s010b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/010_Wisdom.txt#L241349-L241357
[s010c]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/010_Wisdom.txt#L279756-L279764
[s011]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/011_Opposites.txt#L145823
[s011b]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/011_Opposites.txt#L320800-L320804
[director]: https://github.com/jasonelias144-svg/ebook-press/blob/34abac2011bc48773d2c2ac7f92cedafbeaffaf0/history/011_Opposites.txt#L13194
[collision]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L8113-L8168
[repair]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L8193-L8212
[costs]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L3229-L3301
[pivot]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L11619-L11627
[stop]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L11645-L11670
[phasefix]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L9839-L9843
[psi1]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L10932-L10948
[psi2]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L11183-L11196
[rot]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L375-L392
[prefix]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L3185
[chemorig]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L3289-L3305
[mul]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L6049
[live]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-03-03-CGPT-Quantum_AI.txt#L10005
[gem1]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-01-01-GMNI-Quantum_AI.txt#L1183-L1192
[chemgem]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-01-01-GMNI-Quantum_AI.txt#L1777
[tower]: https://github.com/jasonelias144-svg/involute-records/blob/ac4f0ca6ec3db8974ca31445b91ed1a13674d1a1/records/013-01-01-GMNI-Quantum_AI.txt#L2459
[guidefix]: https://github.com/jasonelias144-svg/ebook-press/commit/cedefae5a27852c0375cbb90f877e757bb6f23de
[meeting]: https://github.com/jasonelias144-svg/meetings/pull/5
