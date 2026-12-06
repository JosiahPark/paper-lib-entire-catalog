# Vassiliev

Area `PaperLib.KnotTheory.Vassiliev` of DeepMind's PaperLib: 16 modules, 383 public theorems, 233 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarNatanChordSTUJacobi/ChordDiagramFourTermSTUGlNWeightSystem` | 52 | Bar-Natan Chord Diagrams, Graded Hopf Antipode, and Lie Casimir Weight Systems |
| `BarNatanChordSTUJacobi/JacobiDiagram` | 4 | Unitrivalent Jacobi Diagrams, AS/STU/IHX Relations, and Bar-Natan's Theorem |
| `ChmutovDuzhinHopfLie/ChordDiagramHopf` | 44 | Bar-Natan's Chord Diagram Hopf Algebra and its Deframed Quotient |
| `ChmutovDuzhinHopfLie/ChordSplitting` | 19 | Chord-Subset Splitting and Coproduct Laws |
| `ChmutovDuzhinHopfLie/ChordSplittingCoassoc` | 1 | Coassociativity of Chord-Subset Splitting |
| `ChmutovDuzhinHopfLie/ConwaySkeinCoefficients` | 18 | Conway Skein Coefficients, Finite-Type Invariants, and Braid Linking |
| `ChmutovDuzhinHopfLie/DiagramConnectedSum` | 8 | Chord Diagram Connected Sum and Endpoint-Sliding `(4T)` Invariance |
| `ChmutovDuzhinHopfLie/FourTermBasics` | 26 | Vassiliev Quotient Lifting, Low-Degree Chord Diagrams, and Matching Connected Sum |
| `ChmutovDuzhinHopfLie/FourTermSplit` | 1 | Four-Term Invariance of Chord-Subset Splitting |
| `ChmutovDuzhinHopfLie/HopfPrimitiveConway` | 17 | Chord Diagram Hopf Algebras, Milnor-Moore Decomposition, Conway `c_2`, and `so_N` Weights |
| `ChmutovDuzhinHopfLie/MarkovLinkingCasson` | 35 | Markov Linking Number, Low-Degree Conway Coefficients, and the Braided Casson Invariant |
| `ChmutovDuzhinHopfLie/OrthogonalTraceWeights` | 20 | Orthogonal Lie Algebra `so_N` Trace Weight Systems |
| `ChordDiagramFourTerm/VassilievFiltrationKontsevichWeightSystem` | 71 | Vassiliev Filtration, Unframed Chord Algebra, and Quadratic Lie Weight Systems |
| `LieAlgebraWeightSl2SoN/CasimirWheelWeight` | 28 | $\mathfrak{gl}_N$ and $\mathfrak{sl}_2$ Casimir Weights, Chain Wheels, and Degree-2 Casson |
| `LieAlgebraWeightSl2SoN/ChordDiagramDeframing` | 11 | Hopf-Algebra Deframing Projection and One-Term Annihilation on Chord Diagrams |
| `LieAlgebraWeightSl2SoN/MetrizedLieWeight` | 28 | Metrized Lie Algebra Weight Systems, Casimir Operator, and Four-Term Relations |

### Bar-Natan Chord Diagrams, Graded Hopf Antipode, and Lie Casimir Weight Systems

`PaperLib.KnotTheory.Vassiliev.BarNatanChordSTUJacobi.ChordDiagramFourTermSTUGlNWeightSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/BarNatanChordSTUJacobi/ChordDiagramFourTermSTUGlNWeightSystem.lean) · 52 public theorems · 39 definitions · 1,311 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): `FramedChordAlgebra`/`UnframedChordAlgebra`, connected-sum/coproduct/tensor-valued Takeuchi antipode, `MetrizedLieAlgebra` Casimir weight systems (`gl_N`, `sl_2`), and degree-`2` uniqueness (unitrivalent `JacobiDiagram` and `AS`/`STU`/`IHX` live in sibling `JacobiDiagram`).

**Public declarations** (extracted from source; the module docstring lists none)

`emptyChordDiagram`, `singleChordDiagram`, `parallelTwoChordDiagram`, `crossedTwoChordDiagram`, `HasIsolatedChord`, `hasIsolatedChord_mk_iff`, `not_hasIsolatedChord_empty`, `hasIsolatedChord_single`, `hasIsolatedChord_parallelTwo`, `not_hasIsolatedChord_crossedTwo`, `parallelTwoChordDiagram_ne_crossedTwoChordDiagram`, `eq_emptyChordDiagram`, `eq_singleChordDiagram`, `eq_parallel_or_crossed`, `card_chordDiagram_zero`, `card_chordDiagram_one`, `card_chordDiagram_two`, `SatisfiesOneTerm`, `FramedChordAlgebra`, `oneTermQuotSubmodule`, `UnframedChordAlgebra`, `of`, `fourTerm`, `oneTerm`, `liftEquiv`, `liftEquiv_of`, `framedChordAlgebra_ext`, `unframedChordAlgebra_ext`, `connectedSum_assoc`, `connectedSum_emptyMatching_left`, `connectedSum_emptyMatching_right`, `partialDualGenusPoly_mk_connectedSum`, `hasIsolatedChord_connectedSum_left`, `chordLeftEndpoints`, `card_chordLeftEndpoints`, `subMatching`, `subMatching_empty`, `matchingCoproduct`, `matchingCoproduct_degree_sum`, `gradedHopfAntipode` …

**Literature-linked results**

- *theorem, exact match* — Bar-Natan's framed and unframed chord algebras, metrized Lie algebra Casimir weight systems (gl_N and sl_2), low-degree dimensions (1, 0, 1), and uniqueness of the normalized degree-2 Conway weight system. (10 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### Unitrivalent Jacobi Diagrams, AS/STU/IHX Relations, and Bar-Natan's Theorem

`PaperLib.KnotTheory.Vassiliev.BarNatanChordSTUJacobi.JacobiDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/BarNatanChordSTUJacobi/JacobiDiagram.lean) · 4 public theorems · 23 definitions · 1,495 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): unitrivalent `JacobiDiagram`, vertex orientation reversal (`flipVertex`), orientation-preserving isomorphism (`IsVertexIso`), `IsSTUTriple`, combinatorial `IsIHXTriple`/`IsIHXTripleAt`, and Bar-Natan's theorem (`stuRelation_implies_fourTerm_ihx`) deriving `IHX` (when one vertex is attached to a circle leg without local self-edges) and `4T` from `AS`, `IsVertexIso`, and `STU`.

**Public declarations** (extracted from source; the module docstring lists none)

`JacobiDiagram`, `ofMatching`, `ofMatching_val_inl`, `flipVertex`, `flipVertex_matching`, `flipVertex_flipVertex`, `IsVertexIso`, `IsSTUTriple`, `IsIHXTripleAt`, `IsIHXTriple`, `SatisfiesAS`, `SatisfiesVertexIso`, `SatisfiesSTU`, `SatisfiesIHX`, `stuRelation_implies_fourTerm_ihx`

**Literature-linked results**

- *theorem, exact match* — Involutivity of vertex orientation reversal, chord-embedding evaluation, and Bar-Natan's theorem deriving IHX (when a circle leg attaches to the central edge without local self-edges) and 4T from AS, vertex-isomorphism invariance, and STU. (3 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Bar-Natan's Chord Diagram Hopf Algebra and its Deframed Quotient

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.ChordDiagramHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/ChordDiagramHopf.lean) · 44 public theorems · 22 definitions · 1,415 lines

This module constructs Bar-Natan's connected graded commutative and cocommutative Hopf algebra `ChordDiagramAlgebra R` on chord diagrams modulo `(4T)`, together with its framing ideal `framingIdeal R` and deframed quotient Hopf algebra `DeframedChordDiagramAlgebra R`, using standard Lean axioms.

**Main definitions**

- `KnotTheory.Vassiliev.vassilievMul`, `KnotTheory.Vassiliev.castVassiliev`: connected-sum multiplication and degree transport on `VassilievModule`.
- `KnotTheory.Vassiliev.ChordDiagramAlgebra`, `KnotTheory.Vassiliev.chordDiagramOf`, `KnotTheory.Vassiliev.chordGrade`, `KnotTheory.Vassiliev.chordComul`, `KnotTheory.Vassiliev.chordCounit`: graded commutative cocommutative chord-diagram bialgebra.
- `KnotTheory.Vassiliev.framingCoideal`, `KnotTheory.Vassiliev.framingIdeal`, `KnotTheory.Vassiliev.DeframedChordDiagramAlgebra`, `KnotTheory.Vassiliev.deframedQuotientBialgHom`, `KnotTheory.Vassiliev.deframedGrade`: framing ideal and deframed quotient algebra.
- `KnotTheory.Vassiliev.primTwo`, `KnotTheory.Vassiliev.deframedPrimTwo`: degree-`2` primitive elements surviving deframing.

**Main results**

- `KnotTheory.Vassiliev.vassilievMul_comm`, `KnotTheory.Vassiliev.vassilievMul_assoc`, `KnotTheory.Vassiliev.chordComul_mul`, `KnotTheory.Vassiliev.chordCounit_mul`: graded commutative bialgebra laws on `ChordDiagramAlgebra R`.
- `KnotTheory.Vassiliev.instIsConnectedGradedChordGrade`, `KnotTheory.Vassiliev.instHopfAlgebraChordDiagramAlgebra`, `KnotTheory.Vassiliev.antipode_chordDiagramAlgebra_apply`: connected graded Hopf structure and Takeuchi antipode identification on `ChordDiagramAlgebra R`.
- `KnotTheory.Vassiliev.framingIdeal_eq_span`, `KnotTheory.Vassiliev.framingIdeal_isHomogeneous`, `KnotTheory.Vassiliev.instIsConnectedGradedDeframedGrade`, `KnotTheory.Vassiliev.instHopfAlgebraDeframedChordDiagramAlgebra`, `KnotTheory.Vassiliev.antipode_deframedChordDiagramAlgebra_apply`: principal homogeneity of the framing ideal and connected graded Hopf structure on `DeframedChordDiagramAlgebra R`.
- `KnotTheory.Vassiliev.isPrimitiveElem_primTwo`, `KnotTheory.Vassiliev.isPrimitiveElem_deframedPrimTwo`, `KnotTheory.Vassiliev.deframedPrimTwo_ne_zero`, `KnotTheory.Vassiliev.primTwo_ne_zero`: primitivity and nonvanishing over any nontrivial commutative ring.

**Literature-linked results**

- *theorem, exact match* — Bar-Natan's connected graded commutative cocommutative Hopf algebra A on chord diagrams modulo (4T), the framing ideal generated by the single-chord diagram, its deframed quotient Hopf algebra, and degree-2 primitive elements. (8 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Chord-Subset Splitting and Coproduct Laws

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.ChordSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/ChordSplitting.lean) · 19 public theorems · 8 definitions · 1,103 lines

This module develops restriction of perfect matchings to chord-closed endpoint subsets (`PaperLib.KnotTheory.Vassiliev.SplitSet`) and defines the generic chord-subset splitting functional `PaperLib.KnotTheory.Vassiliev.splitEval` for bilinear pairings on unoriented chord diagrams, proving cyclic shift and cyclic equivalence invariance, cocommutativity, low-degree evaluations at degrees `0`, `1`, and `2`, and multiplicativity under connected sum using standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Vassiliev.SplitSet`: chord-closed endpoint subsets of a perfect matching on `Fin (2 * k)`.
- `PaperLib.KnotTheory.Vassiliev.restrictEquiv`, `PaperLib.KnotTheory.Vassiliev.restrictMatching`: canonical order-preserving bijection onto a chord-closed subset `S` and the induced perfect matching on `Fin (2 * (S.card / 2))`.
- `PaperLib.KnotTheory.Vassiliev.splitEval`: generic splitting sum over all chord-closed endpoint subsets `(S, Sᶜ)` of a perfect matching.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.two_mul_half_card`, `PaperLib.KnotTheory.Vassiliev.splitCompl_inv`, `PaperLib.KnotTheory.Vassiliev.splitCompl_half_card_add`: even cardinality and complement partition laws for chord-closed subsets.
- `PaperLib.KnotTheory.Vassiliev.restrictEquiv_strictMono`, `PaperLib.KnotTheory.Vassiliev.restrictMatching_val_eq_iff`, `PaperLib.KnotTheory.Vassiliev.restrictMatching_eq_of_strictMono`, `PaperLib.KnotTheory.Vassiliev.restrictMatching_univ`: monotonicity, partner characterization, order-preserving identification, and full-set recovery for restricted matchings.
- `PaperLib.KnotTheory.Vassiliev.splitEval_cyclicShift`, `PaperLib.KnotTheory.Vassiliev.splitEval_cyclicEquiv`, `PaperLib.KnotTheory.Vassiliev.splitEval_cocomm`: cyclic invariance and cocommutativity of `splitEval`.
- `PaperLib.KnotTheory.Vassiliev.splitEval_empty`, `PaperLib.KnotTheory.Vassiliev.splitEval_singleChord`, `PaperLib.KnotTheory.Vassiliev.splitEval_nonIntersectingTwo`, `PaperLib.KnotTheory.Vassiliev.splitEval_intersectingTwo`: closed-form evaluations at degrees `0`, `1`, and `2`.
- `PaperLib.KnotTheory.Vassiliev.splitEval_connectedSum`: multiplicativity of `splitEval` under linear connected sum `PerfectMatching.connectedSum`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Coassociativity of Chord-Subset Splitting

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.ChordSplittingCoassoc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/ChordSplittingCoassoc.lean) · 1 public theorems · 3 definitions · 390 lines

This module proves coassociativity for the chord-subset splitting functional `splitEval` by identifying iterated two-way splits `(A, B, (A ∪ B)ᶜ)` with ordered three-way chord-closed partitions using standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`splitEval_coassoc`

**Literature-linked results**

- *theorem, close match* — Coassociativity of the chord-subset splitting functional underlying Bar-Natan's coproduct on chord diagrams. (1 declaration; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Conway Skein Coefficients, Finite-Type Invariants, and Braid Linking

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.ConwaySkeinCoefficients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/ConwaySkeinCoefficients.lean) · 18 public theorems · 15 definitions · 1,223 lines

This module defines the coefficient functionals `conwayCoeff r` of the Conway polynomial on closed braids (`MarkovBraid`) and their Markov quotient (`MarkovLinkClass`), proves that `conwayCoeff r` is a finite-type (Vassiliev) invariant of degree `r` via the skein divisibility `X ^ |J| ∣ vassilievDiffConway w J`, introduces the permutation-level doubled linking sum `braidDoubledLinking` matching `OrientedPDCode.doubledTotalLinkingNumber`, proves its parity (`even_doubledTotalLinkingNumber_closure`), and establishes single-cycle vanishing, crossing-sign jump, and pure two-strand replicate formulas using standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`conwayCoeff`, `conwayCoeff_def`, `conwayCoeff_eq_of_markovEquiv`, `markovSetoid`, `MarkovLinkClass`, `conwayCoeffClass`, `conwayCoeffClass_mk`, `conwayCoeff_one`, `conwayCoeff_strandIncl`, `conwayCoeff_skein_zero`, `conwayCoeff_skein_succ`, `flipWord`, `length_flipWord`, `vassilievDiff`, `vassilievDiff_def`, `IsFiniteTypeInvariant`, `isFiniteTypeInvariant_iff`, `vassilievDiffConway`, `vassilievDiffConway_def`, `X_pow_dvd_vassilievDiffConway`, `conwayCoeff_isFiniteTypeInvariant`, `braidDoubledLinking`, `doubledTotalLinkingNumber_closure_eq_braidDoubledLinking`, `even_doubledTotalLinkingNumber_closure`, `doubledTotalLinkingNumber_closure_eq_zero_of_sameCycle`, `doubledTotalLinkingNumber_closure_cons_sub`, `doubledTotalLinkingNumber_closure_replicate`

**Literature-linked results**

- *theorem, exact match* — Birman--Lin theorem that the r-th coefficient c_r of the Conway polynomial is a finite-type (Vassiliev) invariant of degree at most r, proved via X^|J| divisibility of alternating crossing differences. (4 declarations; Birman & Lin 1993)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Birman & Lin 1993](https://doi.org/10.1007/bf01231287), *Knot polynomials and Vassiliev's invariants*; [Kauffman 1981](https://doi.org/10.1016/0040-9383(81)90017-3), *The Conway polynomial*


### Chord Diagram Connected Sum and Endpoint-Sliding `(4T)` Invariance

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.DiagramConnectedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/DiagramConnectedSum.lean) · 8 public theorems · 8 definitions · 1,177 lines

This module proves that connected sum of chord diagrams descends modulo the four-term `(4T)` relation via Bar-Natan's endpoint-sliding telescoping argument, and establishes the unit laws for `emptyChordMatching` together with the connected sum of two single-chord matchings, using standard Lean axioms.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.of_connectedSum_cyclicShift_right`: cyclic-shift invariance in the right connected-sum factor inside `VassilievModule`.
- `PaperLib.KnotTheory.Vassiliev.of_connectedSum_cyclicEquiv_right`, `PaperLib.KnotTheory.Vassiliev.of_connectedSum_cyclicEquiv_left`: cyclic-equivalence invariance of connected sum in both factors inside `VassilievModule`.
- `PaperLib.KnotTheory.Vassiliev.of_connectedSum_fourTerm_left`, `PaperLib.KnotTheory.Vassiliev.of_connectedSum_fourTerm_right`: four-term `(4T)` invariance of connected sum in both factors inside `VassilievModule`.
- `PaperLib.KnotTheory.Vassiliev.connectedSum_empty_left`, `PaperLib.KnotTheory.Vassiliev.connectedSum_empty_right`: left and right unit laws for `emptyChordMatching` up to degree cast.
- `PaperLib.KnotTheory.Vassiliev.singleChord_connectedSum_singleChord`: identification of `singleChordMatching.connectedSum singleChordMatching` with `nonIntersectingTwoMatching`.

**Literature-linked results**

- *theorem, exact match* — Bar-Natan's endpoint-sliding telescoping proof that connected sum of chord diagrams is well-defined modulo cyclic equivalence and the four-term relation (4T). (4 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Vassiliev Quotient Lifting, Low-Degree Chord Diagrams, and Matching Connected Sum

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.FourTermBasics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/FourTermBasics.lean) · 26 public theorems · 12 definitions · 704 lines

This module develops basic `VassilievModule` quotient lifting (`vassilievLift`), concrete degree-`0`/`1`/`2` chord diagrams (`emptyChord`, `singleChord`, `nonIntersectingTwo`, `intersectingTwo`) with non-degeneracy witnesses over any nontrivial commutative ring, degree-cast equivalences (`finCastEquiv`, `castMatching`), and matching-level connected-sum commutativity, associativity, and left-`(4T)` equivariance under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`vassilievLift`, `vassilievLift_of`, `vassilievLinearMap_ext`, `emptyChordMatching`, `emptyChord`, `singleChordMatching`, `singleChord`, `nonIntersectingTwoMatching`, `intersectingTwoMatching`, `nonIntersectingTwo`, `intersectingTwo`, `singleChordMatching_val`, `emptyChord_def`, `singleChord_def`, `nonIntersectingTwo_def`, `intersectingTwo_def`, `nonIntersectingTwoMatching_val`, `intersectingTwoMatching_val`, `nonIntersectingTwo_ne_intersectingTwo`, `perfectMatching_finZero_unique`, `perfectMatching_finTwo_unique`, `chordDiagram_zero_unique`, `chordDiagram_one_unique`, `satisfiesFourTerm_two`, `vassilievOf_singleChord_ne_zero`, `vassilievOf_nonIntersectingTwo_ne_intersectingTwo`, `chordDiagram_eq_of_congr_dartEquiv`, `finCastEquiv`, `castMatching`, `castMatching_def`, `castMatching_val`, `castMatching_chordDiagram`, `connectedSum_val_lt'`, `connectedSum_val_ge'`, `connectedSum_cyclic_comm_matching`, `connectedSum_assoc_matching`, `connectedSum_fourTerm_left`

**Literature-linked results**

- *theorem, close match* — Universal quotient lift modulo (4T) and low-degree non-degeneracy of degree-1 and degree-2 chord diagrams. (4 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Four-Term Invariance of Chord-Subset Splitting

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.FourTermSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/FourTermSplit.lean) · 1 public theorems · 7 definitions · 1,297 lines

This module proves that the chord-subset splitting functional `splitEval` annihilates four-term relators whenever the evaluation map satisfies `(4T)` in each argument using standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`splitEval_fourTerm`

**Literature-linked results**

- *theorem, exact match* — Four-term (4T) invariance of chord-subset splitting, establishing that Bar-Natan's coproduct descends to chord diagrams modulo (4T). (1 declaration; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Chord Diagram Hopf Algebras, Milnor-Moore Decomposition, Conway `c_2`, and `so_N` Weights

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.HopfPrimitiveConway` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/HopfPrimitiveConway.lean) · 17 public theorems · 3 definitions · 452 lines

This module synthesizes Bar-Natan's chord diagram Hopf algebra `ChordDiagramAlgebra R` and its deframed quotient `DeframedChordDiagramAlgebra R`, establishes the characteristic-zero Milnor-Moore bialgebra isomorphism `SymmetricAlgebra K (primitiveSubmodule K H) ≃ₐc[K] H` for connected `ℕ`-graded commutative cocommutative bialgebras (and specializes it to both chord diagram Hopf algebras), and collects the Conway coefficient `c_2` (braided Casson invariant) crossing-jump and connected-sum theorems together with `(4T)` invariance and separation results for the orthogonal `so_N` trace weight system, under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Vassiliev.primitiveSymmetricAlgebraBialgHom`: the canonical `K`-bialgebra homomorphism `SymmetricAlgebra K (Bialgebra.primitiveSubmodule K H) →ₐc[K] H`.
- `PaperLib.KnotTheory.Vassiliev.symmetricAlgebraPrimitiveBialgEquiv`: the Milnor-Moore bialgebra isomorphism `SymmetricAlgebra K (Bialgebra.primitiveSubmodule K H) ≃ₐc[K] H` for a connected `ℕ`-graded commutative cocommutative bialgebra over a characteristic-zero field.
- `PaperLib.KnotTheory.Vassiliev.soNTraceAlgebraLinear`: the `R`-linear descent of the `so_N` trace weight system to `ChordDiagramAlgebra R`.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.chordDiagramAlgebra_gradedCommCocHopf`: connected `ℕ`-graded commutative cocommutative Hopf structures and Takeuchi antipode agreement on `ChordDiagramAlgebra R` and `DeframedChordDiagramAlgebra R`.
- `PaperLib.KnotTheory.Vassiliev.deframedChordDiagramAlgebra_quotient_and_primTwo`: surjectivity of the deframing quotient, killing of `singleChord`, and survival of `deframedPrimTwo R ≠ 0`.
- `PaperLib.KnotTheory.Vassiliev.primitiveSymmetricAlgebraBialgHom_bijective`: bijectivity of `primitiveSymmetricAlgebraBialgHom K H` for connected `ℕ`-graded commutative cocommutative bialgebras over characteristic-zero fields.
- `PaperLib.KnotTheory.Vassiliev.milnorMoore_primitiveChords_polyGen`: Milnor-Moore bialgebra and polynomial-algebra generation for `ChordDiagramAlgebra K` and `DeframedChordDiagramAlgebra K`.
- `PaperLib.KnotTheory.Vassiliev.conwayCoeff_c2Casson_crossingJump`: finite-type, skein crossing-jump, connected-sum additivity, and `(2, 2k + 1)` torus-knot formulas for `c_2`.
- `PaperLib.KnotTheory.Vassiliev.soNWeightSystem_fourTerm_invariance`: `(4T)` invariance, explicit low-degree evaluations, and characteristic-zero separation for `soNTraceWeight`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Markov Linking Number, Low-Degree Conway Coefficients, and the Braided Casson Invariant

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.MarkovLinkingCasson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/MarkovLinkingCasson.lean) · 35 public theorems · 4 definitions · 665 lines

This module establishes Reidemeister invariance of `OrientedPDCode.doubledTotalLinkingNumber`, constructs the Markov-invariant `PaperLib.KnotTheory.Vassiliev.braidTotalLinkingNumber` on closed braids, identifies `conwayCoeff 0` and `conwayCoeff 1` via `MarkovBraid.eq_of_skein` over `TrivSqZeroExt ℤ ℤ`, proves multiplicativity of the Conway polynomial under `PaperLib.KnotTheory.Vassiliev.braidConnectedSum`, and establishes the crossing-jump skein formula, connected-sum additivity, and `(2, 2k + 1)` torus-knot evaluations for `conwayCoeff 2` (`PaperLib.KnotTheory.Vassiliev.cassonInvariant`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Vassiliev.braidTotalLinkingNumber`: total linking number of a closed braid `β : MarkovBraid`, defined as half the doubled total linking number of any closure presentation.
- `PaperLib.KnotTheory.Vassiliev.twoStrandBraid`: canonical `(2, m)` two-strand torus braid `⟨1, BraidGroup.sigma (n := 2) 0 ^ m⟩`.
- `PaperLib.KnotTheory.Vassiliev.braidConnectedSum`: braided connected sum `β₁ # β₂` sharing one strand.
- `PaperLib.KnotTheory.Vassiliev.cassonInvariant`: braided Casson invariant `conwayCoeff 2 β`.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.reidemeisterEquiv_doubledTotalLinkingNumber_eq`: Reidemeister invariance of `OrientedPDCode.doubledTotalLinkingNumber`.
- `PaperLib.KnotTheory.Vassiliev.braidTotalLinkingNumber_eq_of_markovEquiv`, `PaperLib.KnotTheory.Vassiliev.braidTotalLinkingNumber_eq_zero_of_isKnot`, `PaperLib.KnotTheory.Vassiliev.braidTotalLinkingNumber_twoStrand_even`: Markov invariance, knot vanishing, and even two-strand torus-link evaluations of `braidTotalLinkingNumber`.
- `PaperLib.KnotTheory.Vassiliev.conwayCoeff_zero_eq`, `PaperLib.KnotTheory.Vassiliev.conwayCoeff_one_eq`, `PaperLib.KnotTheory.Vassiliev.conwayCoeff_zero_of_isKnot`, `PaperLib.KnotTheory.Vassiliev.conwayCoeff_one_of_isKnot`: closed formulas for the degree-`0` and degree-`1` Conway coefficients.
- `PaperLib.KnotTheory.Vassiliev.conwayPolynomial_braidConnectedSum`: multiplicativity of the Conway polynomial under `braidConnectedSum`.
- `PaperLib.KnotTheory.Vassiliev.conwayCoeff_two_skein`, `PaperLib.KnotTheory.Vassiliev.conwayCoeff_two_mul_sigma_sq`, `PaperLib.KnotTheory.Vassiliev.conwayCoeff_two_braidConnectedSum`, `PaperLib.KnotTheory.Vassiliev.conwayCoeff_two_twoStrand_odd`: crossing-jump skein law, single-twist jump, connected-sum additivity, and `(2, 2k + 1)` torus-knot evaluations for the Casson invariant.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Orthogonal Lie Algebra `so_N` Trace Weight Systems

`PaperLib.KnotTheory.Vassiliev.ChmutovDuzhinHopfLie.OrthogonalTraceWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChmutovDuzhinHopfLie/OrthogonalTraceWeights.lean) · 20 public theorems · 11 definitions · 1,141 lines

This module constructs the trace weight system `PaperLib.KnotTheory.Vassiliev.soNWeightSystem N R k : WeightSystem k R` associated with the defining representation of `LieAlgebra.Orthogonal.so (Fin N) R` over any commutative ring `R`. Cyclic invariance follows from `Matrix.trace_mul_comm`, `(4T)` invariance follows from the Casimir `ad`-invariance identity for skew-symmetric matrices, and closed-form evaluations on low-degree chord diagrams yield separation and non-degeneracy results under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Vassiliev.SoPair`: ordered index pairs `(fst, snd)` with `fst < snd` indexing the standard basis of `so(N)`.
- `PaperLib.KnotTheory.Vassiliev.soBasisMat`: elementary skew-symmetric generator `E_{ij} - E_{ji}` in `LieAlgebra.Orthogonal.so (Fin N) R`.
- `PaperLib.KnotTheory.Vassiliev.SoColoring`: `so(N)` basis-pair colorings of a perfect matching.
- `PaperLib.KnotTheory.Vassiliev.soNMatchingWeight`, `PaperLib.KnotTheory.Vassiliev.soNTraceWeight`, `PaperLib.KnotTheory.Vassiliev.soNWeightSystem`: trace weight on perfect matchings, its descent to `ChordDiagram k`, and the bundled `(4T)` weight system `WeightSystem k R`.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.casimir_ad_invariance`: Casimir `ad`-invariance identity for `LieAlgebra.Orthogonal.so (Fin N) R`.
- `PaperLib.KnotTheory.Vassiliev.soNMatchingWeight_cyclicShift`, `PaperLib.KnotTheory.Vassiliev.soNMatchingWeight_eq_of_cyclicEquiv`: cyclic invariance.
- `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_satisfiesFourTerm`: four-term invariance `(4T)`.
- `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_emptyChord`, `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_singleChord`, `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_nonIntersectingTwo`, `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_intersectingTwo`: closed-form evaluations at degrees `0`, `1`, and `2`.
- `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_singleChord_ne_zero`, `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_two_eq`, `PaperLib.KnotTheory.Vassiliev.soNTraceWeight_nonIntersectingTwo_ne_intersectingTwo`, `PaperLib.KnotTheory.Vassiliev.soThreeWeightSystem_separates_two`: non-degeneracy and separation in characteristic zero.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie algebras and representation theory*


### Vassiliev Filtration, Unframed Chord Algebra, and Quadratic Lie Weight Systems

`PaperLib.KnotTheory.Vassiliev.ChordDiagramFourTerm.VassilievFiltrationKontsevichWeightSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/ChordDiagramFourTerm/VassilievFiltrationKontsevichWeightSystem.lean) · 71 public theorems · 44 definitions · 1,462 lines

1. `1T`/`4T` weight systems, `UnframedChordAlgebra`, low-degree dims (`1, 0, 1`), Conway `c_2`.

**Public declarations** (extracted from source; the module docstring lists none)

`ChordDiagram`, `chordDiagram_def`, `FourTermWeightSystem`, `fourTermWeightSystem_def`, `HasIsolatedChord`, `hasIsolatedChord_def`, `hasIsolatedChord_mk`, `SatisfiesOneTerm`, `satisfiesOneTerm_iff`, `UnframedWeightSystem`, `ext`, `toFourTermWeightSystem`, `addSubgroup`, `submodule`, `coe_zero`, `coe_add`, `coe_smul`, `oneTermSubmodule`, `UnframedChordAlgebra`, `of`, `fourTerm`, `oneTerm`, `induction_on`, `liftEquiv`, `liftEquiv_of`, `emptyMatching`, `emptyChordDiagram`, `singleMatching`, `singleChordDiagram`, `parallelMatching2`, `crossedMatching2`, `parallelTwoChord`, `crossedTwoChord`, `not_hasIsolatedChord_empty`, `hasIsolatedChord_single`, `hasIsolatedChord_parallelTwoChord`, `not_hasIsolatedChord_crossedTwoChord`, `parallelTwoChord_ne_crossedTwoChord`, `eq_emptyChordDiagram`, `eq_singleChordDiagram` …

**Literature-linked results**

- *theorem, exact match* — Singular-braid Vassiliev extension and filtration, 1T from Markov II stabilization, 4T from Artin braid relations, finite-type degree of all Conway coefficients c_k, and strict degree-2 witness via the Casson invariant c_2. (7 declarations; Birman & Lin 1993)
- *theorem, exact match* — Unframed chord algebra dimensions in degrees 0–2, uniqueness of the Conway c_2 weight system, and four-term theorem for metric Lie algebra weight systems. (8 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie algebras and representation theory*; [Birman & Lin 1993](https://doi.org/10.1007/bf01231287), *Knot polynomials and Vassiliev's invariants*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*; [Kontsevich 1993](https://doi.org/10.1090/advsov/016.2/04), *Vassiliev's knot invariants*


### $\mathfrak{gl}_N$ and $\mathfrak{sl}_2$ Casimir Weights, Chain Wheels, and Degree-2 Casson

`PaperLib.KnotTheory.Vassiliev.LieAlgebraWeightSl2SoN.CasimirWheelWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/LieAlgebraWeightSl2SoN/CasimirWheelWeight.lean) · 28 public theorems · 13 definitions · 1,285 lines

This module specializes the general metrized Lie weight-system and deframing machinery to $\mathfrak{gl}_N$ and $\mathfrak{sl}_2$, proving all results under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Vassiliev.glNTraceBilin`, `PaperLib.KnotTheory.Vassiliev.glNRep`: trace bilinear form and defining representation of $\mathfrak{gl}_N(\mathbb{k})$.
- `PaperLib.KnotTheory.Vassiliev.sl2TraceBilin`, `PaperLib.KnotTheory.Vassiliev.sl2Rep`: trace bilinear form and defining representation of $\mathfrak{sl}_2(\mathbb{k})$.
- `PaperLib.KnotTheory.Vassiliev.chainMatching`, `PaperLib.KnotTheory.Vassiliev.chainDiagram`: recursive chain / wheel chord diagrams of degree `n`.
- `PaperLib.KnotTheory.Vassiliev.sl2TraceWeight`, `PaperLib.KnotTheory.Vassiliev.sl2NormWeight`, `PaperLib.KnotTheory.Vassiliev.sl2NormFourTerm`, `PaperLib.KnotTheory.Vassiliev.cassonSl2DeframedWeight`: normalized and deframed $\mathfrak{sl}_2$ weight systems matching the Conway $c_2$ invariant.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.isMetricLieForm_glNTraceBilin`, `PaperLib.KnotTheory.Vassiliev.glN_casimirEnd`, `PaperLib.KnotTheory.Vassiliev.glN_metrizedLieWeightSystem_eq_pow_orbitCount`: metric form, scalar Casimir `N • 1`, and cycle-counting formula for $\mathfrak{gl}_N$.
- `PaperLib.KnotTheory.Vassiliev.isMetricLieForm_sl2TraceBilin`, `PaperLib.KnotTheory.Vassiliev.casimirEnd_sl2Rep`, `PaperLib.KnotTheory.Vassiliev.sl2_casimir_eq_gl2_sub_half_id`, `PaperLib.KnotTheory.Vassiliev.sl2_casimir_conjugation_neg_half`: $\mathfrak{sl}_2$ Casimir scalar `3 / 2` and Fierz conjugation identity.
- `PaperLib.KnotTheory.Vassiliev.sl2_chainMatching_succ`, `PaperLib.KnotTheory.Vassiliev.sl2_chainDiagram_closedForm`, `PaperLib.KnotTheory.Vassiliev.sl2CasimirWeight_wheelChmutovVarchenko_recur`: Chmutov–Varchenko chain-wheel recurrence and closed form for $\mathfrak{sl}_2$.
- `PaperLib.KnotTheory.Vassiliev.stevedoreSeifertMatrix_conwayPolynomial`, `PaperLib.KnotTheory.Vassiliev.cassonDegreeTwo_vassilievConwayA2`: degree-2 Conway `a_2` identification with the rescaled deframed $\mathfrak{sl}_2$ weight system and Seifert-matrix realizations.

**Literature-linked results**

- *theorem, exact match* — Chmutov--Varchenko sl_2 Fierz/Casimir conjugation identity and chain-wheel recurrence w_{sl_2}(chain_{n+1}) = -(1/2) w_{sl_2}(chain_n) with closed form 3(-1/2)^{n-1}. (5 declarations; Chmutov & Varchenko 1997)
- *theorem, exact match* — Bar-Natan's gl_N cycle-counting weight formula N^{orbits}, sl_2 quadratic Casimir (3/2)·1, and identification of the deframed normalized sl_2 weight system in degree 2 with the Conway/Casson invariant a_2. (5 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie algebras and representation theory*; [Chmutov & Varchenko 1997](https://doi.org/10.1016/0040-9383(95)00071-2), *Remarks on the Vassiliev knot invariants coming from sl2*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Hopf-Algebra Deframing Projection and One-Term Annihilation on Chord Diagrams

`PaperLib.KnotTheory.Vassiliev.LieAlgebraWeightSl2SoN.ChordDiagramDeframing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/LieAlgebraWeightSl2SoN/ChordDiagramDeframing.lean) · 11 public theorems · 4 definitions · 1,437 lines

This module constructs the Hopf-algebra exponential deframing operator on graded four-term weight systems and proves one-term (`1T`) annihilation, four-term (`4T`) preservation, the convolution group law, and scalar-Casimir deframing for metrized Lie weight systems under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Vassiliev.IsIsolatedScaled`: graded chord-diagram families scaling by `c` under deletion of an isolated chord.
- `PaperLib.KnotTheory.Vassiliev.deframeExpFun`: Hopf-algebra exponential deframing operator `w * exp(-c · Θ*)` on chord diagrams.
- `PaperLib.KnotTheory.Vassiliev.deframeWeightSystem`, `PaperLib.KnotTheory.Vassiliev.deframeToUnframed`: bundled four-term and unframed weight systems produced by exponential deframing.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.weightSystem_fourTerm_b_zero`: isolated-chord sliding modulo `4T`.
- `PaperLib.KnotTheory.Vassiliev.deframeExpFun_zero`, `PaperLib.KnotTheory.Vassiliev.deframeExpFun_add`: identity and convolution group law for `deframeExpFun`.
- `PaperLib.KnotTheory.Vassiliev.deframeExpFun_satisfiesOneTerm`: one-term (`1T`) annihilation for `c`-isolated-scaled families.
- `PaperLib.KnotTheory.Vassiliev.deframeExpFun_satisfiesFourTerm`: preservation of `4T` under exponential deframing.
- `PaperLib.KnotTheory.Vassiliev.metrizedLieWeightSystem_isIsolatedScaled`: scalar-Casimir metrized Lie weight systems are `c`-isolated-scaled.
- `PaperLib.KnotTheory.Vassiliev.deframingProjection_primitiveKillIsolatedChord`: combined Hopf deframing projection theorem.

**Literature-linked results**

- *theorem, exact match* — Bar-Natan's Hopf-algebra exponential deframing operator w * exp(-c · Θ*), its one-parameter convolution group law, 1T annihilation, 4T preservation, and specialization to scalar-Casimir metrized Lie weight systems. (6 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Metrized Lie Algebra Weight Systems, Casimir Operator, and Four-Term Relations

`PaperLib.KnotTheory.Vassiliev.LieAlgebraWeightSl2SoN.MetrizedLieWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/LieAlgebraWeightSl2SoN/MetrizedLieWeight.lean) · 28 public theorems · 17 definitions · 1,233 lines

This module constructs Bar-Natan's universal Lie-algebra weight systems on canonical chord diagrams for any finite-dimensional Lie algebra `𝔤` equipped with a symmetric, nondegenerate, `ad`-invariant bilinear form `B` (`IsMetricLieForm B`) and linear representation `ρ : 𝔤 →ₗ[𝕜] Module.End 𝕜 V` satisfying `IsLieEndRep ρ`, under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Vassiliev.structureTensor`: trilinear structure tensor `(x, y, z) ↦ B ⁅x, y⁆ z`.
- `PaperLib.KnotTheory.Vassiliev.IsLieEndRep`: predicate characterizing Lie algebra representations `ρ : 𝔤 →ₗ[𝕜] Module.End 𝕜 V`.
- `PaperLib.KnotTheory.Vassiliev.casimirEnd`: quadratic Casimir operator attached to `(B, ρ)`.
- `PaperLib.KnotTheory.Vassiliev.chordEvalHom`, `PaperLib.KnotTheory.Vassiliev.lieWeightSum`, `PaperLib.KnotTheory.Vassiliev.stdOrientAux`: oriented chord-diagram trace sum and canonical orientation.
- `PaperLib.KnotTheory.Vassiliev.metrizedLieWeightSystem`, `PaperLib.KnotTheory.Vassiliev.metrizedLieFourTermWeightSystem`: Bar-Natan's metrized Lie weight system and bundled four-term weight system.
- `PaperLib.KnotTheory.Vassiliev.subMatchingOfSet`, `PaperLib.KnotTheory.Vassiliev.edgeDarts`, `PaperLib.KnotTheory.Vassiliev.subMatchingEdge`: chord-subset sub-matchings and dart restrictions.

**Main results**

- `PaperLib.KnotTheory.Vassiliev.structureTensor_antisymm`, `PaperLib.KnotTheory.Vassiliev.structureTensor_cyclic`, `PaperLib.KnotTheory.Vassiliev.sum_bilin_mul_dualBasis`, `PaperLib.KnotTheory.Vassiliev.structureTensor_ihx`: `AS`, cyclic invariance, dual-basis contraction, and contracted `IHX` relation for the structure tensor.
- `PaperLib.KnotTheory.Vassiliev.isLieEndRep_toEnd`, `PaperLib.KnotTheory.Vassiliev.casimirEnd_eq_sum_basis`, `PaperLib.KnotTheory.Vassiliev.casimirEnd_comm`: representation compatibility, basis independence, and centrality of `casimirEnd`.
- `PaperLib.KnotTheory.Vassiliev.lieWeightSum_basis_orient_indep`, `PaperLib.KnotTheory.Vassiliev.metrizedLieWeightSystem_empty`, `PaperLib.KnotTheory.Vassiliev.metrizedLieWeightSystem_single`, `PaperLib.KnotTheory.Vassiliev.metrizedLieWeightSystem_satisfies_fourTerm`, `PaperLib.KnotTheory.Vassiliev.metrizedLieWeightSystem_satisfies_fourTermSTU`: basis and orientation invariance, base evaluations, and Bar-Natan's `AS`/`IHX`/`STU`/`4T` theorem.
- `PaperLib.KnotTheory.Vassiliev.subMatchingOfSet_cyclicShift_mk`: cyclic shift invariance of induced sub-matchings.

**Literature-linked results**

- *theorem, exact match* — Bar-Natan's construction of universal weight systems from a finite-dimensional metrized Lie algebra (𝔤, B) and representation ρ, with basis independence and proof of the four-term (4T) and STU relations. (7 declarations; Bar-Natan 1995)

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie algebras and representation theory*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


