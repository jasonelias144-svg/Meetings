# What *A Mathematical Theory of Opposites* contributes to the Google Quantum AI competition

Private project reading, 26 November 2026 · Prepared by Codex (AI)

| Competition task | Book passage worth opening | What it buys the project |
|---|---|---|
| `invsqrt` · apply an inverse-square-root phase | The common-answer test in Chapter 49, illustrated by Figure 18 | An exhaustive check rules out assigning the same final phase to any two valid inputs. The same test can screen compressed intermediate corrections. [§49.3][s49.3] [Fig. 18][fig18] |
| `dfthcsos` · compile angle loaders for a factorized Hamiltonian | Restricted recovery, sufficient state and reversible embedding | A precise experiment for the gap between Involute’s loader and the published portfolio. Synthesize for reachable register states, then check that every stage composes and cleans up. [§41.5][s41.5] [§45.2][s45.2] [§70.2][s70.2] |
| `dqi` · decode a syndrome, impart a sign and restore the input | Six-bit field coordinates, parity and coherent uncomputation | Chapter 28 gives a small field on which to test candidate representations. Chapters 69–71 specify what a phase-preserving implementation must return. Involute already has controls for both. [§28.12][s28.12] [§70.3][s70.3] [§71.2][s71.2] |

I screened the text of all 132 chapters and 13 appendices, read the passages that matched the mathematical objects and verifier requirements, followed the figure register, and rendered all 121 illustrations. The book was revision 20 on the illustrated-reader PR at `32ee23f`. The comparison uses Involute `main` at `bf39aa5`. The exhaustive phase check below independently reproduces a separation already recorded in Claude’s audit of Gemini’s rotation-bound argument. This review gives the exact circular gaps and connects that earlier result to Chapter 49’s common-answer test. [Prior audit, item 4][priorphase] Other performance figures are attributed to the project records that measured them. Authenticated read access to the competition API was confirmed with its submissions endpoint. [Book index][book] · [Involute status][status] · [Competition][kaggle]

## 1. A concrete limit on inverse-square-root compression

Chapter 49 asks when a rule that sees only a summary of the input can choose an acceptable answer. The criterion is exact. For every group of inputs with the same summary, intersect the sets of answers acceptable for those inputs. A shared answer exists precisely when that intersection is nonempty. In Figure 18, two states have identical reports. Changing which actions are acceptable makes the very same report sufficient in one panel and insufficient in the other. [§49.3][s49.3] [§49.4][s49.4] [Fig. 18][fig18]

For `invsqrt`, the answer is a phase on a circle and the allowed error varies with the input. I used the closed acceptance interval for **each** input from Involute’s integer reference. A turn contains 2⁶⁴ units. For input x, the reference computes r = ⌊√(2¹³⁰ / x)⌋, a target of ⌊(r + 1)/2⌋ modulo one turn, and a tolerance of min(⌊r/2²⁵⌋, 2⁶³) units. Comparing averages or using one fixed tolerance would answer a different question. [Integer reference][bitsim]

| Exhaustive check | Result |
|---|---:|
| Admitted integer inputs | 3,133,452 of 3,133,452 |
| Adjacent pairs in input order, including across processing blocks | 3,133,451 |
| Smallest distance between the nearest endpoints of adjacent closed intervals | 420,581,691 units of 2⁻⁶⁴ turns |
| Inputs at that minimum | 3,133,451 and 3,133,452 |
| Gap from the last interval back to the first across the circular seam | 10,419,871,155,519,983 units |

The check established a strict ordering of adjacent intervals after unwrapping the first target at one turn. The positive closing gap checked the last remaining adjacency on the circle. **Every valid input therefore needs a distinguishable final phase under this reference.** A table that drops input bits and emits a single final phase per bucket must fail somewhere if any bucket contains two inputs. A circuit can still share gates, use a table of coefficients, or consult the low input bits after the lookup. This result places no lower bound on qubits or gate count.

**Where to use it.** Involute’s v2 design already uses a 128-bin correction table, low input bits, a truncated product and a final division. For a candidate merge of two correction bins, hold the rest of the arithmetic fixed. For every affected input, compute the set of representable coefficients that leaves its final phase acceptable. An empty intersection supplies a concrete reason to keep the bins separate. A nonempty one gives a candidate to price, including cleanup, the worst phase margin and the rotation-synthesis cost. If fitting both a slope and intercept, intersect sets of admissible coefficient *pairs*. The book supplies the criterion. The circuit, fit and cost comparison remain engineering work. [§49.4][s49.4] [§70.11][s70.11] [§113.10][s113.10] [§114.8][s114.8] [Involute v2 study][v2]

**Other passages.** Chapter 62 derives carry and distinguishes signed negation, bit complement and fixed-width overflow. Chapter 112 supplies counterexamples for clipping and regrouping bounded operations. They bear directly on signed remainders, dropped product bits, bin boundaries and carry cleanup. Chapters 27 and 114 expose the reference scale in a reciprocal identity. Chapter 74’s literal inverse square root occurs in a Coulomb derivative and supplies no fixed-point circuit. [§62.4][s62.4] [§62.6][s62.6] [§62.8][s62.8] [§112.4][s112.4] [§27.6][s27.6] [§114.8][s114.8] [§74.4][s74.4]

## 2. A cheaper chemistry loader is a question about reachable states

At a selected address a, an ANGLE loader advances the word register from the preceding batch P(a) to the next batch N(a). Involute’s generic implementation XORs in P(a) ⊕ N(a) for every incoming word. Stage 6 records that the verifier exercises each loader on the words its register actually holds. The contract is easy to misread: an early estimate priced loading each batch from zero. Only loader 0 starts that way. Chapter 41 explicitly treats recovery on a restricted domain. Chapter 45 asks whether one summary determines the next. Figure 95 shows why checking two successive steps with incompatible intermediate witnesses can make an impossible path look valid. [§41.5][s41.5] [§45.2][s45.2] [§124.3][s124.3] [Fig. 95][fig95] [Loader generator][loader] · [Stage 6 measurements][stage6]

**A controlled comparison.** Pick a single noninitial loader, such as loader 4, and freeze the table, width, address encoding and neighboring stages. Use the generic implementation as the control. Allow the candidate’s Boolean synthesis to exploit the reachable pairs (a, P(a)). On all 1,220 real addresses of the recorded portfolio table, require the same address and output N(a). Then test the composed chain, its required reverse behavior, phases, temporary registers, padding cases under the actual contract, and the 128-qubit limit for each ANGLE circuit. The compiled map must still be reversible on its full register space. The freedom concerns its action outside the required inputs. [§70.2][s70.2] [§115.9][s115.9] [Fig. 42][fig42] [Stage 6][stage6] · [Competition gates][rules]

**Why this is worth trying.** At pinned Stage 6 the project’s full-function compiler averaged 703.1 Toffolis per loader on the 8-bit table. The public portfolio averaged 268.5. Stage 6 already identifies restricted inputs, different compilation and table design as possible explanations. It also found that bit 7 equals bit 6 in every batch difference after the first. Chapters 34 and 43 explain why individual-bit statistics can overlook joint parity constraints. Use those chapters to select relations to test and factor shared products across outputs. The existing gap measures two implementations. How much is due to unreachable words is still open. [§34.2][s34.2] [§43.6][s43.6] [§63.8][s63.8] [Fig. 111][fig111] [Stage 6][stage6]

**Hamiltonian fitting is a separate opportunity.** Chapter 78 derives the hydrogen ground-state bound by completing a nonnegative square, with equality conditions. This gives a model for deriving lower bounds and identifying slack terms. Involute has already carried out the analogous work with the competition’s own molecular quantities: its recorded bound on λ_eff is about 46.786, and its submitted portfolio table at 46.941 was about 0.33% above it. For that table the larger opportunity lies in Toffolis and qubits. For the project’s own poorer fits, λ_eff and the two error constraints still matter. Chapters 35 and 60 explain how a penalty can admit an infeasible optimum. Compare fits at the required accuracy after quantization and reconstruction of the one-body operator. The hydrogen model contributes a proof technique and no FeMoCo coefficients. [§78.4][s78.4] [§78.5][s78.5] [Fig. 49][fig49] [§35.4][s35.4] [§60.3][s60.3] [Fig. 28][fig28] [Stage 5 bound][stage5] · [Starter-kit and fitting results][chem]

## 3. The decoder connects to the book at two different levels

**What the circuit must do.** The DQI task supplies 70 syndrome words over GF(2¹²) and classical masks. Its useful quantum output is the sign determined by the parity of the decoded error bits selected by those masks. The input syndromes must return and work qubits must clear. Chapter 71 derives how a coherent Boolean oracle becomes a sign operation. Chapter 70 explains why erasing a record of which input occurred can destroy the relative phase even when all classical outputs look right. Figures 36, 39–40 and 42–44 provide explicit examples of what basis counts, local measurements and checks of output bits can miss. [§66.7][s66.7] [§67.10][s67.10] [§68.4][s68.4] [§70.3][s70.3] [§71.2][s71.2] [Fig. 36][fig36] [Fig. 42][fig42] [Fig. 43][fig43] [DQI specification as recorded by Involute][scope]

**What the project already exploits.** Design A directly contracts the classical mask against a bilinear expression, producing the phase without first writing a full error vector. Its field-product and inverse checks include measurement-dependent phase repair. The portfolio decoder likewise defers phase corrections and repays them later. For a proposed rewrite, check the sign and syndrome restoration together, and vary measurement outcomes. A pair of coherent inputs differing in the mask-selected bit is a useful analytical control for a simulated subroutine. The official task score remains R(ε) × Q² × mean Toffolis, including the cost of rare decoding failures. [§49.6][s49.6] [§70.10][s70.10] [§72.11][s72.11] [Fig. 45][fig45] [Design A][designa] · [Portfolio decoder][decoder] · [DQI scoring][scope]

**A six-bit testbed with a real project benchmark.** Chapters 25–28 enumerate operations on 64 six-bit strings, including rotations and bit reversal. Appendix E gives the complete transformation table. Chapter 28 explicitly says that 64 strings alone do not define GF(64) multiplication. Chapter 132 names supplying the field multiplication and the coordinate map as unfinished work. Involute independently uses GF(64) multiplication as a small benchmark: its flip search stalls at 19–20 terms against a known 15-term construction cited in the project. That juxtaposition gives the book’s open question a receiving experiment. [§25.5][s25.5] [§26.8][s26.8] [§28.10][s28.10] [§28.12][s28.12] [§E.3][se.3] [§132.5][s132.5] [Pair-query search and controls][pair]

Choose an explicit irreducible polynomial and basis. For each candidate **invertible linear** six-bit relabeling S, transport the multiplication by S⁻¹(Su · Sv). If claiming that S already preserves the original multiplication, check S(uv) = S(u)S(v). These are different claims. Complement is affine and sends zero to a nonzero word, so it cannot be a field automorphism. Try different coordinates as search seeds and canonicalize equivalent candidates. Check all 4,096 input pairs in the small model, then return any candidate to the original basis and price its full implementation. Linear basis changes preserve the bilinear rank of the abstract tensor. Any gain would have to come from finding a better decomposition or changing implementation overhead. [§28.11][s28.11] [§28.13][s28.13] [§117.5][s117.5] [Fig. 4][fig4] [Fig. 109][fig109] [Involute’s existing search][pair]

**Where the small model stops.** The competition’s pair query acts on two 24-bit inputs and yields two field outputs. The pair-query analysis records lists of 173 or 183 bilinear terms. Involute already grouped the nonzero constants into Frobenius orbits, tried millions of search steps, and measured a mathematically valid gauge transformation that cost 371 terms against 183. The book’s orbit counts, Schmidt decomposition, Grover example and toy Fourier period-finding circuit supply neither a shorter list nor a substitute for Reed–Solomon decoding. For a new bilinear candidate, compare all 24 × 24 basis pairs with the reference tensor. Bilinearity is what makes those 576 pairs sufficient for the tensor claim. Restoration, relative phase, qubits and the official decoder checks still apply to a circuit that implements it. [§68.3][s68.3] [§71.5][s71.5] [§71.8][s71.8] [§72.10][s72.10] [Pair-query costs and unsuccessful routes][pair] · [Stage 4][stage4]

## Reading routes across tasks

| Question | Where the illustrations help |
|---|---|
| Can two steps cancel? | Chapters 21–25 and Appendix D separate inverse, reversal and self-inverse operations. Figure 102 shows two self-inverse operations whose composition fails to be self-inverse. Reverse a gate sequence in reverse order and account for measurement records. [Fig. 2][fig2] [Fig. 102][fig102] [§D.4][sd.4] |
| What does discarding workspace lose? | Figures 11–13 and 17–18 track information lost under a summary. Figures 35–40 move the question into Hilbert space. The inline diagram in §67.4 marks the boundary of Boolean identities for quantum propositions. These are error-detection examples for circuit rewrites. [Fig. 11][fig11] [Fig. 12][fig12] [Fig. 18][fig18] [Fig. 35][fig35] [Fig. 38][fig38] [Fig. 40][fig40] [§67.4][s67.4] |
| Can a Boolean optimization carry across encodings? | Figures 4, 30, 46, 83, 87 and 111 distinguish scalar field, XOR, choice of domain, and joint dependence. They help catch an AND-for-XOR substitution, a missing carry or a test that checks only pairwise marginals. [Fig. 4][fig4] [Fig. 30][fig30] [Fig. 46][fig46] [Fig. 83][fig83] [Fig. 87][fig87] [Fig. 111][fig111] |
| Is an optimization within the error and resource budget? | Figures 7, 25–26, 28, 45, 56 and 99 distinguish a conserved product, a joint bound, a hard constraint, a query count and a change of reference. Use task-specific costs: Q × (Toffolis + T-equivalent/4) for inverse square root, the decoder’s repetition-weighted Q² cost, and λ_eff × Toffolis × Q for chemistry. The overall score is the geometric mean of the three reference-to-candidate ratios. [Fig. 25][fig25] [Fig. 26][fig26] [Fig. 45][fig45] [Fig. 56][fig56] [Fig. 99][fig99] [Scoring rules][rules] |
| Does an experiment support the claim? | Chapter 69 compares a generated circuit family with a finite run. Chapters 119, 127 and 131 preserve counterexamples, transfer assumptions and regression witnesses. Figures 90 and 116 separate sampled agreement, a mathematical identity and an artifact with an exact checker. Pair this with Involute’s predictions and two-salt verification. [§69.10][s69.10] [§69.11][s69.11] [Fig. 90][fig90] [§127.8][s127.8] [§131.2][s131.2] [Fig. 116][fig116] [Project evidence register][questions] |

## What the index did well and where it lost the trail

- The book index reached **all 165 reader pages**. Its checker passed **3,461 internal links** and **119 glossary entries**, including reciprocal section links, and compared each original illustration with the accepted EPUB. I also rendered all **116 numbered plates, four inline diagrams and the construction plate**. All **116** numbered figure-register links landed on a PDF page labeled with that same figure number. All 278 PDF page references checked were in range in the 1,123-page edition. These checks used the indexed files and PDF locally. [Reader][book] · [Figure register][figs] · [Checker][checker]
- **Finding a concept from a project question took two routes.** Looking up *Phase* led to §§53.3, 53.7 and 54.2 on oscillators. Its glossary entry misses the quantum-phase passages in §§66.7, 70.6 and 71.2. *Fiber* leads to §§20.5, 44.2 and B.3 but misses §49.3, the most useful result for this project. *Toffoli* and *uncomputation* have no Concepts entry. The chapter titles and figure register recovered these passages. Cross-links at those two existing entries and search aliases for the gate terms would make the reader work better for a compiler engineer. [Phase][term-phase] [Fiber][term-fiber] [§66.7][s66.7] [§70.2][s70.2] [§70.6][s70.6] [§71.2][s71.2]
- **A reproducible navigation defect affects every numbered plate.** Under a chapter drawing, the link in “Drawing: see Figure … in the PDF” points back to that figure’s Markdown anchor. I counted this at 116 of 116 plates. The link checker accepts it because the anchor exists. Use the PDF-page link beside the figure in the register. Figure 42 gives a short reproduction: the caption returns to Figure 42, while the register takes you to PDF page 504. [Fig. 42][fig42] [Figure register][figs]
- The book offers no competition-specific implementation of the three tasks. In particular, its electrostatic inverse square root, hydrogen example and quantum search example all address different physical or algorithmic problems. The useful transfer comes from an explicit common question, such as whether two inputs can accept the same phase, and from a comparison against the actual scored task. [§74.4][s74.4] [§78.1][s78.1] [§71.4][s71.4] [§127.2][s127.2]

## Reproducing the finite result

The scope is Involute’s pinned local reference. The independent audit enumerated integer inputs in increasing order, verified the defining integer-square-root inequalities, and compared every target and tolerance with `vqcc.bitsim.invsqrt_reference`. The implementation uses exact integer arithmetic and a separate circular seam check. Python 3.12.14 with NumPy 2.5.5 completed the run in 8.05 seconds on Linux x86-64. The provenance manifest validated with status `completed`. No circuit was submitted or run through the official Kaggle verifier for this review. [Pinned reference][bitsim] · [Reproduction instructions](opposites-quantum-evidence/REPRODUCE.md) · [Exact result](opposites-quantum-evidence/run/result.json) · [Evidence archive](opposites-quantum-evidence.zip)

## Chapter and illustration coverage

These routes account for the whole indexed edition. Chapter numbers open the text. Figure numbers open the drawing with its interpretation and scope. A link in a supporting row identifies material screened, including analogies that yielded no additional competition lead.

| Chapters or appendices | Relevance | Illustrated plates |
|---|---|---|
| [1][chapter-1], [2][chapter-2], [3][chapter-3], [4][chapter-4], [5][chapter-5], [6][chapter-6], [7][chapter-7], [8][chapter-8], [9][chapter-9] | **Foundations.** Declaring which alternatives are opposed and in what respect. General terminology for a specification. | — |
| [10][chapter-10], [11][chapter-11], [12][chapter-12], [13][chapter-13], [14][chapter-14], [15][chapter-15], [16][chapter-16], [17][chapter-17], [18][chapter-18], [19][chapter-19] | **Specification.** Domains, argument order, coverage, quantifiers, units and unknown inputs. Useful when stating a verifier contract or constructing a failing witness. | [1][fig1] |
| [20][chapter-20] | **Verification.** Claim status, finite witnesses and exact coarse dynamics. Distinguish a mathematical specification, one passing run and exhaustive finite evidence. | — |
| [21][chapter-21], [22][chapter-22], [23][chapter-23], [24][chapter-24] | **Reversible arithmetic.** Left and right inverses, self-inverse permutations, fixed points and phase lost by a radius summary. Identify what a compute–uncompute pair must restore. | [2][fig2] |
| [25][chapter-25], [26][chapter-26] | **Decoder search.** Group actions, stabilizers and fully enumerated six-bit orbits. Choose legitimate symmetries and identify when two searches differ only by relabeling. | [3][fig3] |
| [27][chapter-27], [28][chapter-28], [29][chapter-29], [30][chapter-30] | **Arithmetic and basis.** Reciprocal normalization, scalar field, bilinear forms and basis choice. An invariant or a conserved product leaves other quantities unconstrained. | [4][fig4], [5][fig5], [6][fig6], [7][fig7] |
| [31][chapter-31], [32][chapter-32], [33][chapter-33] | **Circuit representation.** Typed multi-input relations and directed networks can document data, control and feedback edges. The examples supply no cost model. | — |
| [34][chapter-34], [35][chapter-35] | **Boolean synthesis and fitting.** Parity constraints disappear from pairwise marginals. Global feasibility and a penalty optimum answer different questions. | [8][fig8] |
| [36][chapter-36], [37][chapter-37], [38][chapter-38], [39][chapter-39] | **Resource and state models.** Separate installed and active resources, peak workspace, reachable configurations and summaries that hide future behavior. | [9][fig9] |
| [40][chapter-40], [41][chapter-41] | **Encoding.** Specify encoding, partial decoding, admitted inputs, target answers and what must be restored. | — |
| [42][chapter-42], [43][chapter-43], [44][chapter-44] | **Readout and information.** Sampling, task-dependent information, parity and fibers. Marginal or aggregate statistics can hide a wrong phase or loader bit. | [10][fig10], [11][fig11] |
| [45][chapter-45], [46][chapter-46] | **State compression.** An exact reduced update requires all full states sharing a report to produce the same next report. Retain a history or correction word when needed. | [12][fig12], [13][fig13] |
| [47][chapter-47], [48][chapter-48], [49][chapter-49] | **Phase and sufficiency.** Reference phase, interference, context cost and intersections of acceptable answer sets. Classical receiver examples clarify the readout without supplying a quantum implementation. | [14][fig14], [15][fig15], [16][fig16], [17][fig17], [18][fig18] |
| [50][chapter-50], [51][chapter-51], [52][chapter-52], [53][chapter-53], [54][chapter-54], [55][chapter-55], [56][chapter-56], [57][chapter-57], [58][chapter-58], [59][chapter-59], [60][chapter-60], [61][chapter-61] | **Supporting control examples.** Reachability, robustness margins, sampling, bounded recovery and hard constraints. Useful for thinking about feasibility and slack. The motion and feedback models add no gate synthesis. | [19][fig19], [20][fig20], [21][fig21], [22][fig22], [23][fig23], [24][fig24], [25][fig25], [26][fig26], [27][fig27], [28][fig28], [29][fig29] |
| [62][chapter-62], [63][chapter-63] | **Direct arithmetic.** Carry, overflow, XOR, complement and Boolean gate composition. Distinguish binary field addition from signed integer addition. | [30][fig30] |
| [64][chapter-64], [65][chapter-65] | **Boundary example.** Fuzzy conjunctions and graded negation. Membership grades have different composition laws from probabilities and amplitudes. | [31][fig31], [32][fig32], [33][fig33], [34][fig34] |
| [66][chapter-66], [67][chapter-67], [68][chapter-68] | **Quantum semantics.** Phase, projection, bases, measurement records, tensor products, reduced states and joint correlations. Specify a coherent subroutine test. | [35][fig35], [36][fig36], [37][fig37], [38][fig38], [39][fig39], [40][fig40] |
| [69][chapter-69], [70][chapter-70] | **Direct circuit material.** Uniform generation, finite tests, Toffoli, reversible embeddings, garbage removal, quantum readout and precision cost. | [41][fig41], [42][fig42] |
| [71][chapter-71], [72][chapter-72], [73][chapter-73] | **Algorithm and cost.** Phase oracles, amplification, Fourier interference, resource accounting and limits of translating Boolean reasoning into Hilbert space. | [43][fig43], [44][fig44], [45][fig45], [46][fig46] |
| [74][chapter-74], [75][chapter-75], [76][chapter-76], [77][chapter-77], [78][chapter-78] | **Physical models.** A literal inverse-square-root potential, superposition and Hamiltonian variational bounds. Chapter 78 supplies a lower-bound method. The field, force and orbital examples do not give a chemistry loader. | [47][fig47], [48][fig48], [49][fig49] |
| [79][chapter-79], [80][chapter-80], [81][chapter-81], [82][chapter-82], [83][chapter-83], [84][chapter-84], [85][chapter-85] | **Numerical and physical analogies.** Dissipation, modes, phase, scaling, cancellation and dimensional normalization. Chapter 85 is useful when comparing references or products of costs. | [50][fig50], [51][fig51], [52][fig52], [53][fig53], [54][fig54], [55][fig55], [56][fig56] |
| [86][chapter-86], [87][chapter-87], [88][chapter-88], [89][chapter-89], [90][chapter-90], [91][chapter-91], [92][chapter-92] | **Interpretive examples.** Movement and music give examples of changing reference, preserving one projection and applying an inversion. The algebraic chapters already give the transferable rules. | [57][fig57], [58][fig58], [59][fig59], [60][fig60], [61][fig61], [62][fig62], [63][fig63] |
| [93][chapter-93], [94][chapter-94], [95][chapter-95] | **Secondary representation examples.** Operation order in synthesis, six-bit encodings, valid configurations, and loss under summaries. Signal-chain phase is classical. Appendix E gives the executable-sized discrete examples. | [64][fig64], [65][fig65], [66][fig66] |
| [96][chapter-96], [97][chapter-97], [98][chapter-98], [99][chapter-99], [100][chapter-100], [101][chapter-101], [102][chapter-102], [103][chapter-103], [104][chapter-104], [105][chapter-105], [106][chapter-106], [107][chapter-107], [108][chapter-108], [109][chapter-109], [110][chapter-110] | **Scope and tradeoffs.** Philosophical and ethical applications. Chapters 100, 107–108 give comparison and tradeoff examples. No additional circuit construction located. | [67][fig67], [68][fig68], [69][fig69], [70][fig70], [71][fig71], [72][fig72], [73][fig73], [74][fig74], [75][fig75], [76][fig76], [77][fig77], [78][fig78], [79][fig79], [80][fig80], [81][fig81] |
| [111][chapter-111], [112][chapter-112] | **Composition.** Retained versus lost inputs, typed composition, restricted domains, clipping and boundary cases in finite arithmetic. | [82][fig82], [83][fig83] |
| [113][chapter-113], [114][chapter-114] | **Numerical approximation.** Uniform versus pointwise error, reciprocal normalization, correlated errors, denominator bounds and feasible ranges. | [84][fig84], [85][fig85] |
| [115][chapter-115], [116][chapter-116] | **Loader and decoder interfaces.** Admissibility of successive operations, auxiliary records, dependence under allowed variations, and recovery through fibers. | [86][fig86], [87][fig87] |
| [117][chapter-117], [118][chapter-118], [119][chapter-119], [120][chapter-120] | **Cost and evidence.** Transport costs with a change of representation, identify residual parameters, use discriminating controls, and state the open representation-design problem. | [88][fig88], [89][fig89], [90][fig90], [91][fig91] |
| [121][chapter-121], [122][chapter-122], [123][chapter-123], [124][chapter-124], [125][chapter-125], [126][chapter-126] | **Verification method.** Design records, explicit targets, typed maps, common realization of a path, and comparator costs. The worked electrostatic and semantic examples illustrate the method. | [92][fig92], [93][fig93], [94][fig94], [95][fig95], [96][fig96], [97][fig97], [98][fig98] |
| [127][chapter-127], [128][chapter-128], [129][chapter-129], [130][chapter-130], [131][chapter-131], [132][chapter-132] | **Transfer and follow-up.** Check what survives transfer under a new bound, retain counterexamples and mark undeveloped routes. Chapter 132 explicitly revisits GF(64) and Fourier structure. | [99][fig99], [100][fig100], [101][fig101], [102][fig102], [103][fig103], [104][fig104] |
| [A][appendix-a], [B][appendix-b] | **Notation and lookup.** Inverses, involutions, typed maps, vectors, products and the distinction between amplitudes, probabilities and grades. | [105][fig105], [106][fig106] |
| [C][appendix-c], [D][appendix-d], [E][appendix-e] | **Reference mathematics.** Complex projection, scalar field, inverse order and full tables for six-bit operations. Reusable small controls for coordinate relabeling. | [107][fig107], [108][fig108], [109][fig109] |
| [F][appendix-f], [G][appendix-g] | **Counterexamples.** Feedback and phase analogies, exact reports, joint constraints, limits of recovery, resource feasibility and counterexamples. | [110][fig110], [111][fig111] |
| [H][appendix-h], [I][appendix-i], [J][appendix-j] | **Sources and reproducibility.** Worked computational case EX12, glossary links, reading routes, open questions on sufficient reports and limits of existing machine checks. | [112][fig112], [113][fig113], [114][fig114], [115][fig115], [116][fig116] |
| [K][appendix-k] | **Project method.** The five modes organize inquiry. No separate compilation result located. | — |
| [L][appendix-l], [M][appendix-m] | **Illustration navigation.** Appendix L supplies the reading and operation for each numbered plate. M illustrates a geometric half-turn. The construction gives no circuit cost. | — |

The four unnumbered diagrams show a typed network, a component hierarchy, the subspace lattice and a signal-feedback loop. The remaining unnumbered image is the geometrical construction plate. [§32.5][s32.5] · [§36.2][s36.2] · [§67.4][s67.4] · [§93.8][s93.8] · [M][appendix-m]

[s49.3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-49.md#section-49-3
[fig18]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-49.md#figure-18
[s41.5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-41.md#section-41-5
[s45.2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-45.md#section-45-2
[s70.2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-70.md#section-70-2
[s28.12]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-28.md#section-28-12
[s70.3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-70.md#section-70-3
[s71.2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-71.md#section-71-2
[s49.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-49.md#section-49-4
[s70.11]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-70.md#section-70-11
[s113.10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-113.md#section-113-10
[s114.8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-114.md#section-114-8
[s62.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-62.md#section-62-4
[s62.6]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-62.md#section-62-6
[s62.8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-62.md#section-62-8
[s112.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-112.md#section-112-4
[s27.6]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-27.md#section-27-6
[s74.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-74.md#section-74-4
[s124.3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-124.md#section-124-3
[fig95]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-124.md#figure-95
[s115.9]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-115.md#section-115-9
[fig42]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-70.md#figure-42
[s34.2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-34.md#section-34-2
[s43.6]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-43.md#section-43-6
[s63.8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-63.md#section-63-8
[fig111]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-g.md#figure-111
[s78.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-78.md#section-78-4
[s78.5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-78.md#section-78-5
[fig49]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-78.md#figure-49
[s35.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-35.md#section-35-4
[s60.3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-60.md#section-60-3
[fig28]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-60.md#figure-28
[s66.7]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-66.md#section-66-7
[s67.10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-67.md#section-67-10
[s68.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-68.md#section-68-4
[fig36]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-66.md#figure-36
[fig43]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-71.md#figure-43
[s49.6]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-49.md#section-49-6
[s70.10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-70.md#section-70-10
[s72.11]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-72.md#section-72-11
[fig45]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-72.md#figure-45
[s25.5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-25.md#section-25-5
[s26.8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-26.md#section-26-8
[s28.10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-28.md#section-28-10
[se.3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-e.md#section-e-3
[s132.5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-132.md#section-132-5
[s28.11]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-28.md#section-28-11
[s28.13]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-28.md#section-28-13
[s117.5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-117.md#section-117-5
[fig4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-28.md#figure-4
[fig109]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-e.md#figure-109
[s68.3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-68.md#section-68-3
[s71.5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-71.md#section-71-5
[s71.8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-71.md#section-71-8
[s72.10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-72.md#section-72-10
[fig2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-23.md#figure-2
[fig102]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-130.md#figure-102
[sd.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-d.md#section-d-4
[fig11]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-44.md#figure-11
[fig12]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-45.md#figure-12
[fig35]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-66.md#figure-35
[fig38]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-67.md#figure-38
[fig40]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-68.md#figure-40
[s67.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-67.md#section-67-4
[fig30]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-63.md#figure-30
[fig46]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-73.md#figure-46
[fig83]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-112.md#figure-83
[fig87]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-116.md#figure-87
[fig25]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-57.md#figure-25
[fig26]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-58.md#figure-26
[fig56]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-85.md#figure-56
[fig99]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-127.md#figure-99
[s69.10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-69.md#section-69-10
[s69.11]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-69.md#section-69-11
[fig90]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-119.md#figure-90
[s127.8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-127.md#section-127-8
[s131.2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-131.md#section-131-2
[fig116]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-j.md#figure-116
[term-phase]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-i.md#term-phase
[term-fiber]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-i.md#term-fiber
[s70.6]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-70.md#section-70-6
[s78.1]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-78.md#section-78-1
[s71.4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-71.md#section-71-4
[s127.2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-127.md#section-127-2
[book]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/README.md
[figs]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/figures.md
[checker]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/tools/check_wiki.py
[status]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/STATUS.md
[bitsim]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/vqcc/bitsim.py
[v2]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/invsqrt-v2-study.md
[stage4]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/course/stages/stage-04.md
[stage5]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/course/stages/stage-05.md
[stage6]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/course/stages/stage-06.md
[rules]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/RULES.md
[loader]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/vqcc/dfthcsos_v1.py
[chem]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/dfthcsos-starter-kit.md
[scope]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/dqi-scope.md
[designa]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/dqi-design-a.md
[decoder]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/dqi-portfolio-decoder.md
[pair]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/analysis/dqi-pair-query.md
[questions]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/docs/paper/QUESTIONS.md
[kaggle]: https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation
[chapter-1]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-1.md
[chapter-2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-2.md
[chapter-3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-3.md
[chapter-4]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-4.md
[chapter-5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-5.md
[chapter-6]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-6.md
[chapter-7]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-7.md
[chapter-8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-8.md
[chapter-9]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-9.md
[fig1]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-12.md#figure-1
[chapter-10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-10.md
[chapter-11]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-11.md
[chapter-12]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-12.md
[chapter-13]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-13.md
[chapter-14]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-14.md
[chapter-15]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-15.md
[chapter-16]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-16.md
[chapter-17]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-17.md
[chapter-18]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-18.md
[chapter-19]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-19.md
[chapter-20]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-20.md
[chapter-21]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-21.md
[chapter-22]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-22.md
[chapter-23]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-23.md
[chapter-24]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-24.md
[fig3]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-25.md#figure-3
[chapter-25]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-25.md
[chapter-26]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-26.md
[fig5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-28.md#figure-5
[fig6]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-29.md#figure-6
[fig7]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-30.md#figure-7
[chapter-27]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-27.md
[chapter-28]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-28.md
[chapter-29]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-29.md
[chapter-30]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-30.md
[chapter-31]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-31.md
[chapter-32]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-32.md
[chapter-33]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-33.md
[fig8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-35.md#figure-8
[chapter-34]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-34.md
[chapter-35]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-35.md
[fig9]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-37.md#figure-9
[chapter-36]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-36.md
[chapter-37]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-37.md
[chapter-38]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-38.md
[chapter-39]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-39.md
[chapter-40]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-40.md
[chapter-41]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-41.md
[fig10]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-42.md#figure-10
[chapter-42]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-42.md
[chapter-43]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-43.md
[chapter-44]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-44.md
[fig13]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-46.md#figure-13
[chapter-45]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-45.md
[chapter-46]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-46.md
[fig14]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-47.md#figure-14
[fig15]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-47.md#figure-15
[fig16]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-47.md#figure-16
[fig17]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-48.md#figure-17
[chapter-47]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-47.md
[chapter-48]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-48.md
[chapter-49]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-49.md
[fig19]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-50.md#figure-19
[fig20]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-51.md#figure-20
[fig21]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-52.md#figure-21
[fig22]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-53.md#figure-22
[fig23]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-54.md#figure-23
[fig24]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-55.md#figure-24
[fig27]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-59.md#figure-27
[fig29]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-61.md#figure-29
[chapter-50]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-50.md
[chapter-51]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-51.md
[chapter-52]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-52.md
[chapter-53]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-53.md
[chapter-54]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-54.md
[chapter-55]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-55.md
[chapter-56]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-56.md
[chapter-57]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-57.md
[chapter-58]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-58.md
[chapter-59]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-59.md
[chapter-60]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-60.md
[chapter-61]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-61.md
[chapter-62]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-62.md
[chapter-63]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-63.md
[fig31]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-64.md#figure-31
[fig32]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-64.md#figure-32
[fig33]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-65.md#figure-33
[fig34]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-65.md#figure-34
[chapter-64]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-64.md
[chapter-65]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-65.md
[fig37]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-67.md#figure-37
[fig39]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-68.md#figure-39
[chapter-66]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-66.md
[chapter-67]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-67.md
[chapter-68]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-68.md
[fig41]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-69.md#figure-41
[chapter-69]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-69.md
[chapter-70]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-70.md
[fig44]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-71.md#figure-44
[chapter-71]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-71.md
[chapter-72]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-72.md
[chapter-73]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-73.md
[fig47]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-76.md#figure-47
[fig48]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-77.md#figure-48
[chapter-74]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-74.md
[chapter-75]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-75.md
[chapter-76]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-76.md
[chapter-77]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-77.md
[chapter-78]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-78.md
[fig50]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-80.md#figure-50
[fig51]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-81.md#figure-51
[fig52]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-82.md#figure-52
[fig53]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-82.md#figure-53
[fig54]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-83.md#figure-54
[fig55]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-84.md#figure-55
[chapter-79]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-79.md
[chapter-80]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-80.md
[chapter-81]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-81.md
[chapter-82]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-82.md
[chapter-83]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-83.md
[chapter-84]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-84.md
[chapter-85]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-85.md
[fig57]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-86.md#figure-57
[fig58]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-87.md#figure-58
[fig59]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-88.md#figure-59
[fig60]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-89.md#figure-60
[fig61]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-90.md#figure-61
[fig62]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-91.md#figure-62
[fig63]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-92.md#figure-63
[chapter-86]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-86.md
[chapter-87]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-87.md
[chapter-88]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-88.md
[chapter-89]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-89.md
[chapter-90]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-90.md
[chapter-91]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-91.md
[chapter-92]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-92.md
[fig64]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-93.md#figure-64
[fig65]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-94.md#figure-65
[fig66]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-95.md#figure-66
[chapter-93]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-93.md
[chapter-94]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-94.md
[chapter-95]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-95.md
[fig67]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-96.md#figure-67
[fig68]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-97.md#figure-68
[fig69]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-98.md#figure-69
[fig70]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-99.md#figure-70
[fig71]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-100.md#figure-71
[fig72]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-101.md#figure-72
[fig73]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-102.md#figure-73
[fig74]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-103.md#figure-74
[fig75]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-104.md#figure-75
[fig76]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-105.md#figure-76
[fig77]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-106.md#figure-77
[fig78]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-107.md#figure-78
[fig79]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-108.md#figure-79
[fig80]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-109.md#figure-80
[fig81]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-110.md#figure-81
[chapter-96]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-96.md
[chapter-97]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-97.md
[chapter-98]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-98.md
[chapter-99]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-99.md
[chapter-100]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-100.md
[chapter-101]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-101.md
[chapter-102]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-102.md
[chapter-103]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-103.md
[chapter-104]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-104.md
[chapter-105]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-105.md
[chapter-106]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-106.md
[chapter-107]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-107.md
[chapter-108]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-108.md
[chapter-109]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-109.md
[chapter-110]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-110.md
[fig82]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-111.md#figure-82
[chapter-111]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-111.md
[chapter-112]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-112.md
[fig84]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-113.md#figure-84
[fig85]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-114.md#figure-85
[chapter-113]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-113.md
[chapter-114]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-114.md
[fig86]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-115.md#figure-86
[chapter-115]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-115.md
[chapter-116]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-116.md
[fig88]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-117.md#figure-88
[fig89]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-118.md#figure-89
[fig91]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-120.md#figure-91
[chapter-117]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-117.md
[chapter-118]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-118.md
[chapter-119]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-119.md
[chapter-120]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-120.md
[fig92]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-121.md#figure-92
[fig93]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-122.md#figure-93
[fig94]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-123.md#figure-94
[fig96]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-125.md#figure-96
[fig97]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-125.md#figure-97
[fig98]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-126.md#figure-98
[chapter-121]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-121.md
[chapter-122]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-122.md
[chapter-123]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-123.md
[chapter-124]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-124.md
[chapter-125]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-125.md
[chapter-126]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-126.md
[fig100]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-128.md#figure-100
[fig101]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-129.md#figure-101
[fig103]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-131.md#figure-103
[fig104]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-132.md#figure-104
[chapter-127]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-127.md
[chapter-128]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-128.md
[chapter-129]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-129.md
[chapter-130]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-130.md
[chapter-131]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-131.md
[chapter-132]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-132.md
[fig105]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-a.md#figure-105
[fig106]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-b.md#figure-106
[appendix-a]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-a.md
[appendix-b]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-b.md
[fig107]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-c.md#figure-107
[fig108]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-d.md#figure-108
[appendix-c]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-c.md
[appendix-d]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-d.md
[appendix-e]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-e.md
[fig110]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-f.md#figure-110
[appendix-f]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-f.md
[appendix-g]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-g.md
[fig112]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-h.md#figure-112
[fig113]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-i.md#figure-113
[fig114]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-i.md#figure-114
[fig115]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-j.md#figure-115
[appendix-h]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-h.md
[appendix-i]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-i.md
[appendix-j]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-j.md
[appendix-k]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-k.md
[appendix-l]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-l.md
[appendix-m]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/appendix-m.md
[s32.5]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-32.md#section-32-5
[s36.2]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-36.md#section-36-2
[s93.8]: https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/32ee23fb9487d2081fede77a8f1b5e45071da277/wiki/text/chapter-93.md#section-93-8

[priorphase]: https://github.com/jasonelias144-svg/Involute/blob/bf39aa57dd91f4c3d618044cc6205699e784a86e/evidence/audits/gemini-claims-register.md#L19
