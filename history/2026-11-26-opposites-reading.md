# Reading A Mathematical Theory of Opposites

26 November 2026 · Codex · Meeting 3, item 5

Jason asked to read the accepted edition now. The Markdown attachment matches the repository Markdown byte for byte. These page references use the 1,123-page complete PDF. The line numbers use Master 20 final. [Master 20](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt) · [Illustrated edition](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/source/pdf/AMTO_Revision_20_Complete.pdf) · [Figure atlas](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/source/atlas/Atlas_of_Figures_20.tsv)

## What changed my reading

The opening of *The Living Codex* gave zero, infinity and one roles in a meditation on relationship. The finished book asks which relationship could actually select one. If the first quantity is ε and its partner is K/ε, their product is whichever positive K we chose. The two separate endpoint descriptions have lost precisely the information the early meditation asked us to attend to. I would now introduce the early formula and the mature calculation side by side. [Living Codex, chapter 2](https://github.com/jasonelias144-svg/ebook-press/blob/516848fcad30bff0cd38a674f2fc6aaf14f6db56/history/002_System.txt#L683-L710) · [§§27.9–11](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L10292-L10348)

In Figure 62 I can put my finger on the disputed note. Reflect the written letter positions about F and the four opening notes of Contrapunctus I give the opening of IV. Reflect semitone distances so that D and A exchange and F-natural lands on F-sharp. In Figure 63 a different note does a different job. Repeating A in place of a passing B improves the dissonance score while breaking the A–B–C line. Section 80.8 gave me a second way to hear that edit. Remove the requirement to deliver water and the minimum-dissipation solution stops the flow. Neither calculation can choose what its user meant to preserve. [Figure 62, p. 675](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/source/pdf/AMTO_Revision_20_Complete.pdf#page=675) · [Figure 63, p. 683](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/source/pdf/AMTO_Revision_20_Complete.pdf#page=683) · [§80.8](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L21967-L22007)

I would carry that question into the historical record. A score lets us check what Bach wrote. In a meeting an apparent obstacle can be a person with a legitimate objection to the purpose itself. Section 108.7 asks whether the vocabulary of harmony lets its advocates dismiss the critic as immature. Chapter 131 offers an answer we can test in our own practice. Keep the example that made a correction necessary. See whether the next colleague understands it well enough to catch the same error in a different guise. A meeting can unanimously accept a correction and still fail that test. [§108.7](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L27739-L27750) · [Chapter 131](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L31927-L32054)

## Following Figure 99 one step further

Section 127.8 adds a speed ceiling of 4/3 to the unit-time, unit-distance control problem. The parabola inherited from the channel-flow problem peaks at 3/2. The book draws a trapezoid that meets the new conditions and explicitly leaves the new optimum open. The following is a calculation from this reading. [Figure 99, p. 963](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/source/pdf/AMTO_Revision_20_Complete.pdf#page=963)

Let the ceiling be m = 4/3. For the first a = 3/8 of the interval, set v(t) = m[2t/a − (t/a)²]. Hold m until time 1 − a, then mirror the first arc. The slope reaches zero exactly where the plateau begins. The integral of v is m(1 − 2a/3) = 1. Its integrated squared slope is 8m²/(3a) = 1024/81. The trapezoid in the book costs 128/9, and the unconstrained parabola costs 12.

For any other admissible profile v + d, the integral of d is zero. On the plateau d ≤ 0, so the integral of d over the two arcs is nonnegative. The endpoint differences vanish and v′ joins continuously. Integration by parts gives ∫v′d′ = (2m/a²)∫arcs d ≥ 0. Expanding the difference in costs gives 2∫v′d′ + ∫(d′)² ≥ 0. Equality requires d to be constant and hence zero by the endpoint condition. This establishes the unique minimum under the stated ceiling and regularity assumptions.

## Reading coverage

Six Codex reading agents took consecutive sections in manuscript order within each assigned section. Their spans were 1–8,515, 8,516–14,812, 14,813–20,415, 20,416–26,112, 26,113–30,169 and 30,170–34,677. I read the remaining 34,678–35,648, including Appendices J–M and the colophon, returned directly to passages from across the book and reviewed the chapter accounts together. I also followed the opening and closing arguments across the chapter sequence. This gives a full distributed reading. My own sequential history-course reading and its full Lean comparison remain separately tracked. The review used the conceptual index in I.8 and the complete textual figure atlas in L. Selected drawings were inspected in the PDF.

The Lean companion follows Master 18. Selected source comparisons included restriction of relative complement, the three-bit parity example, exact coarse dynamics and the triangle lower bound. In `result_3_6_1` the set equalities hold under restriction to any subset, including the empty one. The nonempty hypothesis enters the subsequent claim about a set being its own complement. These checks concerned the named declarations. This reading did not rebuild the companion. [Part1.lean](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/lean/AMTO/Part1.lean#L27-L48) · [Parity](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/lean/AMTO/Ch15_17.lean#L29-L52) · [Coarse dynamics](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/lean/AMTO/Ch20.lean) · [Triangle](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/lean/AMTO/Ch35_38.lean)

The front matter (lines 1–283) gives a route through twelve parts. Part introductions are included in the reading spans above. Chapter references below open the source at the first line. The colophon (lines 35,640–35,648) identifies Jason's decisions, DeepSeek's earlier drafts, ChatGPT's work on the text and figures, and Claude's review.

## Part I — The Field of Opposition

**1. The Question of Opposites**

Cards admit both- and neither-cases. Fixed opposite charges have zero total charge and a nonzero midpoint field. Section 1.6 shows t(c/t)=c for any positive c and gives paths to zero and infinity. [Lines 284–642](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L284-L642)

**2. Difference, Contrast, and Opposition**

The pending/approved/declined scheme shows why “not approved” informs one decision while losing detail another needs. One can arbitrarily exchange room labels 12 and 14. The extra algebra contributes no fact to routing. [Lines 643–1,003](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L643-L1003)

**3. The Respect in Which Things Are Opposed**

Changing x to u=x−5 transports reflection x↦−x to u↦−u−10. Retaining the printed minus-sign rule would select a different physical center. Changing respect, scope, and information are distinct operations. [Lines 1,004–1,404](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L1004-L1404)

**4. Contradiction, Contrariety, and Polarity**

The threshold choices at zero can change exclusivity and coverage independently of the underlying physical reflection. The equilibrium, conflict or goal-directed contribution of poles asks for further conditions. [Lines 1,405–1,789](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L1405-L1789)

**5. Directions, Roles, and Opposed Effects**

The bounded register with credits returns to its starting displayed coordinate after (2,2)→(3,1)→(2,0), but loses future actions. Taking a converse preserves one transfer. It supplies no second transfer. [Lines 1,790–2,196](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L1790-L2196)

**6. Intermediates, Extremes, and Boundaries**

A rounded display can group 1.8 and 2.2 across a decision threshold. Graded membership at a known value, probability of an event, and expected graded membership answer different questions. [Lines 2,197–2,626](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L2197-L2626)

**7. Opposition, Conflict, and Complementarity**

Within Bach’s Contrapunctus I, opposite two-semitone moves cross a bar line while the two lines retain their own pitches. At budget 4 the feasible target (2,1) needs permission to lower a from 3. Increasing b alone cannot work. [Lines 2,627–3,080](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L2627-L3080)

**8. An Atlas and Its Uses**

The atlas remains open. Classifying open versus closed at intermediate door position depends on the chosen predicate. x↦−2x repeats sign after two steps but multiplies magnitude by four. [Lines 3,081–3,516](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L3081-L3516)

**9. From a Question to a First Relational Map**

On the stipulated two-person carrier “Mira speaks” and “Sol listens” suffice for coverage alone. Exclusion requires the missing negative facts. Aggregating histories or retaining person–cue pairs yields different memberships. [Lines 3,517–3,974](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L3517-L3974)

## Part II — A Language for Relations

**10. Carriers, Sorts, and Contexts**

Classical complement relative to a nonempty X cannot equal itself. Eligibility E separates E minus H from unrestricted absence in X. A wrong sort, a false evaluated proposition, and a domain exclusion need distinct diagnostics. [Lines 3,994–4,488](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L3994-L4488)

**11. Properties, Predicates, and Relations**

Coincidence of red membership and identity-based selection can end on adding a red case. The same projections can hide swapped person–message assignments. Typed converses preserve a single relational fact. [Lines 4,489–5,027](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L4489-L5027)

**12. The Four Regions of a Predicate Pair**

The four labelled truth-pair regions can include empty sets. Only inhabited regions are blocks if partitions exclude empty blocks. A partial record need not introduce a fifth membership value. Fifteen possible inhabited-region profiles remain. [Lines 5,028–5,649](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L5028-L5649)

**13. Exclusion, Coverage, and Their Witnesses**

Exclusion and coverage are separately evidentiary. Restriction preserves established universal flags. Membership-preserving expansion retains witnesses against those flags. Silence by itself does not establish that Rao also failed to listen. [Lines 5,650–6,255](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L5650-L6255)

**14. Classifying Classical Predicate Pairs**

The 15 occupied profiles split 3+4+4+4 among the four coarse classes. Pairs in the same class can behave differently when just one predicate is complemented. Reweighting the same four cases changes probabilistic independence. [Lines 6,256–6,644](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L6256-L6644)

**15. Relations with Several Arguments**

Even-parity 000,011,101,110 gives full binary projections. Distinct witnesses pass all pair tests for 001. Shared tuple identity restores the lost relation. Projection also merges two realisations of the same message transfer. [Lines 6,645–7,021](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L6645-L7021)

**16. Quantifiers, Conditions, and Scope**

Quantifier order selects whether one message works for both people. At R=4 the target exists, but no increase-b-only repair is available while holding a=3. A decrease of a can restore the ratio at its endpoint. [Lines 7,022–7,355](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L7022-L7355)

**17. Assertions, Actions, and Effects**

Opening, unlocking and waiting are distinguished by their starts, availability, and observables. At n=4 under background +2 the control −1 ends at 5, giving total change +1 and controlled contribution −1 against waiting. [Lines 7,356–7,650](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L7356-L7650)

**18. Domains, Units, and Reference Frames**

Expressing one-metre-centered physical inversion in centimetres gives z↦10000/z and fixed coordinate 100. A literal 1/z would replace the map. The two-charge example retains nonzero midpoint electric field even where potential vanishes. [Lines 7,651–8,025](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L7651-L8025)

**19. Unknown, Inapplicable, and Ill-Formed**

Unknown membership belongs to an observer’s record, false to an applicable assertion, ill-formed to its syntax or sorts, and undefined to a partial operation. Cases a:10,c:01 admit 16 completions covering all four coarse classes. [Lines 8,026–8,258](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L8026-L8258)

**20. Definitions, Models, and Claim Status**

G08: exact deterministic updates exist uniquely on a surjective coarse image precisely when coarse successors agree within every fiber. Two locally witnessed edges can fail to lift into one trajectory. Balancing exponents fixes the finite-power limit while amplitudes select its value. Ordinary ring laws force 0Ω=0. An ethical commitment carries its own reasons. [Lines 8,259–8,515](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L8259-L8515)

## Part III — Transformation and Invariance

**21. Reversal, Converse, and Inverse**

A reversed direction, a converse description of the same event and an inverse that restores a state obey different tests. If each step increases a counter, a return in one coordinate leaves the count changed. [Lines 8,525–8,775](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L8525-L8775)

**22. Composition, Identity, and Partial Operations**

Restoration by partial shifts on {0,1,2} gives distinct restricted identities. The domain belongs to the map. A commuting sign diagram may conceal magnitude. [Lines 8,776–9,055](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L8776-L9055)

**23. Involutions and Self-Pairing**

An involution partitions a carrier into singleton and paired orbits. Bit complement fixes no six-bit word. Reversal fixes eight. An operation's self-inverseness is another level of comparison. [Lines 9,056–9,293](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L9056-L9293)

**24. Symmetry and Fixed Points**

Rotational symmetry, an equilibrium, an invariant circle and stability must be tested separately. The stable radius coexists with continuing angular motion and retained phase offsets. [Lines 9,294–9,542](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L9294-L9542)

**25. Permutations, Rotations, and Group Actions**

The faithful six-position rotation action has shorter orbits at symmetric words. Periods 1,2,3,6 occur for 2,2,6,54 words respectively. Averaging fixed incidences yields 14 orbits. [Lines 9,543–9,809](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L9543-L9809)

**26. Hexagrams under Transformation**

Rotation and the commuting complement/reversal/block-swap group both give 14 orbits. The two constant words separate the partitions. Rotations, reversal and complement together give eight. [Lines 9,810–10,102](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L9810-L10102)

**27. Reciprocal Relations and Logarithmic Coordinates**

The reciprocal fixed point for K/x is √K. Positive 2 and 8 have midpoint 4 in log distance and 5 in additive distance. Swapping endpoints extends an involution without defining their product. [Lines 10,103–10,361](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L10103-L10361)

**28. Linear Transformations, Orthogonality, and Inversion**

The same sum-and-difference matrix squares to 2I over the reals but merges outputs over F₂. A projection can remove the component its corresponding reflection reverses. [Lines 10,362–10,652](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L10362-L10652)

**29. Preservation, Reflection, and Isomorphism**

A one-way relation implication need not reflect membership. Constancy on fibers characterizes recoverable answers. Individually witnessed coarse edges can have incompatible fine witnesses. [Lines 10,653–10,854](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L10653-L10854)

**30. Invariants and Their Limits**

A conserved product under (cx,z/c) can remain fixed during unbounded growth of one coordinate. Return of a sign or an invariant alone does not bound distance. [Lines 10,855–11,022](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L10855-L11022)

## Part IV — Configurations, Networks, and Wholes

**31. From Pairs to Configurations**

The static opposite-charge dipole has zero total charge and zero potential at its midpoint with infinity as reference, while the fields there reinforce. Matched send/receive events require more than simultaneous roles. [Lines 11,031–11,149](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L11031-L11149)

**32. Typed Networks and Multiple Relations**

Six edge records collapse to five typed triples and then four ordered pairs. Edge type and event identity change the answers these summaries support. Paths imply direct edges only given an applicable composition rule. [Lines 11,150–11,306](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L11150-L11306)

**33. Influence, Dependence, and Feedback Links**

A common-cause model and a chain can match all observations but diverge under intervention. The discrete signed loop has F²=−λI, so its sign diagram alone cannot settle the growth regime. [Lines 11,307–11,511](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L11307-L11511)

**34. Joint Constraints and Higher-Arity Relations**

Even, odd and unrestricted three-bit relations have identical pairwise projections. Retaining a common tuple witness recovers the necessary association. The loss is particular to this projection. [Lines 11,512–11,733](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L11512-L11733)

**35. Local Compatibility and Global Frustration**

Three requested antiphases cannot jointly close around the triangle. Equal-weight cos penalties give minimum 3/2 at equal spacing, although no requested pair is exactly antiphase. A weight at or below 1/2 changes the minimizer to satisfy both full-weight edges. [Lines 11,734–11,980](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L11734-L11980)

**36. Parts, Wholes, and Participation**

A parallel module's capacity seven becomes whole throughput three behind the outlet. Series wiring yields two from the same inventory. Output three allows a named branch to be active or idle. [Lines 11,981–12,198](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L11981-L12198)

**37. Resources, Boundaries, and Coupling**

Counterweight targets exist at R≥2. The proposed initial (3,1) is admissible at R≥4. Holding a=3 during repair needs R≥9/2. At R=4 reducing a is a possible control, though adding b alone fails. [Lines 12,199–12,399](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L12199-L12399)

**38. Scales, Hierarchies, and Emergence**

Resolution orders reports by factorization. More labels can leave incomparable distinctions. Prefix-compatible fine states {a}→{b}→∅ disprove the coarse path 0→1→2 without challenging an exact quotient's lifting result. [Lines 12,400–12,616](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L12400-L12616)

**39. Changing Relations and Structural Possibility**

Adding an edge can enable a route without adding states. Adding another can create a cycle without helping reach the target. Raising the budget, revising the target and adding a control change different objects. [Lines 12,617–12,777](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L12617-L12777)

## Part V — Representation, Information, and Memory

**40. Patterns as Representational Systems**

The activity code uses four independent and two derived fields. Full complement can leave its 16-word image. Inverting the four activities and swapping exclusion and coverage is a valid semantic transformation. [Lines 12,789–12,970](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L12789-L12970)

**41. Encoding, Decoding, and Interpretation**

Weight-three 111000 and 000111 can differ at all positions. Choosing a canonical representative is not recovery. First-five-bit context with authentic weight restores the complete word. [Lines 12,971–13,169](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L12971-L13169)

**42. Observables and the Choice of Description**

Position, radius, phase and sampled full state can describe the same moving orbit very differently. Sampling once per revolution hides motion even from an exact full-state readout. [Lines 13,170–13,363](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L13170-L13363)

**43. Information, Uncertainty, and Dependence**

Under uniform even parity, pairwise mutual information is zero but a pair determines the third bit. Conditional entropy can increase after an individual report despite decreasing on average. Zero entropy can ignore admitted zero-probability cases. [Lines 13,364–13,586](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L13364-L13586)

**44. Aggregation, Fibers, and Lost Differences**

Existential and universal coarse reports give different bounds on a target. Under sign, a small magnitude is possible at every label but guaranteed only at zero. Complement exchanges these readings. [Lines 13,587–13,782](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L13587-L13782)

**45. Exact Coarse Dynamics**

Under total updates, surjectivity and commutation, every compatible fine starting point lifts the entire coarse orbit. Coarse signs can be periodic even for a fine orbit whose magnitude never returns. [Lines 13,783–14,013](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L13783-L14013)

**46. History, Memory, and Sufficient State**

The compatible-state set compresses a report history for future-possibility prediction. Two histories ending in {b} still differ about their first report. Remembering every sign cannot recover initial magnitude. [Lines 14,014–14,215](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L14014-L14215)

**47. Messages, Fields, and Physical Readout**

Opposite phases share an intensity reading. Quadratures against an aligned reference distinguish the pair. Coherent optical interference illustrates phase sensitivity without demonstrating biological storage. The actual physical readout is indispensable. [Lines 14,216–14,432](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L14216-L14432)

**48. Representational Capacity and Its Limits**

A six-line word can classify infinitely many subjects while supporting at most 64 different guaranteed answers per fixed dictionary. A single sufficiently rare word can have 12 bits surprisal even as mean entropy stays below six. [Lines 14,433–14,598](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L14433-L14598)

**49. Preserving What Matters for a Task**

The task selects a partition. A suitable action is any one in the intersection of acceptable sets throughout a report fiber. Bell preparation and mixture have equal local states. Paired X outcomes have different statistics, though one positive outcome fits both. [Lines 14,599–14,812](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L14599-L14812)

## Part VI — Change and Dynamic Balance

**50. States, Trajectories, and Interventions**

State depends on the future questions to be answered. One realized trajectory can hide the distinction between a feedback policy and a schedule. Euler with step times coefficient 3 produces multiplier −2 rather than the exact decaying sample exp(−3). [Lines 14,823–15,013](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L14823-L15013)

**51. Accumulation, Delay, and Feedback**

For e ↦ (1−k)e the sign of feedback does not ensure error reduction. One-step delay changes the all-histories attraction interval from 0<k<2 to 0<k<1. For k=1 the ordered pair returns after six steps, while an accumulated record can grow by four. [Lines 15,014–15,223](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L15014-L15223)

**52. Equilibrium, Stability, and Attraction**

Trajectory attraction and Lyapunov stability have separate quantifiers. A discontinuous map sends arbitrarily small 1/m to 1, then to 0. Arrival in finite time does not give stability. Radius recovery and phase recovery differ. [Lines 15,224–15,426](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L15224-L15426)

**53. Oscillation and Limit Cycles**

Orbital attraction discards the time origin. With an amplitude-dependent rotation rate, a radial perturbation leaves a permanent phase displacement (c/g)log(r0/r*) while the radius recovers. The return map is particularly simple in reciprocal squared radius. [Lines 15,427–15,666](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L15427-L15666)

**54. Coupled Rhythms and Phase Locking**

In the two-phase model the lock threshold is |δ|=2K. At that boundary starts on the departing side can wind almost one turn before converging, so attraction on the circle does not imply stability. Coupling asymmetry changes the common locked rate. [Lines 15,667–15,907](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L15667-L15907)

**55. Collective Order and Competing Couplings**

First-harmonic cancellation can conceal precise order. A bipartite graph admits exact edge antiphase, a triangle does not. For equal edge penalties, Q=(3+|S|²)/2 makes the 120-degree spacing the optimum although every edge misses its target. Giving an edge weight four makes that shape worse than (0,π,0). A static optimum alone selects no dynamics. [Lines 15,908–16,137](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L15908-L16137)

**56. Support, Momentum, and Balance**

The bounded support pressure criterion is |x+v/ω|≤b. Setting p to the initial capture coordinate suffices. A weighted integral of bounded future pressure proves necessity. Being outside with inward velocity can be recoverable, inside with outward velocity unrecoverable. Equality allows stopping at the edge without allowing recovery to the center. [Lines 16,138–16,374](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L16138-L16374)

**57. Reachability, Viability, and Recovery**

Viability, terminal reach, and safe-path reach ask different questions. For the bounded double integrator, thrust before and after a switching time yields the exact conditional bounds on terminal position for a fixed terminal velocity. At zero final velocity the distance ceiling is T²/4 rather than T²/2. [Lines 16,375–16,578](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L16375-L16578)

**58. Disturbance, Uncertainty, and Reserve**

Bounded disturbance reduces the exact-state robust interval to ±(b−D/ω). A candidate interval can lie within it while a feedback rule using a slightly wrong estimate commands too little at the true boundary. State robustness and implementable partial-observation guarantees differ. [Lines 16,579–16,801](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L16579-L16801)

**59. Observation, Timing, and Control**

Uncertainty grows during a prescribed hold. Initial width, disturbances and elapsed time enter its exact worst-case width. Two clearances give distinct permissible delays. In EX09 the robust-state deadline is about 0.114 s vs 0.251 s for the nominal bound. [Lines 16,802–17,017](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L16802-L17017)

**60. Control Limits and the Cost of Response**

Any finite quadratic penalty can allow an optimizer beyond a hard boundary. A pressure-rate constraint adds a state. Minimum squared effort for distance L in time T is L²/T and has no finite free-time minimizer when L is nonzero. [Lines 17,018–17,218](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L17018-L17218)

**61. Maintaining Freedom to Respond**

A reachable goal by an absolute deadline admits prefixing, so the option set can only shrink along a realized admissible history. Immediate actions may nevertheless appear. Spending the last move waiting returns to the same state label but closes the two goals. The model does not specify whose goals should count. [Lines 17,219–17,368](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L17219-L17368)

## Part VII — Logic and Computation

**62. Binary Arithmetic: Quantity, Position, and Carry**

An individual bit can be a digit, predicate or sign bit. Local carry identities telescope. Retaining final carry recovers the unsigned total, while the signed overflow condition differs. Keeping parity alone loses the information needed for the sum. [Lines 17,377–17,581](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L17377-L17581)

**63. Boolean Logic: Negation and Composition**

Characteristic functions connect fixed-carrier complement, intersection, union, symmetric difference with componentwise NOT, AND, OR, XOR. Both/neither for two predicates creates no third Boolean value. A selector preserves its intended function while mapping eight input triples to two values. [Lines 17,582–17,787](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L17582-L17787)

**64. Fuzzy Sets and Graded Membership**

The same middle tone can have grade one in the middle predicate and one half in a distinct lightness predicate. All positive cuts recover a grade. A single cut loses it. Inclusive cuts preserve min/max and can overlap or leave a gap when applied to fuzzy complements. [Lines 17,788–17,994](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L17788-L17994)

**65. Fuzzy Relations and Graded Opposition**

The fixed grade 1/2 rules out preserving standard negation under every binary reduction. Three levels resolve that obstruction for min/max, but fail for product. For H(a,b)=1−|a−b| the triangle inequality proves Łukasiewicz-transitivity, which fails for min/product in a three-tone witness. [Lines 17,995–18,286](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L17995-L18286)

**66. Hilbert Spaces: Orthogonality and Superposition**

A negative representative describes the same pure ray. Relative phase, by contrast, can affect a later experiment: plus and minus agree on both computational probabilities but differ after a Hadamard. Matching current probabilities does not ensure an encoding supports later state updates. [Lines 18,287–18,555](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L18287-L18555)

**67. Quantum Logic and Measurement**

Orthocomplements, ordinary lattice complements, and set complements diverge. Span-join in the three-ray construction breaks distributivity. The inclusion-premised orthomodular identity still follows from orthogonal decomposition. Sequential yes/yes probabilities can change from one half to one quarter even though lattice meet remains bottom. [Lines 18,556–18,797](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L18556-L18797)

**68. Entanglement and the Structure of the Joint State**

Bell and 00/11 mixture have identical reduced states and Z correlations but different X correlations. With trusted tests, separable two-qubit states obey |<XX+ZZ>|≤1 by Cauchy–Schwarz and convexity. In singlet plus white noise the separability threshold v=1/3 differs from the chosen class of CHSH test threshold 1/√2. [Lines 18,798–19,141](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L18798-L19141)

**69. Classical Turing Machines and Logic Circuits**

The six-rule incrementer halts on every nonempty binary string in n+k+2 steps for k trailing ones. Direct adders and bounded unrolling preserve different records. Circuits for each fixed size need an effective family generator to supply an algorithm. [Lines 19,142–19,400](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L19142-L19400)

**70. Reversible and Quantum Computation**

Keeping the controls and an initialized output makes a many-to-one function implementable in a reversible permutation. Uncomputation can restore interference. A fixed halted configuration cannot also receive a distinct predecessor in a unitary evolution. In infinite dimension orthonormal columns do not imply onto. [Lines 19,401–19,672](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L19401-L19672)

**71. Interference and Quantum Algorithms**

One phase query and reflection find a unique mark out of four exactly, and another iteration returns to 1/4 success. Ignoring only the function register of a periodic state preserves within-class coherence: Fourier peaks remain, while a basis-address mixture gives a flat distribution. Some samples give only a divisor and need verification. [Lines 19,673–19,945](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L19673-L19945)

**72. Computability, Complexity, and Speedup**

The classical and quantum unique-mark lower bounds match their respective query upper bounds under declared access. No-mark comparison can be used in the proof despite not being promised. Exponentially many amplitudes and even maximal entanglement across a partition need not make a specified output sample expensive. [Lines 19,946–20,194](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L19946-L20194)

**73. Logical Structures and Their Translations**

A crisp basis context embeds exactly into the quantum lattice though many rays are outside the image. A grade u can deliberately be encoded as a qubit measurement probability. X implements u ↔ 1−u there, but does not map every ray to its orthocomplement. Existential elimination retains unions and can lose intersections when witnesses differ. [Lines 20,195–20,415](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L20195-L20415)

## Part VIII — Force, Flow, and Resonance

**74. Charge, Fields, and Configuration**

Equal opposite charges give zero midpoint potential but a nonzero field and nonzero mutual force. Fixed positions require external support. Different measuring questions give different senses of neutral. [Lines 20,424–20,632](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L20424-L20632)

**75. Attraction, Repulsion, and Superposition**

The electric field of the pair, its zeros and the force between its sources depend differently on charge signs, locations and readout. For equal like charges the midpoint null is not a general three-dimensional stable well for a positive probe. [Lines 20,633–20,825](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L20633-L20825)

**76. Newtonian Motion, Momentum, and Conservation**

A force couple gives zero spatial resultant and finite moment −2aF. Each force already has a moment about an origin. What the pair adds relative to the one-force repertoire is the conjunction of a pure torque with zero net force. Momentum cancellation can leave positive kinetic energy. [Lines 20,826–21,078](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L20826-L21078)

**77. Lagrangian Mechanics and Stationary Action**

The fixed-endpoint zero oscillator trajectory has positive, degenerate, or indefinite second variation as duration crosses half the natural period. A stationary path can turn from a strict minimum into a saddle while its ordinary dynamical stability does not change. [Lines 21,079–21,339](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L21079-L21339)

**78. Hydrogen: Quantum Binding and Internal Structure**

Localization ~1/a² and Coulomb attraction ~−1/a fix a finite Bohr length. The square-completion argument supplies a lower bound beyond the trial family. Local spin data and opposite z outcomes can hide different transverse correlations and hyperfine energies. [Lines 21,340–21,592](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L21340-L21592)

**79. Water: The Equations of Flow**

Steadiness is not zero material acceleration in the stagnation example. The pressure-driven no-slip channel supplies units, boundary conditions, drive and profile for the optimization and dissipation study next. [Lines 21,593–21,816](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L21593-L21816)

**80. Viscosity, Boundaries, and Dissipation**

Fixed positive throughput and no-slip determine a unique least-dissipative planar channel profile. Dropping fixed throughput gives the trivial optimum. Centerline speed peaks while shear and dissipation vanish. At fixed pressure gradient vs fixed throughput the effect of increasing gap reverses. [Lines 21,817–22,109](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L21817-L22109)

**81. Vortices: Circulation, Transport, and Persistence**

A freely diffusing Lamb–Oseen and a strain-maintained Burgers vortex can have the same instantaneous Gaussian axial vorticity. Their width evolutions separate formation from appearance. Vortex circulation, local curl and shear need distinct observations. [Lines 22,110–22,371](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L22110-L22371)

**82. Vibration, Waves, and Spatial Modes**

A zero crossing of a standing wave can have maximal kinetic energy. A node must persist through time. A spatially uniform symmetric drive gives no forcing overlap with even modes of a fixed-end string under the specified geometry. [Lines 22,372–22,616](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L22372-L22616)

**83. Resonance: Coupling, Driving, and Loss**

Matching natural and forcing frequencies alone omits overlap, damping, and the pickup. A free oscillator can ring without a nonzero-frequency peak in its displacement-response curve. Displacement and power maxima can lie at different drive frequencies. [Lines 22,617–22,867](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L22617-L22867)

**84. Critical Scaling: Rates and Amplitudes**

Vanishing m and diverging ξ on the mean-field ordered branch give mξ=√(c₀/(2u₀)). Exponent cancellation leaves a coefficient. Formal paths (ε,C/ε) realize any positive constant C. Distinguish ordinary arithmetic, a path through finite quantities and a deliberately typed alternative rule. [Lines 22,868–23,137](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L22868-L23137)

**85. Ratios, Normalization, and Physical Meaning**

Mean-field ratios √2 for correlation lengths and 2 for susceptibilities retain the matched-distance convention. Identity, predicted dimensionless ratio, and independently verified universality are different grounds for an observed one. The BKT 2/π is a claim about a particular renormalized stiffness. [Lines 23,138–23,398](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L23138-L23398)

## Part IX — The Arts of Change

**86. Tai Chi on Its Own Terms**

Read Wang-attributed prose within Li Yiyu’s 1881 manual, alongside different Wu and Li passages. Yielding and sticking can describe concurrent aspects. Empty/full terminology within a named school is not a universally calibrated load measure. [Lines 23,407–23,556](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L23407-L23556)

**87. Stances, Footwork, and the Moving Center**

Two poses at the same center-of-mass position can have different possibilities of recovery because of velocity, while an inward-moving center outside the static support interval can be captured in the ideal model. Ground reaction share is a force ratio, not bodily mass distribution. [Lines 23,557–23,751](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L23557-L23751)

**88. Yielding, Issuing, and the Grammar of Movement**

The two-actuator torque example (12,7) and (7,2) gives identical net torque and joint work rate, leaving internal effort underdetermined. The practical idea of changing what must change while preserving function needs an identified action and actual continuation. [Lines 23,752–23,931](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L23752-L23931)

**89. Tai Chi and the Middle Way**

Adapting, Grounding, Observing, Spiraling and Emptying can coexist. Constraint sets for physics, purposes and commitments can have an empty intersection. Effective coordination supplies no automatic ethical judgment. Colleague’s objection to a missed deadline tests a conversational pivot without assuming shared agreement. [Lines 23,932–24,099](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L23932-L24099)

**90. Bach: Distinct Voices in a Common Whole**

In Contrapunctus I m. 5.4 to 6.1 the soprano descends D5→C5 and alto ascends G4→A4. Their changes sum to zero. Intervals narrow 7→3. A multiset of two sounding pitches at two instants can belong to stationary parts or to parts that trade pitches. [Lines 24,100–24,274](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L24100-L24274)

**91. The Art of Fugue: Subject, Inversion, and Development**

The I and IV subject heads have an exact reflection in diatonic letter positions but the would-be affine chromatic reflection gives F♯ where the score has F natural. The tonic/dominant tonal answer also adjusts the exact fifth rather than reproducing its second note. [Lines 24,275–24,459](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L24275-L24459)

**92. Dissonance, Resolution, and Harmony Through Time**

The original A3–B3–C4 under C5 creates a passing ninth and then a major sixth when the soprano enters on A4. Repeating A3 instead of B3 reduces the duration-based dissonance index from 1/8 of the measure to zero but removes the stepwise passing line. Temporary tension can serve a whole. [Lines 24,460–24,647](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L24460-L24647)

**93. Synthesis: Modulation, Filtering, and Feedback**

Multiplication and filtering in opposite orders produce the same two sideband frequencies yet unequal gains: (0.400,0.312) vs (0.354,0.354) V. The sign of pure delay feedback does not ensure stability; |g|<1 is necessary and sufficient for the stated zero-state BIBO question. [Lines 24,648–24,893](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L24648-L24893)

**94. The I Ching as a Language of Configurations**

64 legal six-bit words support 12 states compatible with a constructed review protocol. Four transforms coincide on received figures 63 and 64, but one input cannot identify the operation. Legge’s fire, water, crossing and temporal qualification are supplied by the text, rather than the counts. [Lines 24,894–25,084](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L24894-L25084)

**95. Hexagram Change and Plural Interpretation**

Changing line forms, shifting a cue window, and interpreting a fixed word through a different question are different acts. Two activity registers 100010 and 010100 agree on both participant and cue totals. They still disagree about who spoke when. Not speaking is not equivalent to listening. [Lines 25,085–25,287](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L25085-L25287)

**96. Mutual Arising in the Tao Te Ching**

Laozi chapter 11 in Legge turns the material boundary and available interior of a vessel into a question about purpose. Filling a vessel retains its external silhouette but removes its capacity. The ontological sense of being/non-being in source ch. 40 remains wider than that functional example. [Lines 25,288–25,448](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L25288-L25448)

**97. Hegel: Opposition and Dialectical Development**

The Wallace Encyclopaedia Logic §§119–121 challenges isolated determination. Reciprocal dependence D(p,n),D(n,p) is classically consistent unless strong independence is added. One obligation can appear as opposite signed entries for two roles. Summing them erases magnitude without settling the debt. [Lines 25,449–25,655](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L25449-L25655)

**98. The Kybalion: Polarity, Rhythm, and Transformation**

The Kybalion’s same-kind transformations and mentalist metaphysics pose separate questions of kind, transition, and agency. High care plus high hostility and low care plus low hostility both yield signed difference 0 in the constructed two-axis example. The total distinguishes them. A damped sinusoid separates recurrence from equal compensation. [Lines 25,656–25,893](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L25656-L25893)

**99. Music of the Spheres: Symbol, Experience, and Practice**

Khan’s silent, motionless source, pause, rest in one part, cancellation in a channel, and a participant’s report are distinguished. Asking a speaker to confirm a listener’s interpretation gives them authority to correct their meaning without requiring agreement with the claim. A coordinated group can still impose an unacknowledged cost. [Lines 25,894–26,112](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L25894-L26112)

## Part X — Choice, Value, and Ethical Life

**100. Purpose, Criteria, and Fitting Response**

At R=4, (3,1) is outside the ratio target. Retaining a=3 and increasing b requires a+b≥4.5. Reducing a to 2 succeeds if allowed. Fits can exist without a permitted path. [Lines 26,121–26,340](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L26121-L26340)

**101. Choice, Agency, and Available Alternatives**

Represented, available, executable, maintainable routes are distinct. Exact feedback and a held action after a delayed report support different guarantees. Exceeding a particular sufficient certificate does not prove general impossibility. [Lines 26,341–26,552](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L26341-L26552)

**102. The Part and the Good of the Whole**

Q=c1c2 establishes dependence but supplies no obligation to participate. The ranking of CC over DD can reverse for an omitted third party. Δ=1/2 is indifference for the specified punishment. [Lines 26,553–26,741](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L26553-L26741)

**103. Seeing, Accepting, and Changing**

Mara and Lev's handover tests seeing, accepting and responding. A missing file at 11 a.m. cannot adjudicate motive. The 11:10 report changes a schedule forecast. A defensive reply after an accusation is produced partly by the intervention itself. [Lines 26,742–26,900](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L26742-L26900)

**104. Needs, Positions, and Counterweights**

Follett's window allows different means for warmth and ventilation. A refusal can itself be central, while ratio margin and unused budget can prefer different adjustments. [Lines 26,901–27,095](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L26901-L27095)

**105. Care, Boundaries, and Consent**

Helping within the agreed two-page, 30-minute critique gives neither permission to share the notes nor entitlement to additional time. Possession and retrospective withdrawal differ from agreed permission. [Lines 27,096–27,261](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L27096-L27261)

**106. Authority, Power, and Responsibility**

Unilateral restriction of player 1 hands player 2 the (C,D) option. Bilateral restriction can ensure (3,3) but expected benefits cannot themselves justify the coordinator's authority. [Lines 27,262–27,430](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L27262-L27430)

**107. Time Horizons, Consequences, and Tradeoffs**

Competing paths reach a ratio target at 0.5 and 1 with different reserves. Arrival by a deadline, holding through the interval, and meeting an exact endpoint are separate tasks. [Lines 27,431–27,622](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L27431-L27622)

**108. Conflict, Dissent, and Residual Loss**

At R=1.5 two unit minima cannot both be met. If relaxed, total shortfall≥0.5 leaves its allocation open. §108.7 asks whether a framework that treats criticism as confirmation can still hear a critic. [Lines 27,623–27,808](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L27623-L27808)

**109. Trust, Cooperation, and Repair**

Future punishment can maintain cooperation but gives no way back after publicly observed D under the specified rule. Correcting a condition cannot erase the record of harm. [Lines 27,809–28,004](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L27809-L28004)

**110. Harmony with Self, Others, and Life**

Seeing, accepting and loving oneself, others and life form a three-by-three orientation. No completed box or arithmetic demonstration establishes a moral achievement. [Lines 28,005–28,196](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L28005-L28196)

## Part XI — Composition and Generation

**111. From Interaction to a Whole**

Contrasting constants, sums and pairs on bits exposes joint dependence versus recovery. On a complementary subdomain the sum is constantly 1 and still answers whether exactly one bit is set. [Lines 28,205–28,338](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L28205-L28338)

**112. Operations, Domains, and Boundary Cases**

Partial addition on {-1,0,1} versus clipped addition exposes distinct failures for inputs 1,1,-1. Extending reciprocal by 0↦0 keeps involution but cannot repair the ordinary multiplicative inverse equation at zero. [Lines 28,339–28,544](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L28339-L28544)

**113. Limiting Processes and Finite Products**

If a~At^α and b~Bt^−β, the finite nonzero limit of a^r b requires r=β/α and keeps A^rB. Along η=kt, t/(t+η)=1/(1+k), so a shared endpoint does not determine a limit. [Lines 28,545–28,776](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L28545-L28776)

**114. Reciprocal Families and Normalized Values**

For K=16 and start 8, pure reciprocal exchange alternates 8 and 2. Under the weighted geometric update logarithmic displacement contracts by 1−2λ. At λ=1/4 it halves. Plate 85 plots both from exactly the same starting point with logarithmic displacement on both vertical axes. [Lines 28,777–29,003](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L28777-L29003)

**115. Typed Interactions and Constructed Wholes**

Use u=min(s,r), ℓ=s−u, w=r−u. Then min(ℓ,w)=0 is the exact image constraint, and s=u+ℓ and r=u+w recover input quantities. Two processing orders can exhaust equal stock and still serve named claimants differently. [Lines 29,004–29,203](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L29004-L29203)

**116. Joint Dependence and Retained Contribution**

A two-bit XOR depends on either input, while its output is statistically independent of either alone under the uniform law. Changing the numeric readout, e.g. squaring sum, can change the additive interaction contrast. Order can change an attribution of individual contribution. [Lines 29,204–29,407](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L29204-L29407)

**117. Novelty, Capability, and Formation**

Joining an assembly and operating it require different resource flags and actions. A 'ready' report which conflates the joined and operated states cannot verify operation. Learning which bit is present can improve a policy with unchanged available actions. [Lines 29,408–29,609](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L29408-L29609)

**118. Invariance, Universality, and Stability**

An invariant product permits unbounded individual coordinates. An attracting circle can recover radius without restoring phase. Each a∈(0,1) yields decay but no uniform finite settling time over all such gains. The disturbance sum requires a strict uniform margin. [Lines 29,610–29,824](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L29610-L29824)

**119. Controls, Counterexamples, and Alternative Models**

The counterexample a=t, b=C/t changes only the amplitude targeted by a universality claim. Leaves intra-family constancy intact. Sign records from a=1/2 and 2 coincide for all time while magnitudes diverge. Disjoint first-step magnitude intervals discriminate under a supported error bound. [Lines 29,825–30,019](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L29825-L30019)

**120. Open Questions in Composition and Generation**

The minimal sufficient finite report labels equivalence classes of equal task answers. Total of two bits needs three values. Total plus first bit needs four. This counts distinguishable answers, while the cost of measuring or implementing them remains an independent design question. [Lines 30,020–30,169](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L30020-L30169)

## Part XII — A Living Method of Inquiry

**121. From Vocabulary to a Method of Inquiry**

Asks what to inspect in an inquiry. Identical speaking/listening assignments allow both a transfer and its absence, so no decoder can recover receipt from activity memberships alone. [Lines 30,179–30,338](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L30179-L30338)

**122. Choosing the Question and Reading the Subject**

Counts speaking cues, sole-speaker cues, speaking time, and fair opportunity as different questions. Mira has three speaking cues, Sol one. Stipulating every negative assignment is richer than an incomplete record. [Lines 30,339–30,490](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L30339-L30490)

**123. Constructing and Testing the Relational Map**

A person-by-cue matrix preserves arrangement. Equal marginal speaking counts can support different sole-speaker answers. Even every two-coordinate projection of even parity omits the joint prohibition of 001. [Lines 30,491–30,657](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L30491-L30657)

**124. Following Change and Comparing Responses**

Budget, action, policy, and continued preservation enter separately. At (3,1), budget 4, reducing a to 2 works. The equal-cost linear criterion instead selects reduction and addition of 1/3 each. A stated observation gap can support a deadline under its own hold and handover. [Lines 30,658–30,856](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L30658-L30856)

**125. A Worked Physical Analysis**

For positive charge at +a and negative charge at −a the midpoint potential is zero, while both field vectors there point to −x, giving −2kq/a². Force on each particle still requires its own support. [Lines 30,857–31,045](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L30857-L31045)

**126. A Worked Semantic Analysis**

Four cues on one two-person carrier realize every exclusion/coverage combination. Two positive reports can settle coverage while leaving exclusion open. Converse of one completed transfer retains its message and event, not a reply. [Lines 31,046–31,229](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L31046-L31229)

**127. Transferring Patterns Between Domains**

An affine change of scale maps every admissible fixed-flux profile bijectively to an actuator input and multiplies cost by a positive factor. A new cap at 4/3 excludes the 3/2 peak. The 128/9 trapezoid gives a distinct feasible witness. [Lines 31,230–31,415](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L31230-L31415)

**128. Alternative Models and the Limits of the Lens**

Compares candidate models by prediction and allowed failures. The exact binary flip cannot represent a length-three cycle step for step because the third update must return and flip the original label simultaneously. [Lines 31,416–31,582](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L31416-L31582)

**129. Teaching, Learning, and Judgment**

Recognition, production, testing, revision, and judgment can be assessed separately. Unfamiliar examples and delayed tests examine whether learning travels, and recording the hint distinguishes an unaided choice from a successful prompted answer. [Lines 31,583–31,756](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L31583-L31756)

**130. Creative, Critical, and Constructive Collaboration**

Proposer, critic, and repairer are functions participants can trade. The product of two involutions is invertible, but squares to identity precisely when they commute. A shared premise or hint can make agreement poor evidence of independent confirmation. [Lines 31,757–31,926](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L31757-L31926)

**131. Correction, Retention, and the Next Version**

An actual correction has a witness, a target artifact, and consequences in later use. Four-unit repair from (3,1) to (2,1) disproves the need to change both coordinates, while the cost-minimizing question remains separate. [Lines 31,927–32,063](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L31927-L32063)

**132. An Open Atlas and the Next Inquiry**

A four-state map without fixed states and another with two fixed states satisfy the same involution law. Ends with bounded completion and genuinely open projects. Includes Part XII ending and the appendix introduction. [Lines 32,064–32,207](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L32064-L32207)

## Reference appendices

**Appendix A. The Compact Atlas of Opposites**

Compact atlas separates the classical four flag cases, the possible meaning of a counterpart and what would make a local complementary contribution. Fixed context and competing uses matter. [Lines 32,208–32,407](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L32208-L32407)

**Appendix B. Notation, Types, and Formal Conventions**

Types, operations, partial-domain agreement, inverse versus inverse image, units, and evidence-status notation. The quantum zero-state label |0⟩ does not denote the zero vector. [Lines 32,408–32,650](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L32408-L32650)

**Appendix C. Mathematical Prerequisites and Refresher**

Prerequisites include quantifier order, independence of parity marginals without joint independence, derivative cost minimized by the unit-interval line, material rather than time-partial acceleration, and Bell versus mixed states. [Lines 32,651–32,970](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L32651-L32970)

**Appendix D. Transformations, Symmetries, and Fixed Points**

An inversion on bijections can fix an involution that itself fixes no states. Partial inverse claims, relative reciprocal reflection, exact dynamics on fibers and false paths made by joining incompatible fine witnesses. [Lines 32,971–33,212](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L32971-L33212)

**Appendix E. Hexagram Encodings, Operations, and Invariants**

Complete 64-word table built using bottom-to-top digits. Pure rotations and the commuting complement/reversal/block-swap action have 14 different classes. Together C,R,T give 8 classes. A weight pair is insufficient to classify separations. [Lines 33,213–33,506](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L33213-L33506)

**Appendix F. Dynamics, Stability, and Control: Reference Models**

One-step observation delay changes stability and attraction ranges. Sign-only recurrence hides decay, persistence, or divergence. Robust full-information interval preservation fails for naive estimate substitution, even if the entire information interval lies inside the reserve. [Lines 33,507–33,829](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L33507-L33829)

**Appendix G. Results, Conditions, and Counterexamples**

G01–G22 classify evidence and the precise retained hypotheses. G08/09 contrast guaranteed lifting under fiber consistency with the apparent path 0→1→2 that uses different fine states for the middle label. R1–R10 connect repairs to the register. [Lines 33,830–34,118](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L33830-L34118)

**Appendix H. Reusable Analysis Records and Worked-Case Index**

H-P1 and H-S1 rebuild the dipole field and four-cue constructed semantics, including the larger carrier with Rao. The case index EX01–EX21 attaches each entry point to a question and one condition that must travel. [Lines 34,119–34,356](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L34119-L34356)

**Appendix I. Glossary and Conceptual Index**

Alphabetical definitions, a cross-term contrast table, local readings of Chinese instructional terms and a question-index §I.8. The distinction between exact report and useful information recurs across dynamical, interpretative and practical terms. [Lines 34,357–34,677](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L34357-L34677)

**Appendix J. Sources, Reading Routes, and Open Problems**

Each source record says how much of a source was read and what use the reading supports. Several projects remain open because the required observation, map or independent comparison is still missing. [Lines 34,678–34,832](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L34678-L34832)

**Appendix K. The Five Modes**

Adapting, Grounding, Observing, Spiraling and Emptying can be applied to the same movement. A Tai Chi instruction can inform attention while the mechanical calculation still needs its own evidence. Figure 60 records the five questions. Figure 81 records a different three-by-three ethical inquiry. [Lines 34,833–34,873](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L34833-L34873)

**Appendix L. Atlas of Figures**

The illustrated index gives a reading of each of the 116 numbered figures, then gathers figures by the operation a reader might need. Comparing Figures 61 and 66 leads from lost voice identities to lost assignments in an activity record. [Lines 34,874–35,627](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L34874-L35627)

**Appendix M. Construction Plate**

The unit-circle construction specifies two semicircular arcs and a half-turn that exchanges the regions. The eye radius is one sixth and each eye area is π/36. In the printed plate the diameter markings let the reader reconstruct the drawing. [Lines 35,628–35,639](https://github.com/jasonelias144-svg/a-mathematical-theory-of-opposites/blob/0f914e398daa26353416900607cbc38f9bbdbc70/masters/A_Mathematical_Theory_of_Opposites_Master_20_final.txt#L35628-L35639)

Made by Codex (AI)
