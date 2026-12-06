# Virtual

Area `PaperLib.KnotTheory.Virtual` of DeepMind's PaperLib: 19 modules, 540 public theorems, 234 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaussDiagramParityArrow/ArrowCyclicList` | 32 | Cyclic Endpoint Lists and Exterior Tangle Involutions |
| `GaussDiagramParityArrow/ArrowInvariantInvariance` | 1 | Reidemeister III Invariance of the Arrow Polynomial |
| `GaussDiagramParityArrow/ArrowLocalEval` | 40 | Local Tangle Involutions and Cyclic Position Embeddings |
| `GaussDiagramParityArrow/ArrowPolynomialTangle` | 40 | Arrow Polynomial State Sum and Finite-Boundary Tangle Contraction |
| `GaussDiagramParityArrow/ArrowReidemeisterMoves` | 3 | Reidemeister I and II Invariance of the Arrow Polynomial |
| `GaussDiagramParityArrow/ArrowSegmentDecomp` | 10 | Exterior Segment Decomposition for Gauss Diagrams |
| `GaussDiagramParityArrow/ArrowSegmentGlue` | 2 | Finite-Boundary Segment Gluing Factorization |
| `GaussDiagramParityArrow/ArrowTangleDecomp` | 40 | Computable Bipartite Evaluators and Diagram State-Sum Invariance |
| `GaussDiagramParityArrow/ArrowTangleTransfer` | 29 | Arrow Polynomial Definition and Finite-Boundary Tangle Transfer |
| `GaussDiagramParityArrow/VirtualArrowInvariant` | 3 | Parity Projection Functoriality and Well-Formedness Invariance |
| `GaussDiagramParityArrow/VirtualArrowPolynomial` | 10 | Virtual Knot Invariants: Index Polynomial, Manturov Parity, and Arrow Polynomial |
| `GaussDiagramParityArrow/VirtualParityArrow` | 25 | Virtual Knot Index Polynomials and Manturov Gaussian Parity |
| `GaussParity/ArrowAlgebra` | 56 | Rank-Compression Canonicalization and the Goussarov--Polyak--Viro Arrow Algebra |
| `GaussParity/Defs` | 58 | Based Gauss Diagrams, Manturov Crossing Parity, and Odd-Parity Writhe |
| `GaussParity/Linking` | 57 | Virtual Linking Numbers, Component Crossing-Point Parity, and Endpoint-Rank Parity |
| `GaussParity/Polyak` | 40 | Canonical Polyak Algebra, Gauss-Code Bridge, and Finite-Type Invariants |
| `GaussParity/Reidemeister` | 25 | Gauss Reidemeister Moves, Cyclic Basepoint Shifts, and the Virtual Trefoil |
| `MiyazawaIndexWrithePoly/AffineIndexPoly` | 60 | Odd Writhe and Affine Index Polynomial on Virtual Gauss Diagrams |
| `MiyazawaIndexWrithePoly/GaussianParityProjection` | 9 | Manturov Gaussian-Parity Projection and Virtual Knot Separation |

### Cyclic Endpoint Lists and Exterior Tangle Involutions

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowCyclicList` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowCyclicList.lean) · 32 public theorems · 14 definitions · 944 lines

This module develops cyclic indexing, adjacency, and filter-reachability lemmas for `cycNext` and `cycPrev` on duplicate-free `List ℕ`, and constructs the exterior tangle (`extPosSet`, `extPosEquiv`, `extBeta`, `extAlpha`, `extWeight`) together with the trivial empty-tangle (`emptyTangleAlpha`) used for finite-boundary segment decomposition. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Virtual.extPosSet`: union of circle positions of `D₀` and segment endpoints.
- `PaperLib.KnotTheory.Virtual.extNodePos`: position map on exterior tangle nodes.
- `PaperLib.KnotTheory.Virtual.extPosEquiv`: bijection between exterior node tags and `extPosSet`.
- `PaperLib.KnotTheory.Virtual.extBeta`: exterior tangle arc involution `β_ext`.
- `PaperLib.KnotTheory.Virtual.extAlpha`: exterior tangle smoothing involution `α_ext`.
- `PaperLib.KnotTheory.Virtual.extWeight`: exterior tangle vertex cusp weight.
- `PaperLib.KnotTheory.Virtual.emptyTangleAlpha`: empty local tangle boundary-pairing involution.

**Main results**

- `PaperLib.KnotTheory.Virtual.cycNext_getElem`, `PaperLib.KnotTheory.Virtual.cycPrev_getElem`, `PaperLib.KnotTheory.Virtual.cycNext_pow_getElem`, `PaperLib.KnotTheory.Virtual.cycNext_transitive`, `PaperLib.KnotTheory.Virtual.cycNext_eq_of_no_between`, `PaperLib.KnotTheory.Virtual.cycPrev_eq_of_no_between`, `PaperLib.KnotTheory.Virtual.cycPrev_eq_cycNext_reverse`, `PaperLib.KnotTheory.Virtual.cycNext_filter_reach`, `PaperLib.KnotTheory.Virtual.cycPrev_filter_reach`: cyclic list indexing, adjacency, and filter-reachability properties.
- `PaperLib.KnotTheory.Virtual.extNodePos_injective`, `PaperLib.KnotTheory.Virtual.ext_no_between`, `PaperLib.KnotTheory.Virtual.extBeta_involutive`, `PaperLib.KnotTheory.Virtual.extBeta_inl`, `PaperLib.KnotTheory.Virtual.extBeta_inr`, `PaperLib.KnotTheory.Virtual.extAlpha_involutive`: injectivity, interval avoidance, and branch evaluation formulas for the exterior tangle operators.
- `PaperLib.KnotTheory.Virtual.closedPart_emptyTangle`, `PaperLib.KnotTheory.Virtual.retBdry_emptyTangle`, `PaperLib.KnotTheory.Virtual.bdryWeight_emptyTangle`: empty-tangle invariants for segment decomposition.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Reidemeister III Invariance of the Arrow Polynomial

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowInvariantInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowInvariantInvariance.lean) · 1 public theorems · 18 definitions · 1,484 lines

This module proves invariance of `PaperLib.KnotTheory.Virtual.arrowPoly` under Reidemeister III (`Ω₃`) moves across all `16` sign-orientation coherent configurations on `1`-component closed-circle Gauss diagrams under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.KnotTheory.Virtual.arrowPoly_omega3`: invariance of `arrowPoly` under a Reidemeister III (`Ω₃`) move across all `16` sign-coherent configurations.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Local Tangle Involutions and Cyclic Position Embeddings

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowLocalEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowLocalEval.lean) · 40 public theorems · 11 definitions · 1,301 lines

This module constructs the local tangle `(localAlpha, locBeta, localWeight)` for a finite set of crossings `Lset` contained strictly inside `m` pairwise disjoint segments `seg`, proves the explicit evaluation formula `locBeta_two_pts_seg` on two-point segments, and establishes the cyclic position-list compatibility lemmas needed for finite-boundary gluing of `Lset ∪ D₀`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Virtual.locPosSet`: union of circle positions of `Lset` and segment endpoints.
- `PaperLib.KnotTheory.Virtual.locNodePos`: position map on local tangle nodes.
- `PaperLib.KnotTheory.Virtual.locPosEquiv`: bijection between local node tags and `locPosSet`.
- `PaperLib.KnotTheory.Virtual.locBeta`: local tangle arc involution `β_loc`.
- `PaperLib.KnotTheory.Virtual.localAlpha`: local tangle smoothing involution `α_loc`.
- `PaperLib.KnotTheory.Virtual.localWeight`: local tangle vertex cusp weight.
- `PaperLib.KnotTheory.Virtual.allPosEquiv`: bijection between union tangle node tags and `extPosSet (Lset ∪ D₀) m seg`.

**Main results**

- `PaperLib.KnotTheory.Virtual.cycPrev_no_lt`, `PaperLib.KnotTheory.Virtual.cycNext_no_lt`: interval avoidance bounds for `cycPrev` and `cycNext`.
- `PaperLib.KnotTheory.Virtual.locNodePos_injective`, `PaperLib.KnotTheory.Virtual.locBeta_involutive`, `PaperLib.KnotTheory.Virtual.locBeta_inl`, `PaperLib.KnotTheory.Virtual.locBeta_inr`, `PaperLib.KnotTheory.Virtual.locBeta_two_pts_seg`: injectivity, involutivity, and branch formulas for the local tangle operators.
- `PaperLib.KnotTheory.Virtual.disjoint_of_inside_avoids`, `PaperLib.KnotTheory.Virtual.allNodePos_injective`, `PaperLib.KnotTheory.Virtual.cycNext_ext_eq_all`, `PaperLib.KnotTheory.Virtual.cycPrev_ext_eq_all`, `PaperLib.KnotTheory.Virtual.cycNext_loc_eq_all`, `PaperLib.KnotTheory.Virtual.cycPrev_loc_eq_all`: disjointness and cyclic-order filter compatibility between `D₀`, `Lset`, and `Lset ∪ D₀`.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Arrow Polynomial State Sum and Finite-Boundary Tangle Contraction

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowPolynomialTangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowPolynomialTangle.lean) · 40 public theorems · 19 definitions · 1,369 lines

Flags: 1 formalization caveat

This module defines the algebraic ring `ArrowPolyRing`, the bipartite state-sum evaluator `loopTerm`, and the finite-boundary tangle contraction and gluing theorem `loopTerm_glue` used to prove Reidemeister invariance of the Dye--Kauffman--Miyazawa arrow polynomial.

**Main declarations**

- `KnotTheory.Virtual.ArrowPolyRing`, `KnotTheory.Virtual.arrowA`, `KnotTheory.Virtual.arrowLoopVal`, `KnotTheory.Virtual.arrowVar`, `KnotTheory.Virtual.negThreePow`.
- `KnotTheory.Virtual.permOrbit`, `KnotTheory.Virtual.compSet`, `KnotTheory.Virtual.loopComps`, `KnotTheory.Virtual.loopCuspAbs`, `KnotTheory.Virtual.loopTerm`.
- `KnotTheory.Virtual.retStep`, `KnotTheory.Virtual.retTime`, `KnotTheory.Virtual.retBdryFun`, `KnotTheory.Virtual.retBdry`, `KnotTheory.Virtual.bdryWeight`, `KnotTheory.Virtual.intComps`, `KnotTheory.Virtual.closedPart`, `KnotTheory.Virtual.glueBeta`, `KnotTheory.Virtual.loopTerm_of_segment_quotient`, `KnotTheory.Virtual.loopTerm_glue`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Dye & Kauffman 2009](https://doi.org/10.1142/s0218216509007166), *Virtual crossing number and the arrow polynomial*; [Miyazawa 2008](https://doi.org/10.1142/s0218216508006658), *A multi-variable polynomial invariant for virtual knots and links*


### Reidemeister I and II Invariance of the Arrow Polynomial

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowReidemeisterMoves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowReidemeisterMoves.lean) · 3 public theorems · 16 definitions · 1,083 lines

This module proves invariance of `PaperLib.KnotTheory.Virtual.arrowPoly` under Reidemeister I (`Ω₁`: isolated crossing insertion/removal) and Reidemeister II (`Ω₂`: opposite-sign bigon insertion/removal) moves under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), and evaluates `arrowPoly` on `1`-crossing unknot diagrams.

**Main results**

- `PaperLib.KnotTheory.Virtual.arrowPoly_omega1`: invariance under isolated crossing insertion.
- `PaperLib.KnotTheory.Virtual.arrowPoly_unknot`: normalization on `1`-crossing unknot diagrams.
- `PaperLib.KnotTheory.Virtual.arrowPoly_omega2`: invariance under opposite-sign bigon insertion.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Exterior Segment Decomposition for Gauss Diagrams

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowSegmentDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowSegmentDecomp.lean) · 10 public theorems · 5 definitions · 1,316 lines

This module establishes the finite-boundary gluing factorization `loopTerm_empty_glue_ext`, factoring an ambient `1`-component Gauss diagram `D₀` avoiding `m` pairwise disjoint directed segments `seg` through the empty local tangle `(emptyTangleAlpha m, 1, 0)` glued to `(extAlpha, extBeta, extWeight)`. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.KnotTheory.Virtual.mem_extSort_inl`, `PaperLib.KnotTheory.Virtual.mem_extSort_seg_lo`, `PaperLib.KnotTheory.Virtual.mem_extSort_seg_hi`, `PaperLib.KnotTheory.Virtual.seg_endpoint_notMem_compPos`, `PaperLib.KnotTheory.Virtual.ext_next_ne_hi`, `PaperLib.KnotTheory.Virtual.ext_prev_ne_lo`: membership, avoidance separation, and cyclic neighbor exclusions on the sorted exterior position list.
- `PaperLib.KnotTheory.Virtual.compSet_alpha`, `PaperLib.KnotTheory.Virtual.compSet_closed_alpha`, `PaperLib.KnotTheory.Virtual.step_reach_symm`: invariance and orbit symmetry for bipartite involutions.
- `PaperLib.KnotTheory.Virtual.loopTerm_empty_glue_ext`: exterior gluing factorization against the empty local tangle.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Finite-Boundary Segment Gluing Factorization

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowSegmentGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowSegmentGlue.lean) · 2 public theorems · 8 definitions · 1,266 lines

This module proves the finite-boundary tangle gluing factorizations `diagram_segment_factor` and `arrowStateTerm_segment_factor` for a union `Lset ∪ D₀` of a local crossing set `Lset` lying strictly inside `m` pairwise disjoint segments `seg` and an exterior crossing set `D₀` avoiding those segments. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.KnotTheory.Virtual.diagram_segment_factor`: loop-term factorization across local and exterior tangles on `Lset ∪ D₀`.
- `PaperLib.KnotTheory.Virtual.arrowStateTerm_segment_factor`: full state-sum term factorization across local and exterior tangles on `Lset ∪ D₀`.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Computable Bipartite Evaluators and Diagram State-Sum Invariance

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowTangleDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowTangleDecomp.lean) · 40 public theorems · 17 definitions · 1,205 lines

This module provides computable `List`-based bipartite loop and boundary evaluators (`evalLoopSpec`, `evalIntSpec`, `retBdry_bdryWeight_of_spec`) proved equivalent to `loopTerm`, `closedPart`, `retBdry`, and `bdryWeight`, along with the canonical `1`-component Gauss diagram state-sum terms `arrowStateTerm` and their invariance under order-preserving reparametrization and cyclic basepoint shift.

**Main declarations**

- `KnotTheory.Virtual.orbitNodes`, `KnotTheory.Virtual.compNodes`, `KnotTheory.Virtual.canonReps`, `KnotTheory.Virtual.evalLoopSpec`, `KnotTheory.Virtual.evalIntSpec`.
- `KnotTheory.Virtual.loopTerm_eq_of_evalLoopSpec`, `KnotTheory.Virtual.closedPart_eq_of_evalIntSpec`, `KnotTheory.Virtual.retBdry_bdryWeight_of_spec`.
- `KnotTheory.Virtual.cycNext`, `KnotTheory.Virtual.cycNext_def`, `KnotTheory.Virtual.cycPrev`, `KnotTheory.Virtual.cycPrev_def`, `KnotTheory.Virtual.arrowAInv`, `KnotTheory.Virtual.diagramWrithe`, `KnotTheory.Virtual.endptPos`, `KnotTheory.Virtual.posEquiv`, `KnotTheory.Virtual.diagramBeta`, `KnotTheory.Virtual.diagramAlpha`, `KnotTheory.Virtual.diagramWeight`, `KnotTheory.Virtual.arrowStateTerm`.
- `KnotTheory.Virtual.reparamMemEquiv`, `KnotTheory.Virtual.reparamMemEquiv_coe_apply`, `KnotTheory.Virtual.arrowStateTerm_reparamDiagram`, `KnotTheory.Virtual.cyclicShiftMemEquiv`, `KnotTheory.Virtual.cyclicShiftMemEquiv_coe_apply`, `KnotTheory.Virtual.arrowStateTerm_cyclicBasepointShift`.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Dye & Kauffman 2009](https://doi.org/10.1142/s0218216509007166), *Virtual crossing number and the arrow polynomial*; [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*


### Arrow Polynomial Definition and Finite-Boundary Tangle Transfer

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.ArrowTangleTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/ArrowTangleTransfer.lean) · 29 public theorems · 7 definitions · 769 lines

This module defines the normalized Dye--Kauffman--Miyazawa arrow polynomial `arrowPoly` on `1`-component closed-circle Gauss diagrams under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), proves invariance under strictly increasing reparametrization and admissible cyclic basepoint shifts, and establishes finite-boundary tangle transfer and well-formed insertion helpers for Reidemeister move reductions.

**Main definitions**

- `PaperLib.KnotTheory.Virtual.arrowPoly`: normalized Dye--Kauffman--Miyazawa arrow polynomial `⟨D⟩_A` on `1`-component closed-circle Gauss diagrams.
- `PaperLib.KnotTheory.Virtual.findRetLocal`, `PaperLib.KnotTheory.Virtual.retTarget`, `PaperLib.KnotTheory.Virtual.retSum`: computable bounded-search boundary return evaluators.
- `PaperLib.KnotTheory.Virtual.listNodupBool`: computable boolean distinctness checker on lists.
- `PaperLib.KnotTheory.Virtual.scale3`: gap-preserving `3 * p + 2` coordinate scaling.
- `PaperLib.KnotTheory.Virtual.aBool`: boolean Kauffman smoothing weight `A` / `A⁻¹`.

**Main results**

- `PaperLib.KnotTheory.Virtual.arrowPoly_empty`, `PaperLib.KnotTheory.Virtual.arrowPoly_reparamDiagram`, `PaperLib.KnotTheory.Virtual.arrowPoly_cyclicBasepointShift`: normalization on `∅` and invariance under reparametrization and cyclic basepoint shifts.
- `PaperLib.KnotTheory.Virtual.nodup_of_listNodupBool`: soundness of `listNodupBool`.
- `PaperLib.KnotTheory.Virtual.closedPart_congr_equiv`, `PaperLib.KnotTheory.Virtual.retBdry_bdryWeight_of_equiv`, `PaperLib.KnotTheory.Virtual.closedPart_eq_one_of_bdry_range`, `PaperLib.KnotTheory.Virtual.closedPart_eq_arrowLoopVal_of_cycle`: finite-boundary half-tangle equivariance, transfer, and closed-loop evaluation criteria.
- `PaperLib.KnotTheory.Virtual.isWellFormed_insert_disjoint`, `PaperLib.KnotTheory.Virtual.isWellFormed_insert_isolated`, `PaperLib.KnotTheory.Virtual.isWellFormed_insert_omega2`, `PaperLib.KnotTheory.Virtual.isWellFormed_omega3_side_one`, `PaperLib.KnotTheory.Virtual.sum_union_factor`: well-formedness preservation and state-sum factorization.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Parity Projection Functoriality and Well-Formedness Invariance

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.VirtualArrowInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/VirtualArrowInvariant.lean) · 3 public theorems · 3 definitions · 625 lines

This module proves functorial invariance of Manturov's parity projection `Π(D)` under Reidemeister III (`Ω₃`) moves and closed-`S¹` Reidemeister equivalence, and proves that well-formedness is preserved along closed-`S¹` Reidemeister equivalence on `1`-component Gauss diagrams. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.KnotTheory.Virtual.parityProjection_eqv_of_isOmega3`: functoriality of `parityProjection` under Reidemeister III (`Ω₃`) moves.
- `PaperLib.KnotTheory.Virtual.parityProjection_eqv_of_closedCircleReidemeisterEquiv`: functoriality of `parityProjection` under closed-`S¹` Reidemeister equivalence.
- `PaperLib.KnotTheory.Virtual.IsWellFormed.of_closedCircleReidemeisterEquiv`: invariance of diagram well-formedness along closed-`S¹` Reidemeister equivalence.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Virtual Knot Invariants: Index Polynomial, Manturov Parity, and Arrow Polynomial

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.VirtualArrowPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/VirtualArrowPolynomial.lean) · 10 public theorems · 23 definitions · 1,037 lines

This module synthesizes three invariants on `1`-component closed-circle Gauss diagrams modulo closed-`S¹` Reidemeister equivalence, proved unconditionally under standard Lean axioms:

1. **Henrich--Turaev Index Polynomial and Kauffman Odd Writhe** (`PaperLib.KnotTheory.Virtual.henrichTuraev_oddWrithe_virtualInv`): closed-`S¹` invariance, specializations `W_D(1) = 0` and `W_D(-1) = -2 w_odd(D)` on well-formed diagrams, mirror and orientation-reversal symmetries, and separation of the virtual trefoil `K_{3.1}` from both its mirror image and the unknot `∅`.
2. **Manturov Gaussian Parity Projection Functor** (`PaperLib.KnotTheory.Virtual.manturovGaussianParity_projectionFunctor`): verification of all five Manturov parity axioms for `gaussianParity`, functorial invariance of the parity projection `Π(D)` under closed-`S¹` Reidemeister equivalence, and vanishing on `∅` and `K_{3.1}`.
3. **Dye--Kauffman--Miyazawa Arrow Polynomial and Kishino Knot** (`PaperLib.KnotTheory.Virtual.arrowPoly_eq_of_closedCircleReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.jonesBracketSpecialization`, `PaperLib.KnotTheory.Virtual.arrowPoly_virtualTrefoilDiagram`, `PaperLib.KnotTheory.Virtual.jonesBracketSpecialization_virtualTrefoilDiagram`, `PaperLib.KnotTheory.Virtual.kishinoDiagram`, `PaperLib.KnotTheory.Virtual.dyeKauffmanMiyazawa_arrowPoly_kishino`): closed-`S¹` invariance of `arrowPoly`, its Kauffman bracket specialization `J_D(A)` matching `A⁻⁴ + A⁻⁶ - A⁻¹⁰` on `K_{3.1}`, and nontrivial detection of the Kishino knot despite vanishing odd writhe, index polynomial, and Kauffman bracket specialization.

**Main definitions**

- `PaperLib.KnotTheory.Virtual.jonesBracketSpecialization`: normalized Kauffman bracket specialization `J_D(A) = ⟨D⟩_A|_{K_c = 1} ∈ ℤ[A, A⁻¹]`.
- `PaperLib.KnotTheory.Virtual.kishinoDiagram`: closed `1`-component Gauss diagram of the Kishino virtual knot.

**Main results**

- `PaperLib.KnotTheory.Virtual.henrichTuraev_oddWrithe_virtualInv`: invariance, evaluations, symmetries, and virtual trefoil separation for the Henrich--Turaev index polynomial and odd writhe.
- `PaperLib.KnotTheory.Virtual.manturovGaussianParity_projectionFunctor`: Manturov's five parity axioms and closed-`S¹` functoriality of the parity projection `Π(D)`.
- `PaperLib.KnotTheory.Virtual.arrowPoly_eq_of_closedCircleReidemeisterEquiv`: closed-`S¹` Reidemeister invariance of `arrowPoly`.
- `PaperLib.KnotTheory.Virtual.jonesBracketSpecialization_def`, `PaperLib.KnotTheory.Virtual.jonesBracketSpecialization_eq_of_closedCircleReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.jonesBracketSpecialization_empty`: defining formula, invariance, and normalization of `jonesBracketSpecialization`.
- `PaperLib.KnotTheory.Virtual.arrowPoly_virtualTrefoilDiagram`, `PaperLib.KnotTheory.Virtual.jonesBracketSpecialization_virtualTrefoilDiagram`: exact arrow polynomial `A⁻⁴ + (A⁻⁶ - A⁻¹⁰) K₁` and bracket `A⁻⁴ + A⁻⁶ - A⁻¹⁰` on `K_{3.1}`.
- `PaperLib.KnotTheory.Virtual.kishinoDiagram_def`, `PaperLib.KnotTheory.Virtual.dyeKauffmanMiyazawa_arrowPoly_kishino`: vanishing of odd writhe, index polynomial, and bracket specialization alongside nontrivial arrow polynomial and unknot separation for the Kishino knot.

**Literature-linked results**

- *theorem, exact match* — Closed-circle Reidemeister invariance, specializations at T = ±1, mirror/reversal symmetries, and virtual trefoil separation for the Henrich--Turaev index polynomial. (1 declaration; Henrich 2010)
- *theorem, close match* — Turaev's virtual-string index polynomial formulation underlying the Henrich--Turaev invariant. (1 declaration; Turaev 2004)
- *theorem, exact match* — Kauffman's odd writhe specialization W_D(-1) = -2 w_odd(D) and separation of the virtual trefoil from its mirror image and the unknot. (1 declaration; Kauffman 2004)
- *theorem, exact match* — Verification of Manturov's five parity axioms for Gaussian parity and functorial invariance of the parity projection Π(D) under closed-circle Reidemeister equivalence. (1 declaration; Manturov 2010)
- *theorem, exact match* — Closed-circle invariance of the Dye--Kauffman arrow polynomial, evaluation on the virtual trefoil, and nontrivial detection of the Kishino virtual knot. (4 declarations; Dye & Kauffman 2009)
- *theorem, close match* — Invariance of the Miyazawa multi-variable polynomial and detection of the Kishino knot. (2 declarations; Miyazawa 2008)
- *theorem, exact match* — Invariance of Kauffman's normalized bracket polynomial on virtual knots and its evaluation A⁻⁴ + A⁻⁶ - A⁻¹⁰ on the virtual trefoil. (2 declarations; Kauffman 1999)

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Henrich 2010](https://doi.org/10.1142/s0218216510007917), *A SEQUENCE OF DEGREE ONE VASSILIEV INVARIANTS FOR VIRTUAL KNOTS*; [Turaev 2004](https://doi.org/10.5802/aif.2086), *Virtual strings*; [Kauffman 2004](https://doi.org/10.4064/fm184-0-10), *A self-linking invariant of virtual knots*; [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Dye & Kauffman 2009](https://doi.org/10.1142/s0218216509007166), *Virtual crossing number and the arrow polynomial*; [Miyazawa 2008](https://doi.org/10.1142/s0218216508006658), *A multi-variable polynomial invariant for virtual knots and links*; [Kishino & Satoh 2004](https://doi.org/10.1142/s0218216504003548), *A note on non-classical virtual knots*


### Virtual Knot Index Polynomials and Manturov Gaussian Parity

`PaperLib.KnotTheory.Virtual.GaussDiagramParityArrow.VirtualParityArrow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussDiagramParityArrow/VirtualParityArrow.lean) · 25 public theorems · 8 definitions · 1,297 lines

Flags: 2 formalization caveats

This module develops the foundational definitions and invariants for `1`-component closed-circle Gauss diagrams modulo Reidemeister moves (`Ω₁`, `Ω₂`, `Ω₃`, strictly increasing reparametrization, and cyclic basepoint shift):

1. **Henrich--Turaev Index Polynomial and Kauffman's Odd Writhe** (`crossingIndex`, `indexPoly`): the crossing index `Ind(a; D)` agrees modulo `2` with Manturov's inner endpoint count `ν(a; D)` on well-formed diagrams, and `W_D(T) = ∑_{a ∈ D} σ(a)(T^{Ind(a; D)} - 1)` is a closed-`S¹` Reidemeister invariant satisfying `W_D(1) = 0`, `W_D(-1) = -2 w_odd(D)`, mirror reflection `W_{D*}(T) = -W_D(T⁻¹)`, and orientation reversal `W_{-D}(T) = W_D(T⁻¹)`.
2. **Manturov's Gaussian Parity Axioms and Parity Projection** (`IsManturovParity`, `gaussianParity`, `parityProjection`): verifies all five Manturov parity axioms for `gaussianParity` and defines the parity projection `Π(D)` retaining even crossings.

**Main declarations**

- `KnotTheory.Virtual.inForwardArc`, `KnotTheory.Virtual.crossingIndex`, `KnotTheory.Virtual.indexPoly`, `KnotTheory.Virtual.mirrorDiagram`, `KnotTheory.Virtual.reverseDiagram`, `KnotTheory.Virtual.indexPoly_eq_of_closedCircleReidemeisterEquiv`, `KnotTheory.Virtual.eval_neg_one_indexPoly`, `KnotTheory.Virtual.indexPoly_mirrorDiagram`, `KnotTheory.Virtual.indexPoly_reverseDiagram`.
- `KnotTheory.Virtual.IsManturovParity`, `KnotTheory.Virtual.gaussianParity`, `KnotTheory.Virtual.isManturovParity_gaussianParity`, `KnotTheory.Virtual.parityProjection`.

**Literature-linked results**

- *theorem, exact match* — Henrich--Turaev crossing index and index polynomial W_D(T), closed-circle Reidemeister invariance, specializations at T = ±1, and mirror/reversal symmetries. (7 declarations; Henrich 2010)
- *theorem, exact match* — Manturov's five parity axioms, verification for Gaussian parity on 1-component Gauss diagrams, and the parity projection Π(D). (4 declarations; Manturov 2010)
- *theorem, close match* — Recovery of Kauffman's odd writhe from the index polynomial specialization W_D(-1) = -2 w_odd(D). (1 declaration; Kauffman 2004)

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Henrich 2010](https://doi.org/10.1142/s0218216510007917), *A SEQUENCE OF DEGREE ONE VASSILIEV INVARIANTS FOR VIRTUAL KNOTS*; [Turaev 2004](https://doi.org/10.5802/aif.2086), *Virtual strings*; [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Kauffman 2004](https://doi.org/10.4064/fm184-0-10), *A self-linking invariant of virtual knots*


### Rank-Compression Canonicalization and the Goussarov--Polyak--Viro Arrow Algebra

`PaperLib.KnotTheory.Virtual.GaussParity.ArrowAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussParity/ArrowAlgebra.lean) · 56 public theorems · 14 definitions · 769 lines

Flags: 2 formalization caveats

Rank-compression canonicalization (`componentPositions`, `endpointRank`, `canonicalizeDiagram`, `unrankPositions`), the concatenation monoid `CanonicalArrowDiagram c` on canonical arrow diagrams, the Goussarov--Polyak--Viro arrow algebra `ArrowAlgebra c = ℤ[D^can_c]`, multiplicativity of the canonicalized subdiagram expansion `subdiagramExpansion`, and the symmetric non-degenerate orthonormal `ℤ`-bilinear pairing `arrowPairing`.

**Main definitions**

- `PaperLib.KnotTheory.Virtual.componentPositions`, `PaperLib.KnotTheory.Virtual.endpointRank`, `PaperLib.KnotTheory.Virtual.canonicalizeDiagram`, `PaperLib.KnotTheory.Virtual.unrankPositions`: rank-compression canonicalization and unranking maps on `c`-component Gauss diagrams.
- `PaperLib.KnotTheory.Virtual.CanonicalArrowDiagram`, `PaperLib.KnotTheory.Virtual.CanonicalArrowDiagram.card`, `PaperLib.KnotTheory.Virtual.CanonicalArrowDiagram.shiftBy`, `PaperLib.KnotTheory.Virtual.CanonicalArrowDiagram.instMonoid`: associative concatenation monoid on canonical arrow diagrams.
- `PaperLib.KnotTheory.Virtual.ArrowAlgebra`, `PaperLib.KnotTheory.Virtual.wellFormedSubdiagrams`, `PaperLib.KnotTheory.Virtual.toCanonical`, `PaperLib.KnotTheory.Virtual.subdiagramExpansion`, `PaperLib.KnotTheory.Virtual.subdiagramExpansionMonoidHom`: the Goussarov--Polyak--Viro arrow algebra and canonicalized subdiagram expansion `I`.
- `PaperLib.KnotTheory.Virtual.arrowPairingRight`, `PaperLib.KnotTheory.Virtual.arrowPairing`: orthonormal `ℤ`-bilinear pairing on `ArrowAlgebra c`.

**Main results**

- `PaperLib.KnotTheory.Virtual.unrankPositions_def`, `PaperLib.KnotTheory.Virtual.strictMono_unrankPositions`, `PaperLib.KnotTheory.Virtual.reparamDiagram_unrankPositions_canonicalizeDiagram`, `PaperLib.KnotTheory.Virtual.gaussReidemeisterEquiv_canonicalizeDiagram`, `PaperLib.KnotTheory.Virtual.canonicalizeDiagram_reparamDiagram`, `PaperLib.KnotTheory.Virtual.canonicalizeDiagram_canonicalizeDiagram`, `PaperLib.KnotTheory.Virtual.canonicalizeDiagram_eq_self_iff`, `PaperLib.KnotTheory.Virtual.isWellFormed_canonicalizeDiagram_iff`: rank-compression canonicalization, unranking recovery, and interval characterization.
- `PaperLib.KnotTheory.Virtual.CanonicalArrowDiagram.card_mul`: additivity of arrow cardinality under concatenation.
- `PaperLib.KnotTheory.Virtual.subdiagramExpansion_reparamDiagram`, `PaperLib.KnotTheory.Virtual.subdiagramExpansion_mul`: reparametrization invariance and multiplicativity of `subdiagramExpansion`.
- `PaperLib.KnotTheory.Virtual.arrowPairing_symm`, `PaperLib.KnotTheory.Virtual.arrowPairing_eq_zero_left`, `PaperLib.KnotTheory.Virtual.arrowPairing_eq_zero_right`, `PaperLib.KnotTheory.Virtual.arrowPairing_single_subdiagramExpansion`: symmetry, non-degeneracy, and subdiagram counting identity for `arrowPairing`.

**Literature-linked results**

- *theorem, exact match* — Bilinear arrow-diagram pairing (., .) on ArrowAlgebra and Goussarov-Polyak-Viro subdiagram counting identity. (6 declarations; Goussarov, Polyak & Viro 2000; Polyak 2000)

**Sources**: [Polyak 2000](https://doi.org/10.1023/a:1007689222547), *On the Algebra of Arrow Diagrams*; [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*; [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*


### Based Gauss Diagrams, Manturov Crossing Parity, and Odd-Parity Writhe

`PaperLib.KnotTheory.Virtual.GaussParity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussParity/Defs.lean) · 58 public theorems · 19 definitions · 515 lines

Core definitions and basic invariance properties for based `c`-component Gauss diagrams, componentwise reparametrizations, Manturov's crossing parity counts, and the odd-parity writhe `w_odd(D) ∈ ℤ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.KnotTheory.Virtual.GaussArrow`, `PaperLib.KnotTheory.Virtual.GaussArrow.tailEndpoint`, `PaperLib.KnotTheory.Virtual.GaussArrow.headEndpoint`, `PaperLib.KnotTheory.Virtual.GaussArrow.signInt`, `PaperLib.KnotTheory.Virtual.GaussArrow.IsNonDegenerate`, `PaperLib.KnotTheory.Virtual.GaussArrow.DisjointEndpoints`, `PaperLib.KnotTheory.Virtual.GaussArrow.reparam`: oriented Gauss arrows on `c` parameter rays and their componentwise reparametrizations.
- `PaperLib.KnotTheory.Virtual.GaussDiagram`, `PaperLib.KnotTheory.Virtual.GaussDiagram.IsWellFormed`, `PaperLib.KnotTheory.Virtual.reparamDiagram`: based `c`-component Gauss diagrams, well-formedness, and diagram reparametrizations.
- `PaperLib.KnotTheory.Virtual.endpointIncidence`, `PaperLib.KnotTheory.Virtual.innerPointIndicator`, `PaperLib.KnotTheory.Virtual.outerPointIndicator`, `PaperLib.KnotTheory.Virtual.innerContrib`, `PaperLib.KnotTheory.Virtual.outerContrib`, `PaperLib.KnotTheory.Virtual.innerEndpointCount`, `PaperLib.KnotTheory.Virtual.outerEndpointCount`: component endpoint incidence and inner/outer chord-endpoint counts.
- `PaperLib.KnotTheory.Virtual.IsAllEven`, `PaperLib.KnotTheory.Virtual.oddParityWrithe`: Manturov's all-even parity predicate and odd-parity writhe.

**Main results**

- `PaperLib.KnotTheory.Virtual.GaussArrow.reparam_injective`, `PaperLib.KnotTheory.Virtual.GaussArrow.isNonDegenerate_reparam_iff`, `PaperLib.KnotTheory.Virtual.GaussArrow.disjointEndpoints_reparam_iff`, `PaperLib.KnotTheory.Virtual.card_reparamDiagram_of_injective`, `PaperLib.KnotTheory.Virtual.isWellFormed_reparamDiagram_iff`: preservation of non-degeneracy, disjoint endpoints, cardinality, and well-formedness under componentwise injective reparametrizations.
- `PaperLib.KnotTheory.Virtual.innerContrib_add_outerContrib`, `PaperLib.KnotTheory.Virtual.innerEndpointCount_add_outerEndpointCount`: pointwise and diagram-level inner/outer endpoint incidence partitions.
- `PaperLib.KnotTheory.Virtual.innerContrib_reparam`, `PaperLib.KnotTheory.Virtual.innerEndpointCount_reparamDiagram`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_eq_zero_of_isAllEven`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_reparamDiagram`: vanishing of odd-parity writhe on all-even diagrams and invariance under strictly increasing reparametrizations.

**Literature-linked results**

- *theorem, exact match* — Vanishing of the odd writhe J(D) = 0 whenever every intra-component chord has even Gaussian parity, as in classical Gauss diagrams. (1 declaration; Kauffman 2004)
- *theorem, close match* — Invariance of Kauffman's odd writhe under componentwise monotone coordinate reparameterization. (1 declaration; Kauffman 2004)

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*; [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Kauffman 2004](https://doi.org/10.4064/fm184-0-10), *A self-linking invariant of virtual knots*


### Virtual Linking Numbers, Component Crossing-Point Parity, and Endpoint-Rank Parity

`PaperLib.KnotTheory.Virtual.GaussParity.Linking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussParity/Linking.lean) · 57 public theorems · 13 definitions · 677 lines

Flags: 2 formalization caveats

Intra-component and inter-component Gauss arrows, directed virtual linking numbers `directedLinkingNumber`, `lk12`, `lk21`, `interComponentWrithe`, and `linkingNumber` with full invariance under `GaussReidemeisterEquiv`, component crossing-point parity for `2`-component links, separation of the `2`-component unlink, virtual Hopf link, and classical Hopf link, and the exact endpoint-rank difference formula for Manturov's inner endpoint count on arbitrary well-formed `1`-component Gauss diagrams.

**Main definitions**

- `PaperLib.KnotTheory.Virtual.GaussArrow.IsIntraComponent`, `PaperLib.KnotTheory.Virtual.GaussArrow.IsInterComponent`, `PaperLib.KnotTheory.Virtual.GaussDiagram.intraComponentArrows`, `PaperLib.KnotTheory.Virtual.GaussDiagram.interComponentArrows`: intra-component and inter-component arrow predicates and subdiagrams.
- `PaperLib.KnotTheory.Virtual.GaussDiagram.directedLinkingNumber`, `PaperLib.KnotTheory.Virtual.GaussDiagram.lk12`, `PaperLib.KnotTheory.Virtual.GaussDiagram.lk21`, `PaperLib.KnotTheory.Virtual.GaussDiagram.interComponentWrithe`, `PaperLib.KnotTheory.Virtual.GaussDiagram.linkingNumber`: directed and total virtual linking numbers on Gauss diagrams.
- `PaperLib.KnotTheory.Virtual.GaussDiagram.componentCrossingPoints`: component crossing-point count on component `k`.
- `PaperLib.KnotTheory.Virtual.twoComponentUnlink`, `PaperLib.KnotTheory.Virtual.virtualHopfDiagram`, `PaperLib.KnotTheory.Virtual.classicalHopfDiagram`: canonical `2`-component link witnesses.

**Main results**

- `PaperLib.KnotTheory.Virtual.GaussDiagram.disjoint_intraComponentArrows_interComponentArrows`, `PaperLib.KnotTheory.Virtual.GaussDiagram.intraComponentArrows_union_interComponentArrows`: partition of arrows into intra-component and inter-component crossings.
- `PaperLib.KnotTheory.Virtual.GaussDiagram.interComponentWrithe_eq_lk12_add_lk21`, `PaperLib.KnotTheory.Virtual.GaussDiagram.directedLinkingNumber_eq_of_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.GaussDiagram.lk12_eq_of_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.GaussDiagram.lk21_eq_of_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.GaussDiagram.interComponentWrithe_eq_of_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.GaussDiagram.linkingNumber_eq_of_gaussReidemeisterEquiv`: writhe decomposition and Reidemeister invariance of directed and total virtual linking numbers.
- `PaperLib.KnotTheory.Virtual.GaussDiagram.two_mul_linkingNumber_eq_interComponentWrithe`, `GaussDiagram.forall_even_componentCrossingPoints_iff_even_interComponentArrows`, `GaussDiagram.even_interComponentWrithe_iff_forall_even_componentCrossingPoints` (in `PaperLib.KnotTheory.Virtual`): component crossing-point parity characterization for `2`-component links.
- `PaperLib.KnotTheory.Virtual.not_gaussReidemeisterEquiv_twoComponentUnlink_virtualHopfDiagram`, `PaperLib.KnotTheory.Virtual.not_gaussReidemeisterEquiv_twoComponentUnlink_classicalHopfDiagram`, `PaperLib.KnotTheory.Virtual.not_gaussReidemeisterEquiv_virtualHopfDiagram_classicalHopfDiagram`, `PaperLib.KnotTheory.Virtual.forall_even_componentCrossingPoints_classicalHopfDiagram`, `PaperLib.KnotTheory.Virtual.not_forall_even_componentCrossingPoints_virtualHopfDiagram`: pairwise Reidemeister separation and component parity witnesses for `2`-component links.
- `PaperLib.KnotTheory.Virtual.card_componentPositions_one_eq_two_mul_card`, `PaperLib.KnotTheory.Virtual.innerEndpointCount_add_one_eq_sub_endpointRank`, `PaperLib.KnotTheory.Virtual.odd_innerEndpointCount_iff_endpointRank_mod_two`: exact endpoint-rank difference and modulo-`2` parity criterion on arbitrary well-formed `1`-component Gauss diagrams.

**Literature-linked results**

- *theorem, exact match* — Reidemeister invariance of directed linking numbers lk12, lk21, interComponentWrithe, and linkingNumber under based virtual Reidemeister equivalence. (5 declarations; Goussarov, Polyak & Viro 2000; Kauffman 1999)
- *theorem, close match* — Parity characterization for 2-component Gauss diagrams: every component has even crossing-point count iff the number of inter-component crossings (and interComponentWrithe) is even, ensuring 2 * linkingNumber = interComponentWrithe. (6 declarations; Manturov 2010; Goussarov, Polyak & Viro 2000)
- *theorem, exact match* — Witness separating the virtual Hopf link (lk12 = 1, lk21 = 0, odd crossing-point count) up to GaussReidemeisterEquiv from both the 2-component unlink and the classical Hopf link. (22 declarations; Goussarov, Polyak & Viro 2000; Kauffman 1999)
- *theorem, close match* — Integer-division evaluation linkingNumber virtualHopfDiagram = 1 / 2 = 0 whereas lk12 = 1 and interComponentWrithe = 1. (1 declaration; Goussarov, Polyak & Viro 2000)
- *theorem, close match* — Endpoint-rank parity identity on well-formed 1-component Gauss diagrams expressing innerEndpointCount via endpointRank differences modulo 2. (3 declarations; Manturov 2010; Kauffman 2004)

**Sources**: [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*; [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Kauffman 2004](https://doi.org/10.4064/fm184-0-10), *A self-linking invariant of virtual knots*


### Canonical Polyak Algebra, Gauss-Code Bridge, and Finite-Type Invariants

`PaperLib.KnotTheory.Virtual.GaussParity.Polyak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussParity/Polyak.lean) · 40 public theorems · 12 definitions · 741 lines

This file connects `TauCeti.BasedOrientedGaussCode` to well-formed `1`-component Gauss diagrams, defines the unlabeled Gauss Reidemeister step relation and the Reidemeister relation submodule `reidemeisterSubmodule c ≤ ArrowAlgebra c` on canonical arrow diagrams, constructs the Polyak algebra `polyakAlgebra c` as the orthogonal complement under `arrowPairing` together with its degree truncations `truncatedPolyakAlgebra c n`, proves invariance of `gpvInvariant` under full `GaussReidemeisterEquiv`, establishes degree-`1` vanishing for `1`-component knots (`c = 1`), and constructs a non-constant degree-`1` Polyak invariant recovering `lk12` on `2`-component links (`c = 2`).

**Main definitions**

- `PaperLib.KnotTheory.Virtual.ofBasedOrientedGaussCode`: bridge from `TauCeti.BasedOrientedGaussCode n` to `1`-component Gauss diagrams.
- `PaperLib.KnotTheory.Virtual.IsGaussReidemeisterStep`, `PaperLib.KnotTheory.Virtual.IsGaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.reidemeisterGenerators`, `PaperLib.KnotTheory.Virtual.reidemeisterSubmodule`, `PaperLib.KnotTheory.Virtual.polyakAlgebra`, `PaperLib.KnotTheory.Virtual.truncateLe`, `PaperLib.KnotTheory.Virtual.truncateLt`, `PaperLib.KnotTheory.Virtual.truncatedPolyakAlgebra`: Gauss Reidemeister steps, canonical Polyak algebra `P_c ≤ ArrowAlgebra c`, and degree-`n` truncations `P_{c, n}`.
- `PaperLib.KnotTheory.Virtual.gpvInvariant`: Goussarov--Polyak--Viro integer invariant `φ_A(D) = ⟨A, I(D)⟩`.
- `PaperLib.KnotTheory.Virtual.canonicalInterArrow`, `PaperLib.KnotTheory.Virtual.lk12PolyakElem`: canonical inter-component arrow and degree-`1` Polyak element realizing the directed linking number `lk12`.

**Main results**

- `PaperLib.KnotTheory.Virtual.isWellFormed_ofBasedOrientedGaussCode`, `PaperLib.KnotTheory.Virtual.card_ofBasedOrientedGaussCode`, `PaperLib.KnotTheory.Virtual.sum_signInt_ofBasedOrientedGaussCode`: well-formedness, cardinality, and writhe recovery for `ofBasedOrientedGaussCode`.
- `PaperLib.KnotTheory.Virtual.equivalence_isGaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.IsGaussReidemeisterEquiv.toGaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.sub_mem_reidemeisterSubmodule_of_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.mem_polyakAlgebra_iff`, `PaperLib.KnotTheory.Virtual.mem_polyakAlgebra_iff_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.truncatedPolyakAlgebra_le_polyakAlgebra`: equivalence, full Reidemeister invariance characterization of `P_c`, and truncation inclusion.
- `PaperLib.KnotTheory.Virtual.gpvInvariant_eq_of_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.gpvInvariant_eq_of_mem_truncatedPolyakAlgebra`: full `GaussReidemeisterEquiv` invariance of GPV finite-type invariants.
- `PaperLib.KnotTheory.Virtual.polyakAlgebra_coeff_eq_zero_of_card_eq_one`, `PaperLib.KnotTheory.Virtual.eq_zero_of_mem_polyakAlgebra_of_degree_eq_one`: degree-`1` vanishing for `1`-component knots (`c = 1`).
- `PaperLib.KnotTheory.Virtual.gpvInvariant_lk12PolyakElem`, `PaperLib.KnotTheory.Virtual.lk12PolyakElem_mem_truncatedPolyakAlgebra`, `PaperLib.KnotTheory.Virtual.exists_mem_polyakAlgebra_nonconstant_gpvInvariant`: non-constant degree-`1` Polyak invariant on `2`-component links (`c = 2`).

**Literature-linked results**

- *theorem, exact match* — Goussarov-Polyak-Viro finite-type invariant gpvInvariant A D = &lt;A, I(D)> and invariance under full based Gauss Reidemeister equivalence for A in polyakAlgebra or truncatedPolyakAlgebra. (8 declarations; Goussarov, Polyak & Viro 2000; Polyak 2000)
- *theorem, exact match* — Degree-1 vanishing in the canonical Polyak algebra for 1-component knots via Omega1 invariance, plus degree-0 nontriviality and non-tautology witnesses. (4 declarations; Goussarov, Polyak & Viro 2000)
- *theorem, exact match* — Non-constant degree-1 Polyak element lk12PolyakElem in truncatedPolyakAlgebra 2 1 recovering the directed virtual linking number lk12 and separating the 2-component unlink from the virtual Hopf link. (10 declarations; Goussarov, Polyak & Viro 2000)

**Sources**: [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*; [Polyak 2000](https://doi.org/10.1023/a:1007689222547), *On the Algebra of Arrow Diagrams*; [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*


### Gauss Reidemeister Moves, Cyclic Basepoint Shifts, and the Virtual Trefoil

`PaperLib.KnotTheory.Virtual.GaussParity.Reidemeister` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/GaussParity/Reidemeister.lean) · 25 public theorems · 14 definitions · 803 lines

Based Gauss Reidemeister moves (`Ω₁`, `Ω₂`, `Ω₃`, and strictly increasing componentwise reparametrizations), Manturov's odd-parity writhe invariance on based diagrams, elementary cyclic basepoint shifts under even component endpoint incidence (with an explicit `2`-component odd incidence counterexample), closed-`S¹` Reidemeister invariance for `1`-component diagrams, and non-planarity of the virtual trefoil knot `K_{3.1}`.

**Main definitions**

- `PaperLib.KnotTheory.Virtual.AvoidsSegment`, `PaperLib.KnotTheory.Virtual.DisjointSegments`, `PaperLib.KnotTheory.Virtual.IsIsolatedArrow`, `PaperLib.KnotTheory.Virtual.IsOmega2Pair`, `PaperLib.KnotTheory.Virtual.segmentSign`, `PaperLib.KnotTheory.Virtual.Omega3SignCoherent`, `PaperLib.KnotTheory.Virtual.IsOmega3Move`, `PaperLib.KnotTheory.Virtual.GaussReidemeisterEquiv`: based Gauss Reidemeister conditions and equivalence relation on `c`-component Gauss diagrams.
- `PaperLib.KnotTheory.Virtual.cyclicShiftCoord`, `PaperLib.KnotTheory.Virtual.cyclicBasepointShift`, `PaperLib.KnotTheory.Virtual.AdmitsCyclicShift`, `PaperLib.KnotTheory.Virtual.oddIncidenceExample`: elementary cyclic basepoint shifts and the `2`-component odd-incidence witness.
- `PaperLib.KnotTheory.Virtual.ClosedCircleReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.virtualTrefoilDiagram`: closed-`S¹` Reidemeister equivalence on `1`-component diagrams and the virtual trefoil Gauss diagram `K_{3.1}`.

**Main results**

- `PaperLib.KnotTheory.Virtual.equivalence_gaussReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_eq_of_gaussReidemeisterEquiv`: equivalence property and invariance of Manturov's odd-parity writhe under based Gauss Reidemeister moves.
- `PaperLib.KnotTheory.Virtual.oddParityWrithe_cyclicBasepointShift`, `PaperLib.KnotTheory.Virtual.admitsCyclicShift_oddIncidenceExample`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_oddIncidenceExample`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_cyclicBasepointShift_oddIncidenceExample`: cyclic basepoint shift invariance under even endpoint incidence and its failure for odd incidence.
- `PaperLib.KnotTheory.Virtual.equivalence_closedCircleReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_eq_of_closedCircleReidemeisterEquiv`, `PaperLib.KnotTheory.Virtual.isWellFormed_virtualTrefoilDiagram`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_virtualTrefoilDiagram`, `PaperLib.KnotTheory.Virtual.oddParityWrithe_virtualTrefoilDiagram_ne_zero`, `PaperLib.KnotTheory.Virtual.not_closedCircleReidemeisterEquiv_virtualTrefoilDiagram_of_isAllEven` : closed-`S¹` Reidemeister invariance and non-planarity of the virtual trefoil.

**Literature-linked results**

- *theorem, exact match* — Invariance of Kauffman's odd writhe under based virtual Reidemeister equivalence GaussReidemeisterEquiv. (1 declaration; Kauffman 2004; Manturov 2010)
- *theorem, exact match* — Invariance of Kauffman's odd writhe under cyclic basepoint shifts preserving even endpoint incidence and under ClosedCircleReidemeisterEquiv. (2 declarations; Kauffman 2004; Manturov 2010)
- *theorem, exact match* — The virtual trefoil Gauss diagram has oddParityWrithe = 2 != 0 and is not closed-circle Reidemeister equivalent to any diagram with all even crossings, certifying non-classicality. (5 declarations; Kauffman 2004; Kauffman 1999)

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*; [Kauffman 2004](https://doi.org/10.4064/fm184-0-10), *A self-linking invariant of virtual knots*; [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*


### Odd Writhe and Affine Index Polynomial on Virtual Gauss Diagrams

`PaperLib.KnotTheory.Virtual.MiyazawaIndexWrithePoly.AffineIndexPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/MiyazawaIndexWrithePoly/AffineIndexPoly.lean) · 60 public theorems · 9 definitions · 1,270 lines

Flags: 3 formalization caveats

This module develops cyclic arc membership, signed arrow exit contributions, Kauffman's odd writhe, and the Henrich–Cheng–Gao–Miyazawa affine index polynomial on 1-component virtual Gauss diagrams, establishing joint virtual and classical Reidemeister invariance, mirror reversal identities, classical vanishing via a planar cellular `H¹ = 0` face potential, and mirror amphicheirality obstructions under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`inCyclicArc`, `inCyclicArc_def`, `arrowExitContrib`, `arrowExitContrib_def`, `gaussArrowIndex`, `gaussArrowIndex_def`, `odd_gaussArrowIndex_iff_odd_innerEndpointCount`, `odd_gaussArrowIndex_iff_endpointRank_mod_two`, `kauffmanOddWrithe`, `kauffmanOddWrithe_def`, `kauffmanOddWrithe_eq_oddParityWrithe`, `henrichChengIndexPoly`, `henrichChengIndexPoly_def`, `coeff_henrichChengIndexPoly`, `eval_one_henrichChengIndexPoly`, `mirrorArrow`, `mirrorArrow_def`, `mirrorDiagram`, `mirrorDiagram_def`, `isWellFormed_mirrorDiagram_iff`, `henrichChengIndexPoly_mirrorDiagram`, `gaussArrowIndex_cyclicBasepointShift`, `kauffmanOddWrithe_cyclicBasepointShift`, `henrichChengIndexPoly_cyclicBasepointShift`, `gaussArrowIndex_insert_of_isIsolatedArrow_self`, `gaussArrowIndex_insert_of_isIsolatedArrow_mem`, `kauffmanOddWrithe_insert_of_isIsolatedArrow`, `henrichChengIndexPoly_insert_of_isIsolatedArrow`, `gaussArrowIndex_insert_of_isOmega2Pair_mem`, `gaussArrowIndex_insert_of_isOmega2Pair_pair`, `kauffmanOddWrithe_insert_of_isOmega2Pair`, `henrichChengIndexPoly_insert_of_isOmega2Pair`, `gaussArrowIndex_of_isOmega3Move`, `kauffmanOddWrithe_virtualReidemeister_invar`, `kauffmanOddWrithe_eq_of_closedCircleReidemeisterEquiv`, `henrichChengIndexPoly_eq_of_closedCircleReidemeisterEquiv`, `gaussArrowIndex_ofBasedOrientedGaussCode_eq_zero_of_isPlanar`, `henrichChengIndexPoly_ofBasedOrientedGaussCode_eq_zero_of_isPlanar`, `kauffmanOddWrithe_ofBasedOrientedGaussCode_eq_zero_of_isPlanar`, `not_closedCircleReidemeisterEquiv_mirrorDiagram_of_ne` …

**Literature-linked results**

- *theorem, exact match* — Kauffman's odd writhe, Reidemeister invariance, mirror negation, and vanishing on classical (planar) knots. (4 declarations; Kauffman 2004)
- *theorem, exact match* — Kauffman's affine index polynomial invariant of virtual knots: Reidemeister invariance, mirror-reversal formula, vanishing on classical knots, and mirror amphicheirality obstruction. (6 declarations; Kauffman 2013)
- *theorem, exact match* — Cheng--Gao writhe polynomial (equivalent to the affine index polynomial), its invariance under virtual Reidemeister moves, and classical vanishing. (3 declarations; Cheng & Gao 2013)
- *theorem, close match* — Degree-one Vassiliev / index polynomial formulation on Gauss diagrams and joint invariance with odd writhe. (2 declarations; Henrich 2010)

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman 2004](https://doi.org/10.4064/fm184-0-10), *A self-linking invariant of virtual knots*; [Kauffman 2013](https://doi.org/10.1142/s0218216513400075), *AN AFFINE INDEX POLYNOMIAL INVARIANT OF VIRTUAL KNOTS*; [Cheng & Gao 2013](https://doi.org/10.1142/s0218216513410022), *A POLYNOMIAL INVARIANT OF VIRTUAL LINKS*; [Henrich 2010](https://doi.org/10.1142/s0218216510007917), *A SEQUENCE OF DEGREE ONE VASSILIEV INVARIANTS FOR VIRTUAL KNOTS*


### Manturov Gaussian-Parity Projection and Virtual Knot Separation

`PaperLib.KnotTheory.Virtual.MiyazawaIndexWrithePoly.GaussianParityProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Virtual/MiyazawaIndexWrithePoly/GaussianParityProjection.lean) · 9 public theorems · 4 definitions · 962 lines

This module defines Manturov's Gaussian-parity projection on `1`-component virtual Gauss diagrams, proves its functoriality under closed-circle virtual Reidemeister equivalence, and establishes explicit virtual trefoil and `4`-crossing all-even separation theorems distinguishing the Henrich--Cheng--Gao--Miyazawa affine index polynomial from Kauffman's odd writhe and from the parity projection. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.KnotTheory.Virtual.manturovParityProjection`: Manturov's Gaussian-parity projection retaining precisely the even-parity crossings of a `1`-component Gauss diagram.
- `PaperLib.KnotTheory.Virtual.fourCrossingEvenNonClassicalDiagram`: canonical `4`-crossing all-even non-classical virtual Gauss diagram `D₄`.

**Main results**

- `PaperLib.KnotTheory.Virtual.manturovParityProjection_def`, `PaperLib.KnotTheory.Virtual.manturovParityProjection_empty`, `PaperLib.KnotTheory.Virtual.mem_manturovParityProjection`, `PaperLib.KnotTheory.Virtual.manturovParityProjection_eq_self_of_isAllEven`, `PaperLib.KnotTheory.Virtual.manturovParityProjection_reparamDiagram`: defining formula, boundary values, all-even fixed-point property, and reparametrization equivariance.
- `PaperLib.KnotTheory.Virtual.manturovGaussianParity_projection_functorial`: functoriality of `manturovParityProjection` under closed-circle virtual Reidemeister equivalence.
- `PaperLib.KnotTheory.Virtual.virtualTrefoilDiagram_oddWrithe_indexPoly_nonClassical`: odd writhe, affine index polynomial, trivial parity projection, chirality, and non-classicality of `K_{3.1}`.
- `PaperLib.KnotTheory.Virtual.fourCrossingEvenNonClassicalDiagram_def`, `PaperLib.KnotTheory.Virtual.fourCrossingEvenNonClassicalDiagram_indexPoly_separation`: separation of the affine index polynomial from Kauffman's odd writhe and Manturov's parity projection on `D₄`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


