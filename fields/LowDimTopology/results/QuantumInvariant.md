# Quantum Invariant

Area `PaperLib.LowDimTopology.QuantumInvariant` of DeepMind's PaperLib: 10 modules, 804 public theorems, 246 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DottedCobordism/Category` | 71 | The Dagger Category of Unoriented Dotted One-Cobordisms with Boundary |
| `DottedCobordism/Gluing` | 113 | Weighted Two-Involution Gluings and Two-Stage Contraction for Dotted Cobordisms |
| `DottedCobordism/Monoidal` | 65 | Symmetric Monoidal Structure, Bending, and Frobenius Trace on Dotted One-Cobordisms |
| `DottedCobordism/Universal` | 90 | Formal Power Series Evaluations and Universal Linearized Cobordism Categories |
| `KnottedTrivalentKontsevich` | 95 | Graded Formal Series, Infinitesimal Braided Towers, Drinfeld Associators, and the |
| `KnottedTrivalentKontsevichCore1` | 70 | Framed Trivalent Skeletons, Jacobi Diagram Algebras, and Metric Lie Weight Data |
| `KnottedTrivalentKontsevichCore2` | 21 | Framed Knotted Trivalent Graphs, Jacobi Diagram Algebras, Drinfeld Associators, and the |
| `SU2LevelKVerlindeST/ModularVerlindeFormula` | 33 | Modular `S`/`T` Matrices, Verlinde Formula, and Jeffrey Lens-Space WRT Formula for `SU(2)_k` |
| `TuraevViro/RacahWigner` | 155 | Racah–Wigner Quantum 6j-Symbols and Admissible Tetrahedra |
| `TuraevViro/SixJSystem` | 91 | Tetrahedral `6j`-Systems, Pentagon Reductions, and Homologically Trivial Subsystems |

### The Dagger Category of Unoriented Dotted One-Cobordisms with Boundary

`PaperLib.LowDimTopology.QuantumInvariant.DottedCobordism.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/DottedCobordism/Category.lean) · 71 public theorems · 15 definitions · 988 lines

This module constructs the skeletal dagger category `PaperLib.DottedCobordism.CobOne` of unoriented dotted 1-cobordisms with partitioned inner and outer boundary, modeled combinatorially by outer-boundary involutions, arc-invariant dot weights, and finitely supported closed-component histograms.

**Main definitions**

- `PaperLib.DottedCobordism.CobBoundary`, `PaperLib.DottedCobordism.CobOne`, `PaperLib.DottedCobordism.CobOne.isOneArc`, `PaperLib.DottedCobordism.CobOne.isTwoArc`, `PaperLib.DottedCobordism.CobOne.recast`, `PaperLib.DottedCobordism.CobOne.openPart`, `PaperLib.DottedCobordism.CobOne.closedPart`.
- `PaperLib.DottedCobordism.CobOne.id`, `PaperLib.DottedCobordism.CobOne.refl`, `PaperLib.DottedCobordism.CobOne.gluingSystem`, `PaperLib.DottedCobordism.CobOne.compOuterEquiv`, `PaperLib.DottedCobordism.CobOne.comp`.

**Main results**

- `PaperLib.DottedCobordism.CobOne.refl_refl`, `PaperLib.DottedCobordism.CobOne.refl_id`, `PaperLib.DottedCobordism.CobOne.refl_comp`, `PaperLib.DottedCobordism.CobOne.id_comp`, `PaperLib.DottedCobordism.CobOne.comp_id`, `PaperLib.DottedCobordism.CobOne.comp_assoc`.

**Literature-linked results**

- *theorem, related* — Brauer diagrams as fixed-point-free involutions (perfect matchings) of the boundary points, their composition, identities, and the anti-involution reversing source and target. (10 declarations; Lehrer & Zhang 2015)
- *theorem, related* — Dagger structure: the reflection is an involutive contravariant identity-on-objects functor. (3 declarations; Selinger 2010)

**Sources**: [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Lehrer & Zhang 2015](https://doi.org/10.4171/jems/558), *The Brauer category and invariant theory*; [Selinger 2010](https://doi.org/10.1007/978-3-642-12821-9_4), *A Survey of Graphical Languages for Monoidal Categories*; [Khovanov 2024](https://doi.org/10.1016/j.jpaa.2024.107689), *Decorated one-dimensional cobordisms and tensor envelopes of noncommutative recognizable power series*


### Weighted Two-Involution Gluings and Two-Stage Contraction for Dotted Cobordisms

`PaperLib.LowDimTopology.QuantumInvariant.DottedCobordism.Gluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/DottedCobordism/Gluing.lean) · 113 public theorems · 29 definitions · 1,455 lines

This module develops the finite dihedral gluing theory of weighted two-involution systems (`PaperLib.DottedCobordism.TwoInvGluing V`), providing the combinatorial engine for composing, tensoring, relabelling, and closing dotted 1-cobordisms and sheeted foams.

**Main definitions**

- `PaperLib.DottedCobordism.TwoInvGluing`, `Adj`, `compSetoid`, `Comp`, `compFinset`, `Outer`.
- `PaperLib.DottedCobordism.TwoInvGluing.walkPerm`, `halfWeight`, `arcDotSum`, `compDots`, `hasOuter`, `hasInner`, `isClosedInterval`, `isClosedCircle`, `newIntervals`, `newCircles`, `inducedArc`, `inducedDots`.
- `PaperLib.DottedCobordism.TwoInvGluing.outerMap`, `compMap`, `congr`, `sum`, `sumOuterEquiv`, `restrictGlue`, `stageTwo`, `totalGluing`, `stageOuterEquiv`.

**Main results**

- `PaperLib.DottedCobordism.TwoInvGluing.two_mul_arcDotSum`, `arcDotSum_union`, `arcDotSum_biUnion`, `two_mul_compDots`: exact additivity of half-edge dot weights on `arc`-invariant finsets and components.
- `PaperLib.DottedCobordism.TwoInvGluing.inducedArc_involutive`, `mk_compSetoid_outer_eq_iff`, `inducedArc_eq_self_iff`, `inducedDots_inducedArc`: induced boundary involution and dot weights.
- `PaperLib.DottedCobordism.TwoInvGluing.inducedArc_outerMap`, `inducedDots_outerMap`, `newIntervals_eq_of_equiv`, `newCircles_eq_of_equiv`, `sumOuterEquiv_inducedArc`, `inducedDots_sum`, `newIntervals_sum`, `newCircles_sum`: equivariant transport and disjoint-sum splitting.
- `PaperLib.DottedCobordism.TwoInvGluing.stageOuterEquiv_inducedArc`, `inducedDots_stageTwo`, `newIntervals_add_stageTwo`, `newCircles_add_stageTwo`: two-stage gluing contraction identities.

**Literature-linked results**

- *theorem, related* — Through-strands and closed loops produced by concatenating two matchings: the induced matching on the outer boundary and the count of closed components. (9 declarations; Lehrer & Zhang 2015)

**Sources**: [Lehrer & Zhang 2015](https://doi.org/10.4171/jems/558), *The Brauer category and invariant theory*; [Brauer 1937](https://doi.org/10.2307/1968843), *On Algebras Which are Connected with the Semisimple Continuous Groups*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*


### Symmetric Monoidal Structure, Bending, and Frobenius Trace on Dotted One-Cobordisms

`PaperLib.LowDimTopology.QuantumInvariant.DottedCobordism.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/DottedCobordism/Monoidal.lean) · 65 public theorems · 9 definitions · 1,320 lines

This module equips `PaperLib.DottedCobordism.CobOne` with horizontal disjoint union `PaperLib.DottedCobordism.CobOne.tensor`, source-to-target bending `PaperLib.DottedCobordism.CobOne.bend`, nested cup cobordisms `PaperLib.DottedCobordism.CobOne.cupCob`, and two-sided trace closure `PaperLib.DottedCobordism.CobOne.trace`, establishing strict monoidal functoriality, geometric cup-bending realization, Frobenius adjunction, and concrete 1-arc/cup gluing witnesses.

**Main definitions**

- `PaperLib.DottedCobordism.CobOne.tensorBoundaryEquiv`, `PaperLib.DottedCobordism.CobOne.tensor`, `PaperLib.DottedCobordism.CobOne.bendBoundaryEquiv`, `PaperLib.DottedCobordism.CobOne.bend`, `PaperLib.DottedCobordism.CobOne.cupCob`.
- `PaperLib.DottedCobordism.CobOne.traceGluing`, `PaperLib.DottedCobordism.CobOne.trace`, `PaperLib.DottedCobordism.CobOne.twoOneArcs`, `PaperLib.DottedCobordism.CobOne.dottedCup`.

**Main results**

- `PaperLib.DottedCobordism.CobOne.id_tensor_id`, `PaperLib.DottedCobordism.CobOne.tensor_id_zero`, `PaperLib.DottedCobordism.CobOne.recast_id_zero_tensor`, `PaperLib.DottedCobordism.CobOne.recast_tensor_assoc`, `PaperLib.DottedCobordism.CobOne.refl_tensor`, `PaperLib.DottedCobordism.CobOne.tensor_comp_tensor`.
- `PaperLib.DottedCobordism.CobOne.cupCob_eq_bend_id`, `PaperLib.DottedCobordism.CobOne.comp_tensor_id_cupCob`.
- `PaperLib.DottedCobordism.CobOne.trace_symm`, `PaperLib.DottedCobordism.CobOne.trace_refl`, `PaperLib.DottedCobordism.CobOne.refl_trace`, `PaperLib.DottedCobordism.CobOne.trace_eq_comp_refl_bend`, `PaperLib.DottedCobordism.CobOne.trace_zero_left`, `PaperLib.DottedCobordism.CobOne.trace_comp_left`, `PaperLib.DottedCobordism.CobOne.trace_comp_right`.
- `PaperLib.DottedCobordism.CobOne.dottedCup_zero`, `PaperLib.DottedCobordism.CobOne.trace_twoOneArcs_dottedCup`, `PaperLib.DottedCobordism.CobOne.comp_refl_dottedCup_twoOneArcs`, `PaperLib.DottedCobordism.CobOne.trace_dottedCup_self`, `PaperLib.DottedCobordism.CobOne.comp_refl_dottedCup_self`.

**Literature-linked results**

- *theorem, related* — Monoidal structure by disjoint union: unit, associativity, and the interchange law between composition and disjoint union. (7 declarations; Kock 2003)
- *theorem, related* — Compact closed structure: bending strands with cups identifies morphisms n -> m with states on n + m, and the trace closes a pair of morphisms into a scalar (closed diagram), symmetric and adjoint with respect to the dagger. (11 declarations; Selinger 2010)

**Sources**: [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Lehrer & Zhang 2015](https://doi.org/10.4171/jems/558), *The Brauer category and invariant theory*; [Selinger 2010](https://doi.org/10.1007/978-3-642-12821-9_4), *A Survey of Graphical Languages for Monoidal Categories*; [Turaev 1994](https://doi.org/10.1515/9783110883275), *Quantum Invariants of Knots and 3-Manifolds*


### Formal Power Series Evaluations and Universal Linearized Cobordism Categories

`PaperLib.LowDimTopology.QuantumInvariant.DottedCobordism.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/DottedCobordism/Universal.lean) · 90 public theorems · 41 definitions · 1,491 lines

This module develops formal power series evaluations `PaperLib.DottedCobordism.PowerSeriesEval` on closed dotted 1-cobordisms (`PaperLib.DottedCobordism.CobOne 0 0`), constructs the associated bilinear state-space pairings and nondegenerate universal state spaces `PaperLib.DottedCobordism.stateSpace`, and quotients the free linearized cobordism modules by the two-sided trace radical `PaperLib.DottedCobordism.homTraceRadical` to obtain the universal strict monoidal `R`-linear category `PaperLib.DottedCobordism.CobAlphaHom`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.DottedCobordism.PowerSeriesEval`, `PowerSeriesEval.evalClosed`, `PowerSeriesEval.linear`.
- `PaperLib.DottedCobordism.statePairing`, `stateRadical`, `stateSpace`, `stateSpacePairing`.
- `PaperLib.DottedCobordism.homTracePairing`, `homTraceRadical`, `CobAlphaHom`, `CobAlpha.mk`, `CobAlpha.id`, `CobAlpha.comp`, `CobAlpha.tensor`, `CobAlpha.refl`, `CobAlpha.bendIso`.
- `PaperLib.DottedCobordism.CobOne.oneArc`.

**Main results**

- `PaperLib.DottedCobordism.stateSpacePairing_nondegenerate`.
- `PaperLib.DottedCobordism.stateSpace_zero_finrank_linear`, `stateSpace_one_linearIndependent_iff`, `stateSpace_one_finrank_of_ne_zero`, `stateSpace_one_finrank_of_eq_zero`, `stateSpace_one_subsingleton_of_zero`.

**Literature-linked results**

- *theorem, related* — By construction the pairing induced on the quotient state spaces is symmetric and nondegenerate. (3 declarations; Blanchet, Habegger, Masbaum & Vogel 1995)
- *theorem, related* — Structure of the quotient category: composition, tensor product and reflection descend to the quotient, the induced pairing on hom spaces is nondegenerate, and bending identifies hom spaces with state spaces. (6 declarations; Khovanov 2024)
- *theorem, narrower than source* — Bases and Gram determinants of the hom spaces of Khovanov's theory of decorated unoriented one-dimensional cobordisms when both generating functions are linear; the Lean statements treat the state spaces with zero and one boundary point. (6 declarations; Im & Zimmer 2022)
- *theorem, related* — The pair of linear generating functions and the Gram matrix of the one-endpoint state space in the basis of undotted and once-dotted arcs. (6 declarations; Im & Zimmer 2022)

**Sources**: [Blanchet, Habegger, Masbaum & Vogel 1995](https://doi.org/10.1016/0040-9383(94)00051-4), *Topological quantum field theories derived from the Kauffman bracket*; [Khovanov 2024](https://doi.org/10.1016/j.jpaa.2024.107689), *Decorated one-dimensional cobordisms and tensor envelopes of noncommutative recognizable power series*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Im & Zimmer 2022](https://doi.org/10.2140/involve.2022.15.319), *One-dimensional topological theories with defects and linear generating functions*


### Graded Formal Series, Infinitesimal Braided Towers, Drinfeld Associators, and the

`PaperLib.LowDimTopology.QuantumInvariant.KnottedTrivalentKontsevich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/KnottedTrivalentKontsevich.lean) · 95 public theorems · 38 definitions · 1,480 lines

Combinatorial Kontsevich Integral of Framed Knotted Trivalent Graphs

**Public declarations** (extracted from source; the module docstring lists none)

`FormalSeries`, `HasOrderGe`, `map`, `mapBilin`, `exp`, `StrandTower`, `perm`, `tensorSeries`, `tensorRight3Hom`, `InfinitesimalBraidedTower`, `RMatrix`, `RMatrixInv`, `rev3`, `cyc312`, `swap12`, `Hom`, `DrinfeldAssociator`, `map_pentagon`, `map`, `AssocSite`, `KTGExpr`, `finAddAssocEquiv`, `finZeroAddSuccEquiv`, `finConnSumAssocEquiv`, `KTGRel`, `KTG`, `StrandSplicing`, `KontsevichTarget`, `twistFactor`, `braidPos`, `braidNeg`, `evalAssocSite`, `kontsevichIntegralExpr`, `kontsevichIntegral_respects_ktgRel`, `kontsevichIntegral`, `singularize`, `kontsevichIntegral_finiteType_vanishing`, `kontsevichIntegral_leadingSymbol`, `casimirTensor_fourT`, `LieStrandTower` …

**Literature-linked results**

- *theorem, exact match* — Textbook foundation module (KnottedTrivalentKontsevich): FormalSeries, StrandTower, InfinitesimalBraidedTower, DrinfeldAssociator, indexed KTG algebra, combinatorial Kontsevich integral, Vassiliev finite-type vanishing and leading-symbol theorems, and metric Lie algebra Casimir tower specialization (standard Lean axioms only). (51 declarations; Bar-Natan 1995)

**Sources**: [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*


### Framed Trivalent Skeletons, Jacobi Diagram Algebras, and Metric Lie Weight Data

`PaperLib.LowDimTopology.QuantumInvariant.KnottedTrivalentKontsevichCore1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/KnottedTrivalentKontsevichCore1.lean) · 70 public theorems · 55 definitions · 1,487 lines

This module formalizes the foundational combinatorial and algebraic structures for framed knotted trivalent graphs and Vassiliev weight systems:

1. Abstract framed trivalent skeletons (`FramedTrivalentSkeleton`) and their combinatorial operations (unknot, theta, tetrahedron, framing twists, disjoint union, and triangle moves), with handshaking lemmas (`even_numVertices`, `two_mul_numEdges`).
2. A trivalence bridge (`IsTrivalentKontsevich`, `isWeightDimensional_of_isTrivalentKontsevich_two`) to `KontsevichAdmissibleGraph`.
3. Uni-trivalent Jacobi diagrams (`JacobiDiagram`) on `m` strands, the space `JacobiSpace k m` modulo the AS, IHX, and STU relations (`jacobiRelSubmodule`, `stuDiagramS`, `stuDiagramT`, `stuDiagramU`), and metric Lie algebra / multi-strand representation data (`MetricLieAlgebra`, `MultiStrandRep`).

**Public declarations** (extracted from source; the module docstring lists none)

`FramedTrivalentSkeleton`, `numEdges`, `doubleEdgeFramingSum`, `even_numVertices`, `two_mul_numEdges`, `unknot`, `theta`, `tetraMate`, `tetrahedron`, `twistCircle`, `twistEdge`, `disjointUnionMate`, `disjointUnionFraming`, `disjointUnion`, `triangleLiftHalfEdge`, `triangleMoveMate`, `triangleMoveFraming`, `triangleMove`, `IsTrivalentKontsevich`, `isWeightDimensional_of_isTrivalentKontsevich_two`, `JacobiDiagram`, `JacobiHalfEdge`, `totalStrandLegs`, `degree`, `two_mul_degree`, `empty`, `singleChord`, `isolatedChord`, `swapInternal`, `ihxPerm`, `cycleIHX`, `HasInternalEdge`, `insertFin`, `insertTwoFin`, `stuPort`, `stuHalfEdgeEquivTURaw`, `stuDiagramTU`, `stuDiagramT`, `stuDiagramU`, `stuHalfEdgeEquivTU` …

**Literature-linked results**

- *theorem, exact match* — Trivalent Kontsevich admissible graphs (constant out-degree 2 at aerial vertices) and automatic weight-dimensionality on 2 boundary points. (4 declarations; Kontsevich 2003)

**Sources**: [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*; [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Kontsevich 2003](https://doi.org/10.1023/b:math.0000027508.00421.bf), *Deformation Quantization of Poisson Manifolds*


### Framed Knotted Trivalent Graphs, Jacobi Diagram Algebras, Drinfeld Associators, and the

`PaperLib.LowDimTopology.QuantumInvariant.KnottedTrivalentKontsevichCore2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/KnottedTrivalentKontsevichCore2.lean) · 21 public theorems · 10 definitions · 1,328 lines

Kontsevich Integral

**Public declarations** (extracted from source; the module docstring lists none)

`structConst`, `strandProd`, `allStrandsProd`, `stateScalar`, `weight`, `casimirTensor`, `weight_as`, `weight_ihx`, `strandProdInsert`, `stuAllStrandsInsert`, `weight_stu`, `freeWeight`, `weightSystem`, `weightSystem_ofDiagram`

**Literature-linked results**

- *theorem, exact match* — Textbook foundation module (KnottedTrivalentKontsevichCore2): Knotted Trivalent Graphs, Associators, and the Kontsevich Integral (1442 lines, 20 verified public declarations, standard Lean axioms only). (20 declarations; Bar-Natan 1995)

**Sources**: [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)00025-t), *On the Vassiliev knot invariants*


### Modular `S`/`T` Matrices, Verlinde Formula, and Jeffrey Lens-Space WRT Formula for `SU(2)_k`

`PaperLib.LowDimTopology.QuantumInvariant.SU2LevelKVerlindeST.ModularVerlindeFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/SU2LevelKVerlindeST/ModularVerlindeFormula.lean) · 33 public theorems · 12 definitions · 1,446 lines

Flags: 3 formalization caveats

Develops the `SU(2)_k` modular data (`r = k + 2 ≥ 3`): `su2SMatrix`, `su2TMatrix`, unitarity and projective `SL₂(ℤ)` relations (`su2LevelK_modularSMatrix_unitarySL2Z`), truncated Clebsch–Gordan fusion (`su2Fusion`, `verlindeFormula_su2k_clebschGordanExact`), the Verlinde genus-`g` closed form (`su2HandleMatrix`, `verlindeGenusG_su2k_dimensionClosedForm`), and Jeffrey's quadratic Gauss-sum formula for lens spaces separating `L(7, 1)` and `L(7, 2)` at `r = 7` (`jeffreySL2Matrix`, `wrtChainMatrix`, `wrtInvariant_lensSpace_gaussSumExact`, `wrtInvariant_lens71_ne_lens72`).

**Public declarations** (extracted from source; the module docstring lists none)

`su2SMatrix`, `su2SMatrix_apply`, `su2TMatrix`, `su2TMatrix_apply`, `su2Fusion`, `su2Fusion_def`, `su2FusionMatrix`, `su2FusionMatrix_apply`, `su2HandleMatrix`, `su2HandleMatrix_def`, `jeffreySL2Matrix`, `jeffreySL2Matrix_apply`, `jeffreyLensGaussSum`, `jeffreyLensGaussSum_of_three_le`, `sl2S`, `sl2S_apply`, `sl2T`, `sl2T_apply`, `sl2ChainMatrix`, `sl2ChainMatrix_nil`, `sl2ChainMatrix_cons`, `wrtChainMatrix`, `wrtChainMatrix_nil`, `wrtChainMatrix_cons`, `su2SMatrix_transpose`, `su2SMatrix_conjTranspose`, `su2SMatrix_mul_self`, `su2TMatrix_mul_conjTranspose`, `su2TMatrix_conjTranspose_mul`, `su2SMatrix_mul_su2TMatrix_cube`, `su2LevelK_modularSMatrix_unitarySL2Z`, `su2SMatrix_zero_pos`, `su2Fusion_comm`, `su2Fusion_symm_right`, `su2Fusion_zero_left`, `su2SMatrix_mul_div_zero`, `verlindeFormula_su2k_clebschGordanExact`, `su2Fusion_assoc`, `verlindeGenusG_su2k_dimensionClosedForm`, `verlindeGenusG_zero` …

**Literature-linked results**

- *theorem, exact match* — Explicit SU(2)_k (r = k + 2 ≥ 3) modular S- and T-matrices, symmetry, unitarity (S^2 = I), and projective SL_2(Z) relation (ST)^3 = c I. (6 declarations; Kirby & Melvin 1991)
- *theorem, close match* — Quantum-group modular data at root order r = k + 2 and chain-matrix evaluation of WRT invariants. (2 declarations; Reshetikhin & Turaev 1991)
- *theorem, exact match* — Chern–Simons modular S/T matrices for SU(2) at level k and Verlinde dimension of the genus-g conformal block space. (3 declarations; Witten 1989)
- *theorem, exact match* — Truncated SU(2)_k Clebsch–Gordan fusion coefficients, exact Verlinde formula N_{ab}^c = ∑_j S_{aj} S_{bj} S_{cj}^* / S_{0j}, and closed-form genus-g Verlinde dimension. (9 declarations; Verlinde 1988)
- *theorem, exact match* — Jeffrey's quadratic Gauss-sum formula for SU(2)_k WRT invariants of lens spaces L(p, q) and explicit separation of the homotopy-equivalent non-homeomorphic lens spaces L(7, 1) and L(7, 2) at r = 7. (6 declarations; Jeffrey 1992)

**Sources**: [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Turaev 2010](https://doi.org/10.1515/9783110221848), *Quantum Invariants of Knots and 3-Manifolds*; [Kirby & Melvin 1991](https://doi.org/10.1007/bf01232277), *The 3-manifold invariants of Witten and Reshetikhin-Turaev for sl(2, C)*; [Reshetikhin & Turaev 1991](https://doi.org/10.1007/bf01239527), *Invariants of 3-manifolds via link polynomials and quantum groups*; [Witten 1989](https://doi.org/10.1007/bf01217730), *Quantum field theory and the Jones polynomial*; [Verlinde 1988](https://doi.org/10.1016/0550-3213(88)90603-7), *Fusion rules and modular transformations in 2D conformal field theory*; [Jeffrey 1992](https://doi.org/10.1007/bf02097243), *Chern-Simons-Witten invariants of lens spaces and torus bundles, and the semiclassical approximation*


### Racah–Wigner Quantum 6j-Symbols and Admissible Tetrahedra

`PaperLib.LowDimTopology.QuantumInvariant.TuraevViro.RacahWigner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/TuraevViro/RacahWigner.lean) · 155 public theorems · 15 definitions · 1,136 lines

Flags: 5 formalization caveats

This module develops combinatorial admissibility of triples and tetrahedra, unit-circle and root-of-unity quantum-integer properties, canonical real-to-complex square roots, Turaev–Viro colour weights, and factorwise-root algebraic as well as single-radical complex Racah–Wigner quantum `6j`-symbols for Turaev–Viro state-sum invariants of `3`-manifolds.

**Main declarations**

- `PaperLib.TuraevViro.IsAdmissibleTriple`, `PaperLib.TuraevViro.IsAdmissibleTetrahedron`: level-`r` admissible face triples and tetrahedra, with computable `Decidable` instances, symmetric and Coxeter invariances, parity laws, denominator index bounds, and exact `ℚ`-cast half-spin bridges.
- `PaperLib.TuraevViro.racahAlpha`, `PaperLib.TuraevViro.racahBeta`: tetrahedral lower and upper summation bounds for the Racah–Wigner sum, satisfying `racahAlpha ≤ racahBeta` on admissible tetrahedra.
- `PaperLib.TuraevViro.turaevViroRoot`, `PaperLib.TuraevViro.realComplexSqrt`: the canonical `2r`-th root of unity `exp(π i / r)` and canonical complex square root of real numbers, together with reality and positivity of unit-circle quantum integers and quantum factorials.
- `PaperLib.TuraevViro.turaevViroWeight`, `PaperLib.TuraevViro.quantumFactorialSqrt`, `PaperLib.TuraevViro.racahDeltaAlg`, `PaperLib.TuraevViro.racahSumTerm`, `PaperLib.TuraevViro.racahSixJAlg`, `PaperLib.TuraevViro.evenRacahSixJAlg`: factorwise-root algebraic Racah–Wigner quantum `6j`-symbols over any field `K` and their `iUnit`-free even-colour specialization.
- `PaperLib.TuraevViro.racahDelta`, `PaperLib.TuraevViro.racahSixJ`, `PaperLib.TuraevViro.racahSixJ_eq_racahSixJAlg_of_pos`, `PaperLib.TuraevViro.racahSixJ_turaevViroRoot_eq_racahSixJAlg`: complex single-radical Racah–Wigner quantum `6j`-symbols and their exact agreement with `racahSixJAlg` on positive-chamber roots of unity.

**Literature-linked results**

- *theorem, exact match* — Factorwise-root algebraic and single-radical complex Racah–Wigner quantum 6j-symbols, nonvanishing denominators at primitive 2r-th roots, Coxeter S_4 symmetries, parity vanishing, and coincidence at exp(i*pi/r). (18 declarations; Turaev & Viro 1992; Kirillov & Reshetikhin 1990; Turaev 2010)

**Sources**: [Turaev & Viro 1992](https://doi.org/10.1016/0040-9383(92)90015-a), *State sum invariants of 3-manifolds and quantum 6j-symbols*; [Turaev 2010](https://doi.org/10.1515/9783110221848), *Quantum Invariants of Knots and 3-Manifolds*; [Matveev 2003](https://doi.org/10.1007/978-3-662-05102-3), *Algorithmic Topology and Classification of 3-Manifolds*; [Kirillov & Reshetikhin 1990](https://doi.org/10.1142/9789812798329_0012), *Representations of the algebra U_q(sl(2)), q-orthogonal polynomials and invariants of links*


### Tetrahedral `6j`-Systems, Pentagon Reductions, and Homologically Trivial Subsystems

`PaperLib.LowDimTopology.QuantumInvariant.TuraevViro.SixJSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/QuantumInvariant/TuraevViro/SixJSystem.lean) · 91 public theorems · 22 definitions · 996 lines

This module develops the combinatorial and algebraic theory of tetrahedral `6j`-systems underlying Turaev–Viro and Turaev–Viro type state-sum invariants of `3`-manifolds: the `Equiv.Perm (Fin 4)` action on `Fin 6`-indexed edge colourings `(i, j, k, l, m, n)` of a `3`-simplex and its Coxeter transposition generators, the canonical `Pi.Lex` orbit minimum `tetrahedralOrbitMin`, Matveev's Biedenharn–Elliott pentagon systems with symmetry and outer-face admissibility reductions, and Sokolov's homologically trivial even-colour subsystem correspondence with `Fin 2` benchmarks.

**Main declarations**

- `PaperLib.TuraevViro.sixTupleOf`, `PaperLib.TuraevViro.applySixTuple`, `PaperLib.TuraevViro.tetrahedralEdge`, `PaperLib.TuraevViro.tetrahedralEdgePerm`, `PaperLib.TuraevViro.tetrahedralAct`, `PaperLib.TuraevViro.IsTetrahedrallySymmetric`, `PaperLib.TuraevViro.isTetrahedrallySymmetric_iff`, `PaperLib.TuraevViro.tetrahedralOrbitMin`.
- `PaperLib.TuraevViro.biedenharnElliottLHS`, `PaperLib.TuraevViro.biedenharnElliottRHS`, `PaperLib.TuraevViro.IsBiedenharnElliott`, `PaperLib.TuraevViro.IsTuraevViroSystem`, `PaperLib.TuraevViro.IsTuraevViroSystem.compEquiv`, `PaperLib.TuraevViro.IsTuraevViroSystem.map`, `PaperLib.TuraevViro.biedenharnElliott_of_not_outer_adm`, `PaperLib.TuraevViro.isBiedenharnElliott_of_reduced`.
- `PaperLib.TuraevViro.evenFinEmbed`, `PaperLib.TuraevViro.evenWeight`, `PaperLib.TuraevViro.evenSixJ`, `PaperLib.TuraevViro.IsTuraevViroSystem.evenRestriction`, `PaperLib.TuraevViro.homologicallyTrivialWeight`, `PaperLib.TuraevViro.homologicallyTrivialSixJ`, `PaperLib.TuraevViro.isTuraevViroSystem_homologicallyTrivial_iff`, `PaperLib.TuraevViro.zmod2Weight`, `PaperLib.TuraevViro.zmod2SixJ`, `PaperLib.TuraevViro.isTuraevViroSystem_zmod2`.

**Literature-linked results**

- *theorem, exact match* — S_4 tetrahedral action and 3-Coxeter-generator characterization, canonical lexicographic orbit minima, Matveev's Turaev–Viro type 6j-system axioms, and outer-face/symmetry reductions of the Biedenharn–Elliott equations. (15 declarations; Turaev & Viro 1992; Matveev 2003; Biedenharn 1952)
- *theorem, exact match* — Sokolov's homologically trivial even-colour subsystem theorem (2i restriction and zero-extension equivalence under face-sum parity), plus Fin 2 untwisted Z/2Z cohomology and parity-sharpness benchmarks. (13 declarations; Sokolov 1996; Matveev 2003)

**Sources**: [Turaev & Viro 1992](https://doi.org/10.1016/0040-9383(92)90015-a), *State sum invariants of 3-manifolds and quantum 6j-symbols*; [Matveev 2003](https://doi.org/10.1007/978-3-662-05102-3), *Algorithmic Topology and Classification of 3-Manifolds*; [Biedenharn 1952](https://doi.org/10.1002/sapm1952311287), *An Identity Satisfied by the Racah Coefficients*; [Sokolov 1996](https://doi.org/10.4153/cmb-1996-055-1), *The Turaev-Viro Invariant for 3-Manifolds is a Sum of Three Invariants*


