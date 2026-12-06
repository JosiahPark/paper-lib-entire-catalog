# PD Code

Area `PaperLib.KnotTheory.PDCode` of DeepMind's PaperLib: 23 modules, 1,238 public theorems, 327 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adequate` | 84 | Adequate PD-Codes, Complementary-State Circle Bounds, and Kauffman Bracket Spread |
| `AlexanderNumbering` | 17 | Alexander Numberings of Planar Oriented PD-Codes |
| `Alternating` | 76 | Nugatory Crossings, Alternating PD-Codes, and the Kauffman–Murasugi–Thistlethwaite Theorem |
| `Benchmarks` | 73 | Disjoint-Union Structural Laws and Hopf Link and Figure-Eight Knot Benchmarks |
| `DisjointUnion` | 64 | Monoidal Laws, Congruence, Seifert Additivity, and Jones Formula for Disjoint Unions |
| `LinkingNumber/Basic` | 90 | Component Self-Writhe, Linking Numbers, Symmetries, and Blackboard Framing |
| `LinkingNumber/Invariance` | 25 | Regular-Isotopy and Reidemeister Invariance of Component Self-Writhe and Linking Numbers |
| `LowCrossing` | 8 | Low-Crossing Planar Knot Diagrams and Equivalence to the Unknot |
| `PretzelDiagram` | 23 | Standard Oriented Planar Diagrams of Odd Pretzel Knots |
| `Region/Basic` | 68 | Planar Regions, Oriented Crossing Corners, and Reidemeister I / Symmetry Face Actions |
| `Region/Clasp` | 30 | Planar Regions and Oriented Corner Actions under Reidemeister II Clasps |
| `Region/Triangle` | 15 | Reidemeister III Face Bijections, Triangle Corner Equations, and Diagram Witnesses |
| `Region/TwoCircle` | 7 | Planar Regions and Oriented Corner Actions for Two-Circle Clasps |
| `RegularIsotopy` | 117 | Unoriented Reidemeister Equivalence and Kauffman Regular Isotopy of PD-Codes |
| `SeifertGraph` | 112 | Seifert Graphs and Signed Smoothings of Oriented PD-Codes |
| `SpecialAlternating` | 70 | Positive, Negative, Uniform-Sign, and Special Alternating Planar Diagram Codes |
| `TaitGraph/Basic` | 86 | Weighted Cycle Polynomials and Consolidated Tait-Graph Sums |
| `TaitGraph/Benchmarks` | 11 | Explicit Evaluations on Trefoil and Nugatory Kink Diagrams |
| `TaitGraph/Checkerboard` | 100 | Alternating Checkerboard Coloring and Consolidated Tait Graphs |
| `TaitGraph/Invariance` | 9 | Reidemeister Invariance of Weighted Tait-Graph Cycle Polynomials |
| `TaitGraph/Trace` | 16 | Matrix Trace Identities and Crossing-Number and Writhe Recovery |
| `TaitGraph/Weights` | 107 | Crossing Weights, Consolidated Edge Weights, and Weighted Adjacency Matrices |
| `VirtualDiagram` | 30 | Virtual Planar Diagram Codes and Semiarc Alexander Numberings |

### Adequate PD-Codes, Complementary-State Circle Bounds, and Kauffman Bracket Spread

`PaperLib.KnotTheory.PDCode.Adequate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/Adequate.lean) · 84 public theorems · 12 definitions · 1,041 lines

Flags: 7 formalization caveats

Evaluated at $T \in \mathbb{Z}[T, T^{-1}]^\times$, the Kauffman bracket of `D : TauCeti.PDCode n` is a Laurent polynomial `D.intKauffmanBracket` whose extremal $T$-powers and span (defined via canonical `PaperLib.LaurentPolynomial.minExp`, `PaperLib.LaurentPolynomial.maxExp`, and `PaperLib.LaurentPolynomial.expSpan`) are governed by the all-`A` state (`fun _ ↦ true`) and the all-`B` state (`fun _ ↦ false`). This module develops plus-adequate, minus-adequate, and adequate PD-codes, universal complementary-state circle bounds for arbitrary (not necessarily planar) PD-codes, general and adequate Kauffman bracket degree and spread formulas, unoriented Reidemeister spread invariance, the factor-of-two comparison with the Jones $T$-spread, and non-degenerate positive and negative adequacy witnesses on `TauCeti.rightHandedTrefoilPDCode` (`n = 3`) and `TauCeti.PDCode.kink` (`n = 1`).

**Main declarations**

- `TauCeti.PDCode.allALoopCount`, `TauCeti.PDCode.allBLoopCount`, `TauCeti.PDCode.IsPlusAdequate`, `TauCeti.PDCode.IsMinusAdequate`, `TauCeti.PDCode.IsAdequate`, `TauCeti.PDCode.intKauffmanBracket`, `TauCeti.PDCode.kauffmanMinExp`, `TauCeti.PDCode.kauffmanMaxExp`, `TauCeti.PDCode.kauffmanSpread`, `TauCeti.OrientedPDCode.jonesMinExp`, `TauCeti.OrientedPDCode.jonesMaxExp`, `TauCeti.OrientedPDCode.jonesSpread`.
- `TauCeti.PDCode.card_monodromyOrbit_le_crossingComponentCount`, `TauCeti.PDCode.stateLoopCount_add_stateLoopCount_not_le_componentCount`, `TauCeti.PDCode.stateLoopCount_add_stateLoopCount_not_le_monodromyOrbit`, `TauCeti.PDCode.kauffmanSpread_le_add_componentCount`, `TauCeti.PDCode.kauffmanSpread_le_add_monodromyOrbit`, `TauCeti.PDCode.IsAdequate.kauffmanSpread_eq`, `TauCeti.PDCode.ReidemeisterEquiv.kauffmanSpread_eq`, `TauCeti.OrientedPDCode.kauffmanSpread_toPDCode`, `TauCeti.OrientedPDCode.ReidemeisterEquiv.jonesSpread_eq`.
- `TauCeti.PDCode.isAdequate_rightHandedTrefoilPDCode`, `TauCeti.PDCode.isPlusAdequate_kink`, `TauCeti.PDCode.not_isMinusAdequate_kink`, `TauCeti.PDCode.not_isAdequate_kink`, `TauCeti.PDCode.kauffmanSpread_kink`.

**Literature-linked results**

- *theorem, exact match* — Exact maximal exponent, minimal exponent, and breadth/spread formulas for the Kauffman bracket of plus-adequate, minus-adequate, and adequate diagrams. (3 declarations; Lickorish & Thistlethwaite 1988)
- *theorem, exact match* — Reidemeister invariance of the Kauffman and Jones spreads and the universal 4n upper bound on Kauffman bracket spread. (3 declarations; Kauffman 1987)

**Sources**: [Lickorish & Thistlethwaite 1988](https://doi.org/10.1007/bf02566777), *Some links with non-trivial polynomials and their crossing-numbers*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Alexander Numberings of Planar Oriented PD-Codes

`PaperLib.KnotTheory.PDCode.AlexanderNumbering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/AlexanderNumbering.lean) · 17 public theorems · 10 definitions · 693 lines

This module defines integer Alexander numberings on the faces of an oriented planar diagram code `D : TauCeti.OrientedPDCode n`, extracts the canonical incoming-left slot `leftInSlot` and semiarc Alexander number `arcAlexanderNumber` at every crossing, and proves unconditionally that every planar oriented PD-code (`D.toPDCode.IsPlanar`) admits an Alexander numbering.

**Main declarations**

- `TauCeti.OrientedPDCode.IsAlexanderNumbering`, `TauCeti.OrientedPDCode.isAlexanderNumbering_def`, `TauCeti.OrientedPDCode.isAlexanderNumbering_iff`: face-difference predicate for an integer Alexander numbering.
- `TauCeti.OrientedPDCode.leftInSlot`, `TauCeti.OrientedPDCode.eq_leftInSlot_iff`, `TauCeti.OrientedPDCode.isOver_leftInSlot`: canonical incoming-left slot at each crossing and its over/under relation with `crossingSign`.
- `TauCeti.OrientedPDCode.arcAlexanderNumber`, `TauCeti.OrientedPDCode.arcAlexanderNumber_edgePair`, `TauCeti.OrientedPDCode.arcAlexanderNumber_leftOut`, `TauCeti.OrientedPDCode.arcAlexanderNumber_rightOut`, `TauCeti.OrientedPDCode.arcAlexanderNumber_rightIn`: arc-invariant Alexander number and the exact `(k, k, k + 1, k + 1)` crossing-slot increment law.
- `TauCeti.OrientedPDCode.exists_isAlexanderNumbering`: every planar oriented PD-code admits an integer Alexander numbering.
- `KnotTheory.exists_isAlexanderNumbering_positiveKink`, `KnotTheory.exists_not_isAlexanderNumbering`: planar base case and non-planar sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Existence of an Alexander numbering for every planar oriented link diagram. (1 declaration; Alexander 1928)

**Sources**: [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Carter, Kamada & Saito 2000](https://doi.org/10.1090/s0002-9939-00-05479-4), *Alexander numbering of knotted surface diagrams*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Nugatory Crossings, Alternating PD-Codes, and the Kauffman–Murasugi–Thistlethwaite Theorem

`PaperLib.KnotTheory.PDCode.Alternating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/Alternating.lean) · 76 public theorems · 9 definitions · 944 lines

Flags: 2 formalization caveats

On an alternating PD-code `D : TauCeti.PDCode n`, every arc joins an over-strand slot to an under-strand slot, splitting `[4n]` into complementary `D.facePerm`- and constant-state `D.statePerm`-invariant subsets where `D.facePerm` agrees piecewise with `(D.statePerm s_-)⁻¹` and `(D.statePerm s_+)⁻¹`. This module develops nugatory crossings, reduced PD-codes, half-edge over-strand indicators, and alternating PD-codes, proves the Turaev–Tait state–face identity, adequacy–reducedness equivalence, and the Kauffman–Murasugi–Thistlethwaite spread and crossing-minimality theorems, and gives positive and sharpness witnesses on `rightHandedTrefoilPDCode`, `PDCode.kink`, `PDCode.twoCircleClasp`, and `toroidalGridLink`.

**Main declarations**

- `TauCeti.PDCode.IsNugatoryCrossing`, `TauCeti.PDCode.IsReduced`, `TauCeti.PDCode.halfEdgeIsOver`, `TauCeti.PDCode.IsAlternating`.
- `TauCeti.PDCode.IsAlternating.allALoopCount_add_allBLoopCount`, `TauCeti.PDCode.IsAlternating.isPlanar_iff_allALoopCount_add_allBLoopCount_eq`, `TauCeti.PDCode.IsAlternating.isAdequate_iff_isReduced`, `TauCeti.PDCode.IsAlternating.kauffmanSpread_eq_four_mul`, `TauCeti.PDCode.IsAlternating.jonesSpread_eq_two_mul`, `TauCeti.PDCode.IsAlternating.le_crossing_of_reidemeisterEquiv_of_monodromyOrbit_add_le_one`, `TauCeti.PDCode.IsAlternating.le_crossing_of_reidemeisterEquiv_of_componentCount_le_one`, `TauCeti.OrientedPDCode.le_crossing_of_reidemeisterEquiv_of_isAlternating`.
- `TauCeti.faceCount_rightHandedTrefoilPDCode`, `TauCeti.isConnected_rightHandedTrefoilPDCode`, `TauCeti.isPlanar_rightHandedTrefoilPDCode`, `TauCeti.isPlanar_mirror_rightHandedTrefoilPDCode`, `TauCeti.PDCode.isAlternating_rightHandedTrefoilPDCode`, `TauCeti.PDCode.isReduced_rightHandedTrefoilPDCode`, `TauCeti.PDCode.kauffmanSpread_rightHandedTrefoilPDCode`, `TauCeti.OrientedPDCode.jonesSpread_rightHandedTrefoilPDCode`, `TauCeti.PDCode.isAlternating_kink`, `TauCeti.PDCode.isNugatoryCrossing_kink`, `TauCeti.PDCode.not_isReduced_kink`, `TauCeti.PDCode.not_isAlternating_twoCircleClasp`, `TauCeti.OrientedPDCode.toroidalGridLink`, `TauCeti.OrientedPDCode.kauffmanSpread_toroidalGridLink`.

**Literature-linked results**

- *theorem, exact match* — Kauffman–Murasugi–Thistlethwaite theorem: a reduced planar alternating diagram has Kauffman spread 4n, Jones spread 2n (in T = t^{1/2}), and achieves the minimal crossing number (Tait's first conjecture). (4 declarations; Kauffman 1987)
- *theorem, exact match* — Murasugi's proof of Tait's first conjecture (crossing minimality of reduced alternating link diagrams via the Jones polynomial span). (2 declarations; Murasugi 1987)
- *theorem, exact match* — Thistlethwaite's proof of the Kauffman–Murasugi–Thistlethwaite spread and crossing-minimality theorem for reduced alternating diagrams. (2 declarations; Thistlethwaite 1987)
- *theorem, exact match* — Turaev–Tait state–face identity relating all-A and all-B smoothing circle counts to diagram face counts on alternating diagrams. (2 declarations; Turaev 1990)
- *theorem, exact match* — Equivalence between adequacy and reducedness for alternating link diagrams. (1 declaration; Lickorish & Thistlethwaite 1988)

**Sources**: [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Murasugi 1987](https://doi.org/10.1016/0040-9383(87)90058-9), *Jones polynomials and classical conjectures in knot theory*; [Thistlethwaite 1987](https://doi.org/10.1016/0040-9383(87)90003-6), *A spanning tree expansion of the Jones polynomial*; [Turaev 1990](https://doi.org/10.1142/9789812798329_0031), *A simple proof of the Murasugi and Kauffman theorems on alternating links*; [Lickorish & Thistlethwaite 1988](https://doi.org/10.1007/bf02566777), *Some links with non-trivial polynomials and their crossing-numbers*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Disjoint-Union Structural Laws and Hopf Link and Figure-Eight Knot Benchmarks

`PaperLib.KnotTheory.PDCode.Benchmarks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/Benchmarks.lean) · 73 public theorems · 10 definitions · 902 lines

This module establishes the structural disjoint-union laws on `TauCeti.PDCode` (additivity of all-`A` and all-`B` state loop counts and preservation of plus-adequacy, minus-adequacy, adequacy, nugatory crossings, reducedness, half-edge over/under indicators, and alternation) and develops comprehensive diagram-level benchmark suites for the positive and negative Hopf link PD-codes (`hopfLinkPDCode` and `hopfLinkPDCode.mirror`) and the amphicheiral figure-eight knot PD-code (`figureEightPDCode`).

**Main declarations**

- `TauCeti.PDCode.allALoopCount_disjointUnion`, `TauCeti.PDCode.allBLoopCount_disjointUnion`, `TauCeti.PDCode.isPlusAdequate_disjointUnion_iff`, `TauCeti.PDCode.isMinusAdequate_disjointUnion_iff`, `TauCeti.PDCode.isAdequate_disjointUnion_iff`, `TauCeti.PDCode.isReduced_disjointUnion_iff`, `TauCeti.PDCode.isAlternating_disjointUnion_iff`.
- `TauCeti.OrientedPDCode.hopfLinkPDCode`: connectedness, planarity, alternation, reducedness, adequacy, loop/face/component counts, writhe, doubled total linking numbers, Kauffman/Jones spreads, Jones polynomials of `hopfLinkPDCode` and `hopfLinkPDCode.mirror`, pairwise oriented Reidemeister inequivalence with each other and `2`-component unlinks, and `2`-crossing minimality.
- `TauCeti.OrientedPDCode.figureEightPDCode`: connectedness, planarity, alternation, reducedness, adequacy, loop/face/component counts, writhe `0`, Jones polynomial, self-dual Kauffman brackets, first Alexander ideal `(-T + 3 - T⁻¹)`, oriented and unoriented amphicheirality, unconditional `4`-crossing minimality, and inequivalence with the unknot and both trefoils.

**Literature-linked results**

- *theorem, exact match* — Standard benchmark computations of Jones polynomials, amphicheirality, and crossing minimality for the Hopf link and figure-eight knot 4_1. (5 declarations; Lickorish 1997)
- *theorem, exact match* — First Alexander ideal (-T + 3 - T⁻¹) of the figure-eight knot and classical link-equivalence separations for the Hopf link, trefoil, and figure-eight knot. (3 declarations; Rolfsen 1976)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Monoidal Laws, Congruence, Seifert Additivity, and Jones Formula for Disjoint Unions

`PaperLib.KnotTheory.PDCode.DisjointUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/DisjointUnion.lean) · 64 public theorems · 10 definitions · 1,079 lines

Symmetric monoidal unit, braiding, and associator laws of `disjointUnion` up to canonical index relabelling, congruence of all four diagram equivalence relations, Seifert circle additivity, and the Jones polynomial disjoint-union formula (`PDCode` and `OrientedPDCode`).

**Main declarations**

- `KnotTheory.PDCode.disjointUnionZeroLeftHalfEdgeEquiv`, `KnotTheory.PDCode.disjointUnionCommHalfEdgeEquiv`, `KnotTheory.PDCode.disjointUnionAssocHalfEdgeEquiv`: unit, braiding, and associator half-edge equivalences.
- `KnotTheory.PDCode.relabel_empty_disjointUnion`, `KnotTheory.PDCode.disjointUnion_empty`, `KnotTheory.PDCode.relabel_disjointUnion_comm`, `KnotTheory.PDCode.relabel_disjointUnion_assoc` (+ `KnotTheory.OrientedPDCode`): monoidal laws and equivalence corollaries.
- `KnotTheory.PDCode.RegularEquiv.disjointUnion`, `KnotTheory.PDCode.ReidemeisterEquiv.disjointUnion`, `KnotTheory.OrientedPDCode.RegularEquiv.disjointUnion`, `KnotTheory.OrientedPDCode.ReidemeisterEquiv.disjointUnion`: congruence under disjoint union.
- `KnotTheory.OrientedPDCode.seifertState_disjointUnion`, `KnotTheory.OrientedPDCode.stateLoopCount_seifertState_disjointUnion`, `KnotTheory.OrientedPDCode.card_seifertCircle_disjointUnion`, `KnotTheory.OrientedPDCode.jonesPolynomial_disjointUnion`: Seifert and Jones laws.

**Literature-linked results**

- *theorem, exact match* — Disjoint-union (split link) multiplicativity formula for the Jones polynomial. (1 declaration; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman 1990](https://doi.org/10.1090/s0002-9947-1990-0958895-7), *An Invariant of Regular Isotopy*


### Component Self-Writhe, Linking Numbers, Symmetries, and Blackboard Framing

`PaperLib.KnotTheory.PDCode.LinkingNumber.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/LinkingNumber/Basic.lean) · 90 public theorems · 16 definitions · 783 lines

Half-edge and crossing component projections, component self-writhe, over-crossing and doubled symmetric linking numbers, off-diagonal linking multisets, and total off-diagonal linking numbers on `TauCeti.OrientedPDCode`, together with the unconditional writhe partition, disjoint-union additivity, mirror/reversal symmetries, and blackboard framing on `FramedOrientedPDCode`.

**Main declarations**

- `OrientedPDCode.instDecidableEqCrossingComponent`, `OrientedPDCode.instFintypeCrossingComponent`: canonical decidable equality and finiteness on `CrossingComponent` (inducing `Component`).
- `OrientedPDCode.componentOfHalfEdge`, `overComponent`, `underComponent`, `disjointUnionOutgoingEquiv`, `disjointUnionComponentEquiv`, `reverseComponentEquiv`: component projections and canonical outgoing/component bijections.
- `OrientedPDCode.componentWrithe`, `totalSelfWrithe`, `overLinkingNumber`, `doubledLinkingNumber`, `doubledTotalLinkingNumber`, `overLinkingMultiset`, `doubledLinkingMultiset`.
- `OrientedPDCode.writhe_eq_totalSelfWrithe_add_doubledTotalLinkingNumber`, `finsum_*`, `totalSelfWrithe_disjointUnion`, `doubledTotalLinkingNumber_disjointUnion`, `overLinkingMultiset_eq_of_componentEquiv`, `doubledLinkingMultiset_eq_of_componentEquiv`.
- `OrientedPDCode.toBlackboardFramed`, `FramedOrientedPDCode.framing_eq_of_sameCycle`, `FramedOrientedPDCode.crossingComponentFraming`, `FramedOrientedPDCode.blackboardFramingShift`.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Regular-Isotopy and Reidemeister Invariance of Component Self-Writhe and Linking Numbers

`PaperLib.KnotTheory.PDCode.LinkingNumber.Invariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/LinkingNumber/Invariance.lean) · 25 public theorems · 6 definitions · 784 lines

Component-bijection transport of component self-writhe, over-crossing linking numbers, doubled symmetric linking numbers, off-diagonal linking multisets, total self-writhe, and doubled total linking number across all elementary oriented regular and Reidemeister moves, together with virtual chiral asymmetry and odd doubled linking on `TauCeti.OrientedPDCode.nonplanarOneCrossing`.

**Main declarations**

- `TauCeti.OrientedPDCode.totalSelfWrithe_adjoinCircle`, `totalSelfWrithe_relabel`, `totalSelfWrithe_rotateCrossing`, `totalSelfWrithe_insertClasp`, `totalSelfWrithe_insertCircleClasp`, `totalSelfWrithe_adjoinTwoCircleClasp`, `totalSelfWrithe_reidemeisterThree`.
- `TauCeti.OrientedPDCode.IsRegularMove` / `RegularEquiv`: `exists_componentEquiv_componentWrithe_and_overLinkingNumber`, `totalSelfWrithe_eq`.
- `TauCeti.OrientedPDCode.IsReidemeisterMove.exists_componentEquiv_overLinkingNumber`, `TauCeti.OrientedPDCode.IsReidemeisterMove.doubledTotalLinkingNumber_eq`, `TauCeti.OrientedPDCode.ReidemeisterEquiv.exists_componentEquiv_overLinkingNumber`, `TauCeti.OrientedPDCode.ReidemeisterEquiv.doubledTotalLinkingNumber_eq`, `TauCeti.OrientedPDCode.ReidemeisterEquiv.overLinkingMultiset_eq`, `TauCeti.OrientedPDCode.ReidemeisterEquiv.doubledLinkingMultiset_eq`.
- `TauCeti.OrientedPDCode.nonplanarOneCrossingOverComponent`, `TauCeti.OrientedPDCode.nonplanarOneCrossingUnderComponent`, `TauCeti.OrientedPDCode.nonplanarOneCrossingOverComponent_ne_underComponent`, `TauCeti.OrientedPDCode.overLinkingNumber_nonplanarOneCrossing_over_under`, `TauCeti.OrientedPDCode.overLinkingNumber_nonplanarOneCrossing_under_over`, `TauCeti.OrientedPDCode.doubledTotalLinkingNumber_nonplanarOneCrossing`, `TauCeti.OrientedPDCode.not_reidemeisterEquiv_nonplanarOneCrossing_mirror`, `TauCeti.OrientedPDCode.not_reidemeisterEquiv_nonplanarOneCrossing_unlink`.

**Literature-linked results**

- *theorem, exact match* — Reidemeister invariance of pairwise linking numbers, off-diagonal linking multisets, and total linking number. (3 declarations; Rolfsen 1976)
- *theorem, exact match* — Regular-isotopy invariance of component self-writhes and total self-writhe. (2 declarations; Kauffman 1990)
- *theorem, close match* — Asymmetric over/under linking numbers and odd doubled linking number on a non-planar virtual 1-crossing link diagram. (4 declarations; Kauffman 1999)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Kauffman 1990](https://doi.org/10.1090/s0002-9947-1990-0958895-7), *An Invariant of Regular Isotopy*; [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Low-Crossing Planar Knot Diagrams and Equivalence to the Unknot

`PaperLib.KnotTheory.PDCode.LowCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/LowCrossing.lean) · 8 public theorems · 1 definitions · 1,234 lines

Every spherical planar link diagram of one component with at most two crossings (`n ≤ 2`) presents the unknot. This module establishes the classification for both unoriented planar-diagram codes (`TauCeti.PDCode`) and oriented planar-diagram codes (`TauCeti.OrientedPDCode`).

**Main declarations**

- `TauCeti.PDCode.reidemeisterEquiv_unknot_of_zero`, `TauCeti.PDCode.reidemeisterEquiv_unknot_of_one`, `TauCeti.PDCode.exists_monogon_of_isPlanar_of_two`, `TauCeti.PDCode.reidemeisterEquiv_unknot_of_two`, `TauCeti.PDCode.reidemeisterEquiv_unknot_of_le_two`: unoriented Reidemeister equivalence to `(OrientedPDCode.unknot true).toPDCode` for all `n ≤ 2`.
- `TauCeti.OrientedPDCode.reidemeisterEquiv_unknot_false_true`, `TauCeti.OrientedPDCode.reidemeisterEquiv_unknot_iff`, `TauCeti.OrientedPDCode.reidemeisterEquiv_unknot_of_le_two`: oriented Reidemeister equivalence between the two crossing-free unknots on $S^2$ and to `unknot true` for all `n ≤ 2`.

**Literature-linked results**

- *theorem, exact match* — Every planar unoriented or oriented knot diagram with at most 2 crossings is Reidemeister equivalent to the unknot. (2 declarations; Reidemeister 1927)

**Sources**: [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Cromwell 2004](https://doi.org/10.1017/cbo9780511809767), *Knots and Links*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Standard Oriented Planar Diagrams of Odd Pretzel Knots

`PaperLib.KnotTheory.PDCode.PretzelDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/PretzelDiagram.lean) · 23 public theorems · 19 definitions · 1,492 lines

This module constructs the canonical oriented planar diagram code `pretzelPDCode p hp` of every odd pretzel knot $P(a_1, \dots, a_n)$ (`hp : PaperLib.KnotTheory.IsOddPretzel p`), and proves its exact combinatorial invariants: single-component knot property (`componentCount = 1`), spherical planarity (`IsPlanar`), crossing signs (`-Int.sign p[i]`), writhe (`-p.sum`), explicit Seifert circle classification `SeifertCircle ≃ Bool ⊕ (Σ i : Fin p.length, Fin (p[i].natAbs - 1))`, connected Seifert graph (`seifertComponentCount = 1`), signed-subgraph component counts $O_+(D)$ and $O_-(D)$, slice–Bennequin linear-combination evaluations, and explicit small-parameter evaluations.

**Main declarations**

- `TauCeti.OrientedPDCode.pretzelCrossingEquiv`, `pretzelPDCode`: crossing bijection and standard oriented PD-code of an odd pretzel knot `p : List ℤ` (`hp : PaperLib.KnotTheory.IsOddPretzel p`).
- `TauCeti.OrientedPDCode.pretzelPDCode_crossingSign`, `pretzelPDCode_writhe`, `pretzelPDCode_writhe_eq_negAbsSum_sub_posAbsSum`.
- `TauCeti.OrientedPDCode.pretzelPDCode_componentCount`, `pretzelPDCode_isConnected`, `pretzelPDCode_faceCount`, `pretzelPDCode_isPlanar`.
- `TauCeti.OrientedPDCode.PretzelSeifertIndex`, `pretzelSeifertCircleEquiv`, `pretzelPDCode_seifertCircleCount`, `pretzelPDCode_seifertComponentCount`, `pretzelPDCode_posSeifertComponentCount`, `pretzelPDCode_negSeifertComponentCount`.
- `TauCeti.OrientedPDCode.pretzelPDCode_bennequin_lower`, `pretzelPDCode_bennequin_upper`.
- `TauCeti.OrientedPDCode.pretzelPDCode_benchmark_one`, `pretzelPDCode_benchmark_one_negFive_negThree`, `pretzelPDCode_benchmark_trefoils`.

**Literature-linked results**

- *theorem, close match* — Planarity, single-component knot property, writhe, and Seifert circle count of standard odd pretzel knot diagrams. (4 declarations; Kawauchi 1996)
- *theorem, close match* — Exact signed Seifert-subgraph component counts O_+(D), O_-(D) and diagrammatic slice–Bennequin linear combinations on odd pretzel knot diagrams. (4 declarations; Lewark 2014)
- *theorem, close match* — Diagrammatic slice-genus / Rasmussen slice–Bennequin bounds evaluated on odd pretzel diagrams. (2 declarations; Lobb 2009)

**Sources**: [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Lewark 2014](https://doi.org/10.1016/j.aim.2014.04.003), *Rasmussen's spectral sequences and the slN -concordance invariants*; [Lobb 2009](https://doi.org/10.1016/j.aim.2009.06.001), *A slice genus lower bound from sl(n) Khovanov–Rozansky homology*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Planar Regions, Oriented Crossing Corners, and Reidemeister I / Symmetry Face Actions

`PaperLib.KnotTheory.PDCode.Region.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/Region/Basic.lean) · 68 public theorems · 25 definitions · 908 lines

This module lays the foundations for planar regions and oriented crossing corners on `TauCeti.OrientedPDCode n`. It equips `D.Face` with its computable `Fintype` instance, defines planar knot diagrams (`IsPlanarKnot`) and topological regions on $S^2$ (`DiagramRegion`), proves Reidemeister invariance of `IsPlanarKnot` and the $n + 2$ region count, defines the outgoing over-strand slot `overOutgoingSlot` and the four oriented corner faces `(cornerA, cornerB, cornerC, cornerD)`, proves the equivalence with `PDCode.IsNugatoryCrossing` and the mirror/reversal corner laws, and builds explicit face bijections and corner transport theorems for `relabel`, `rotateCrossing`, `reidemeisterOne`, and `adjoinKink`.

**Main declarations**

- `TauCeti.PDCode.instFintypeFace`, `TauCeti.PDCode.card_face_eq_faceCount`, `TauCeti.PDCode.faceCast`, `TauCeti.PDCode.faceLift`, `TauCeti.PDCode.faceEquivOfConj`, `TauCeti.PDCode.faceEquivOfPerm`.
- `TauCeti.OrientedPDCode.IsPlanarKnot`, `TauCeti.OrientedPDCode.IsPlanarKnot.isConnected_toPermutationTriple`, `TauCeti.OrientedPDCode.IsPlanarKnot.faceCount_eq`, `TauCeti.OrientedPDCode.IsPlanarKnot.crossinglessComponentCount_eq_one`, `TauCeti.OrientedPDCode.IsReidemeisterMove.isPlanarKnot_iff`, `TauCeti.OrientedPDCode.ReidemeisterEquiv.isPlanarKnot_iff`, `TauCeti.OrientedPDCode.DiagramRegion`, `TauCeti.OrientedPDCode.DiagramRegion.equivFace`, `TauCeti.OrientedPDCode.IsPlanarKnot.card_diagramRegion`.
- `TauCeti.OrientedPDCode.overOutgoingSlot`, `TauCeti.OrientedPDCode.cornerSlot`, `TauCeti.OrientedPDCode.cornerFace`, `TauCeti.OrientedPDCode.cornerA`, `TauCeti.OrientedPDCode.cornerB`, `TauCeti.OrientedPDCode.cornerC`, `TauCeti.OrientedPDCode.cornerD`, `TauCeti.OrientedPDCode.isNugatoryCrossing_iff_corners`, `TauCeti.OrientedPDCode.mirrorFaceEquiv`, `TauCeti.OrientedPDCode.reverseFaceEquiv`, `TauCeti.OrientedPDCode.cornerFace_mirror`, `TauCeti.OrientedPDCode.cornerFace_reverse`.
- `TauCeti.PDCode.relabelFaceEquiv`, `TauCeti.PDCode.rotateCrossingFaceEquiv`, `TauCeti.PDCode.reidemeisterOneMonogon`, `TauCeti.PDCode.reidemeisterOneFaceEquiv`, `TauCeti.PDCode.adjoinKinkFaceEquiv`, and their `OrientedPDCode` counterparts with exact corner-face equations (`cornerFace_relabel`, `cornerFace_rotateCrossing`, `cornerFace_reidemeisterOne_castSucc`, `corners_reidemeisterOne_last`, `cornerFace_adjoinKink_castSucc`, `corners_adjoinKink_last`).

**Literature-linked results**

- *theorem, exact match* — Euler-characteristic region count (n + 2 regions for an n-crossing planar knot diagram) and Reidemeister invariance of planar knot diagrams. (3 declarations; Cromwell 2004)

**Sources**: [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Cromwell 2004](https://doi.org/10.1017/cbo9780511809767), *Knots and Links*; [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Planar Regions and Oriented Corner Actions under Reidemeister II Clasps

`PaperLib.KnotTheory.PDCode.Region.Clasp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/Region/Clasp.lean) · 30 public theorems · 12 definitions · 980 lines

Explicit face bijections and oriented corner-face equations for Reidemeister II clasp insertions (`insertClasp` in both same-face and distinct-face regimes, and `insertCircleClasp`) on `TauCeti.PDCode` and `TauCeti.OrientedPDCode`.

**Main declarations**

- `TauCeti.PDCode.insertClaspBigon`, `TauCeti.PDCode.sameCycle_facePerm_insertClasp_inl`, `TauCeti.PDCode.face_insertClasp_new_slots`, `TauCeti.PDCode.insertClaspBigon_ne_face_old`, `TauCeti.PDCode.insertClaspSameFaceEquiv`, `TauCeti.PDCode.insertClaspSameFace_old_split`, `TauCeti.PDCode.face_insertClasp_eq_of_face_ne`, `TauCeti.PDCode.insertClaspMergeFaceEquiv`, `TauCeti.PDCode.face_ne_of_not_mem_orbit`, `TauCeti.PDCode.insertCircleClaspFaceEquiv`.
- `TauCeti.OrientedPDCode.insertClaspSameFaceEquiv`, `TauCeti.OrientedPDCode.insertClaspMergeFaceEquiv`, `TauCeti.OrientedPDCode.cornerSlot_insertClasp_castSucc_castSucc`, `TauCeti.OrientedPDCode.cornerFace_insertClasp_sameFace_castSucc_castSucc_of_ne`, `TauCeti.OrientedPDCode.cornerFace_insertClasp_sameFace_castSucc_castSucc_split`, `TauCeti.OrientedPDCode.cornerFace_insertClasp_merge_castSucc_castSucc`, `TauCeti.OrientedPDCode.corners_insertClasp_new`, `TauCeti.OrientedPDCode.cornerFace_insertClasp_eq_of_face_ne`, `TauCeti.OrientedPDCode.insertCircleClaspFaceEquiv`, `TauCeti.OrientedPDCode.cornerFace_insertCircleClasp_castSucc_castSucc`, `TauCeti.OrientedPDCode.cornerFace_insertCircleClasp_new_eq`.

**Literature-linked results**

- *theorem, close match* — Explicit complementary-region bijections and corner-face transport under Reidemeister II clasp insertions. (3 declarations; Reidemeister 1927)

**Sources**: [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Cromwell 2004](https://doi.org/10.1017/cbo9780511809767), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Reidemeister III Face Bijections, Triangle Corner Equations, and Diagram Witnesses

`PaperLib.KnotTheory.PDCode.Region.Triangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/Region/Triangle.lean) · 15 public theorems · 12 definitions · 839 lines

This module establishes the explicit face bijection `reidemeisterThreeFaceEquiv` and exact 12-slot corner-face dictionary (`reidemeisterThree_triangle_faces`, `cornerFace_reidemeisterThree_of_notMem`, `cornerSlot_reidemeisterThree_triangle`, `corners_reidemeisterThree_triangle`) for Reidemeister III moves on `TauCeti.PDCode` and `TauCeti.OrientedPDCode`.

**Main declarations**

- `TauCeti.PDCode.reidemeisterThreeFaceEquiv`, `TauCeti.PDCode.reidemeisterThreeFaceEquiv_face_of_notMem`, `TauCeti.PDCode.reidemeisterThree_triangle_faces`.
- `TauCeti.OrientedPDCode.reidemeisterThreeFaceEquiv`, `TauCeti.OrientedPDCode.cornerFace_reidemeisterThree_of_notMem`, `TauCeti.OrientedPDCode.cornerSlot_reidemeisterThree_triangle`, `TauCeti.OrientedPDCode.corners_reidemeisterThree_triangle`.
- `TauCeti.rightHandedTrefoilFaceEquiv`, `TauCeti.rightHandedTrefoilPDCode_corners`, `TauCeti.rightHandedTrefoilPDCode_mirror_corners`, `TauCeti.isPlanarKnot_rightHandedTrefoilPDCode`, `TauCeti.isPlanarKnot_unknot`, `TauCeti.isPlanarKnot_positiveKink`, `TauCeti.not_isPlanarKnot_empty`, `TauCeti.positiveKinkFaceEquiv`, `TauCeti.positiveKink_corners`, `TauCeti.positiveKink_corners_table`, `TauCeti.rightHandedTrefoilPDCode_opposite_corners_ne`.

**Literature-linked results**

- *theorem, close match* — Explicit complementary-region bijection and triangle corner-face transport under Reidemeister III moves. (3 declarations; Reidemeister 1927)

**Sources**: [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Cromwell 2004](https://doi.org/10.1017/cbo9780511809767), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Planar Regions and Oriented Corner Actions for Two-Circle Clasps

`PaperLib.KnotTheory.PDCode.Region.TwoCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/Region/TwoCircle.lean) · 7 public theorems · 3 definitions · 243 lines

Explicit `Fin 4` face bijections and oriented corner-face equations for the isolated two-circle clasp (`twoCircleClasp`) and disjoint two-circle clasp adjunction (`adjoinTwoCircleClasp`) on `TauCeti.PDCode` and `TauCeti.OrientedPDCode`.

**Main declarations**

- `TauCeti.PDCode.twoCircleClaspFaceEquiv`, `TauCeti.PDCode.twoCircleClaspFaceEquiv_apply`, `TauCeti.PDCode.face_twoCircleClasp_one`.
- `TauCeti.PDCode.adjoinTwoCircleClaspFaceEquiv`, `TauCeti.PDCode.adjoinTwoCircleClaspFaceEquiv_inl_face`, `TauCeti.PDCode.adjoinTwoCircleClaspFaceEquiv_inr`.
- `TauCeti.OrientedPDCode.cornerFace_twoCircleClasp_eq`, `TauCeti.OrientedPDCode.adjoinTwoCircleClaspFaceEquiv`, `TauCeti.OrientedPDCode.adjoinTwoCircleClaspFaceEquiv_inl_face`, `TauCeti.OrientedPDCode.cornerFace_adjoinTwoCircleClasp`.

**Literature-linked results**

- *theorem, close match* — Explicit region bijections and corner-face identities for isolated and disjoint two-circle Reidemeister II clasps. (3 declarations; Reidemeister 1927)

**Sources**: [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Cromwell 2004](https://doi.org/10.1017/cbo9780511809767), *Knots and Links*


### Unoriented Reidemeister Equivalence and Kauffman Regular Isotopy of PD-Codes

`PaperLib.KnotTheory.PDCode.RegularIsotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/RegularIsotopy.lean) · 117 public theorems · 6 definitions · 1,001 lines

Omitting the first Reidemeister move from ambient isotopy isolates Kauffman's *regular isotopy* of link diagrams, under which both the unnormalized Kauffman bracket and the oriented writhe are invariants.

**Main declarations**

- `TauCeti.PDCode.IsReidemeisterMove`, `TauCeti.PDCode.ReidemeisterEquiv`: canonical 8-constructor unoriented counterpart of `TauCeti.OrientedPDCode.IsReidemeisterMove` and generated equivalence.
- `TauCeti.PDCode.IsRegularMove`, `TauCeti.PDCode.IsRegularMove.elim`, `TauCeti.PDCode.RegularEquiv`: parity-preserving unoriented regular moves and regular isotopy.
- `TauCeti.PDCode.isPlanar_adjoinCircle`, `TauCeti.PDCode.ReidemeisterEquiv.isPlanar_iff`, `TauCeti.PDCode.ReidemeisterEquiv.componentCount_eq`, `TauCeti.PDCode.ReidemeisterEquiv.exists_kauffmanBracket_eq`, `TauCeti.PDCode.RegularEquiv.modEq_two`, `TauCeti.PDCode.RegularEquiv.even_iff`, `TauCeti.PDCode.RegularEquiv.kauffmanBracket_eq`: unoriented Reidemeister and regular invariants.
- `TauCeti.OrientedPDCode.IsRegularMove`, `TauCeti.OrientedPDCode.IsRegularMove.elim`, `TauCeti.OrientedPDCode.RegularEquiv`: oriented regular moves built directly on `TauCeti.OrientedPDCode.IsReidemeisterMove`, bridges, symmetries, and invariants.
- Strict separation and distinct-crossing witnesses for `positiveKink`, `kink`, `unknot`, `twoCircleClasp`, and their mirrors.

**Literature-linked results**

- *theorem, exact match* — Regular-isotopy invariance of the unnormalized Kauffman bracket and oriented crossing writhe. (3 declarations; Kauffman 1990)
- *theorem, exact match* — Kauffman bracket scaling under Reidemeister I and invariance of the normalized bracket and Jones polynomial. (3 declarations; Kauffman 1987)

**Sources**: [Kauffman 1990](https://doi.org/10.1090/s0002-9947-1990-0958895-7), *An Invariant of Regular Isotopy*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Seifert Graphs and Signed Smoothings of Oriented PD-Codes

`PaperLib.KnotTheory.PDCode.SeifertGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/SeifertGraph.lean) · 112 public theorems · 42 definitions · 1,095 lines

This module defines the Seifert graph $\Gamma(D)$ and its positive and negative subgraphs $\Gamma_+(D)$ and $\Gamma_-(D)$ for any oriented planar diagram code `D : TauCeti.OrientedPDCode n`, with connected-component counts $O(D)$, $O_+(D)$, and $O_-(D)$ (used in Lewark's slice–Bennequin inequality and signed-smoothing bounds). Vertices are `D.SeifertCircle`; each crossing `i : Fin n` joins the circles at opposite slots `0` and `2`, which coincide as an unordered pair with slots `1` and `3` (`seifertCircle_crossing_pair_eq`).

**Main declarations**

- `SimpleGraph.connectedComponentEquivOfLabels`, `natCard_connectedComponent_eq_of_labels`, `connectedComponentBotEquiv`, `connectedComponentSumEquiv`, `natCard_connectedComponent_sum`.
- `TauCeti.OrientedPDCode.seifertCircleCount`, `seifertCircle_crossing_pair_eq`, `seifertCircle_crossing_pair_eq_of_slot`.
- `TauCeti.OrientedPDCode.seifertGraph`, `posSeifertGraph`, `negSeifertGraph`, `posSeifertGraph_sup_negSeifertGraph`.
- `TauCeti.OrientedPDCode.seifertComponentCount`, `posSeifertComponentCount`, `negSeifertComponentCount`, bounds, sign-homogeneous evaluations, and labelling helpers.
- Graph isomorphisms and component-count laws for `mirror`, `reverse`, `relabel`, `rotateCrossing`, and `disjointUnion`.
- Benchmarks on `empty`, `unknot`, `positiveKink`, `rightHandedTrefoilPDCode`, mirrors, and `positiveKink.disjointUnion positiveKink.mirror`.

**Sources**: [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Cromwell 1989](https://doi.org/10.1112/jlms/s2-39.3.535), *Homogeneous links*; [Kawamura 2015](https://doi.org/10.1016/j.topol.2015.05.034), *An estimate of the Rasmussen invariant for links and the determination for certain links*; [Lewark 2014](https://doi.org/10.1016/j.aim.2014.04.003), *Rasmussen's spectral sequences and the slN -concordance invariants*; [Cromwell 2004](https://doi.org/10.1017/cbo9780511809767), *Knots and Links*


### Positive, Negative, Uniform-Sign, and Special Alternating Planar Diagram Codes

`PaperLib.KnotTheory.PDCode.SpecialAlternating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/SpecialAlternating.lean) · 70 public theorems · 5 definitions · 680 lines

Flags: 3 formalization caveats

This module develops positive, negative, uniform-sign, and special alternating oriented planar diagram codes (`TauCeti.OrientedPDCode`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Positive and negative diagrams**: `PaperLib.OrientedPDCode.IsPositiveDiagram` (`∀ i, D.crossingSign i = 1`) and `PaperLib.OrientedPDCode.IsNegativeDiagram` (`∀ i, D.crossingSign i = -1`), with decidability, mirror duality, orientation-reversal, relabelling, crossing-rotation, and disjoint-union laws, writhe formulas (`D.writhe = n` and `D.writhe = -n`), and Seifert-circle / signed-Seifert-graph specializations (`seifertCircleCount = allALoopCount` / `allBLoopCount`).
2. **Uniform-sign and special alternating diagrams**: `PaperLib.OrientedPDCode.IsUniformSign` (`IsPositiveDiagram D ∨ IsNegativeDiagram D`, equivalently constant Seifert state so that Seifert's algorithm produces the all-`A` or all-`B` smoothing), `PaperLib.OrientedPDCode.IsUniformSignAlternating` (`IsUniformSign D ∧ D.toPDCode.IsAlternating`), and `PaperLib.OrientedPDCode.IsSpecialAlternating` (`D.toPDCode.IsPlanar ∧ KnotTheory.TaitGraph.IsNonSplitDiagram D.toPDCode ∧ IsUniformSign D ∧ D.toPDCode.IsAlternating`), together with mirroring into a positive alternating diagram (`IsSpecialAlternating.isPositiveDiagram_or_mirror`). In classical knot theory (Murasugi 1958; Crowell 1959; Burde–Zieschang 2003), a diagram is *special* when no Seifert circle separates other Seifert circles; on non-split planar alternating diagrams this coincides with uniform crossing sign (`IsUniformSign`, constant Seifert state), while diverging on non-alternating, non-planar, or split diagrams.
3. **Benchmarks and sharpness counterexamples**: positive witnesses on `rightHandedTrefoilPDCode`, `rightHandedTrefoilPDCode.mirror`, and `hopfLinkPDCode`; figure-eight sharpness (`figureEightPDCode` is alternating and reduced, yet neither uniform-sign nor special alternating); non-planar sharpness (`toroidalGridLink` is connected and `IsUniformSignAlternating`, yet non-planar and not special alternating); and split sharpness (`hopfLinkPDCode.disjointUnion hopfLinkPDCode.mirror` is alternating, yet fails `IsUniformSign` and `IsSpecialAlternating`).

**Main definitions**

- `PaperLib.OrientedPDCode.IsPositiveDiagram`: oriented PD-code whose crossings all have sign `+1`.
- `PaperLib.OrientedPDCode.IsNegativeDiagram`: oriented PD-code whose crossings all have sign `-1`.
- `PaperLib.OrientedPDCode.IsUniformSign`: oriented PD-code that is either positive or negative (equivalently, constant Seifert state).
- `PaperLib.OrientedPDCode.IsUniformSignAlternating`: uniform-sign oriented PD-code whose underlying unoriented PD-code is alternating.
- `PaperLib.OrientedPDCode.IsSpecialAlternating`: planar, non-split, uniform-sign, alternating oriented PD-code (coinciding on non-split planar alternating diagrams with classical Seifert-circle non-separation).

**Main results**

- `PaperLib.OrientedPDCode.isPositiveDiagram_mirror_iff`, `PaperLib.OrientedPDCode.isNegativeDiagram_mirror_iff`, `PaperLib.OrientedPDCode.isUniformSign_mirror_iff`, `PaperLib.OrientedPDCode.isUniformSignAlternating_mirror_iff`, `PaperLib.OrientedPDCode.isSpecialAlternating_mirror_iff`: mirror-reflection laws.
- `PaperLib.OrientedPDCode.isPositiveDiagram_reverse_iff`, `PaperLib.OrientedPDCode.isPositiveDiagram_relabel_iff`, `PaperLib.OrientedPDCode.isPositiveDiagram_rotateCrossing_iff`, `PaperLib.OrientedPDCode.isPositiveDiagram_disjointUnion_iff`: orientation-reversal, relabelling, crossing-rotation, and disjoint-union laws (with negative, uniform-sign, uniform-sign alternating, and special alternating variants).
- `PaperLib.OrientedPDCode.IsPositiveDiagram.writhe_eq`, `PaperLib.OrientedPDCode.IsNegativeDiagram.writhe_eq`, `PaperLib.OrientedPDCode.not_isPositiveDiagram_and_isNegativeDiagram_of_pos`: writhe formulas and mutual exclusivity for `0 < n`.
- `PaperLib.OrientedPDCode.isUniformSign_iff_seifertState_const`, `PaperLib.OrientedPDCode.IsPositiveDiagram.seifertCircleCount_eq_allALoopCount`, `PaperLib.OrientedPDCode.IsNegativeDiagram.seifertCircleCount_eq_allBLoopCount`, `PaperLib.OrientedPDCode.IsUniformSign.seifertCircleCount_eq_allALoopCount_or_allBLoopCount`, `PaperLib.OrientedPDCode.IsUniformSignAlternating.isPositiveDiagram_or_mirror`, `PaperLib.OrientedPDCode.IsSpecialAlternating.isPositiveDiagram_or_mirror`: Seifert-state characterization, extremal circle counts, and positive alternating mirror normalization.
- `PaperLib.OrientedPDCode.isSpecialAlternating_rightHandedTrefoilPDCode`, `PaperLib.OrientedPDCode.isSpecialAlternating_mirror_rightHandedTrefoilPDCode`, `PaperLib.OrientedPDCode.isSpecialAlternating_hopfLinkPDCode`, `PaperLib.OrientedPDCode.not_isUniformSign_figureEightPDCode`, `PaperLib.OrientedPDCode.not_isSpecialAlternating_figureEightPDCode`, `PaperLib.OrientedPDCode.isUniformSignAlternating_toroidalGridLink`, `PaperLib.OrientedPDCode.not_isSpecialAlternating_toroidalGridLink`, `PaperLib.OrientedPDCode.not_isUniformSign_hopfLink_disjointUnion_mirror`, `PaperLib.OrientedPDCode.not_isSpecialAlternating_hopfLink_disjointUnion_mirror`: benchmarks and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Uniform-sign and uniform-sign alternating diagrams, and characterization of uniform crossing sign by constancy of the Seifert smoothing state (all-A or all-B smoothing). (4 declarations; Crowell 1959)

**Sources**: [Murasugi 1958](https://doi.org/10.2969/jmsj/01010094), *On the genus of the alternating knot, I.*; [Crowell 1959](https://doi.org/10.2307/1970181), *Genus of alternating link types*; [Cromwell 1989](https://doi.org/10.1112/jlms/s2-39.3.535), *Homogeneous links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Weighted Cycle Polynomials and Consolidated Tait-Graph Sums

`PaperLib.KnotTheory.PDCode.TaitGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/TaitGraph/Basic.lean) · 86 public theorems · 8 definitions · 951 lines

Flags: 2 formalization caveats

This module defines the weighted Tait-graph cycle polynomials (`KnotTheory.TaitGraph.Oriented.cbPoly`, `KnotTheory.TaitGraph.Oriented.cwPoly`), the ordered $CWR_k$ pair (`KnotTheory.TaitGraph.Oriented.cwrPair`), and the unordered $WRP$ pair (`KnotTheory.TaitGraph.Oriented.wrpSet`) for alternating oriented planar diagram codes (`TauCeti.OrientedPDCode`). It proves isomorphism transport for weighted edge and simple-cycle sums (`SimpleGraph.Iso.sum_edgeFinset`, `SimpleGraph.Iso.sum_cyclesOfLength`), specialization of $CB_k$ and $CW_k$ at $(w, r) = (1, 1)$ to unoriented $k$-cycle counts for $k > 2$, equivalence of polynomial vanishing with cycle-count vanishing, bipartite odd-cycle vanishing, and diagram symmetry laws under `mirror`, `reverse`, `relabel`, and `rotateCrossing`, all under standard Lean axioms.

**Main declarations**

- `SimpleGraph.Iso.sum_edgeFinset`, `SimpleGraph.Iso.sum_cyclesOfLength`.
- `KnotTheory.TaitGraph.Oriented.cbPoly`, `KnotTheory.TaitGraph.Oriented.cwPoly`, `KnotTheory.TaitGraph.Oriented.cwrPair`, `KnotTheory.TaitGraph.Oriented.wrpSet`.
- `KnotTheory.TaitGraph.Oriented.cwrSqSubst_cbPoly_two`, `KnotTheory.TaitGraph.Oriented.cwrSqSubst_cwPoly_two`.
- `KnotTheory.TaitGraph.Oriented.eval_one_cbPoly_of_two_lt`, `KnotTheory.TaitGraph.Oriented.eval_one_cwPoly_of_two_lt`, `KnotTheory.TaitGraph.Oriented.cbPoly_eq_zero_iff_cycleCount_eq_zero`, `KnotTheory.TaitGraph.Oriented.cwPoly_eq_zero_iff_cycleCount_eq_zero`, `KnotTheory.TaitGraph.Oriented.cbPoly_eq_zero_of_isBipartite_of_odd`, `KnotTheory.TaitGraph.Oriented.cwPoly_eq_zero_of_isBipartite_of_odd`.
- `KnotTheory.TaitGraph.Oriented.cbPoly_mirror`, `KnotTheory.TaitGraph.Oriented.cwPoly_mirror`, `KnotTheory.TaitGraph.Oriented.cwrPair_mirror`, `KnotTheory.TaitGraph.Oriented.wrpSet_mirror`, `KnotTheory.TaitGraph.Oriented.cwrPair_reverse`, `KnotTheory.TaitGraph.Oriented.cwrPair_relabel`, `KnotTheory.TaitGraph.Oriented.cwrPair_rotateCrossing`.

**Literature-linked results**

- *theorem, exact match* — Specialization of CB_k and CW_k at (w, r) = (1, 1) to simple k-cycle counts (k > 2) and mirror/reversal symmetries. (4 declarations; Jabłonowski 2024)

**Sources**: [Jabłonowski 2024](https://doi.org/10.1142/s0218216524500524), *CWR sequence of invariants of alternating links and its properties*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Explicit Evaluations on Trefoil and Nugatory Kink Diagrams

`PaperLib.KnotTheory.PDCode.TaitGraph.Benchmarks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/TaitGraph/Benchmarks.lean) · 11 public theorems · 6 definitions · 679 lines

This module computes the consolidated black and white Tait graphs, edge weights, $CB_k$ and $CW_k$ polynomials, $WRP$ unordered pair, and mirror values on `TauCeti.rightHandedTrefoilPDCode`, and records the length-`2` evaluations `KnotTheory.cbPoly_positiveKink_two` (`0`) and `KnotTheory.cwPoly_positiveKink_two` (`cwrW`) on `TauCeti.OrientedPDCode.positiveKink` (which is alternating but not reduced), all under standard Lean axioms.

**Main declarations**

- `KnotTheory.rightHandedTrefoilBlackFaceEquiv`, `KnotTheory.rightHandedTrefoilWhiteFaceEquiv`.
- `KnotTheory.cbPoly_rightHandedTrefoilPDCode_two`, `KnotTheory.cbPoly_rightHandedTrefoilPDCode_three`, `KnotTheory.cbPoly_rightHandedTrefoilPDCode_of_three_lt`, `KnotTheory.cwPoly_rightHandedTrefoilPDCode_two`, `KnotTheory.cwPoly_rightHandedTrefoilPDCode_of_two_lt`, `KnotTheory.wrpSet_rightHandedTrefoilPDCode`.
- `KnotTheory.cbPoly_mirror_rightHandedTrefoilPDCode_two`, `KnotTheory.cwPoly_mirror_rightHandedTrefoilPDCode_two`, `KnotTheory.cwPoly_mirror_rightHandedTrefoilPDCode_three`.
- `KnotTheory.cbPoly_positiveKink_two`, `KnotTheory.cwPoly_positiveKink_two`.

**Literature-linked results**

- *theorem, exact match* — Explicit evaluations of CB_k, CW_k, and WRP on the right-handed and left-handed trefoil diagrams and on the non-reduced positive kink. (6 declarations; Jabłonowski 2024)

**Sources**: [Jabłonowski 2024](https://doi.org/10.1142/s0218216524500524), *CWR sequence of invariants of alternating links and its properties*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Alternating Checkerboard Coloring and Consolidated Tait Graphs

`PaperLib.KnotTheory.PDCode.TaitGraph.Checkerboard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/TaitGraph/Checkerboard.lean) · 100 public theorems · 52 definitions · 1,150 lines

This module constructs the alternating checkerboard coloring (`KnotTheory.TaitGraph.faceIsOver`), black and white face vertex types (`KnotTheory.TaitGraph.BlackFace`, `KnotTheory.TaitGraph.WhiteFace`), diagram non-splitness (`KnotTheory.TaitGraph.IsNonSplitDiagram`), crossing incidence pairs (`KnotTheory.TaitGraph.blackCrossingFaces`, `KnotTheory.TaitGraph.whiteCrossingFaces`), and simple consolidated Tait graphs (`KnotTheory.TaitGraph.blackTaitGraph`, `KnotTheory.TaitGraph.whiteTaitGraph`) for alternating planar diagram codes (`TauCeti.PDCode`), together with symmetry transport and graph isomorphisms under `mirror`, `relabel`, and `rotateCrossing`, all proved under standard Lean axioms.

**Main declarations**

- `KnotTheory.TaitGraph.mirrorFaceEquiv`, `KnotTheory.TaitGraph.faceIsOver`.
- `KnotTheory.TaitGraph.BlackFace`, `KnotTheory.TaitGraph.WhiteFace`.
- `KnotTheory.TaitGraph.IsNonSplitDiagram`, `KnotTheory.TaitGraph.IsNonSplitDiagram.of_componentCount_le_one`, `KnotTheory.TaitGraph.isNonSplitDiagram_mirror_iff`, `KnotTheory.TaitGraph.isNonSplitDiagram_relabel_iff`, `KnotTheory.TaitGraph.isNonSplitDiagram_rotateCrossing_iff`.
- `KnotTheory.TaitGraph.blackCrossingFaces`, `KnotTheory.TaitGraph.whiteCrossingFaces`, `KnotTheory.TaitGraph.isNugatoryCrossing_iff_isDiag_crossingFaces`.
- `KnotTheory.TaitGraph.blackTaitGraph`, `KnotTheory.TaitGraph.whiteTaitGraph`.
- `KnotTheory.TaitGraph.mirrorBlackTaitGraphIso`, `KnotTheory.TaitGraph.mirrorWhiteTaitGraphIso`, `KnotTheory.TaitGraph.relabelBlackTaitGraphIso`, `KnotTheory.TaitGraph.relabelWhiteTaitGraphIso`, `KnotTheory.TaitGraph.rotateCrossingBlackTaitGraphIso`, `KnotTheory.TaitGraph.rotateCrossingWhiteTaitGraphIso`.

**Sources**: [Thistlethwaite 1987](https://doi.org/10.1016/0040-9383(87)90003-6), *A spanning tree expansion of the Jones polynomial*; [Jabłonowski 2024](https://doi.org/10.1142/s0218216524500524), *CWR sequence of invariants of alternating links and its properties*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Reidemeister Invariance of Weighted Tait-Graph Cycle Polynomials

`PaperLib.KnotTheory.PDCode.TaitGraph.Invariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/TaitGraph/Invariance.lean) · 9 public theorems · 0 definitions · 286 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module declares the canonical literature megatheorem `PaperLib.KnotTheory.PDCode.TaitGraph.cwrPair_eq_of_reidemeisterEquiv` (Jabłonowski 2024; Menasco 1984; Menasco–Thistlethwaite 1993) establishing Reidemeister invariance of the ordered weighted Tait-graph polynomial sequence $CWR_k(D; w, r) = (CB_k(D; w, r), CW_k(D; w, r))$ across non-split reduced planar alternating oriented diagram codes, derives its `@[megatheorem_corollary]` consequences (`cbPoly_eq_of_reidemeisterEquiv`, `cwPoly_eq_of_reidemeisterEquiv`, `wrpSet_eq_of_reidemeisterEquiv`, `writhe_eq_of_reidemeisterEquiv`, and `IsPlanarKnot` specializations), and proves three unmarked theorems strictly under standard Lean axioms:

1. `PaperLib.KnotTheory.PDCode.TaitGraph.cwrPair_eq_of_reidemeisterEquiv_of_zero`: unconditional crossing-free base case (`n₁ = 0`) deduced from Kauffman–Murasugi–Thistlethwaite crossing-minimality.
2. `PaperLib.KnotTheory.PDCode.TaitGraph.exists_not_isReduced_cwrPair_ne`: sharpness of the `IsReduced` hypothesis witnessed by `OrientedPDCode.unknot true` (`CWR_2 = (0, 0)`) and `OrientedPDCode.positiveKink` (`CWR_2 = (0, w)`).
3. `PaperLib.KnotTheory.PDCode.TaitGraph.cwrPair_rightHandedTrefoilPDCode_ne_mirror`: chirality separation of the right-handed and left-handed trefoil diagrams at `k = 2` (`(3w, w^3) ≠ (r^3, 3r)`).

**Megatheorems (literature results taken as axioms)**

- `cwrPair_eq_of_reidemeisterEquiv` — Reidemeister invariance of the $CWR$ sequence on non-split reduced planar alternating diagrams [Jabłonowski 2024]

**Main declarations**

- `PaperLib.KnotTheory.PDCode.TaitGraph.cwrPair_eq_of_reidemeisterEquiv` (`@[megatheorem]`).
- `PaperLib.KnotTheory.PDCode.TaitGraph.cbPoly_eq_of_reidemeisterEquiv`, `PaperLib.KnotTheory.PDCode.TaitGraph.cwPoly_eq_of_reidemeisterEquiv`, `PaperLib.KnotTheory.PDCode.TaitGraph.wrpSet_eq_of_reidemeisterEquiv`, `PaperLib.KnotTheory.PDCode.TaitGraph.writhe_eq_of_reidemeisterEquiv`, `PaperLib.KnotTheory.PDCode.TaitGraph.IsPlanarKnot.cwrPair_eq_of_reidemeisterEquiv`, `PaperLib.KnotTheory.PDCode.TaitGraph.IsPlanarKnot.wrpSet_eq_of_reidemeisterEquiv` (`@[megatheorem_corollary]`).
- `PaperLib.KnotTheory.PDCode.TaitGraph.cwrPair_eq_of_reidemeisterEquiv_of_zero`, `PaperLib.KnotTheory.PDCode.TaitGraph.exists_not_isReduced_cwrPair_ne`, `PaperLib.KnotTheory.PDCode.TaitGraph.cwrPair_rightHandedTrefoilPDCode_ne_mirror` (proved under standard Lean axioms).

**Literature-linked results**

- *theorem, exact match* — Megatheorem stating Reidemeister invariance of the ordered weighted Tait-graph cycle polynomial sequence CWR_k(D; w, r) across non-split reduced planar alternating oriented diagrams. (1 declaration; Jabłonowski 2024)
- *theorem, close match* — Tait flyping conjecture (classification of reduced alternating link diagrams up to flypes), which underlies Reidemeister invariance of CWR_k and writhe. (2 declarations; Menasco & Thistlethwaite 1993)
- *theorem, close match* — Menasco's theorem characterizing split alternating links via disconnected alternating diagrams, paired with Menasco–Thistlethwaite (1993). (1 declaration; Menasco 1984)

**Sources**: [Jabłonowski 2024](https://doi.org/10.1142/s0218216524500524), *CWR sequence of invariants of alternating links and its properties*; [Menasco & Thistlethwaite 1993](https://doi.org/10.2307/2946636), *The classification of alternating links*; [Menasco 1984](https://doi.org/10.1016/0040-9383(84)90023-5), *Closed incompressible surfaces in alternating knot and link complements*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Matrix Trace Identities and Crossing-Number and Writhe Recovery

`PaperLib.KnotTheory.PDCode.TaitGraph.Trace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/TaitGraph/Trace.lean) · 16 public theorems · 0 definitions · 629 lines

This module proves the matrix trace identities at lengths `2` and `3`, $2 \cdot CB_2(D) = \mathrm{tr}(\overline A_B(D) A_B(D))$ and $6 \cdot CB_3(D) = \mathrm{tr}(\overline A_B(D)^3)$ (together with their white Tait-graph analogues), and proves exact crossing-number and writhe recovery from $(\partial_w \pm \partial_r) CB_2|_{w=r=1}$ and $(\partial_w \pm \partial_r) CW_2|_{w=r=1}$ on reduced alternating diagrams, all under standard Lean axioms.

**Main declarations**

- `KnotTheory.TaitGraph.Oriented.two_mul_cbPoly_two_eq_trace`, `KnotTheory.TaitGraph.Oriented.two_mul_cwPoly_two_eq_trace`.
- `KnotTheory.TaitGraph.Oriented.six_mul_cbPoly_three_eq_trace`, `KnotTheory.TaitGraph.Oriented.six_mul_cwPoly_three_eq_trace`.
- `KnotTheory.TaitGraph.Oriented.eval_pderiv_add_cbPoly_two`, `KnotTheory.TaitGraph.Oriented.eval_pderiv_sub_cbPoly_two`, `KnotTheory.TaitGraph.Oriented.eval_pderiv_add_cwPoly_two`, `KnotTheory.TaitGraph.Oriented.eval_pderiv_sub_cwPoly_two`.

**Literature-linked results**

- *theorem, exact match* — Matrix trace identities expressing 2*CB_2, 2*CW_2, 6*CB_3, and 6*CW_3 in terms of the weighted Tait-graph adjacency matrices. (4 declarations; Jabłonowski 2024)
- *theorem, exact match* — Exact crossing-number and writhe recovery on reduced alternating diagrams from partial derivatives (d_w ± d_r) CB_2 and CW_2 evaluated at (w, r) = (1, 1). (4 declarations; Jabłonowski 2024)

**Sources**: [Jabłonowski 2024](https://doi.org/10.1142/s0218216524500524), *CWR sequence of invariants of alternating links and its properties*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Crossing Weights, Consolidated Edge Weights, and Weighted Adjacency Matrices

`PaperLib.KnotTheory.PDCode.TaitGraph.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/TaitGraph/Weights.lean) · 107 public theorems · 45 definitions · 1,421 lines

This module defines the crossing-weight variables (`KnotTheory.cwrW`, `KnotTheory.cwrR`), the squaring endomorphism (`KnotTheory.cwrSqSubst`) on $\mathbb{Z}[w, r]$, the crossing and consolidated Tait-graph edge weights (`KnotTheory.TaitGraph.Oriented.crossingWeight`, `KnotTheory.TaitGraph.Oriented.blackEdgeWeight`, `KnotTheory.TaitGraph.Oriented.whiteEdgeWeight`), and the weighted adjacency matrices (`KnotTheory.TaitGraph.Oriented.blackWeightedAdjMatrix`, `KnotTheory.TaitGraph.Oriented.whiteWeightedAdjMatrix`) for alternating oriented planar diagram codes (`TauCeti.OrientedPDCode`), together with monic evaluation at $(1, 1)$, squaring formulas, and symmetry transport under `mirror`, `reverse`, `relabel`, and `rotateCrossing`, proved under standard Lean axioms.

**Main declarations**

- `KnotTheory.cwrW`, `KnotTheory.cwrR`, `KnotTheory.cwrSqSubst`.
- `KnotTheory.TaitGraph.Oriented.crossingWeight`, `KnotTheory.TaitGraph.Oriented.eval_one_crossingWeight`, `KnotTheory.TaitGraph.Oriented.cwrSqSubst_crossingWeight`.
- `KnotTheory.TaitGraph.Oriented.blackEdgeWeight`, `KnotTheory.TaitGraph.Oriented.whiteEdgeWeight`, `KnotTheory.TaitGraph.Oriented.eval_one_blackEdgeWeight`, `KnotTheory.TaitGraph.Oriented.eval_one_whiteEdgeWeight`, `KnotTheory.TaitGraph.Oriented.cwrSqSubst_blackEdgeWeight`, `KnotTheory.TaitGraph.Oriented.cwrSqSubst_whiteEdgeWeight`.
- `KnotTheory.TaitGraph.Oriented.blackWeightedAdjMatrix`, `KnotTheory.TaitGraph.Oriented.whiteWeightedAdjMatrix`.
- `KnotTheory.TaitGraph.Oriented.mirrorBlackTaitGraphIso`, `KnotTheory.TaitGraph.Oriented.mirrorWhiteTaitGraphIso`, `KnotTheory.TaitGraph.Oriented.reverseBlackTaitGraphIso`, `KnotTheory.TaitGraph.Oriented.reverseWhiteTaitGraphIso`, `KnotTheory.TaitGraph.Oriented.relabelBlackTaitGraphIso`, `KnotTheory.TaitGraph.Oriented.relabelWhiteTaitGraphIso`, `KnotTheory.TaitGraph.Oriented.rotateCrossingBlackTaitGraphIso`, `KnotTheory.TaitGraph.Oriented.rotateCrossingWhiteTaitGraphIso`.

**Sources**: [Jabłonowski 2024](https://doi.org/10.1142/s0218216524500524), *CWR sequence of invariants of alternating links and its properties*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Virtual Planar Diagram Codes and Semiarc Alexander Numberings

`PaperLib.KnotTheory.PDCode.VirtualDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PDCode/VirtualDiagram.lean) · 30 public theorems · 18 definitions · 508 lines

This module defines virtual oriented planar diagram codes `PaperLib.KnotTheory.VirtualPDCode n` as oriented planar diagram codes equipped with a classical/virtual crossing partition `isVirtual : Fin n → Bool`. From each virtual diagram code `D`, we extract its finite types of oriented arcs `D.Arc`, semiarcs `D.Semiarc`, classical crossings `D.ClassicalCrossing`, virtual crossings `D.VirtualCrossing`, and its canonical classical biquandle diagram `D.toOrientedDiagram : PaperLib.Biquandle.OrientedDiagram`.

**Main declarations**

- `PaperLib.KnotTheory.VirtualPDCode`: oriented planar diagram code with a classical/virtual crossing flag.
- `PaperLib.KnotTheory.VirtualPDCode.Arc`, `PaperLib.KnotTheory.VirtualPDCode.arcOf`, `PaperLib.KnotTheory.VirtualPDCode.Semiarc`, `PaperLib.KnotTheory.VirtualPDCode.semiarcOf`: oriented arcs and semiarcs of a virtual PD-code with edge-pair invariance.
- `PaperLib.KnotTheory.VirtualPDCode.ClassicalCrossing`, `PaperLib.KnotTheory.VirtualPDCode.VirtualCrossing`, `PaperLib.KnotTheory.VirtualPDCode.classicalInc`, `PaperLib.KnotTheory.VirtualPDCode.virtLeftIn`, `PaperLib.KnotTheory.VirtualPDCode.virtLeftOut`, `PaperLib.KnotTheory.VirtualPDCode.virtRightOut`, `PaperLib.KnotTheory.VirtualPDCode.virtRightIn`, `PaperLib.KnotTheory.VirtualPDCode.toOrientedDiagram`: crossing incidences and the induced `PaperLib.Biquandle.OrientedDiagram`.
- `PaperLib.KnotTheory.VirtualPDCode.semiarcAlexanderNumber`, `PaperLib.KnotTheory.VirtualPDCode.semiarcAlexanderNumber_classical_pos`, `PaperLib.KnotTheory.VirtualPDCode.semiarcAlexanderNumber_classical_neg`, `PaperLib.KnotTheory.VirtualPDCode.semiarcAlexanderNumber_virt`, `PaperLib.KnotTheory.VirtualPDCode.exists_isAlexanderNumbering`: semiarc Alexander numbers, crossing jump laws, and existence on planar virtual PD-codes.
- `PaperLib.KnotTheory.VirtualPDCode.underlyingBraidWord`, `PaperLib.KnotTheory.VirtualPDCode.ofVirtualBraidWord`, `PaperLib.KnotTheory.VirtualPDCode.isPlanar_ofVirtualBraidWord`, `PaperLib.KnotTheory.VirtualPDCode.virtualTrefoilPDCode`, `PaperLib.KnotTheory.VirtualPDCode.nonplanarOneCrossingVirtual`: virtual braid closure PD-codes, planar virtual trefoil, and non-planar one-crossing virtual witness.

**Literature-linked results**

- *theorem, broader than source* — Existence of Alexander numberings for planar virtual PD-codes and lifted semiarc unit-jump laws at classical and virtual crossings. (5 declarations; Alexander 1928)

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Fenn, Jordan-Santana & Kauffman 2004](https://doi.org/10.1016/j.topol.2004.06.008), *Biquandles and virtual links*; [Kauffman & Manturov 2005](https://doi.org/10.4064/fm188-0-6), *Virtual biquandles*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*


