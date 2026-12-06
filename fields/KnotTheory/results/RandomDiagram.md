# Random Diagram

Area `PaperLib.KnotTheory.RandomDiagram` of DeepMind's PaperLib: 10 modules, 341 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexanderDeterminant` | 66 | Planar Winding Numbers, Reduced Alexander Determinants, and Normalized Alexander Invariance |
| `ChapmanPattern` | 8 | Chapman's Pattern Theorem for Random Planar Knot Diagrams |
| `DiagramGraph` | 51 | Diagram Coordinates, Bridgelessness, and Crossing-Graph Reducedness |
| `DiagramRigidity` | 58 | Rooted Diagram Isomorphisms, Canonical Root Orientation, and Labelled Orbit Rigidity |
| `Ensembles` | 55 | Chapman's Planar Diagram Ensembles, Non-Emptiness Thresholds, and Reidemeister Knot Carriers |
| `GrowthConstant` | 7 | Exponential Growth Constant and Supermultiplicativity of Planar Knot Diagram Ensembles |
| `MultiSplice` | 10 | Kesten–Madras Multi-Edge Tangle Splicing and Cut-Submodularity Rigidity |
| `PatternOccurrence` | 50 | Two-Leg Tangle Occurrences, Rigidity, Asymmetric Trefoil Witness, and Greedy Separation |
| `PatternSharpness` | 24 | Connect-Sum Splicing, Pattern Sharpness Witnesses, and Uniform Ensembles |
| `Splicing` | 12 | Connect-Sum Splicing Equivalence and Exterior Diagram Decomposition |

### Planar Winding Numbers, Reduced Alexander Determinants, and Normalized Alexander Invariance

`PaperLib.KnotTheory.RandomDiagram.AlexanderDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/AlexanderDeterminant.lean) · 66 public theorems · 18 definitions · 1,464 lines

Flags: 1 formalization caveat

For a connected planar oriented link diagram `D : TauCeti.OrientedPDCode n` with `1 ≤ n`, contracting a spanning tree merges the `n` crossing rotations into one cyclic order on which cotree arcs form a noncrossing partial matching. Prefix sums of signed cotree steps construct dual Alexander--Conway region winding numbers jumping by `±1` across every arc, giving checkerboard `2`-colorings and a Laurent-monomial linear dependence among the `2n` Alexander relations on `D.Edge`. Dropping a base edge `e₀` and one under-crossing relation `v₀` presents `D.ReducedAlexanderModule` by a `(2n - 1) × (2n - 1)` matrix `D.reducedAlexanderMatrix` whose determinant generates `D.elementaryIdeal 1`, evaluates to `±1` at `T = 1` on knots, and specializes at `T = -1` (up to sign) to `D.toPDCode.foxDeterminant`. Unit-invariant Laurent normalization yields `D.normalizedAlexanderPoly` and unoriented Reidemeister invariance and oddness of `foxDeterminant`.

**Public declarations** (extracted from source; the module docstring lists none)

`evalNegOne`, `evalNegOne_def`, `evalNegOne_apply`, `evalNegOne_C`, `evalNegOne_T`, `evalNegOne_smul`, `isUnit_iff_exists_zpow`, `cast_zmod_two_evalNegOne`, `normalizeAlexanderLaurent`, `normalizeAlexanderLaurent_def`, `normalizeAlexanderLaurent_zero`, `normalizeAlexanderLaurent_one`, `normalizeAlexanderLaurent_unit_mul`, `evalOne_normalizeAlexanderLaurent`, `natAbs_evalNegOne_normalizeAlexanderLaurent`, `span_singleton_normalizeAlexanderLaurent`, `normalizeAlexanderLaurent_idem`, `normalizeAlexanderLaurent_eq_of_span_singleton_eq`, `isPretransitive_closure_of_crossingComponentCount_eq_one`, `isConnected_of_isPretransitive_closure`, `exists_orientedPDCode`, `isPretransitive_closure_of_crossingComponentCount_eq_one`, `exists_planarWinding`, `exists_planarWinding_of_crossingComponentCount_eq_one`, `exists_checkerboardColoring`, `exists_checkerboardColoring_of_isConnected`, `Edge`, `edge`, `edge_def`, `edge_edgePair`, `edge_eq_edge_iff`, `edge_surjective`, `card_edge`, `card_subtype_edge_ne`, `reducedRowEquiv`, `reducedEdgeEquiv`, `foxOverVec`, `foxOverVec_def`, `foxCrossingVec`, `foxCrossingVec_def` …

**Literature-linked results**

- *theorem, close match* — Planar region winding numbers, checkerboard 2-colorability, principal first elementary ideal, Δ(1) = ±1, |Δ(-1)| = det(K), Reidemeister invariance, and oddness of knot determinants. (8 declarations; Alexander 1928; Crowell & Fox 1977; Lickorish 1997)

**Sources**: [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Chapman's Pattern Theorem for Random Planar Knot Diagrams

`PaperLib.KnotTheory.RandomDiagram.ChapmanPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/ChapmanPattern.lean) · 8 public theorems · 0 definitions · 753 lines

This module proves Chapman's exponential pattern theorem for rooted `1`-component planar knot diagrams (`ChapmanDiagram mode n` for `mode ∈ {.gen, .red}`) unconditionally from standard Lean axioms via an elementary Kesten–Madras multi-edge splicing and cut-submodularity argument over the Fekete growth constant `chapmanGrowthConstant mode`, derives its consequences (labelled-diagram lifting, the separated asymmetric trefoil slot tail bound, and uniform `PMF` probability bounds), and proves hypothesis-sharpness refutations showing that dropping planarity, `1`-component connectivity, or reducedness (in `.red`) makes the theorem's conclusion unconditionally false.

**Main declarations**

- `TauCeti.PDCode.chapman_pattern_theorem`: Chapman's exponential pattern theorem on `ChapmanDiagram mode n`, proved unconditionally from standard Lean axioms.
- `TauCeti.PDCode.chapman_pattern_theorem_labelled`, `TauCeti.PDCode.chapman_trefoil_pattern_labelled`, `TauCeti.PDCode.chapmanDiagramPMF_occurrenceCount_lt_le`, `TauCeti.PDCode.labelledRootedDiagramPMF_trefoil_separated_tail`: consequences on `ChapmanDiagram`, `LabelledRootedDiagram`, and their uniform `PMF`s.
- `TauCeti.PDCode.not_chapman_pattern_bound_of_not_isPlanar`, `TauCeti.PDCode.not_chapman_pattern_bound_of_componentCount_ne_one`, `TauCeti.PDCode.not_chapman_pattern_bound_of_not_isReduced`: refutations of the pattern-theorem conclusion for concrete inadmissible patterns (`nonPlanarOneCompCode`, `hopfLinkCode`, and `figureEightLoopCode`).

**Literature-linked results**

- *theorem, exact match* — Chapman's exponential pattern theorem for random planar knot diagrams (general and reduced ensembles), labelled-ensemble transfer, and separated trefoil slot tail bounds. (5 declarations; Chapman 2017)
- *theorem, broader than source* — Kesten–Madras exponential pattern-theorem methodology applied to random planar knot diagram ensembles. (1 declaration; Kesten 1963; Madras 1999)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Kesten 1963](https://doi.org/10.1063/1.1704022), *On the Number of Self-Avoiding Walks*; [Madras 1999](https://doi.org/10.1007/bf01608793), *A pattern theorem for lattice clusters*; [Cantarella, Chapman & Mastin 2016](https://doi.org/10.1088/1751-8113/49/40/405001), *Knot probabilities in random diagrams*


### Diagram Coordinates, Bridgelessness, and Crossing-Graph Reducedness

`PaperLib.KnotTheory.RandomDiagram.DiagramGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/DiagramGraph.lean) · 51 public theorems · 8 definitions · 1,114 lines

This module develops the combinatorial graph and isomorphism infrastructure for random knot diagram ensembles on `TauCeti.PDCode n`:

- crossing/slot half-edge coordinates (`crossingIndex`, `slotIndex`, `slotZeroOverSign`) and opposite-cycle strand disjointness of `PDCode.componentPerm`;
- vertex cuts (`halfEdgesOf`, `cutBoundary`, `internalCutBoundary`), even vertex-cut parity, bridgelessness of four-regular diagram shadows (`isPretransitive_deleteEdge`), face separation across every arc of a planar connected diagram (`face_ne_face_edgePair_of_isPlanar`), and the opened-tangle cut equivalence (`three_le_card_internalCutBoundary_iff`);
- the underlying simple crossing graph `PDCode.crossingGraph`, looplessness `PDCode.IsLoopless`, and the graph-theoretic characterization of `PDCode.IsReduced` (absence of nugatory crossings) as loopless `2`-vertex-connectivity on `1`-component planar diagrams (`n ≥ 3`).

**Main declarations**

- `TauCeti.PDCode.crossingIndex`, `TauCeti.PDCode.slotIndex`, `TauCeti.PDCode.slotZeroOverSign`.
- `TauCeti.PDCode.not_sameCycle_componentPerm_edgePair`, `TauCeti.PDCode.not_sameCycle_componentPerm_crossingTurn`, `TauCeti.PDCode.two_mul_crossingComponentCount`, `TauCeti.PDCode.crossingComponentCount_eq_one_iff`, `TauCeti.PDCode.sameCycle_componentPerm_or_edgePair`.
- `TauCeti.PDCode.halfEdgesOf`, `TauCeti.PDCode.cutBoundary`, `TauCeti.PDCode.internalCutBoundary`, `TauCeti.PDCode.even_card_cutBoundary`, `TauCeti.PDCode.two_le_card_cutBoundary`, `TauCeti.PDCode.isPretransitive_deleteEdge`, `TauCeti.PDCode.face_ne_face_edgePair_of_isPlanar`, `TauCeti.PDCode.three_le_card_internalCutBoundary_iff`.
- `TauCeti.PDCode.crossingGraph`, `TauCeti.PDCode.IsLoopless`, `TauCeti.PDCode.not_isReduced_of_one`, `TauCeti.PDCode.not_isReduced_of_two`, `TauCeti.PDCode.three_le_of_isReduced`, `TauCeti.PDCode.isReduced_iff_isLoopless_and_twoConnected`.

**Literature-linked results**

- *theorem, close match* — Even cut-parity, bridgelessness of 4-regular shadows, face separation across arcs, and characterization of reducedness as loopless 2-vertex-connectivity. (4 declarations; Chapman 2017; Cantarella, Chapman & Mastin 2016)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Cantarella, Chapman & Mastin 2016](https://doi.org/10.1088/1751-8113/49/40/405001), *Knot probabilities in random diagrams*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Rooted Diagram Isomorphisms, Canonical Root Orientation, and Labelled Orbit Rigidity

`PaperLib.KnotTheory.RandomDiagram.DiagramRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/DiagramRigidity.lean) · 58 public theorems · 20 definitions · 981 lines

This module develops diagram isomorphisms, rooted diagram rigidity, canonical root-induced strand orientations, and the free transitive action of `Perm (Fin n) × (Fin n → Fin 4)` on standard-labelled rooted diagram ensembles.

**Main declarations**

- `TauCeti.PDCode.IsDiagramIso`, `TauCeti.PDCode.IsRootedDiagramIso`, `TauCeti.PDCode.RootedIso`, `TauCeti.PDCode.IsDiagramIso.regularEquiv` (`\label{prop:rd-iso-reidemeister}`), `TauCeti.PDCode.IsRootedDiagramIso.unique` (`\label{thm:rd-labelled-rigidity}`(1)).
- `TauCeti.PDCode.rootedOrientation`, `TauCeti.PDCode.toRootedOrientedPDCode`: canonical orientation of a `1`-component rooted diagram `(D, r)` induced by `D.componentPerm` from root `r`, preserved by rooted diagram isomorphisms and lifting to `OrientedPDCode.ReidemeisterEquiv` and `OrientedPDCode.normalizedAlexanderPoly` invariance.
- `TauCeti.PDCode.portShiftPerm`, `TauCeti.PDCode.portShiftCode`, `TauCeti.PDCode.DiagramMode`, `TauCeti.PDCode.LabelledRootedDiagram`, `TauCeti.PDCode.ChapmanDiagram`, `TauCeti.PDCode.card_fiber_eq`, `TauCeti.PDCode.card_labelledRootedDiagram_eq`, `TauCeti.PDCode.uniform_pushforward_probability`.

**Literature-linked results**

- *theorem, exact match* — Rooted diagram automorphism rigidity (trivial stabilizer) and exact n! · 4^n orbit-fiber correspondence between labelled and unlabelled rooted diagrams. (5 declarations; Chapman 2017)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Cantarella, Chapman & Mastin 2016](https://doi.org/10.1088/1751-8113/49/40/405001), *Knot probabilities in random diagrams*


### Chapman's Planar Diagram Ensembles, Non-Emptiness Thresholds, and Reidemeister Knot Carriers

`PaperLib.KnotTheory.RandomDiagram.Ensembles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/Ensembles.lean) · 55 public theorems · 23 definitions · 1,022 lines

This module completes the ensemble foundations for random knot diagrams:

- shadow-invariance lemmas showing that replacing `overPair` on a `PDCode n` (`{D with overPair := σ}`) preserves `halfEdge`, `IsPlanar`, `componentCount`, and `IsReduced`;
- explicit witness families (`figureEightLoopCode`, `generalChainCode`, `twistCode`) populating Chapman's general (`\mathrm{gen}`, `1 ≤ n`) and diagrammatically reduced (`\mathrm{red}`, `3 ≤ n`) rooted `1`-component planar diagram ensembles, establishing exact non-emptiness thresholds (`\label{prop:rd-twist-nonempty}`);
- canonical Reidemeister knot-type carriers `TauCeti.OrientedKnot` and `TauCeti.UnorientedKnot` together with well-defined `normalizedAlexanderPoly` and `foxDeterminant` invariants, concrete `unknot` and `rightHandedTrefoil` constructors (`rightHandedTrefoil ≠ unknot`), and canonical projections from `ChapmanDiagram mode n`.

**Main declarations**

- `TauCeti.PDCode.halfEdge_withOverPair`, `TauCeti.PDCode.isPlanar_withOverPair`, `TauCeti.PDCode.componentCount_withOverPair`, `TauCeti.PDCode.isReduced_withOverPair`.
- `TauCeti.PDCode.figureEightLoopCode`, `TauCeti.PDCode.generalChainCode`, `TauCeti.PDCode.twistCode`, `TauCeti.PDCode.nonempty_chapmanDiagram_iff`.
- `TauCeti.OrientedKnot`, `TauCeti.OrientedKnot.normalizedAlexanderPoly`, `TauCeti.OrientedKnot.foxDeterminant`, `TauCeti.OrientedKnot.unknot`, `TauCeti.OrientedKnot.rightHandedTrefoil`, `TauCeti.OrientedKnot.rightHandedTrefoil_ne_unknot`.
- `TauCeti.UnorientedKnot`, `TauCeti.OrientedKnot.toUnorientedKnot`, `TauCeti.UnorientedKnot.foxDeterminant`.
- `TauCeti.PDCode.ChapmanDiagram.toOrientedKnot`, `TauCeti.PDCode.ChapmanDiagram.toUnorientedKnot`, `TauCeti.PDCode.ChapmanDiagram.normalizedAlexanderPoly`, `TauCeti.PDCode.ChapmanDiagram.foxDeterminant`.

**Literature-linked results**

- *theorem, close match* — Exact non-emptiness crossing thresholds (n ≥ 1 for general, n ≥ 3 for reduced) for Chapman's rooted diagram ensembles and knot-type invariant descent. (3 declarations; Chapman 2017)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Cantarella, Chapman & Mastin 2016](https://doi.org/10.1088/1751-8113/49/40/405001), *Knot probabilities in random diagrams*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Exponential Growth Constant and Supermultiplicativity of Planar Knot Diagram Ensembles

`PaperLib.KnotTheory.RandomDiagram.GrowthConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/GrowthConstant.lean) · 7 public theorems · 1 definitions · 1,013 lines

This module establishes the elementary enumerative bounds and Fekete growth-constant asymptotics for Chapman's general (`\mathrm{gen}`) and diagrammatically reduced (`\mathrm{red}`) rooted `1`-component planar knot diagram ensembles `ChapmanDiagram mode n`:

- spanning-tree contraction encoding of every rooted isomorphism class in `ChapmanDiagram mode n` by two noncrossing involutions (tree and cotree chords) together with half-edge over/under bits, bounding `Nat.card (ChapmanDiagram mode n) ≤ (2 ^ 20) ^ n` via Catalan numbers;
- exact minimal period `2 * n` of the directed strand-traversal permutation `componentPerm` on `1`-component diagrams, deterministic recovery of rooted connected-sum summands from `2 * b` strand steps starting at the host root, and supermultiplicativity `Nat.card (ChapmanDiagram mode a) * Nat.card (ChapmanDiagram mode b) ≤ Nat.card (ChapmanDiagram mode (a + b))`;
- the Fekete exponential growth constant `chapmanGrowthConstant mode ∈ [1, 2 ^ 20]`, satisfying the universal upper bound `(Nat.card (ChapmanDiagram mode n) : ℝ) ≤ chapmanGrowthConstant mode ^ n` and the asymptotic Fekete lower bound `μ₀ ^ n ≤ K * (Nat.card (ChapmanDiagram mode n) : ℝ)` for every `0 < μ₀ < chapmanGrowthConstant mode`.

**Main declarations**

- `TauCeti.PDCode.card_chapmanDiagram_le_pow`: exponential upper bound `(2 ^ 20) ^ n` on `Nat.card (ChapmanDiagram mode n)`.
- `TauCeti.PDCode.card_chapmanDiagram_mul_le`: supermultiplicativity of `Nat.card (ChapmanDiagram mode ·)`.
- `TauCeti.PDCode.chapmanGrowthConstant`, `TauCeti.PDCode.one_le_chapmanGrowthConstant`, `TauCeti.PDCode.chapmanGrowthConstant_le`, `TauCeti.PDCode.card_chapmanDiagram_le_chapmanGrowthConstant_pow`, `TauCeti.PDCode.exists_pow_le_mul_card_chapmanDiagram`: Fekete growth constant and two-sided exponential bounds.

**Literature-linked results**

- *theorem, exact match* — Exponential upper bound and connected-sum supermultiplicativity for rooted planar 1-component knot diagrams. (2 declarations; Chapman 2017)
- *theorem, close match* — Fekete supermultiplicative asymptotics yielding upper and lower exponential envelopes around the growth constant μ(mode). (2 declarations; Fekete 1923)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [Kesten 1963](https://doi.org/10.1063/1.1704022), *On the Number of Self-Avoiding Walks*


### Kesten–Madras Multi-Edge Tangle Splicing and Cut-Submodularity Rigidity

`PaperLib.KnotTheory.RandomDiagram.MultiSplice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/MultiSplice.lean) · 10 public theorems · 8 definitions · 1,244 lines

This module develops the simultaneous multi-edge tangle-splicing and occurrence-counting machinery underlying Chapman's pattern theorem on `TauCeti.PDCode`:

- the set `posGoodDarts D rD` of positive-orientation half-edges avoiding the root crossing on both endpoints, pairwise edge-disjointness under `D.edgePair`, and the lower bound `n ≤ (posGoodDarts D rD).card` for `n ≥ 4`;
- cut-boundary submodularity for crossing subsets, carrier disjointness/equality (`carrier_eq_or_disjoint_of_isTwoLegPrime`), and tangle-asymmetric carrier uniqueness (`eq_of_carrier_eq_of_isTangleAsymmetric`);
- simultaneous `m`-edge splicing `multiSplice D P rP s hs_disj : PDCode (n + k * m)` preserving connectivity, planarity, `1`-component count, and reducedness (`multiSplice_ensemble`);
- canonical spliced occurrences `multiSpliceOccurrence`, the occurrence-count upper bound `occurrenceCount ≤ m + P.occurrenceCount rP D rD` (`occurrenceCount_multiSplice_le`), and host summand + dart-subset recovery under rooted diagram isomorphism (`multiSplice_recovery_iso`).

**Main declarations**

- `TauCeti.PDCode.posGoodDarts`, `TauCeti.PDCode.mem_posGoodDarts`, `TauCeti.PDCode.edgePair_ne_of_mem_posGoodDarts`, `TauCeti.PDCode.card_posGoodDarts_ge`.
- `TauCeti.PDCode.carrier_eq_or_disjoint_of_isTwoLegPrime`, `TauCeti.PDCode.eq_of_carrier_eq_of_isTangleAsymmetric`.
- `TauCeti.PDCode.multiHalfEquiv`, `TauCeti.PDCode.multiSplice`, `TauCeti.PDCode.multiSplice_halfEdge`, `TauCeti.PDCode.multiSplice_ensemble`.
- `TauCeti.PDCode.multiSpliceOccurrence`, `TauCeti.PDCode.multiSpliceOccurrence_crossingMap_apply`, `TauCeti.PDCode.occurrenceCount_multiSplice_le`, `TauCeti.PDCode.multiSplice_recovery_iso`.

**Literature-linked results**

- *theorem, close match* — Cut-submodularity disjointness of prime 2-leg tangle occurrences, ensemble preservation under multi-splicing, occurrence bounds, and host recovery. (5 declarations; Chapman 2017; Madras 1999)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Madras 1999](https://doi.org/10.1007/bf01608793), *A pattern theorem for lattice clusters*; [Kesten 1963](https://doi.org/10.1063/1.1704022), *On the Number of Self-Avoiding Walks*


### Two-Leg Tangle Occurrences, Rigidity, Asymmetric Trefoil Witness, and Greedy Separation

`PaperLib.KnotTheory.RandomDiagram.PatternOccurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/PatternOccurrence.lean) · 50 public theorems · 16 definitions · 982 lines

This module develops the pattern-occurrence infrastructure for Chapman's pattern theorem on `TauCeti.PDCode`:

- embeddings `PatternOccurrence P rP D rD` of `(P, rP)^\circ` into `(D, rD)` avoiding the host root crossing, occurrence counts `occurrenceCount`, transport along `IsRootedDiagramIso`, and descent to `ChapmanDiagram.occurrenceCount`;
- connected-tangle rigidity (`PatternOccurrence.eq_of_halfEdgeMap_eq`) and the bound `P.occurrenceCount rP D rD ≤ 4 * n` (`\label{prop:rd-pattern-sharpness}`(1));
- two-leg primality (`IsTwoLegPrime`), tangle asymmetry (`IsTangleAsymmetric`), and Chapman admissibility (`IsChapmanAdmissible`, `\label{def:rd-pattern-occurrence}`);
- the explicit asymmetric `3`-crossing trefoil witness `trefoilAsymPattern` (`trefoilAsymRoot = 0`) satisfying `IsChapmanAdmissible` for `.gen` and `.red` (`\label{cor:rd-trefoil-pattern}`);
- distance-`3` separation (`PatternOccurrence.AreDistanceThreeSeparated`) and greedy extraction (`\label{prop:rd-greedy-separated}`).

**Main declarations**

- `TauCeti.PDCode.PatternOccurrence`, `TauCeti.PDCode.PatternOccurrence.halfEdgeMap`, `TauCeti.PDCode.PatternOccurrence.carrier`, `TauCeti.PDCode.occurrenceCount`, `TauCeti.PDCode.IsRootedDiagramIso.patternOccurrenceEquiv`, `TauCeti.PDCode.ChapmanDiagram.occurrenceCount`.
- `TauCeti.PDCode.PatternOccurrence.eq_of_halfEdgeMap_eq`, `TauCeti.PDCode.occurrenceCount_le_four_mul`, `TauCeti.PDCode.ChapmanDiagram.occurrenceCount_le_four_mul`.
- `TauCeti.PDCode.IsTwoLegPrime`, `TauCeti.PDCode.tangleMap`, `TauCeti.PDCode.IsTangleAsymmetric`, `TauCeti.PDCode.IsChapmanAdmissible`.
- `TauCeti.PDCode.trefoilAsymPattern`, `TauCeti.PDCode.trefoilAsymRoot`, `TauCeti.PDCode.trefoilAsymPattern_isChapmanAdmissible`.
- `TauCeti.PDCode.PatternOccurrence.AreDistanceThreeSeparated`, `TauCeti.PDCode.exists_separated_patternOccurrences`.

**Literature-linked results**

- *theorem, close match* — Connected-tangle occurrence rigidity, linear bound ν_P ≤ 4n, admissibility of the asymmetric trefoil pattern, and greedy extraction of separated occurrences. (4 declarations; Chapman 2017)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Cantarella, Chapman & Mastin 2016](https://doi.org/10.1088/1751-8113/49/40/405001), *Knot probabilities in random diagrams*


### Connect-Sum Splicing, Pattern Sharpness Witnesses, and Uniform Ensembles

`PaperLib.KnotTheory.RandomDiagram.PatternSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/PatternSharpness.lean) · 24 public theorems · 11 definitions · 942 lines

This module builds on `PaperLib.KnotTheory.RandomDiagram.Splicing` to deliver the standard Lean axioms connect-sum construction, admissibility sharpness theorems, and uniform `PMF` ensembles:

- explicit connect-sum splicing `PDCode.splice` preserving ensemble membership and strictly increasing pattern occurrence counts (`occurrenceCount_splice_ge`), yielding an unconditional standard Lean axioms infinite family `exists_chapmanDiagram_occurrenceCount_ge` attaining `≥ m` occurrences of any Chapman-admissible pattern in `ChapmanDiagram mode (mode.threshold + m * k)`;
- pattern-admissibility sharpness (`\label{prop:rd-pattern-sharpness}`(3)): zero occurrences for every non-planar, multi-component, or (in `.red`) non-reduced connected pattern, together with concrete witnesses `nonPlanarOneCompCode`, `hopfLinkCode`, and `figureEightLoopCode`;
- uniform `PMF` ensembles `labelledRootedDiagramPMF` and `chapmanDiagramPMF` together with the exact pushforward theorem `labelledRootedDiagramPMF_map_toChapmanDiagram` (`\label{cor:rd-uniform-pushforward}`).

**Main declarations**

- `TauCeti.PDCode.spliceEquiv`, `TauCeti.PDCode.splice`, `TauCeti.PDCode.isSplicedEquiv_splice`, `TauCeti.PDCode.splice_isConnected`, `TauCeti.PDCode.occurrenceCount_splice_ge`, `TauCeti.PDCode.exists_chapmanDiagram_occurrenceCount_ge`.
- `TauCeti.PDCode.ChapmanDiagram.occurrenceCount_eq_zero_of_not_isPlanar`, `TauCeti.PDCode.ChapmanDiagram.occurrenceCount_eq_zero_of_crossingComponentCount_ne_one`, `TauCeti.PDCode.ChapmanDiagram.occurrenceCount_eq_zero_of_componentCount_ne_one`, `TauCeti.PDCode.ChapmanDiagram.occurrenceCount_eq_zero_of_not_isReduced`.
- `TauCeti.PDCode.nonPlanarOneCompCode`, `TauCeti.PDCode.hopfLinkCode`, `TauCeti.PDCode.figureEightLoopCode_not_isReduced`.
- `TauCeti.PDCode.labelledRootedDiagramPMF`, `TauCeti.PDCode.chapmanDiagramPMF`, `TauCeti.PDCode.labelledRootedDiagramPMF_map_toChapmanDiagram`.

**Literature-linked results**

- *theorem, close match* — Infinite families achieving arbitrary pattern multiplicity, sharpness vanishing for inadmissible patterns, and exact uniform PMF pushforward. (5 declarations; Chapman 2017)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Cantarella, Chapman & Mastin 2016](https://doi.org/10.1088/1751-8113/49/40/405001), *Knot probabilities in random diagrams*


### Connect-Sum Splicing Equivalence and Exterior Diagram Decomposition

`PaperLib.KnotTheory.RandomDiagram.Splicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomDiagram/Splicing.lean) · 12 public theorems · 6 definitions · 1,135 lines

This module establishes the algebraic cycle-merging theory for edge-splicing of planar diagram codes and the exterior diagram code decomposition of any two-leg tangle occurrence:

- permutation cycle-merging algebra under a single transposition (`sameCycle_swap_mul_iff_of_not_sameCycle`) and disjoint-sum orbit additivity (`orbitCount_sumCongr`);
- unified connect-sum splicing equivalence `IsSplicedEquiv` giving exact `crossingComponentCount` additivity, `IsPlanar` equivalence, face-cycle restriction, and `IsReduced` equivalence;
- the exterior diagram code `PatternOccurrence.exteriorCode` of an occurrence `ι : PatternOccurrence P rP D rD` in a connected host diagram (`\label{prop:rd-pattern-sharpness}`(2)), proving connectivity, component-count decomposition, planarity equivalence, and reducedness equivalence.

**Main declarations**

- `TauCeti.PDCode.IsSplicedEquiv`, `TauCeti.PDCode.IsSplicedEquiv.crossingComponentCount_eq`, `TauCeti.PDCode.IsSplicedEquiv.isPlanar_iff`, `TauCeti.PDCode.IsSplicedEquiv.sameCycle_facePerm_inl_iff`, `TauCeti.PDCode.IsSplicedEquiv.sameCycle_facePerm_inr_iff`, `TauCeti.PDCode.IsSplicedEquiv.isReduced_iff`.
- `TauCeti.PDCode.PatternOccurrence.lt_crossings`, `TauCeti.PDCode.PatternOccurrence.exteriorEdgeRoot`, `TauCeti.PDCode.PatternOccurrence.exteriorCode`, `TauCeti.PDCode.PatternOccurrence.exteriorFullEquiv`, `TauCeti.PDCode.PatternOccurrence.isSplicedEquiv_exteriorCode`, `TauCeti.PDCode.PatternOccurrence.isConnected_exteriorCode`, `TauCeti.PDCode.PatternOccurrence.crossingComponentCount_eq`, `TauCeti.PDCode.PatternOccurrence.isPlanar_iff`, `TauCeti.PDCode.PatternOccurrence.isReduced_iff`.

**Literature-linked results**

- *theorem, close match* — Component-count additivity and planarity/reducedness equivalence under connect-sum tangle splicing and exterior diagram decomposition. (5 declarations; Chapman 2017)

**Sources**: [Chapman 2017](https://doi.org/10.1088/1751-8121/aa6e45), *Asymptotic laws for random knot diagrams*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


